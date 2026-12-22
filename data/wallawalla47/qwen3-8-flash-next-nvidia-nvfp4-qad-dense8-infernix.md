# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix es una conversión de pesos del modelo Qwen3.8-Flash-Next en su variante NVFP4-QAD publicada por NVIDIA, empaquetada en el formato propietario del motor Infernix por el usuario wallawalla47. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE con 48 capas, 512 expertos enrutados por capa (top 10), un experto compartido en NVFP4 por capa, un borrador MTP y torre de visión. El objetivo de la conversión es ejecutar el modelo en una única GPU RTX 5090 de 32 GB, repartiendo los 24.576 expertos enrutados (63,3 GiB) entre una caché en VRAM y RAM del sistema fijada, con parte del cálculo de fallos en CPU y la tabla PLE n-gram de 52 GB leída desde NVMe.

La relevancia de esta ficha radica en que documenta un artefacto de cuantización agresiva para hardware de consumo, no un modelo nuevo. La conversión mantiene bit-exactos los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram FP8 de NVIDIA, y almacena en 8 bits las clases que el checkpoint original guarda en BF16 (mezcladores de hiperconexión, proyecciones PLE, mezclador final y `lm_head`). El autor advierte explícitamente de que el artefacto, la receta de conversión y la mayor parte de la model card se generaron con IA y que es trabajo de aficionado, potencialmente incompleto o inexacto.

