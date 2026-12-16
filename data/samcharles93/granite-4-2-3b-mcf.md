# samcharles93/Granite-4.2-3B-MCF

## Resumen

Granite-4.2-3B-MCF es una compilación cuantizada en formato MCF (Model Container Format) del modelo base ibm-granite/granite-4.2-3b de IBM, publicada por el usuario samcharles93 para su uso con el motor de inferencia Mantle. El modelo mantiene la arquitectura y el entrenamiento originales de Granite 4.2, pero redistribuye sus pesos en contenedores optimizados para GPUs de consumo, con cuantización GPTQ calibrada por Hessian y precisión mixta.

El objetivo de esta publicación es ofrecer variantes de 1,93 GiB y 2,26 GiB que permitan ejecutar un modelo de 3.000 millones de parámetros con ventanas de contexto de hasta 16.000 tokens dentro de 4 GiB de VRAM, algo relevante para portátiles y GPUs de gama de entrada. La ficha describe las dos variantes disponibles, sus mapas de precisión, los resultados de fidelidad medidos frente al contenedor BF16 de referencia y las cifras de rendimiento publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de ibm-granite/granite-4.2-3b) |
| Parametros totales | 3.000 millones (modelo base); 363 tensores cuantizados en MCF |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 16.000 tokens en las pruebas de rendimiento publicadas |
| Tipos de cuantizacion | GPTQ nq4-32 (4 bits no uniforme, 16 niveles, escalas BF16 por grupo de 32), q8 (8 bits simétrico por bloques), bf16 para RMSNorm |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (aligned64) con manifiestos integrity.v1; no se publican safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Granite-4.2-3B de IBM, un transformer decoder-only de 3.000 millones de parámetros con 40 capas de atención y FFN, entrenado originalmente por IBM con licencia Apache 2.0. Esta publicación no reentrena el modelo: toma los pesos, la configuración y la plantilla de chat del commit 4e9c275e232f10211ec88644d106a1f6a1b60e06 de ibm-granite/granite-4.2-3b y los reempaqueta en contenedores MCF.

La cuantización se realizó con GPTQ calibrado sobre 4.096 tokens de matemáticas, chat, código Go y documentación técnica, usando amortiguación 0,3 y act-order. Los 81 tensores RMSNorm (405 KiB) se mantienen en BF16. La variante nq4-32-gptq aplica cuantización uniforme de 4 bits a todos los tensores lineales; la variante nq4-32-q8 combina GPTQ de 4 bits en las proyecciones FFN (gate, up y down) y en parte de la atención, con q8 en embeddings, lm_head y proyecciones de atención sensibles (todas las v_proj, 23 o_proj y 6 k_proj). El emparejamiento de gate y up en las 40 capas FFN preserva la ruta rápida de MMA fusionada gate+up+act+quant.

## Capacidades

- Generación de texto conversacional en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento con modo de pensamiento: la model card etiqueta el modelo con "reasoning" y "thinking", lo que implica soporte de etiquetas think en la plantilla de chat.
- Tool calling y function calling, según las etiquetas del repositorio.
- Capacidades de código y matemáticas, evidenciadas por el conjunto de calibración (código Go, matemáticas) y las pruebas de calidad.
- Integración con el motor Mantle mediante el formato MCF v1.4, con manifiestos de integridad BLAKE3 embebidos.
- No se documentan capacidades de visión, audio ni agentes multi-paso más allá del tool calling.

## Casos de uso

- Asistente conversacional local en portátiles con GPU de 4 GiB: la variante nq4-32-gptq ocupa 1,93 GiB y deja espacio para caché KV f16 de 16.000 tokens dentro de 3,70 GiB de VRAM, lo que permite conversaciones multi-turno largas sin servidor externo.
- Generación de código en entornos sin conexión: el modelo soporta tool calling y se calibró con código Go, por lo que puede integrarse en editores o pipelines locales de revisión de código con latencia de decodificación de unos 44-67 tok/s en una RTX 3050 Laptop.
- Atención al cliente multilingüe: con 12 idiomas declarados y 16.000 tokens de contexto, puede gestionar hilos de soporte con historial extenso y respuestas en el idioma del usuario.
- Procesamiento de documentación técnica: la ventana de 16.000 tokens permite resumir o extraer información de manuales y documentación extensa en una sola pasada.
- Razonamiento con modo de pensamiento en tareas de matemáticas: las etiquetas think permiten activar cadenas de razonamiento explícitas para problemas aritméticos o de lógica.
- Despliegue embebido con Mantle: el formato MCF con integridad BLAKE3 verificable facilita distribuir el modelo en aplicaciones de escritorio con comprobación de integridad de pesos.
- Evaluación comparativa de cuantizaciones: las dos variantes y las métricas KL publicadas sirven como referencia para estudiar el compromiso entre tamaño y fidelidad en modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización frente al contenedor BF16 de referencia (PPL de referencia 6,1046 en mezcla de matemáticas, código, documentación y chat; 12,0913 en prosa literaria):

