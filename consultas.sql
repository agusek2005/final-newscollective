SHOW DATABASES;

use  `bd-newscollective`;  
show tables;

INSERT INTO usuario (id, username, email, pass, tipo_usuario) 
VALUES
(NULL, 'luna_star22', 'luna22@gmail.com', 'Luna!2025', 'usuario'),
(NULL, 'tom_rivera89', 'tomr89@outlook.com', 'Tom_Rev#98', 'usuario'),
(NULL, 'jessie_moon', 'jessie.moon@hotmail.com', 'Jmoon*74', 'usuario'),
(NULL, 'kevin_gamer_x', 'kevx92@gmail.com', 'K3v!nGame', 'usuario'),
(NULL, 'sofia.skyline', 'sofia_skyline@yahoo.com', 'Sofi2025#', 'usuario'),
(NULL, 'marco_travels', 'marco.t@gmail.com', 'Marco_TvL!', 'usuario'),
(NULL, 'natalie_reads', 'nat.reads@mail.com', 'Read#Nat21', 'usuario'),
(NULL, 'rolo_mix33', 'rolo.mix33@gmail.com', 'RoloMix33!', 'usuario'),
(NULL, 'cata_wave_7', 'cata.wave@yahoo.com', 'C@taW7ve', 'usuario'),
(NULL, 'felix_builds', 'felix.builds@outlook.com', 'BuilD@Felix', 'usuario'),
(NULL, 'vicky_artpop', 'vicky.artpop@mail.com', 'V!ckyP0p', 'admin'),
(NULL, 'leo_dancer_01', 'leo.d01@gmail.com', 'DanceLeo_01', 'admin'),
(NULL, 'maya_lens', 'maya.lens@outlook.com', 'MayaL3ns#', 'usuario'),
(NULL, 'tony.pixels', 'tony.pixels@mail.com', 'Tpix!2025', 'admin'),
(NULL, 'andrea.zeta', 'andrea.zeta@gmail.com', 'AZeta_88', 'usuario'),
(NULL, 'chris_wolf24', 'chriswolf24@live.com', 'Wolfie!24', 'usuario'),
(NULL, 'emma.noir', 'emma.noir@yahoo.com', 'Emm@Noir2025', 'usuario'),
(NULL, 'bruno_coder21', 'bruno21@code.com', 'C0derBrun0', 'admin'),
(NULL, 'mila.voice', 'mila.voice@mail.com', 'Voice*Mila1', 'usuario'),
(NULL, 'dan_rush90', 'dan.rush90@gmail.com', 'Rush_90Dan!', 'usuario');



SELECT * FROM usuario;

INSERT INTO categoria (id, nombre)
VALUES
(NULL,'politica'),
(NULL,'economia'),
(NULL,'deportes'),
(NULL,'entretenimiento'),
(NULL,'mundo'),
(NULL,'espectaculos'),
(NULL,'juegos');

SELECT * FROM categoria;