Requiere una versión concreta del motor Infernix (commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`) y un volumen n-gram PLE externo de 52 GB que no está incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con MTP (multi-token prediction); 48 capas, 512 expertos enrutados por capa (top 10), un experto compartido NVFP4 por capa, torre de visión |
| Parametros totales | no disponible (el tamaño del repo es de 76,8 GB; los expertos enrutados ocupan 63,3 GiB) |
| Parametros activos | no disponible (top 10 de 512 expertos enrutados por capa, más experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atención e indexer), FP8 (tabla PLE n-gram), 8 bits (clases BF16 del checkpoint: mezcladores de hiperconexión, proyecciones PLE, mezclador final y `lm_head`) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (etiqueta `license:other`; el repositorio incluye también la Qwen Community License 1.0) |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix), en 3 partes: 32.000.000.000 + 32.000.000.000 + 12.536.650.752 bytes |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Qwen3.8-Flash-Next-NVFP4-QAD` (revisión `a874339c`), una destilación con conciencia de cuantización (QAD, quantization-aware distillation) de Qwen3.8-Flash-Next. Según la card de NVIDIA citada, el checkpoint procede de 100 actualizaciones de optimizador de QAD a partir de un profesor BF16 congelado. La receta QAD cuantiza más componentes que la release NVFP4 estándar: los expertos enrutados pasan a NVFP4 entrenados por QAD, los expertos compartidos pasan de BF16 a NVFP4 entrenados por QAD, y las proyecciones GDN, de atención e indexer pasan de BF16 a MXFP8 (con el indexer congelado). La tabla PLE n-gram, el borrador MTP, la visión, los routers y `lm_head` se conservan congelados desde la release NVFP4.

NVIDIA validó el checkpoint en GB300 con vLLM y con MTP desactivado, y no reporta una ganancia de precisión estadísticamente establecida frente a la misma receta sin QAD; tampoco evaluó MTP sobre estos pesos. En Infernix, el borrador MTP solo afecta a la velocidad, ya que el modelo completo verifica cada borrador. El motor ejecuta el experto compartido NVFP4 como un registro de experto adicional por capa, residente en VRAM, al final de la llamada a los expertos enrutados, usando la aritmética de 4 bits de estos y sus propias escalas de activación.

La conversión "Dense8" de este repositorio es la más rápida de las dos conversiones de Infernix del autor: mantiene bit-exactos los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram FP8 de NVIDIA, y comprime a 8 bits las clases que el checkpoint guarda en BF16. Existe una alternativa bit-exacta (`Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix`) que conserva todos los pesos del modelo principal y de la torre de visión tal como los almacena NVIDIA; según el autor, ambas midieron calidad equivalente (perplejidad 3,4422 frente a 3,4385 de este artefacto) y la bit-exacta decodificó entre un 1,8 % y un 7,4 % más lenta en dos ejecuciones (249,4 y 250,8 frente a 254,0 y 269,4 tok/s).

## Capacidades

- Generación de texto conversacional multimodal: el pipeline declarado es `image-text-to-text`, con torre de visión incluida en el checkpoint.
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen3.8-Flash-Next; no se detallan en la información disponible.
- Decodificación especulativa mediante borrador MTP integrado, con verificación por el modelo completo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Ejecución en una sola GPU de consumo (RTX 5090, 32 GB) con reparto de expertos entre VRAM, RAM fijada y almacenamiento NVMe.

## Casos de uso

- Inferencia multimodal local en estación de trabajo: el modelo acepta imagen y texto y puede ejecutarse en una única RTX 5090 de 32 GB, lo que permite desplegar análisis de imágenes y conversación multimodal sin GPU de centro de datos, a cambio de requerir 52 GB de tabla n-gram en NVMe y RAM del sistema para los expertos no residentes.
- Prototipado de modelos MoE de gran escala en hardware de consumo: sirve para estudiar el comportamiento de un MoE de 512 expertos por capa y top 10 en un entorno de un solo usuario, midiendo el impacto del reparto VRAM/RAM/CPU en la latencia.
- Evaluación de recetas de cuantización: al coexistir con la conversión bit-exacta del mismo checkpoint, permite comparar perplejidad y velocidad (tok/s) entre mantener todos los pesos de NVIDIA y comprimir a 8 bits las clases BF16.
- Experimentación con decodificación especulativa MTP: el borrador MTP incluido permite medir aceleraciones de decodificación verificadas por el modelo completo en un entorno controlado.
- Investigación sobre destilación con conciencia de cuantización: el artefacto permite reproducir en local las diferencias entre la release NVFP4 y la NVFP4-QAD de NVIDIA (expertos compartidos en NVFP4, proyecciones en MXFP8).
- Banco de pruebas de motores de inferencia C++/CUDA: útil para desarrolladores que trabajan en Infernix o en motores similares, ya que el artefacto exige una versión concreta del motor y falla de forma explícita en versiones antiguas.
- Uso educativo y de aficionado: el autor declara que es trabajo de hobby generado en gran parte con IA, adecuado para aprendizaje y experimentación, no para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento presentes en la model card son mediciones internas del autor con Infernix:

| Metrica | Dense8 (este artefacto) | Bit-exacta (Infernix) |
|---|---|---|
| Perplejidad | 3,4385 | 3,4422 |
| Velocidad de decodificación (tok/s), ejecución 1 | 254,0 | 249,4 |
| Velocidad de decodificación (tok/s), ejecución 2 | 269,4 | 250,8 |

No se especifican en la información disponible las condiciones exactas de estas mediciones (prompt, longitud de salida, configuración de MTP).

## Requisitos de hardware

- VRAM: el modelo está diseñado para caber en una RTX 5090 de 32 GB. Los 24.576 expertos enrutados (63,3 GiB) se reparten entre una caché en VRAM (expertos calientes) y RAM del sistema fijada (el resto); parte del cálculo de fallos de cada capa se ejecuta en CPU.
- Almacenamiento: se necesita un volumen n-gram PLE de 52 GB (FP8) en una unidad NVMe, pasado con `--ngram-volume`. No está incluido en este repositorio; el autor recomienda el volumen `Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram` del repositorio `Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix`.
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado. No hay datos sobre otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090; no hay información sobre modelos inferiores.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde GitHub `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`. Las builds anteriores se niegan a cargar el artefacto con el error "missing logical parameter text/layers/0/moe/shared/gate". No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: el autor reporta 254,0 y 269,4 tok/s en dos ejecuciones en su configuración; no se detallan latencia de primera token ni condiciones de medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix (este) | no disponible (48 capas, 512 expertos enrutados top 10) | no disponible | Perplejidad 3,4385; 254,0-269,4 tok/s en Infernix | NVIDIA Open Model License | `.infernix` (3 partes, 76,8 GB), motor Infernix |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix (bit-exacta) | no disponible (mismo modelo base) | no disponible | Perplejidad 3,4422; 249,4-250,8 tok/s en Infernix | NVIDIA Open Model License | `.infernix`, motor Infernix |
| nvidia/Qwen3.8-Flash-Next-NVFP4-QAD | no disponible (mismo modelo base) | no disponible | Validado en GB300 con vLLM, MTP desactivado; sin ganancia de precisión reportada frente a la receta sin QAD | NVIDIA Open Model License | Pesos NVIDIA; ejecutable con vLLM según la card de NVIDIA |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | Experto compartido en BF16, proyecciones en BF16; sin datos de precisión en la información disponible | NVIDIA Open Model License | Pesos NVIDIA |

No se dispone de datos de parámetros totales, contexto ni benchmarks de tareas para ninguno de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de aficionado: el autor declara explícitamente que el artefacto, la receta de conversión, el motor y la mayor parte de la card se generaron con IA (principalmente Claude Opus 5.5) y que probablemente no estén completos ni sean del todo exactos. No debe tratarse como una release verificada.
- Dependencia de un motor concreto: solo funciona con Infernix en una versión mínima determinada; no hay soporte para vLLM, llama.cpp, Ollama ni TGI. Las builds antiguas fallan al cargar.
- Dependencia de un volumen externo: sin el volumen n-gram PLE de 52 GB en NVMe el modelo no es utilizable; el repositorio no lo incluye.
- Requisitos de sistema elevados más allá de la VRAM: RAM del sistema fijada para los expertos no residentes, CPU participando en el cálculo de fallos y lectura de 52 GB desde NVMe, lo que condiciona la latencia real frente a los tok/s reportados.
- Precisión no validada en tareas: NVIDIA no reporta ganancia de precisión estadísticamente establecida del checkpoint QAD frente a la receta sin QAD, y no evaluó MTP sobre estos pesos. La compresión adicional a 8 bits de las clases BF16 en esta conversión no tiene evaluación de tareas publicada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; aplican los riesgos habituales de un modelo de lenguaje sin evaluación publicada en esta ficha.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada.
- Licencia: NVIDIA Open Model License (etiqueta `license:other`), con la Qwen Community License 1.0 incluida en el repositorio. Deben revisarse ambos textos antes de cualquier uso comercial; la información disponible no detalla las restricciones concretas.
- Uso en producción: no recomendado por el propio autor; el artefacto está orientado a experimentación en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Conversión bit-exacta del mismo autor: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Repositorio del volumen n-gram PLE: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Volumen n-gram PLE (52 GB FP8): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