| Variante | Tamano | Mean KL (mixto) | Top-1 agree (mixto) | Mean KL (prosa) | Top-1 agree (prosa) |
|---|---:|---:|---:|---:|---:|
| nq4-32-q8 (GPTQ mixto) | 2,26 GiB | 0,03004 | 93,35% | 0,03599 | 89,43% |
| nq4-32-gptq (GPTQ uniforme) | 1,93 GiB | 0,03734 | 92,56% | 0,05060 | 88,26% |
| nq4-32 sin calibrar (ref) | 1,93 GiB | 0,18390 | 86,89% | 0,10617 | 82,78% |
| k4 sin calibrar (ref) | 1,85 GiB | 0,16737 | 84,93% | 0,12722 | 81,21% |

Rendimiento medido en una NVIDIA RTX 3050 Laptop de 4 GiB (3,70 GiB usables) con Mantle v1.3.0:

| Variante | Carga | KV | Prefill | Decode | VRAM |
|---|---|---|---:|---:|---:|
| nq4-32-gptq | chat-2k --cold | f16 | 1.689 tok/s | 66,8 tok/s | 2,31 GiB |
| nq4-32-gptq | chat-2k --cold | q8 | 1.653 tok/s | 66,0 tok/s | 2,16 GiB |
| nq4-32-gptq | 16k depth | f16 | 1.151 tok/s | 44,1 tok/s | 3,40 GiB |
| nq4-32-gptq | 16k depth | q8 | 1.015 tok/s | 43,9 tok/s | 2,93 GiB |
| nq4-32-q8 | chat-2k --cold | f16 | 1.669 tok/s | 60,2 tok/s | 2,90 GiB |

## Requisitos de hardware

- VRAM para inferencia: 2,16-2,31 GiB en carga corta con nq4-32-gptq; hasta 3,40 GiB con contexto de 16.000 tokens y KV f16; 2,93 GiB con KV q8.
- La variante nq4-32-q8 requiere 2,90 GiB en carga corta con KV f16.
- GPU recomendadas: cualquier GPU con 4 GiB o más de VRAM; el autor midió en una RTX 3050 Laptop de 4 GiB. GPUs superiores (RTX 4090, A100, H100) pueden ejecutar el modelo con mayor margen de contexto y throughput.
- Cabe en GPU de consumo: sí, en GPUs de 4 GiB o más con el motor Mantle.
- Opciones de despliegue: Mantle (formato nativo MCF, backend CUDA). No se publican pesos en GGUF, safetensors ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: prefill de 1.015-1.689 tok/s y decodificación de 43,9-66,8 tok/s según variante, longitud de contexto y tipo de KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-3B-MCF (nq4-32-gptq) | 3B | hasta 16k en pruebas | KL medio 0,0373 vs BF16 | Apache 2.0 | MCF solo vía Mantle |
| Granite-4.2-3B-MCF (nq4-32-q8) | 3B | hasta 16k en pruebas | KL medio 0,0300 vs BF16 | Apache 2.0 | MCF solo vía Mantle |
| ibm-granite/granite-4.2-3b (BF16) | 3B | no disponible en esta ficha | Referencia (PPL 6,1046 mixto) | Apache 2.0 | Hugging Face, safetensors |
| k4 sin calibrar (referencia interna) | 3B | no disponible | KL medio 0,1674 | Apache 2.0 | MCF interno del autor |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- El repositorio solo publica pesos en formato MCF, ejecutables únicamente con el motor Mantle; no hay conversión a GGUF, safetensors ni compatibilidad con ecosistemas estándar como llama.cpp o vLLM.
- La cuantización de 4 bits introduce pérdida de fidelidad frente al BF16: la variante uniforme tiene un KL medio de 0,0373 en mezcla y 0,0506 en prosa, con un máximo de KL de 1,91 en prosa.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica que la publicación no ha sido validada por la comunidad.
- El autor no documenta sesgos del modelo base ni riesgos de alucinación específicos de esta cuantización.
- La calibración se hizo con un conjunto reducido (4.096 tokens de matemáticas, chat, código Go y documentación técnica); dominios muy alejados de esa mezcla pueden degradarse más.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en el repositorio original de IBM.
- El contexto máximo efectivo con KV f16 en 4 GiB de VRAM está cerca de 16.000 tokens; superarlo exige KV q8 o GPUs con más memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/Granite-4.2-3B-MCF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Motor Mantle: https://github.com/samcharles93/mantle
- Especificación del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
