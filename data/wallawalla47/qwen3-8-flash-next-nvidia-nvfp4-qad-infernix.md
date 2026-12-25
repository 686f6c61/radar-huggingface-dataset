# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix es un checkpoint cuantizado del modelo multimodal Qwen3.8-Flash-Next en su variante NVFP4-QAD publicada por NVIDIA, empaquetado por el usuario wallawalla47 para el motor de inferencia Infernix (C++/CUDA). Se trata de un MoE multimodal con vision y drafter MTP, pensado para ejecutarse en una unica GPU consumer de gama alta, en concreto una RTX 5090 de 32 GB, apoyandose en memoria host fijada y en una tabla n-gram PLE almacenada en NVMe.

El checkpoint deriva de la destilacion con cuantizacion (QAD) de NVIDIA sobre un profesor BF16 congelado: 100 actualizaciones de optimizador que cuantizan los expertos compartidos a NVFP4 y las proyecciones GDN, de atencion e indexador a MXFP8, mientras que la tabla n-gram PLE, el drafter MTP, la vision, los routers y el `lm_head` se mantienen congelados desde la release NVFP4 previa. La conversion realizada es bit-exacta respecto al checkpoint de NVIDIA.

Su relevancia actual es practica: permite ejecutar un modelo MoE de gran escala (48 capas, 512 expertos enrutados por capa con top-10, mas un experto compartido NVFP4 por capa) en hardware de consumo Blackwell, a costa de requerir el motor Infernix en una version concreta, un volumen n-gram PLE de 52 GB adicional y una gestion cuidadosa de VRAM, RAM y almacenamiento NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto) con 48 capas, 512 expertos enrutados por capa (top-10), experto compartido NVFP4 por capa, drafter MTP y componentes GDN/atencion/indexador |
| Parametros totales | No disponible de forma explicita (el repo ocupa 78,0 GB y los expertos enrutados suman 63,3 GiB; 24.576 expertos enrutados en total) |
| Parametros activos | No disponible (top-10 sobre 512 expertos enrutados por capa, mas experto compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y expertos compartidos, entrenados por QAD), MXFP8 (proyecciones GDN, atencion e indexador), BF16 (hyper-connection mixers, proyecciones PLE, mixer final y `lm_head`), FP8 (tabla n-gram PLE congelada de un volumen externo) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (license_name: nvidia-open-model-license), con aviso de atribucion y Qwen Community License 1.0 incluidos en el repositorio |
| Formato de pesos | `.infernix` (tres ficheros de 32 GB, 32 GB y 13,70 GB aproximadamente), mas fichero `.conversion.json`; formato propietario de Infernix, no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un MoE multimodal con 48 capas y 512 expertos enrutados por capa con enrutado top-10, lo que da 24.576 expertos enrutados en total. Cada capa incorpora ademas un experto compartido en NVFP4, ejecutado en Infernix como un registro de experto adicional en VRAM al final de la llamada de los expertos enrutados, usando la misma aritmetica de 4 bits y sus propias escalas de activacion. El modelo incluye componentes GDN, proyecciones de atencion e indexador, un drafter MTP (multi-token prediction) para decodificacion especulativa y capacidad de vision. Los expertos enrutados (63,3 GiB) se reparten entre una cache en VRAM, que conserva los "calientes", y RAM host fijada para el resto; parte de los fallos de cache de cada capa se calculan en CPU. La tabla n-gram PLE asociada (52 GB en FP8) se lee desde un NVMe externo.

