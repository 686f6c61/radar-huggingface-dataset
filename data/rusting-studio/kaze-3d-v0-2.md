# rusting-studio/Kaze-3D-v0.2

## Resumen

Kaze-3D-v0.2 es un modelo pequeno de image-to-3D desarrollado por rusting-studio que genera una malla 3D (geometria, sin textura ni color) a partir de una unica imagen. El modelo se entrena desde cero y se ejecuta por completo en Rust sobre el framework RustingBrain, sin dependencias de Python ni en entrenamiento ni en inferencia.

La arquitectura combina un codificador de imagen DINOv2 ViT-B/14 congelado (197 tokens por imagen), un transformer de flow matching de 103,2 M de parametros y un VAE de forma de 31,4 M de parametros que produce un campo de distancia con signo, convertido a malla mediante marching tetrahedra. El repositorio pesa 0,8 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en la eficiencia y la trazabilidad: entrenado en una unica RTX 3060 de 12 GB, genera una malla en 3,4 segundos con unos 2,1 GiB de VRAM y tambien funciona en CPU. Respecto a v0.1 duplica la precision en objetos no vistos (F@0.02 de 0,215 a 0,480) y su corpus de entrenamiento se limita a datos CC-BY y CC0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (transformer de flujo) + VAE de forma (campo de distancia con signo) + encoder de imagen DINOv2 ViT-B/14 congelado |
| Parametros totales | 134.668.033 (103.219.968 del transformer de flujo + 31.448.065 del VAE de forma; el encoder DINOv2 no se incluye en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de 197 tokens de imagen a 196x196) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen a 3D, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero `flow.safetensors`); salida en GLB/glTF |

## Arquitectura y entrenamiento

El pipeline consta de tres piezas. El codificador de imagen es DINOv2 ViT-B/14 a 196x196, congelado y descargado aparte desde `facebook/dinov2-base`, que transforma la imagen en 197 tokens. El transformer de flujo (103,2 M de parametros) convierte ruido en un latente de forma guiado por esos tokens de imagen. El VAE de forma (31,4 M de parametros) decodifica el latente en un campo de distancia con signo del que se extrae la malla con marching tetrahedra. La inferencia usa 28 pasos con guidance 4 por defecto.

El entrenamiento se realizo sobre 112.364 objetos renderizados desde 8 vistas cada uno: 1.031 escaneos de Google Scanned Objects (CC-BY 4.0) y 111.333 objetos de Objaverse restringidos a licencias CC-BY 4.0 (110.699) y CC0 1.0 (634), excluyendo objetos con licencias no comerciales o share-alike. El transformer de flujo se entreno durante 415.000 pasos (frente a 127.500 en v0.1). El VAE de forma se entreno con un subconjunto previo mas pequeno de 53.688 objetos con las mismas licencias. Respecto a v0.1, el cambio principal es sustituir el encoder CLIP ViT-B/16 por DINOv2 ViT-B/14 y reajustar el transformer de flujo a sus tokens; la arquitectura y el VAE de forma se mantienen.

## Capacidades

- Generacion de malla 3D a partir de una unica imagen (image-to-3D), con salida en GLB/glTF.
- Reproduccion de forma y tamano global de objetos cotidianos simples, solidos y centrados.
- Salida solo de geometria: sin textura ni color.
- Ejecucion en GPU NVIDIA con CUDA o en CPU.
- Parametros de control: `--seed`, `--steps`, `--guidance` y `--faces`.
- Deteccion automatica del encoder de imagen requerido a partir de `flow.safetensors`.
- No soporta tool calling, agentes, razonamiento multilingue ni modos de pensamiento.

## Casos de uso

- Prototipado rapido de assets 3D: generar una malla base desde una foto de producto o un render para iterar en Blender sin modelado manual, gracias a un tiempo de generacion de 3,4 segundos por malla.
- Catalogacion de productos fisicos: convertir fotos de cajas, botellas o zapatos en mallas aproximadas para previsualizacion en comercio electronico; el modelo obtiene buenos resultados en objetos simples y solidos.
- Poblar escenas y prototipos de videojuego o VR: crear geometria de relleno para objetos de fondo donde no se requiere detalle fino.
- Escaneo y digitalizacion ligera: obtener una malla aproximada de un objeto con una sola fotografia sin equipo de escaneo ni Photogrammetry, aceptando bordes redondeados y perdida de detalle pequeno.
- Integracion en pipelines en Rust: al no depender de Python, el runner `rusting-runner` puede encadenarse a servicios o herramientas escritas en Rust para generacion por lotes.
- Investigacion en generacion 3D con restricciones de licencia: algoritmo y pesos Apache-2.0 entrenados solo con datos CC-BY/CC0, con `ATTRIBUTION.csv` que traza cada objeto de Objaverse empleado, lo que facilita la auditoria de procedencia.
- Experimentacion en hardware modesto: entrenamiento e inferencia en una RTX 3060 de 12 GB (unos 2,1 GiB de memoria) o en CPU permiten reproducir y modificar el pipeline en equipos de consumo.

