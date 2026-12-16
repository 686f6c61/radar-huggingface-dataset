# SU-IKA/Qwen4-JP-35B-A3B-2.0-safetensors

## Resumen

Qwen4-JP-35B-A3B-2.0-safetensors es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por el usuario SU-IKA, orientado a mejorar el rendimiento en japones mediante la sustitucion del vocabulario del tokenizador y el reentrenamiento parcial de los expertos. El modelo conserva la arquitectura original de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, 40 capas y 256 expertos (8 activos por token), e incorpora un tokenizador japones con 51.575 compuestos que reduce en torno a un 10% el numero de tokens necesarios para el mismo texto en japones.

El ajuste sustituye 60.601 tokens poco usados en japones por esos 51.575 compuestos, manteniendo los IDs, y actualiza las embeddings de entrada y salida, el router, LoRA de expertos, 5 millones de filas de la embedding n-gram PLE y los pesos de los expertos en 31 de las 40 capas. El resultado es una mejora notable en tareas en japones (JMMLU +6,13 puntos, MATH-500 +2,80 puntos) a costa de una ligera perdida en tareas en ingles (MMLU -0,67 puntos). Se distribuye en safetensors (12 shards, 112,75 GB) bajo licencia Apache 2.0, con una version GGUF en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM, model_type qwen4_moe_text) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings); probado hasta 32.768 en llama.cpp |
| Tipos de cuantizacion | GGUF (Q8_0 evaluado); safetensors en BF16 en el repo principal |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards + model-mtp.safetensors, 112,75 GB en total); GGUF en repo hermano |

Datos adicionales: 40 capas, 256 expertos con 8 activos por token, 248.320 embeddings de token (9.026 sin cadena asignada: 1.000 reservados para digitos y 8.026 sin asignar), PLE (n-gram embeddings) con 160.003.584 filas, de las que 5 millones se actualizaron durante el ajuste.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas, 256 expertos y 8 expertos activos por token. El ajuste de SU-IKA reemplaza 60.601 tokens poco frecuentes en japones por 51.575 compuestos japoneses sin cambiar los IDs, lo que permite reutilizar la estructura de la embedding n-gram PLE (que indexa filas por secuencia de IDs). Se actualizaron las embeddings de entrada y salida de los tokens sustituidos, el router, LoRA de expertos, 5 millones de filas de PLE y los pesos de expertos en 31 de las 40 capas; las 9 restantes conservan los pesos con el LoRA de expertos ya fusionado.

El entrenamiento uso 173.846 documentos y 180.022.767 tokens, distribuidos en japones escrito (60,89M tokens), japones conversacional y de razonamiento (56,80M), ejemplos de tokens anadidos (17,33M) y ingles y codigo (45,00M). Las fuentes incluyen Wikipedia en japones, LongBlocks, Wikitext y the-stack-smol-xl. No se documenta el uso de RLHF o DPO. El repositorio incluye model-mtp.safetensors con 31 tensores `mtp` (multi-token prediction), aunque su uso en inferencia no ha sido verificado con transformers ni con vLLM.

## Capacidades

- Generacion de texto conversacional en japones e ingles con plantilla de chat incluida (chat_template.jinja).
- Razonamiento y matematicas: MATH-500 con 0,5980 en formato chat en japones, superior al modelo base (0,5700).
- Comprension en japones: JMMLU 0,6852 frente a 0,6239 del base (+6,13 puntos).
- Comprension en ingles: MMLU 0,8121, ARC-Challenge 0,9505, HellaSwag 0,8924 (ligeramente por debajo del base).
- Tokenizacion japonesa mas eficiente: aproximadamente un 10% menos de tokens para el mismo texto.
- Capacidad de codigo: el dataset de entrenamiento incluye the-stack-smol-xl, aunque no se publican benchmarks especificos de codigo.
- No soporta vision: los 1.133 tensores del indice no incluyen pesos de imagen, pese a incluir archivos de configuracion de preprocesado.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Atencion al cliente en japones: el tokenizador reduce un 10% los tokens por consulta, lo que abarata el coste por peticion en produccion y permite ventanas efectivas mayores dentro del limite de 32.768 tokens probados.
- Generacion de contenido en japones: redaccion de articulos, resumenes y documentacion tecnica aprovechando la mejora en bits per byte en japones escrito (-3,5%) y conversacional (-21,9%) frente al base en BF16.
- Tutoria y resolucion de problemas matematicos en japones: MATH-500 con 0,5980 en formato chat lo hace adecuado para asistentes educativos en japones con verificacion humana de las respuestas.
- Clasificacion y respuesta a preguntas de opcion multiple en japones: JMMLU 0,6852 permite usarlo en evaluaciones academicas o filtros de conocimiento en japones.
- Chat multi-turno en japones: el ajuste mejora especialmente el modelado de dialogo japones (reduccion del 21,9% en bits per byte), lo que se traduce en respuestas mas coherentes en conversaciones largas.
- Despliegue en entornos con recursos limitados: con ~3B parametros activos por token, la version GGUF cuantizada del repo hermano permite servir el modelo en una unica GPU consumer de gama alta con cuantizacion agresiva, manteniendo calidad aceptable.
- Procesamiento de codigo y texto mixto ingles-japones: el entrenamiento incluye 45M tokens de ingles y codigo, por lo que puede usarse en tareas de generacion de codigo con comentarios o instrucciones en japones.