NVIDIA genero este checkpoint mediante destilacion con cuantizacion (QAD) durante 100 actualizaciones de optimizador a partir de un profesor BF16 congelado, con una receta mas agresiva que su release NVFP4 estandar: los expertos enrutados pasan a NVFP4 entrenado, los expertos compartidos pasan de BF16 a NVFP4 entrenado, y las proyecciones GDN, atencion e indexador pasan de BF16 a MXFP8 (con el indexador congelado). La tabla n-gram PLE, el drafter MTP, la vision, los routers y el `lm_head` se conservan congelados del release NVFP4. Segun NVIDIA, no hay una ganancia de precision por tarea estadisticamente establecida respecto a la misma receta sin QAD, y MTP no se evaluo sobre estos pesos en su validacion con vLLM en GB300 (MTP deshabilitado). En Infernix, el borrador solo afecta a la velocidad: el modelo completo verifica cada borrador. La conversion para Infernix es bit-exacta, manteniendo NVFP4, MXFP8, BF16 y la tabla FP8 tal y como los almacena el checkpoint.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Entrada y salida multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada; se hereda del modelo base Qwen3.8-Flash-Next.
- Decodificacion especulativa mediante drafter MTP: el modelo completo verifica los borradores, por lo que afecta a velocidad y no a calidad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no disponibles en la model card).
- Capacidades adicionales: uso de tabla n-gram PLE externa para la capa de embeddings posicionales PLE; integracion con el motor Infernix en CUDA para Blackwell; opcion Dense8 variante con mezcladores hyper-connection, proyecciones PLE, mixer final y `lm_head` en 8 bits.

## Casos de uso

- Inferencia local en una RTX 5090: el checkpoint esta disenado para ejecutarse en 32 GB de VRAM de una unica GPU Blackwell, con parte de los expertos en RAM host fijada y la tabla n-gram en NVMe, lo que permite experimentar con un MoE de 48 capas de gran escala en un puesto de trabajo de gama alta.
- Investigacion sobre cuantizacion QAD: permite comparar el comportamiento de la receta NVFP4-QAD frente al release NVFP4 sin QAD y frente a la variante Dense8 (perplejidad 3,4385 frente a 3,4422 y 254,0 y 269,4 tok/s frente a 249,4 y 250,8 tok/s en dos ejecuciones).
- Desarrollo de motores de inferencia CUDA: sirve como referencia bit-exacta para validar implementaciones de expertos enrutados y compartidos, aritmetica de 4 bits y gestion de fallos de cache con computo en CPU.
- Prototipos de asistentes conversacionales multimodales: al aceptar imagen y texto como entrada, permite construir demos de preguntas y respuestas sobre imagenes en un entorno local con un motor C++/CUDA.
- Evaluacion de decodificacion especulativa: el drafter MTP junto con la verificacion del modelo completo sirve para medir el impacto de la decodificacion especulativa en throughput sin comprometer la correccion de la salida.
- Experimentacion academica sobre MoE con cache jerarquica VRAM/RAM/NVMe: el reparto de 24.576 expertos entre cache en VRAM y RAM host fijada, con lectura de la tabla PLE desde NVMe, ofrece un caso de estudio concreto de sistemas de memoria para LLM.
- Prototipado de clasificadores o pipelines de imagen-texto: el pipeline `image-text-to-text` permite integrar el modelo en flujos donde la entrada sea una imagen y la salida texto estructurado, siempre que se respete la licencia de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta datos comparativos de la variante Dense8 frente a este artifact:

| Metrica | Este artifact (QAD-Infernix) | Variante Dense8-Infernix |
|---|---|---|
| Perplejidad | 3,4422 | 3,4385 |
| Velocidad (ejecucion 1) | 249,4 tok/s | 254,0 tok/s |
| Velocidad (ejecucion 2) | 250,8 tok/s | 269,4 tok/s |

NVIDIA no reporta ganancia de precision por tarea estadisticamente establecida respecto a la misma receta sin QAD, y no evaluo MTP sobre estos pesos.

## Requisitos de hardware