## Benchmarks y rendimiento

Evaluacion sobre 64 objetos de Google Scanned Objects no vistos en entrenamiento, con F@0.02 (F-score a distancia del 1 % del lado mas largo, 50.000 puntos por superficie) y IoU. Cuanto mas alto, mejor.

| Modelo / componente | Objetos | F@0.02 | IoU |
|---|---|---|---|
| VAE de forma, reconstruccion | 32 | 0,923 | 0,868 |
| Image-to-shape Kaze-3D v0.2 (28 pasos, guidance 4) | 64 | 0,480 | 0,548 |
| Image-to-shape v0.1 (mismos ajustes) | 64 | 0,215 | 0,344 |
| Kaze-3D v0.2 sobre 256 objetos de Objaverse no vistos | 256 | 0,392 | 0,435 |

Detalles adicionales: 27 de los 64 objetos superan el objetivo interno de 0,55 (frente a 6 en v0.1) y ninguno salio vacio; las puntuaciones oscilan entre 0,999 para una botella pequena y 0,047 para una figura. En el conjunto de Objaverse, 5 de las 256 salidas casi vacias se volvieron a muestrear con una semilla distinta, cosa que el runner no hace de forma automatica.

## Requisitos de hardware

- VRAM estimada: unos 2,1 GiB de memoria de tarjeta durante la generacion en RTX 3060, con carga de pesos incluida.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el desarrollo y la evaluacion se hicieron en una RTX 3060 de 12 GB. No se han publicado datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en cualquier GPU NVIDIA consumer reciente; tambien se ejecuta en CPU.
- Opciones de despliegue: ejecutable nativo `rusting-runner` (Rust, con o sin la feature `cuda`), construido desde los repositorios RustingBrain y RustingRunner. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,4 segundos por malla en RTX 3060 (dos ejecuciones en caliente de 3,37 s; la primera tras arrancar tardo 5,1 s). El encoder DINOv2 se ejecuta en CPU tanto en entrenamiento como en inferencia. No se publica latencia en CPU.
- Espacio en disco: repositorio de 0,8 GB, mas `model.safetensors` de DINOv2 ViT-B/14 descargado aparte.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos image-to-3D en la informacion disponible. La unica comparacion documentada es interna, entre esta version y la anterior.

| Version | Encoder de imagen | Pasos de entrenamiento del flujo | F@0.02 (64 objetos) | IoU |
|---|---|---|---|---|
| Kaze-3D v0.1 | CLIP ViT-B/16 | 127.500 | 0,215 | 0,344 |
| Kaze-3D v0.2 | DINOv2 ViT-B/14 | 415.000 | 0,480 | 0,548 |

## Limitaciones y advertencias

- Solo genera geometria: la malla resultante no tiene textura ni color.
- Aristas y esquinas agudas se redondean; el detalle pequeno (cordones, recortes, bordes finos) suele perderse, en parte por el VAE de forma, sin cambios desde v0.1.
- Peor rendimiento en animales, figuras, juguetes de varias piezas y objetos finos, donde la salida suele ser una forma tosca.
- Entrenado con renders de un unico objeto: fotografias reales, escenas y varias figuras en una misma imagen estan fuera de su dominio.
- La varianza de calidad es amplia: F@0.02 desde 0,999 hasta 0,047 en el mismo conjunto de evaluacion.
- Entrada recomendada: un objeto centrado, sobre fondo liso o transparente, visto ligeramente desde arriba, idealmente a 512x512.
- El runner debe actualizarse antes de usar v0.2: las versiones antiguas solo reconocen CLIP y piden los pesos equivocados.
- Requiere descargar por separado `facebook/dinov2-base`, cuyas condiciones de uso corresponden a su propia licencia y no a la Apache-2.0 del repositorio.
- Licencia Apache-2.0 permite uso comercial del modelo; el corpus de entrenamiento se limito a CC-BY 4.0 y CC0 1.0, pero conviene revisar `ATTRIBUTION.csv` para obligaciones de atribucion de los datos.
- Riesgo de alucinacion geometrica: el modelo puede inventar o suavizar estructuras no presentes en la imagen de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/Kaze-3D-v0.2
- Framework RustingBrain: https://github.com/RustingStudio/RustingBrain
- Runner RustingRunner: https://github.com/RustingStudio/RustingRunner
- Encoder de imagen DINOv2 (facebook/dinov2-base): https://huggingface.co/facebook/dinov2-base
- Objaverse (Deitke et al., CVPR 2023): no disponible (sin URL en la informacion proporcionada)
- Paper, blog o demo del modelo: no disponible
