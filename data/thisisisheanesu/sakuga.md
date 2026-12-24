# thisisisheanesu/sakuga

## Resumen

Sakuga es un sistema de generacion de video texto-a-video orientado a animacion de estilo anime y storybook, desarrollado por el usuario de Hugging Face thisisisheanesu. A diferencia de los modelos generativos convencionales, combina dos redes neuronales pequenas (unos 10 millones de parametros en total, entrenadas desde cero sin pesos preentrenados) con un motor procedural escrito a mano en Python y en Rust/WebAssembly para el navegador. El problema que resuelve es la generacion de clips animados de 5 segundos (o peliculas mas largas con `--seconds 0`) a 1080p de forma completamente offline, sin descargar modelos externos ni requerir GPU de alta gama.

El sistema separa la comprension del prompt (`reader.pt`, 1,9 M de parametros) de la generacion visual (`sakuga.pt`, 8,1 M de parametros), y delega la coreografia, el dibujo de personajes, animales, lugares y efectos a codigo procedural. Es relevante porque demuestra una via alternativa a los modelos de difusion para video: modelos minusculos combinados con reglas deterministas, ejecutables en un portatil con grafica integrada Intel UHD 620 y en el navegador via WebGL/WebAssembly.

El proyecto se publica bajo licencia Apache 2.0, soporta unicamente ingles y su repositorio ocupa 0,1 GB. La model card no reporta cifras de benchmarks ni detalles de la arquitectura interna de las dos redes neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: dos redes neuronales pequenas (`sakuga.pt`, `reader.pt`) mas motor procedural determinista en Python y Rust/WebAssembly; arquitectura interna de las redes no disponible |
| Parametros totales | Aproximadamente 10 M (8,1 M en `sakuga.pt` + 1,9 M en `reader.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt se procesa por reglas y un lector neuronal; no se declara ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (archivos `.pt`, presumiblemente PyTorch) |

## Arquitectura y entrenamiento

Sakuga no es un modelo generativo de difusion ni un transformer de video al uso. El pipeline consta de cinco etapas: (1) `lexicon.py` corrige ortografia y sustituye palabras desconocidas por sinonimos dibujables usando `words.json.gz`; (2) `reader.pt` (1,9 M de parametros) extrae del texto quien aparece, su aspecto, acciones, y cambios de lugar, hora o clima; (3) `stage.py` convierte esa lectura en escenas, coreografia y planos mediante reglas escritas a mano; (4) `sakuga.pt` (8,1 M de parametros) pinta fondos y redibuja objetos de la biblioteca para ajustarse al prompt, apoyandose en modulos procedurales (`odd.py`, `motions.py`, `acts.py`, `gear.py`, `camera.py`, `render.py`, `character.py`, `actors.py`, `animals.py`, `creatures.py`, `things.py`, `objects2d.py`, `places.py`); (5) opcionalmente con `--look 3d`, los modulos `sculpt.py`, `creatures3d.py`, `objects3d.py`, `sets.py`, `solid.py` y `shaders3d.py` construyen figuras 3D a partir de solidos fusionados, con camara en movimiento, sombras suaves, profundidad de campo y desenfoque de movimiento.

Segun la model card, ambos modelos se entrenaron desde cero sin pesos preentrenados. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los datos auxiliares de vocabulario derivan de Open English WordNet 2025 (CC BY 4.0, reducido a listas de palabras y un mapeo) y las frecuencias de palabras provienen de los captions de `alfredplpl/anime-with-caption-cc0` (CC0), sin usar imagenes de ese conjunto. La generacion de personajes, animales (70 con cuerpo propio), lugares (mas de 30 escenas), acciones (mas de 60 verbos) y objetos (mas de 20 objetos agarrables) se implementa mediante codigo escrito a mano, no aprendido.

## Capacidades

- Generacion de texto a video de clips de 5 segundos a 1080p, con opcion de peliculas mas largas via `--seconds 0` y `--limit` (por defecto 60 s).
- Estilo storybook-anime con pintura procedural; opcion `--look 3d` con figuras modeladas, camara movil, sombras suaves, profundidad de campo y motion blur.
- Control de temporalidad y ritmo: `--seed` cambia el fondo, `--fps 60` o `--fps 24`, `--samples` (por defecto 8 en 3D) para el promediado de imagenes por fotograma.
- Hasta cuatro personajes simultaneos; 70 animales con cuerpos propios (gatos, perros, osos, aves, animales de granja y safari, vida marina, dragon, dinosaurio, unicornio); criaturas especiales (sirenas, ranas, aliens, fantasmas, goblins, esqueletos, zombis, robots, ciborgs, monstruos).
- Objetos animados (zapato, tetera, pizza, banana, cactus, tostadora, calabaza, hamburguesa) que cobran vida; comida que se come bocado a bocado.
- Lugares predefinidos: prado, ciudad, playa, lago, santuario, panaderia, bambu, bano, dormitorio, puente, carnaval, castillo, cueva, aula, desierto, mazmorra, granja, bosque, pasillo, puerto, casa encantada, jungla, cocina, laboratorio, biblioteca, mercado, parque, azotea, habitacion, ruinas, mar, espacio, estadio, pantano y volcan; condiciones de dia/amanecer/atardecer/anochecer/noche y precipitacion (lluvia, nieve, petalos, hojas, luciernagas).
- Mas de 60 acciones, incluyendo caminar, correr, saltar, sentarse, arrodillarse, saludar, luchar, hablar, sonrei, llorar, abrazar, bailar, volar, comer, beber, leer, senalar, perseguir, montar, dar, lanzar, robar, cocinar, y acciones adicionales como mortal, rueda lateral, aclamar, aplaudir, trepar, cavar, explotar, desmayo, pescar, flotar, montar escoba, crecer, martillar, esconderse, saltar a la cuerda, patear balon, pasear, levantar, marchar, derretirse, musica, pintar, tirar, empujar, flexiones, rodar, saludo militar, temblar, encoger hombros, cantar, patinar, deslizarse, acechar, estornudar, girar, estirarse, barrer, nadar, andar de puntillas, transformarse y tropezar.
- Objetos agarrables: comidas, flor, paraguas, globo, pelota, regalo, farol, gema, moneda, telefono, carta, bolsa, llave, guitarra, varita, osito, hueso, piedra, bola de nieve, libro, taza y corazon.
- Ejecucion 100% offline en escritorio y en navegador via WebAssembly/WebGL.
- No soportado: jugar a juegos, construir cosas, y herramientas u objetos fuera de las listas cerradas; el programa imprime que ha omitido.

## Casos de uso

- Prototipado rapido de escenas anime en navegador: la demo publica en `sakuga-cmt.pages.dev` ejecuta todo en el dispositivo del usuario, util para previsualizar prompts sin coste de inferencia en servidor ni envio de datos.
- Generacion de cortinillas y bumpers animados: con clips de 5 segundos a 1080p y `--seed` para variar fondos, se pueden producir cortinillas para canales, podcasts o redes sociales sin GPU dedicada.
- Storyboards animados para preproduccion audiovisual: `--seconds 0` permite peliculas de hasta 60 s que siguen una historia multi-escena ("At sunset a young hero... Later, at night..."), util para comunicar ideas antes de producir animacion real.
- Educacion y demostraciones en el aula: al ejecutarse offline con Python y ffmpeg y caber en grafica integrada Intel UHD 620, es adecuado para entornos educativos sin acceso a la nube.
- Creacion de contenido infantil y cuentos visuales: el estilo storybook y el vocabulario limitado a objetos y acciones dibujables reducen la incertidumbre visual, adecuado para cuentos interactivos con hasta cuatro personajes.
- Integracion en pipelines deterministas de contenido: al no depender de modelos descargados y combinar reglas escritas a mano con redes pequenas, el resultado es reproducible con `--seed` y auditable (imprime cada correccion y omision), lo que facilita pruebas automaticas y CI/CD.
- Videos renderizados en cliente para aplicaciones web: la version `web/` y `engine/` basada en WebAssembly y WebGL permite incrustar generacion de video en el navegador sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en escritorio: validada en un portatil con grafica integrada Intel UHD 620; el modelo completo son unos 10 M de parametros, por lo que cabe sobradamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) o iGPU es suficiente. No se requiere A100 ni H100.
- Opciones de despliegue: script de linea de comandos (`python release/generate.py`) con `requirements.txt` y ffmpeg en el PATH; version navegador en `web/` y `engine/` con Rust, WebAssembly y WebGL. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la demo en navegador con Intel UHD 620 se muestra a 8x de velocidad para el dibujado y reproduccion a velocidad normal para los clips terminados; no se publican cifras formales de latencia ni de fotogramas por segundo. El render admite `--fps 60` (por defecto) o `--fps 24`.

## Comparativa con modelos similares

No disponible. La model card no reporta comparaciones con otros modelos de texto-a-video, y las alternativas habituales (Sora, Veo, Runway, Stable Video Diffusion) no son comparables en arquitectura, tamano (millones frente a miles de millones de parametros) ni enfoque (generativo frente a procedural hibrido).

## Limitaciones y advertencias

- Arquitectura mayoritariamente basada en reglas: solo un numero cerrado de animales, lugares, acciones, objetos y alimentos; lo que no esta en las listas se omite o se sustituye por el pariente mas cercano y se informa por consola.
- No soporta jugar a juegos, construir cosas ni herramientas u objetos fuera de las listas cerradas.
- Solo ingles; el lexicon corrige ortografia y cambia palabras desconocidas por otras dibujables, lo que puede alterar la intencion original del prompt.
- Clips estandar de 5 segundos; para historias mas largas se ajustan pausas y velocidades, y si no basta se eliminan las ultimas acciones, lo que puede degradar la narrativa.
- Sin datos publicados de sesgos, alucinacion, evaluacion cuantitativa ni benchmarks; no hay evidencia categorica del rendimiento fuera de la demo del autor.
- Licencia Apache 2.0 permite uso comercial, pero los datos derivados de Open English WordNet 2025 (CC BY 4.0) llevan obligacion de atribucion; los captions de `alfredplpl/anime-with-caption-cc0` son CC0.
- Proyecto con 0 descargas y 1 like en el momento de la consulta, actualizado el mismo dia de la consulta: madurez y soporte comunitario muy limitados.
- Requiere ffmpeg en el PATH en la version de linea de comandos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thisisisheanesu/sakuga
- Demo en navegador: https://sakuga-cmt.pages.dev/
- Demostracion en video: https://huggingface.co/thisisisheanesu/sakuga/resolve/main/examples/demo.mp4
- Open English WordNet 2025: https://en-word.net
- Dataset de captions CC0: https://huggingface.co/alfredplpl/anime-with-caption-cc0
