# tt-hous/Qwen4-35B-A3B-p150-ttq

## Resumen

Qwen4-35B-A3B-p150-ttq es una conversión de pesos del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (texto e imagen), publicada por el usuario tt-hous para el motor de inferencia `tt-lab` sobre un único chip Tenstorrent Blackhole. No se trata de un modelo nuevo ni de un reentrenamiento: todos los tensores provienen del modelo base de Qwen en la revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`, y la conversión es un redondeo al más cercano sin datos de calibración.

El interés de esta ficha es doble. Por un lado, documenta el modelo base Qwen4-35B-A3B (35.000 millones de parámetros totales, de los que unos 3.000 millones estarían activos por token según la nomenclatura A3B, aunque el dato exacto no se detalla en la información disponible). Por otro, describe un artefacto de despliegue muy específico: pesos empaquetados en formatos de coma flotante por bloques (BFP8 y BFP4) que caben en los 32 GB de memoria de un chip Blackhole, incluyendo una tabla de embeddings n-gram de 160 millones de filas que se lee desde memoria del host.

La relevancia de esta publicación es práctica para el ecosistema de aceleradores alternativos: demuestra que un modelo MoE multimodal de 35B puede servirse, con tool calling y razonamiento, en hardware de Tenstorrent de un solo chip, un segmento tradicionalmente dominado por GPU de NVIDIA. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención lineal Gated DeltaNet (GDN) y predicción multi-token (MTP); torre de visión incluida |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | 3B (según la nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (expertos enrutados, tabla n-gram) y BFP8 (matrices densas: atención, GDN, cabeza del modelo, torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ttq` (formato propio del motor `tt-lab`), más `ple-table.bin`, `tokenizer.json`, `config.json` y `generation_config.json` |
| Tamano del repo | 34,1 GB |
| Hardware objetivo | 1 chip Tenstorrent Blackhole (32 GB de memoria) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capas de atención lineal Gated DeltaNet (GDN) combinadas con atención estándar, y una capa de predicción multi-token (MTP). Incorpora además una torre de visión, lo que lo convierte en un modelo image-text-to-text. La model card de esta conversión menciona explícitamente las siglas GDN, MTP y KV, lo que confirma la presencia de atención lineal y de caché de clave-valor convencional.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos corresponden a la model card original de Qwen, que no se incluye en la información proporcionada. La innovación técnica destacable de esta publicación no está en el entrenamiento sino en el empaquetado: conversión a formatos BFP4/BFP8 por bloques sin calibración, y una tabla de embeddings n-gram (`ple-table.bin`) de 160.003.584 filas de 128 valores en BFP4 que se lee desde memoria del host en lugar de residir en el chip.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo de razonamiento (la model card menciona "reasoning" y etiquetas think en el modelo base).
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión en BFP8.
- Tool calling / function calling, citado explícitamente como capacidad servida por el motor.
- Predicción multi-token (MTP) para decodificación acelerada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el tool calling y el modo de razonamiento lo habilitan.

## Casos de uso

- Asistente multimodal en el borde: desplegar un modelo de 35B con visión en un único chip Blackhole de 32 GB permite montar asistentes que analizan imágenes y responden texto sin depender de un clúster de GPU.
- Automatización de soporte técnico con capturas de pantalla: la torre de visión permite interpretar imágenes enviadas por el usuario (errores, interfaces) y combinarlas con texto en conversaciones multi-turno.
- Agentes con tool calling en entornos industriales: el soporte de function calling y el modo de razonamiento permiten construir agentes que consultan APIs o bases de datos internas en despliegues locales.
- Extracción de datos de documentos escaneados: el pipeline image-text-to-text sirve para transcribir y estructurar información de facturas, formularios o tickets.
- Prototipado en hardware Tenstorrent: investigadores que evalúan aceleradores alternativos pueden usar este artefacto como referencia de un MoE multimodal de 35B funcionando en un solo chip.
- Generación de código asistida con contexto visual: combinando razonamiento y visión, el modelo puede explicar diagramas de arquitectura o capturas de errores y proponer parches.
- Investigación en cuantización extrema: la combinación BFP4 en expertos y BFP8 en capas densas es un caso de estudio para medir la degradación de calidad frente al modelo base en fp16/bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el artefacto completo ocupa 34,1 GB en disco; el modelo de texto pesa 22,1 GB, la tabla n-gram 11,5 GB (leída desde host) y la torre de visión 0,48 GB. El objetivo declarado es un único chip Tenstorrent Blackhole con 32 GB de memoria.
- GPU: no aplica; el formato `.ttq` está diseñado para el motor `tt-lab` sobre Tenstorrent, no para CUDA.
- GPU de consumo: no es desplegable en GPU de consumo con este formato; requeriría reconvertir los pesos al formato del modelo base.
- Despliegue: exclusivamente mediante `tt-model pull` y `tt-model serve` del repositorio `tt-hous/qwen4-35b-a3b-p150-regen`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-p150-ttq | 35B totales / 3B activos (según nombre) | no disponible | Apache-2.0 | 1 chip Tenstorrent Blackhole | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | GPU convencionales | Hugging Face |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Artefacto de conversión, no modelo original: la calidad final depende del redondeo a BFP4/BFP8 sin calibración, lo que puede degradar la precisión respecto al modelo base en fp16/bf16.
- Formato propietario: los pesos `.ttq` solo son utilizables con el motor `tt-lab` y hardware Tenstorrent Blackhole; no son portables a otros stacks sin reconversión.
- Dependencia de memoria del host: la tabla n-gram de 11,5 GB se lee desde el host, por lo que el sistema anfitrión necesita RAM suficiente además de los 32 GB del chip.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card del modelo base antes de desplegar en producción multilingüe.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada específica para esta conversión.
- Sesgos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado conviene conservar el aviso de licencia y verificar los términos del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/tt-hous/Qwen4-35B-A3B-p150-ttq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia asociado: https://huggingface.co/tt-hous/qwen4-35b-a3b-p150-regen
