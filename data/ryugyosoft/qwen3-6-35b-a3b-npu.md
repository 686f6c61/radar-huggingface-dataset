# ryugyosoft/Qwen3.6-35B-A3B-npu

## Resumen

Qwen3.6-35B-A3B-npu es una conversión del modelo Qwen/Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario ryugyosoft, pensada para ejecutarse íntegramente en la NPU integrada de los procesadores Intel Core Ultra. El modelo original es un transformer de tipo MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, que combina 30 capas de Gated DeltaNet con 10 capas de atención con compuertas, y admite entrada de texto e imagen.

El problema que resuelve esta conversión es la ausencia de soporte oficial de OpenVINO para ejecutar Qwen3.6 en NPU: según la model card, OpenVINO solo cubre CPU y GPU para esta familia, de modo que esta es, según su autor, la primera implementación pública que lleva un MoE de 35B con Gated DeltaNet y entrada de imagen a la NPU de Intel. El repositorio contiene únicamente pesos y grafos en formato OpenVINO (no safetensors ni GGUF), junto con los metadatos que consume el motor onw, que debe descargarse por separado.

Es relevante ahora porque permite inferencia local de un modelo de 35B con capacidades multimodales en PCs con NPU (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake) sin GPU dedicada, con un consumo de memoria de trabajo de unos 20 GB y velocidades de generación de 6,8 tok/s en una NPU 3720, con una variante NF4 que alcanza 15,6 tok/s en Panther Lake.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención con compuertas; 256 expertos por capa, 8 activos más experto compartido |
| Parámetros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible (la model card menciona pruebas con ~6.000 tokens y procesamiento de prompts de 1.024 tokens) |
| Tipos de cuantización | Expertos en INT4 por canal y por grupo (redondeo); embeddings INT4; capa de salida INT8; codificador de imagen INT8; variante NF4 disponible |
| Idiomas soportados | en, ja (según metadatos del repo); el modelo base puede cubrir más idiomas, pero no se documenta |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (`.xml` + `.bin`), grafos por segmento (`seg*_S1.xml`, `seg*_S16.xml`, `seg*_S64m.xml`), `experts.bin`, `shared.bin`, `vision.xml` |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos mecanismos de secuencia: 30 capas de Gated DeltaNet (un modelo de estado recurrente con compuertas, del linaje DeltaNet) y 10 capas de atención con compuertas. Sobre esa columna vertebral se dispone una capa MoE con 256 expertos por capa, de los que se activan 8 más un experto compartido, lo que da los ~3B parámetros activos por token sobre 35B totales. El modelo es multimodal: incluye un codificador de imagen que en esta conversión procesa entradas de 512×512 y las proyecta a 256 tokens, con posiciones MRoPE gestionadas en el host.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO/SFT) del modelo original en la información proporcionada. La innovación técnica destacable de esta conversión es la ejecución en NPU: el grafo se divide en 41 segmentos más la capa de salida, con los pesos de los 10.240 expertos (40 capas × 256) residentes en memoria visible por la NPU en INT4 por canal, y el host enlaza sin copia los buffers de los 8 expertos seleccionados por cada router. Para el preprocesado de prompts, onw 2.0 agrupa los tokens que eligen el mismo experto y los calcula en un único producto matricial con hasta 32 expertos en paralelo, leyendo cada peso una sola vez por prompt. Gated DeltaNet se implementa en forma matricial para generación y en forma de chunks con inversa exacta por bloques duplicados para el prompt, con escalado ×1024 de la salida para evitar el rango subnormal de FP16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen (image-text-to-text): el codificador procesa imágenes de 512×512 en 256 tokens.
- Razonamiento y respuesta a preguntas en inglés y japonés documentados.
- Ejecución local en NPU Intel sin GPU dedicada.
- Exposición mediante API compatible con OpenAI (`http://localhost:8000/v1`), lo que habilita integración con clientes existentes.
- Procesamiento de prompts largos con el modo de prompt paralelo de onw 2.0 (segmentos de 64 tokens).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local en portátil con NPU: el modelo corre sobre la NPU de un Core Ultra con ~20 GB de memoria de trabajo, sin consumir la GPU ni depender de la nube, adecuado para entornos con requisitos de privacidad.
- Análisis de documentos e imágenes escaneadas: la entrada multimodal permite enviar una imagen de 512×512 junto con una pregunta; en la NPU 3720 una imagen más la pregunta (281 tokens) tarda 0,5 s de codificación y 16 s de procesamiento.
- Automatización de oficina en japonés e inglés: redacción, resumen y traducción entre ambos idiomas en aplicaciones de escritorio que consuman la API compatible con OpenAI.
- Prototipado de aplicaciones LLM sin infraestructura cloud: al exponer un endpoint OpenAI, se pueden probar pipelines de agentes o RAG contra el servidor local antes de migrar a producción.
- Despliegue en equipos con 16 GB de RAM: el modo que lee expertos desde SSD reduce el conjunto de trabajo a unos 13 GB, lo que permite usar el modelo en portátiles de gama media con NPU.
- Evaluación de modelos MoE multimodales en hardware de borde: útil para investigadores que quieran medir latencia y calidad de un MoE de 35B en NPU frente a CPU o GPU integrada.
- Sustitución de modelos densos pequeños: según la model card, la generación a 6,8 tok/s supera a un modelo denso de 9B en la misma NPU, por lo que puede reemplazar a modelos densos en asistentes locales con mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad en hardware concreto:

| Métrica (NPU 3720, Core Ultra 9 285HX) | Valor |
|---|---|
| Velocidad de generación | 6,8 tok/s (superior a un denso de 9B en la misma NPU) |
| Procesamiento de prompt (imagen + pregunta, 281 tokens) | 0,5 s imagen + 16 s procesamiento |
| Procesamiento de prompt (onw 2.0, 1.024 tokens) | ~100 tok/s (~10 s); ~147 tok/s en Panther Lake con 24 GB o más |
| Descarga | 17 GB |
| Memoria de trabajo tras carga | ~20 GB (16 GB de RAM: ~13 GB leyendo expertos desde SSD) |
| Primer arranque (compilación para NPU) / posteriores | ~7 min / ~20 s |
| Generación en Panther Lake (onw 3.2.1) | 13,1 tok/s; ~10 tok/s con contexto de ~6.000 tokens |
| Variante NF4 en Panther Lake | 15,6 tok/s, memoria de proceso 1,5 GB |

## Requisitos de hardware

- NPU Intel integrada en Core Ultra series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake); sistema operativo Windows 11 o Ubuntu 22.04 o superior.
- Memoria: ~20 GB de conjunto de trabajo tras la carga; con 16 GB de RAM el motor lee expertos desde SSD y baja a ~13 GB.
- Almacenamiento: 17 GB de descarga del modelo.
- No requiere GPU dedicada; el cómputo se realiza en la NPU.
- Motor de inferencia: onw (exclusivo para este formato), instalable con un script de PowerShell o `curl | bash`; expone API compatible con OpenAI.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato OpenVINO específico para onw.
- Latencia y throughput: 6,8 tok/s de generación en NPU 3720; ~100 tok/s de procesamiento de prompt en onw 2.0; primer arranque de ~7 minutos por la compilación para NPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-npu (esta ficha) | 35B totales, ~3B activos | no disponible | Sí (texto + imagen) | Apache 2.0 | Hugging Face, motor onw |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Sí | Apache 2.0 | Hugging Face, formatos estándar |
| ryugyosoft/Qwen3.6-REAP-18B-A3B-onw | 18B (podado) | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face, motor onw |
| ryugyosoft/Qwen3.6-35B-A3B-nf4-onw | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face, motor onw |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las cifras de velocidad citadas en la model card.

## Limitaciones y advertencias

- La cuantización INT4 por canal y grupo de los expertos provoca divergencia en la formulación respecto al modelo bf16 a partir de unos pocos tokens, aunque la model card indica que la predicción del primer token coincide con bf16.
- El modelo solo está documentado para inglés y japonés; el rendimiento en castellano no está verificado.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no deben asumirse.
- Dependencia total del motor onw: los pesos no son utilizables en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en infraestructura estándar.
- Requiere hardware Intel Core Ultra con NPU; no funciona en GPU NVIDIA, AMD ni en CPUs sin NPU.
- El primer arranque implica una compilación para NPU de ~7 minutos; el rendimiento varía según el modelo de NPU y la cantidad de memoria.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero los pesos son una recompresión del modelo original y el autor no ofrece garantías sobre la fidelidad completa respecto a bf16.
- Repositorio con muy poca tracción (47 descargas, 0 likes) y actualizado por última vez en octubre de 2026; la madurez y el soporte a largo plazo no están garantizados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-npu
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Variante podada REAP-18B: https://huggingface.co/ryugyosoft/Qwen3.6-REAP-18B-A3B-onw
- Variante NF4: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-nf4-onw