## Benchmarks y rendimiento

Evaluacion sobre GGUF Q8_0 (no medida sobre el safetensors de este repositorio). Comparacion con el modelo base Qwen/Qwen4-35B-A3B convertido con el mismo procedimiento:

| Tarea | Problemas | Este modelo | Modelo base | Diferencia |
|---|---:|---:|---:|---:|
| MMLU (5-shot) | 14.042 | 0,8121 | 0,8188 | -0,0067 |
| ARC-Challenge (25-shot) | 1.172 | 0,9505 | 0,9590 | -0,0085 |
| HellaSwag (10-shot) | 10.042 | 0,8924 | 0,9025 | -0,0101 |
| JMMLU (0-shot) | 1.420 | 0,6852 | 0,6239 | +0,0613 |
| MATH-500 | 500 | 0,5980 | 0,5700 | +0,0280 |

Bits per byte sobre 120 documentos de desarrollo (40 japones escrito, 40 japones conversacional, 40 ingles y codigo), no usados en entrenamiento:

| Conjunto | BF16 base | Este modelo | Diferencia |
|---|---:|---:|---:|
| Japones escrito | 0,86505 | 0,83473 | -3,5% |
| Japones conversacional | 0,68059 | 0,53139 | -21,9% |
| Ingles y codigo | 0,64152 | 0,55237 | -13,9% |

Notas de evaluacion: MMLU, ARC-Challenge, HellaSwag y JMMLU se puntuaron por probabilidad del token de la opcion A-D; los casos donde la opcion no entraba en los 20 tokens mas probables se contaron como fallo (MMLU 0 casos en este modelo, 3 en el base; JMMLU 22 en este modelo, 145 en el base). MATH-500 se evaluo con instruccion en japones en formato chat, extrayendo la respuesta final.

## Requisitos de hardware

- VRAM para inferencia en BF16: los pesos ocupan 112,75 GB, por lo que se requieren al menos 2 GPUs de 80 GB (A100/H100) o 3-4 GPUs de 48 GB.
- VRAM con cuantizacion GGUF Q8_0: aproximadamente 40-45 GB; cabe en una A100 80 GB o H100 80 GB, y en configuraciones de 48 GB con margen ajustado.
- VRAM con cuantizacion Q4: aproximadamente 20-25 GB; cabe en una RTX 4090 (24 GB) o RTX 5090, con contexto reducido.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; para consumer, RTX 4090/5090 con GGUF Q4 y contexto limitado.
- Opciones de despliegue: transformers (no probado por el autor), vLLM (soporte de qwen4_moe_text no verificado), llama.cpp, Ollama, LM Studio y llama-cpp-python mediante el repo GGUF hermano.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad. Con ~3B parametros activos por token, el throughput esperado en GPU es alto, pero no hay datos confirmados.
- RAM: la carga en CPU requiere al menos 128 GB de RAM para el safetensors completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-JP-35B-A3B-2.0 (este) | 35B (3B activos) | 1.048.576 (32.768 probados) | Apache 2.0 | safetensors + GGUF | Mejor en japones que el base |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1.048.576 | Apache 2.0 | safetensors + GGUF | Base; mejor en ingles |
| Qwen3.8-JP-9B-Distill | 9B | no disponible | no disponible | safetensors | Modelo del mismo autor, usado para el tokenizador |

No se dispone de datos de benchmarks de otros modelos japoneses comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al modelo previo del autor.

## Limitaciones y advertencias

- Sesgos: el autor advierte de que en temas relacionados con China el modelo puede ofrecer explicaciones alineadas con la postura del gobierno chino; no verificado.
- Mezcla de idiomas: las respuestas en japones pueden incluir texto en ingles o caracteres simplificados chinos, con mayor frecuencia de ingles que de simplificado.
- Conocimiento limitado: el autor indica que la cantidad de conocimiento del modelo no es alta.
- Alucinaciones: no se han publicado tasas especificas; el riesgo es el habitual en modelos de 35B con entrenamiento adicional limitado (180M tokens).
- Contexto: aunque config.json declara 1.048.576 tokens, solo se ha probado hasta 32.768 en llama.cpp; no hay garantia de comportamiento correcto por encima de esa cifra.
- Vision no funcional: el repositorio incluye archivos de configuracion de imagen y video pero no pesos visuales; las entradas de imagen no funcionan.
- MTP sin verificar: model-mtp.safetensors no ha sido probado con transformers ni con vLLM.
- Evaluacion limitada: los benchmarks miden comprension en opcion multiple y matematicas; no se evaluan generacion larga, calidad de dialogo ni seguimiento de instrucciones.
- Tokens sin cadena: 9.026 embeddings no tienen cadena asignada (1.000 reservados para digitos, 8.026 sin asignar) y no se emiten como salida.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Idiomas distintos del japones e ingles: no se han medido su rendimiento ni el impacto del nuevo tokenizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SU-IKA/Qwen4-JP-35B-A3B-2.0-safetensors
- Repositorio GGUF hermano: https://huggingface.co/SU-IKA/Qwen4-JP-35B-A3B-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo del autor: https://huggingface.co/SU-IKA/Qwen3.8-JP-9B-Distill
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset LongBlocks: https://huggingface.co/datasets/utter-project/LongBlocks
- Dataset Wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset the-stack-smol-xl: https://huggingface.co/datasets/bigcode/the-stack-smol-xl
