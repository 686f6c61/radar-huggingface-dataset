# RedRoman/Omni-H3-Image

## Resumen

Omni-H3-Image es un sistema de restauración de imagen ciega todo en uno (all-in-one blind image restoration) desarrollado por Zihao He y Songhua Liu en la Universidad Jiao Tong de Shanghái. El sistema aborda la restauración de imágenes degradadas sin conocer de antemano el tipo de degradación (ruido, desenfoque, lluvia, niebla, baja luminosidad), formulando el problema como una proyección posterior restringida en tres etapas aproximadas sobre backbones fundacionales no modificados de 33B de parámetros (MiniMax-H3-Image y Qwen3-VL-32B).

El repositorio de Hugging Face no contiene el sistema completo, sino únicamente el módulo auxiliar entrenado: un pre-acondicionador meteorológico compacto de 909.739 parámetros (0,92M), que representa menos del 0,003% de los pesos del backbone DiT de 33B. Este módulo actúa en la etapa I del pipeline, aplicando pre-acondicionamiento físico guiado por el modelo de Koschmieder cuando un consenso VLM confirma condiciones severas de lluvia, nieve, niebla o tormentas compuestas.

La relevancia del trabajo reside en su enfoque de "priors fundacionales restringidos": en lugar de entrenar un modelo de restauración desde cero, aprovecha backbones generativos masivos congelados y añade módulos mínimos entrenados para guiar la proyección hacia la imagen limpia. El checkpoint se distribuye bajo licencia MIT en formato safetensors float32 (3,5 MB, 78 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pre-acondicionador meteorologico auxiliar sobre backbone DiT fundacional (MiniMax-H3-Image, 33B) y VLM (Qwen3-VL-32B) |
| Parametros totales | 909.739 (0,92M) en el modulo auxiliar; backbone de 33B no incluido en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint en float32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (tarea de vision; el VLM auxiliar Qwen3-VL-32B soporta multiples idiomas) |
| Licencia | MIT (los backbones fundacionales mantienen sus licencias respectivas) |
| Formato de pesos | safetensors (float32, 78 tensores, 3,5 MB) |

## Arquitectura y entrenamiento

Omni-H3 formula la restauración ciega todo en uno como una proyección posterior restringida en tres etapas aproximadas sobre backbones fundacionales sin modificar. El pipeline combina un DiT generativo de 33B (MiniMax-H3-Image) con un VLM de 32B (Qwen3-VL-32B) que actúa como verificador semántico y de consenso. El único módulo entrenado en todo el sistema es el pre-acondicionador meteorológico de 0,92M parámetros alojado en este repositorio, que se activa estrictamente cuando el consenso VLM-Koschmieder confirma lluvia, nieve, niebla o tormentas compuestas severas, y que nunca altera fotografías limpias.

El pre-acondicionador aplica un modelo físico de dispersión atmosférica (Koschmieder) para estimar la transmitancia y la luz atmosférica antes de la proyección generativa. El entrenamiento se realizó sobre 925 tareas estrictamente ciegas según la model card, con validación en conjuntos held-out 2K. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un módulo de restauración de este tamaño).

## Capacidades

- Restauración ciega de imagen: corrige degradaciones desconocidas sin necesidad de especificar el tipo de corrupción.
- Super-resolución óptica 4x (evaluada en RealSR-Val y Urban100).
- Eliminación de niebla (dehazing) mediante el modelo físico de Koschmieder.
- Eliminación de lluvia (deraining) y nieve.
- Mejora de baja luminosidad (low-light enhancement).
- Restauración de texto en imagen: mejora la precisión de OCR (evaluada con Qwen y RapidOCR en TextZoom-Medium).
- Preservación de imágenes limpias: el módulo no se activa ni altera fotos sin degradación (PSNR de 76,59 dB en CBSD68 Clean ID).
- Pre-acondicionamiento selectivo: activación condicionada por consenso VLM-Koschmieder para evitar sobreprocesamiento.
- Ejecución en GPU CUDA y en NPU Huawei Ascend 910B3 (según el ejemplo de la model card).

## Casos de uso

- Restauración de fotografías de vigilancia: el pipeline corrige imágenes capturadas con lluvia, niebla o poca luz, condiciones habituales en cámaras exteriores, mejorando la identificabilidad de matrículas y rostros sin necesidad de conocer la degradación.
- Digitalización de documentos y carteles: la capacidad de restauración de texto (40,0% de WordAcc en TextZoom-Medium) permite recuperar legibilidad en escaneos degradados o fotos de documentos tomadas con el móvil.
- Preprocesado para pipelines de OCR y visión por computador: el módulo puede actuar como etapa previa a sistemas de reconocimiento, detección o segmentación que fallen con imágenes degradadas.
- Restauración de patrimonio fotográfico: imágenes antiguas o dañadas por condiciones ambientales se pueden recuperar mediante la proyección generativa restringida, preservando la estructura original.
- Mejora de imágenes satelitales y de teledetección: la eliminación de niebla y la corrección atmosférica son directamente aplicables a escenas aéreas con dispersión atmosférica.
- Fotografía computacional en dispositivos: el módulo de 0,92M parámetros es lo bastante pequeño para integrarse en flujos de cámara que decidan si aplicar pre-acondicionamiento antes de un modelo mayor.
- Restauración de vídeo frame a frame: al ser un módulo determinista y ligero, puede aplicarse por fotograma en pipelines de vídeo con degradación meteorológica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 925 tareas estrictamente ciegas:

| Benchmark | Metrica | Omni-H3 |
|---|---|---|
| Public Degraded-429 | PSNR | 21,47 dB (#1 Omni) |
| Public Degraded-429 | DISTS | 0,207 (#1) |
| Public Degraded-429 | NIQE | 4,45 (#1) |
| Public Degraded-429 | Edge-F1 | 0,807 (#1) |
| RealSR-Val (100, SR optico 4x) | DISTS | 0,222 (#1) |
| Urban100 4x SR (100) | LPIPS | 0,288 (#1) |
| Urban100 4x SR (100) | DISTS | 0,163 (#1) |
| Urban100 4x SR (100) | ChP95 | 0,80 (-91,6%) |
| CBSD68 Clean ID (68) | PSNR | 76,59 dB (#1) |
| TextZoom-Medium (50) | Qwen WordAcc | 40,0% (#1) |
| TextZoom-Medium (50) | RapidOCR WordAcc | 36,0% (#1) |
| Held-Out locked_test 2K | NonClean-22 DISTS | 0,173 (#1) |

No se dispone en la información proporcionada de comparaciones numéricas directas con modelos alternativos en estos mismos benchmarks.

## Requisitos de hardware

- El checkpoint auxiliar (0,92M parámetros, 3,5 MB) se ejecuta en CPU sin problema; no requiere VRAM significativa por sí solo.
- El pipeline completo requiere cargar el backbone MiniMax-H3-Image (33B) y el VLM Qwen3-VL-32B, lo que implica decenas de GB de VRAM en precisión completa; no se especifican requisitos exactos en la información disponible.
- GPU recomendadas para el pipeline completo: A100, H100 o superiores; el ejemplo de la model card menciona también NPU Huawei Ascend 910B3.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en el pipeline completo con ambos backbones a precisión nativa; el módulo auxiliar sí.
- Opciones de despliegue: el paquete `omnih3` (instalable desde GitHub con `pip install -e .`) y el módulo independiente `restoreh3.precond` para cargar solo el pre-acondicionador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Omni-H3-Image | 0,92M auxiliares + 33B backbone | Proyeccion posterior restringida sobre priors fundacionales | MIT (modulo); backbones con sus licencias | Checkpoint auxiliar en HF; codigo en GitHub |
| AirNet | no disponible | Restauracion ciega todo en uno con red dedicada | no disponible | no disponible |
| Restormer | no disponible | Transformer para restauracion de imagen | no disponible | no disponible |
| PromptIR | no disponible | Restauracion todo en uno guiada por prompts | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos directos (parametros, contexto o rendimiento) con estos modelos; la comparativa se limita a la categoria y el enfoque.

## Limitaciones y advertencias

- El repositorio solo contiene el módulo auxiliar de 0,92M parámetros; el sistema completo requiere descargar los backbones MiniMax-H3-Image y Qwen3-VL-32B por separado, con sus respectivas licencias.
- El pre-acondicionador se activa únicamente ante consenso VLM-Koschmieder de degradación meteorológica severa; no corrige otras degradaciones por sí solo.
- Riesgo de alucinación generativa: al apoyarse en un DiT de 33B, la restauración puede introducir detalles plausibles pero no presentes en la imagen original, especialmente en zonas muy degradadas.
- Los resultados de benchmarks proceden de la model card del autor; no se dispone de validación independiente en la información proporcionada.
- No se documentan sesgos demográficos, geográficos o de otro tipo; al ser un modelo de imagen, los sesgos provendrían principalmente de los backbones fundacionales.
- La licencia MIT cubre el módulo auxiliar, pero el uso comercial del pipeline completo queda sujeto a las licencias de MiniMax-H3-Image y Qwen3-VL-32B.
- No se especifican limitaciones de resolución de entrada ni de idioma para el componente de OCR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedRoman/Omni-H3-Image
- Paper en arXiv: https://arxiv.org/abs/2611.28836
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.28836
- Repositorio de código: https://github.com/RedRoman/Omni-H3
- Resultados de benchmarks: https://github.com/RedRoman/Omni-H3/tree/main/benchmarks/results