- VRAM: 32 GB en una unica RTX 5090; los expertos enrutados suman 63,3 GiB y se reparten entre la cache en VRAM y RAM host fijada, con parte de los fallos calculados en CPU.
- GPU recomendadas: RTX 5090 (32 GB, Blackwell) es el objetivo declarado; el modelo se cuantiza en NVFP4/MXFP8, formatos soportados por la arquitectura Blackwell. No se confirma su ejecucion en generaciones anteriores.
- Almacenamiento: alrededor de 78,0 GB en el repositorio del modelo (tres ficheros `.infernix` de 32 GB, 32 GB y 13,70 GB aproximadamente) mas un volumen n-gram PLE FP8 de 52 GB en un disco NVMe.
- RAM host: no disponible en cifras exactas; se requiere RAM host fijada para alojar los expertos enrutados que no caben en VRAM.
- Opciones de despliegue: el motor Infernix (C++/CUDA, GitHub Wallawalla47/Infernix), con `--ngram-volume` para pasar la tabla n-gram desde NVMe. Requiere una version de Infernix construida desde `main` con commit `eac2b3d8` o posterior, o un release de Windows posterior a `windows-2026.11.07`. No soporta vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput estimados: aproximadamente 249,4 y 250,8 tok/s en dos ejecuciones sobre RTX 5090 con Infernix (la variante Dense8 obtiene 254,0 y 269,4 tok/s).
- Volumen adicional obligatorio: `Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram` (FP8, 52 GB) de Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix, o una copia equivalente en el repositorio Dense8.

## Comparativa con modelos similares

| Modelo | Arquitectura / parametros | Contexto | Rendimiento (perplejidad / tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix (este) | MoE multimodal, 48 capas, 512 expertos enrutados top-10, MTP, NVFP4/MXFP8/BF16 | No disponible | 3,4422 / 249,4 y 250,8 | NVIDIA Open Model License | HF, formato Infernix, ~78 GB + 52 GB n-gram PLE |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix | Misma base con hyper-connection, proyecciones PLE, mixer final y `lm_head` en 8 bits | No disponible | 3,4385 / 254,0 y 269,4 | NVIDIA Open Model License | HF, formato Infernix |
| nvidia/Qwen3.8-Flash-Next-NVFP4-QAD (base de la conversion) | Mismo modelo con QAD; expertos compartidos NVFP4 y proyecciones MXFP8 | No disponible | Sin ganancia estadisticamente significativa frente a la receta sin QAD, segun NVIDIA | NVIDIA Open Model License | HF |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | Mismo modelo sin QAD; expertos compartidos BF16 y proyecciones BF16 | No disponible | No disponible | Licencia asociada a la release de NVIDIA (no detallada) | HF |

No hay datos de comparacion de estos modelos con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El artifact y la model card fueron elaborados en gran parte con asistencia de IA; el propio autor advierte de que puede estar incompleto o tener inexactitudes.
- Requiere el volumen n-gram PLE de 52 GB en un disco NVMe; sin el, el modelo no puede ejecutarse. Ningun volumen n-gram se incluye en este repositorio.
- Dependencia estricta de una version concreta del motor Infernix: versiones antiguas fallan al cargar con el error "missing logical parameter text/layers/0/moe/shared/gate".
- NVIDIA no ha establecido una ganancia de precision por tarea estadisticamente significativa frente a la misma receta sin QAD, por lo que el beneficio real de QAD debe evaluarse en cada caso de uso.
- MTP no ha sido evaluado por NVIDIA sobre estos pesos; en Infernix, el borrador solo afecta a la velocidad porque el modelo completo verifica cada borrador.
- Idiomas soportados no disponibles en la model card; no se acredita un rendimiento multilingue concreto.
- Riesgo de alucinacion y sesgos no documentados en la informacion proporcionada.
- La NVIDIA Open Model License no es una licencia de codigo abierto estandar; es necesario revisar sus condiciones de uso comercial y de distribucion. El repositorio incluye ademas la Qwen Community License 1.0 y un aviso de atribucion, por lo que aplican dos marcos legales a la vez.
- El directorio `loop-adapter/` contiene un adaptador de bucle de Jason Titus bajo licencia MIT, con su propio regimen de licencia.
- El directorio `ablation/` contiene material de ablacion (por ejemplo, `refusal-cut-v2-q38-flash`), con implicaciones de seguridad que deben revisarse antes de usar el modelo en produccion.
- No es un checkpoint portable: la cuantizacion y el formato `.infernix` impeden usarlo con vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 sin QAD: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Repositorio del volumen n-gram PLE: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Volumen n-gram PLE (52 GB, FP8): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Documento NGRAM-VOLUME.md del repositorio: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix/blob/main/NGRAM-VOLUME.md
- Informe de conversion: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix-00001-of-00003.infernix.conversion.json
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
