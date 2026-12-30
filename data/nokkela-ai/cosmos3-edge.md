# nokkela-ai/Cosmos3-Edge

## Resumen

Cosmos3-Edge es un modelo fundacional "omnimodal" de mundo fisico desarrollado por NVIDIA, distribuido en Hugging Face como fork independiente por nokkela-ai. Forma parte de la familia Cosmos 3, orientada a IA fisica: robotica, conduccion autonoma y entornos industriales o de fabrica. El modelo acepta combinaciones de texto, imagen y trayectorias de accion, y genera texto, imagen, video y acciones, lo que lo convierte en una pieza para simulacion, prediccion de futuro y aprendizaje de politicas encarnadas.

Arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: una torre autorregresiva para tokens discretos (texto) y una torre de difusion para generacion multimodal continua (imagen, video, audio y acciones mediante denoising iterativo). El modelo declara 4.000 millones de parametros entrenables y una ventana de texto de 4096 tokens.

Su relevancia actual radica en que unifica comprension y generacion multimodal en un unico marco con soporte nativo en vLLM, vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers, y con una licencia OpenMDW 1.1 que permite uso comercial. Es un checkpoint de tipo "Edge", pensado para despliegues con requisitos de recursos mas contenidos dentro de la suite Cosmos 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusion |
| Parametros totales | 4B (parametros entrenables declarados por el autor) |
| Parametros activos | no disponible (no se declara como MoE disperso) |
| Longitud de contexto | 4096 tokens (texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (licencia "other" en metadatos) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,2 GB |
| Modalidades de entrada | texto, imagen (jpg, png, jpeg, webp), trayectoria de accion (JSON) |
| Modalidades de salida | texto, imagen (JPG), video (MP4), accion (JSON) |
| Resolucion de imagen | 256p y 480p; ratios 16:9, 4:3, 1:1, 3:4, 9:16 |
| Longitud de secuencia de accion | 16 a 400 |
| Modelo base | nvidia/Cosmos3-Edge |

## Arquitectura y entrenamiento

Cosmos3 se construye sobre una arquitectura Mixture-of-Transformers con dos torres: una torre autorregresiva que genera texto mediante decodificacion next-token estandar, y una torre de difusion que sintetiza modalidades no textuales (imagen, video, audio y acciones) mediante denoising iterativo. Este diseno permite modelar modalidades heterogeneas dentro de un mismo marco preservando el mecanismo de generacion mas adecuado para cada una.

El modelo se desarrollo sobre el Cosmos Framework de NVIDIA. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones especificas de decodificacion especulativa o atencion lineal. La entrada de acciones admite dimensiones especificas por "embodiment": movimiento de camara general (9D), vehiculo autonomo (9D), movimiento egocentrico (57D), brazo Franka Panda simple con pinza RobotiQ (10D), doble Franka Panda con RobotiQ (20D), Agibot (29D), UR (10D), Google Robot (10D), WidowX 250 (10D) y UMI (10D).

## Capacidades

- Generacion de texto autorregresiva con ventana de 4096 tokens.
- Generacion de imagen en resoluciones 256p y 480p con cinco relaciones de aspecto.
- Generacion de video en formato MP4 a partir de texto, imagen o trayectorias de accion.
- Generacion de audio (mencionada en la descripcion de la familia Cosmos3 como modalidad soportada por el marco omnimodal).
- Generacion y prediccion de trayectorias de accion para multiples "embodiments" roboticos y de conduccion.
- Comprension multimodal: interpretacion conjunta de texto, imagen y accion.
- Simulacion de mundo y prediccion de futuro para entornos fisicos.
- Razonamiento sobre acciones ("action reasoning") para politicas encarnadas.
- Integracion con frameworks de inferencia: vLLM, vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers.
- No se documenta soporte de tool calling, function calling ni modo de pensamiento explicito.

## Casos de uso

- Simulacion de entornos roboticos: el modelo genera video y acciones coherentes a partir de una trayectoria de entrada, util para previsualizar el resultado de una politica antes de ejecutarla en hardware real.
- Prediccion de futuro en conduccion autonoma: con entrada de trayectoria 9D de vehiculo autonomo, el modelo puede generar video del entorno esperado para validar planes de conduccion.
- Generacion de datos sinteticos para entrenamiento: produce pares imagen/video/accion etiquetados que alimentan el entrenamiento de politicas encarnadas sin necesidad de capturar datos reales.
- Aumento de datasets de robotica: a partir de una trayectoria existente de un brazo Franka Panda (10D o 20D), el modelo genera variaciones de video para ampliar la cobertura del dataset.
- Prototipado de politicas en entornos de fabrica: el soporte de "embodiments" como Agibot, UR o WidowX 250 permite simular tareas industriales concretas antes de desplegar en planta.
- Investigacion en world models: el modelo sirve como base para experimentos de comprension y generacion de mundo fisico, con pesos abiertos y licencia que permite uso academico y comercial.
- Generacion de video creativo condicionado por imagen: dada una imagen de entrada (256p o 480p) y una descripcion textual, se genera un clip MP4 coherente, aprovechando la torre de difusion.
- Evaluacion de "embodied AI": el modelo puede actuar como simulador de referencia para comparar politicas de control entrenadas por otros equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados de benchmark se actualizaron el 25 de agosto de 2026, pero no incluye cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 9,2 GB en pesos safetensors, pero la model card no declara requisitos de VRAM ni cuantizaciones soportadas.
- GPU recomendadas: no disponible. El autor no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; no se puede confirmar sin datos de cuantizacion ni de requisitos de memoria.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers, segun las etiquetas y la model card.
- Latencia y throughput: no disponible.
- Nota: el recuento de parametros (4B) proviene de la model card; el tamano del repositorio y los parametros no deben usarse para inferir VRAM sin datos adicionales del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokkela-ai/Cosmos3-Edge (este) | 4B | 4096 tokens (texto) | texto, imagen, video, audio, accion | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge (modelo base) | 4B | 4096 tokens (texto) | texto, imagen, video, audio, accion | OpenMDW 1.1 | Hugging Face |
| Otros modelos de la familia Cosmos3 | no disponible | no disponible | omnimodal | OpenMDW 1.1 | Coleccion nvidia/cosmos3 |
| Alternativas de world models de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos competidores en la informacion proporcionada. La comparativa mas directa posible es con el modelo base nvidia/Cosmos3-Edge, del que este repositorio es un fork independiente; las diferencias concretas entre ambos no estan documentadas en el material disponible.

## Limitaciones y advertencias

- Es un fork independiente ("independent copy by Nokkela.AI") del modelo nvidia/Cosmos3-Edge; no se documentan cambios respecto al original, por lo que la reproducibilidad y el soporte dependen del fork.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion; al ser un modelo generativo multimodal, la generacion de video, imagen y acciones puede producir contenido fisicamente inconsistente.
- No se documentan idiomas soportados; el rendimiento multilingue es desconocido.
- La entrada de imagen no admite escala de grises (solo RGB de 8 bits por canal en sRGB).
- La entrada de accion solo funciona con los "embodiments" listados; otros robots o dimensiones no estan soportados.
- La longitud de texto esta limitada a 4096 tokens y la de accion a 400 pasos.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar el texto completo de la licencia (enlace mas abajo) para obligaciones de atribucion y redistribucion.
- El checkpoint se actualizo el 25 de agosto de 2026; usuarios que descarguen desde `main` deben refrescar su snapshot local por compatibilidad y reproducibilidad.
- El recuento de parametros declarado por el autor no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan cuantizaciones soportadas, lo que dificulta planificar despliegues en GPU consumer.
- El numero de descargas y "likes" del repositorio es 0 en el momento de la consulta, lo que indica un fork recien creado sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Cosmos3-Edge
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Coleccion Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Codigo: https://github.com/nvidia/cosmos
- White Paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Website: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Anuncio de actualizacion: https://huggingface.co/nvidia/Cosmos3-Edge/discussions/62