INSERT INTO post (id, id_usuario, id_categoria, fechahora, titulo, textarea, img, estado) 
VALUES
(NULL, '18', '2', '2025-06-12 04:09:12.000000','JPMorgan advierte sobre la economía de EE.UU.',
'Jamie Dimon, CEO de JPMorgan Chase, expresó preocupaciones sobre la estabilidad económica de EE.UU. en el segundo semestre de 2025, señalando que los efectos de los estímulos fiscales están desapareciendo y que podría haber señales de recesión si la inflación persiste.',
'https://media.ambito.com/p/c723ef5399ffec5571c937c9aefa7818/adjuntos/239/imagenes/039/981/0039981733/jp-morganjpg.jpg', 'oculto'),
(NULL, '19', '3', '2025-06-12 05:04:12.000000','Baller League indoor definirá su Final Four en Londres',
'La Baller League, una liga emergente de fútbol indoor, anunció que su Final Four se disputará en el O2 Arena de Londres. Este torneo ha ganado popularidad por su formato dinámico y su combinación de deporte, espectáculo y cultura urbana.',
'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSxj9P4vHUXDI-lJjQMPzb50H9wFA0DppMljQ&s', 'publico'),
(NULL, '9', '3', '2025-06-12 05:27:12.000000','Craig Kimbrel firma con los Texas Rangers',
'El veterano lanzador Craig Kimbrel ha firmado un contrato con los Texas Rangers. El equipo busca reforzar su bullpen con su experiencia, luego de una destacada carrera en equipos como los Braves y los Red Sox.',
'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSpvmYj1BqE-jMYCoRRixdxAuYDpkcAFNZFaQ&s', 'publico'),
(NULL, '2', '3', '2025-06-12 06:10:12.000000','Jazz Chisholm Jr. responde tras entrada violenta',
'Durante un juego tenso entre Yankees y Royals, Jazz Chisholm Jr. reaccionó ante una entrada agresiva de un rival, advirtiendo públicamente que si la situación se repite, tomará represalias. El incidente generó opiniones divididas en redes sociales.',
'https://a57.foxnews.com/static.foxnews.com/foxnews.com/content/uploads/2024/10/896/500/jazz-hr-1.jpg?ve=1&tl=1', 'oculto'),
(NULL, '8', '3', '2025-06-12 06:45:12.000000','Caleb Williams brilla en prácticas de los Bears',
'Caleb Williams, mariscal de campo novato de los Chicago Bears, dejó una gran impresión en los entrenamientos organizados por el equipo. Los entrenadores destacaron su precisión y liderazgo, generando altas expectativas para la temporada.',
'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQUAUVJNMxK3DVRJq3mYyJaI8-xtPImVweOoQ&s', 'publico'),
(NULL, '2', '4', '2025-06-12 07:25:12.000000','Katy Perry continúa con su gira “The Lifetimes Tour”',
'Katy Perry está en plena gira mundial “The Lifetimes Tour”, que inició en abril de 2025. Destacan las funciones en México, Estados Unidos, Europa y Sudamérica, incluyendo shows en Buenos Aires en septiembre, con una puesta en escena inspirada en videojuegos y luces espectaculares.', 
'https://www.lasrosas.com.ar/portal/wp-content/uploads/katy-perry.webp', 'oculto'),
(NULL, '8', '2', '2025-06-12 09:05:12.000000','Pakistán proyecta crecimiento de 3.6% en FY25',
'El gobierno de Pakistán proyecta un crecimiento económico del 3.6% para el año fiscal 2025. Aunque se espera una mejora gracias a la producción agrícola, el país enfrenta retos como la inflación y la deuda externa.',
'https://upload.wikimedia.org/wikipedia/commons/thumb/3/32/Flag_of_Pakistan.svg/800px-Flag_of_Pakistan.svg.png', 'oculto'),
(NULL, '2', '5', '2025-06-12 09:58:12.000000','OTAN aprueba nueva estrategia en ciencia y tecnología',
'La OTAN presentó su nueva estrategia de ciencia y tecnología, que busca impulsar el desarrollo de capacidades en inteligencia artificial, computación cuántica y biotecnología. El plan tiene como objetivo mantener la superioridad tecnológica frente a rivales globales.',
'https://upload.wikimedia.org/wikipedia/commons/3/37/Flag_of_NATO.svg', 'oculto'),
(NULL, '7', '2', '2025-06-12 10:30:12.000000','Banco Mundial alerta por el crecimiento global más lento',
'Según el Banco Mundial, la economía global está creciendo al ritmo más lento desde la crisis financiera de 2008. Se han revisado a la baja las proyecciones de crecimiento en más del 70 % de los países, citando factores como conflictos geopolíticos y presión inflacionaria.',
'https://fce.uncuyo.edu.ar/cache/social-share_732_1296.jpg', 'oculto'),
(NULL, '18', '1', '2025-06-12 04:10:12.000000','Argentina trasladará su embajada en Israel a Jerusalén en 2026',
'El presidente Javier Milei anunció durante su visita al parlamento israelí que Argentina trasladará oficialmente su embajada de Tel Aviv a Jerusalén en 2026, marcando un cambio diplomático significativo en su política exterior y alineándose con naciones que reconocen a Jerusalén como capital de Israel.', 
'https://s.france24.com/media/display/b5891690-e594-11ee-8993-005056a90284/w:1280/p:16x9/03-18-24%20Milei.JPG', 'publico'),
(NULL, '20', '6', '2025-06-12 12:05:12.000000','Google Pixel añade funciones de IA gratis',
'Google presentó nuevas funciones de inteligencia artificial en su línea Pixel, incluyendo Gemini Nano, una herramienta de resumen de llamadas y mejoras en seguridad. Las funciones estarán disponibles gratuitamente en su próxima actualización.',
'https://media.es.wired.com/photos/66bb9f0ee20db28291214689/16:9/w_2560%2Cc_limit/Google-Pixel-9-Series-SOURCE-Julian-Chokkattu.jpg', 'publico'),
(NULL, '8', '2', '2025-06-12 13:00:12.000000','Mistral lanza asistente de codificación empresarial','Mistral AI lanzó un asistente de programación diseñado para empresas, ofreciendo integración local y privacidad avanzada. Este nuevo competidor de Copilot busca posicionarse como la solución preferida para desarrollo de software corporativo.',
'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTVqppTxIQGPa6tsK6PLZikJzS5_SCywJPDsg&s', 'oculto');

SELECT * FROM post;

INSERT INTO likep (id, id_usuario, id_post) 
VALUES 
(NULL, 12, 89), 
(NULL, 17, 85),
(NULL, 3, 95),
(NULL, 5, 92),
(NULL, 15, 87),
(NULL, 1, 86),
(NULL, 10, 96),
(NULL, 4, 93),
(NULL, 6, 88),
(NULL, 11, 90),
(NULL, 14, 94),
(NULL, 16, 91);


SELECT * FROM likep;

INSERT INTO dislike (id, id_usuario, id_post) 
VALUES 
(NULL, 12, 89), 
(NULL, 17, 85),
(NULL, 3, 95),
(NULL, 5, 92),
(NULL, 15, 87),
(NULL, 1, 86),
(NULL, 10, 96),
(NULL, 4, 93),
(NULL, 6, 88),
(NULL, 11, 90),
(NULL, 14, 94),
(NULL, 16, 91);

SELECT * FROM dislike;
-- Actualizar contraseñas de usuarios
UPDATE usuario SET pass = "juanfer10" WHERE id = 1;
UPDATE usuario SET pass = "Luna2025" WHERE id = 3;

-- ver los posts de un usuario
SELECT * from post where id_usuario = 2;

-- ver los posts públicos
SELECT * from post where estado = "publico";

-- ver los likes de un post
SELECT * from likep where id_post = 91;

-- ver las notiticas que publico un usuario
SELECT * from post where id_usuario = 8;

-- ver los usuarios que postearon y sus posts
select * from usuario INNER join post on usuario.id = post.id_usuario;

-- ver los ususarios que tienen una o en su username
select * from usuario where username LIKE "%o%";

-- ver los post y quien le dio like
SELECT * from post 
INNER JOIN likep on post.id = likep.id_post 
inner JOIN usuario on usuario.id = likep.id_usuario;

-- ver los post y su categoria
SELECT * from post inner join categoria on post.id_categoria = categoria.id;

-- ver los post de la categoria economia
SELECT * from post 
inner join categoria on post.id_categoria = categoria.id 
where categoria.nombre = "economia";

SELECT username as nombre_usuario from usuario;



select * from  post 
ORDER BY  id_usuario asc;

select usuario.username, post.titulo from usuario inner join post on usuario.id = post.id_usuario;

ALTER TABLE usuario MODIFY pass VARCHAR(255) NOT NULL;

INSERT INTO usuario (id, username, email, pass, tipo_usuario) 
VALUES
(NULL, 'miguel57', 'miguel57@gmail.com', 'Miguel57', 'admin');

SELECT * FROM usuario;


