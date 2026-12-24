# saddestmartian/Qwen4-35B-A3B-MDD

## Resumen

Qwen4-35B-A3B-MDD es un paquete de ejecución en runtime para GPU Blackwell (sm_120a) distribuido por el usuario saddestmartian bajo el formato `.jane` de la herramienta Phylotic. No se trata de un modelo entrenado desde cero, sino de un empaquetado optimizado del modelo base Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, arquitectura MoE con 3.000 millones activos), derivado a su vez de Qwen4-35B-A3B-Abliterated-v3 con licencia Apache-2.0.

El paquete combina pesos en precisión mixta NVFP4 + FP8, una tabla de embeddings por capa (PLE) comprimida de forma sin pérdidas con DFloat11 y gestión de caché KV configurable, que va desde 512K tokens con K8V8 (por defecto) hasta un máximo de 1M de tokens mediante K4V4 con cola rodante en FP16. Incorpora además un borrador especulativo propio, el 5L DMTP B=16, con decodificación exacta (TVD=0) y un presupuesto de 24 GB de VRAM para alcanzar el contexto completo de 1M tokens en una sola GPU de consumo.

Es relevante para desarrolladores que trabajen en despliegues de contexto largo en hardware consumer Blackwell (RTX 5090), ya que promete más de 1.000 tokens por segundo en decodificación especulativa, prefill de alrededor de 60.000 tokens por segundo a 64K y un TTFT en caché de entre 4,5 y 7,8 ms. Sin embargo, el proyecto es muy reciente (creado el 17 de diciembre de 2026, con 0 descargas y 0 likes) y sus resultados provienen únicamente de la documentación del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferido del sufijo A3B del modelo base; detalles no disponibles) |
| Parámetros totales | 35.000 millones (según el nombre del modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3.000 millones (según el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 1M de tokens (512K con K8V8 por defecto; 768K–1M con K4V4 + Rolling FP16 Tail) |
| Tipos de cuantización | NVFP4 + FP8 en pesos; K8V8 y K4V4 en caché KV; FP16 en la cola rodante; DFloat11 para la tabla PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propietario `.jane` (19,559 GiB) + tabla PLE `.bin` en DFloat11 (16,048 GiB) + `tokenizer.json` |

Datos de empaquetado adicionales:

| Archivo | Tamaño | SHA-256 |
|---|---|---|
| `qwen4-35b-a3b-mdd.jane` | 19,559 GiB | `137d293e3df71a973a1bea5bd1dfbe2c7e468ce0fe7618e64a06a4fbea9a78e8` |
| `qwen4-35b-a3b-mdd-ple-df11.bin` | 16,048 GiB | `5acfd3a44635df16d2ac34aa5c22907b07b5cfdcad5946815934360ad638f525` |
| `tokenizer.json` | 0,012 GiB | `acfb8b5f1aefe5b6705cb33f4bd82e0525efcd6c26658f26a15397696983262e` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica el nombre del checkpoint. Los pesos del transformer objetivo están empaquetados en NVFP4 + FP8 a partir de Qwen4-35B-A3B-Abliterated-v3 (Apache-2.0), una variante independiente del modelo Qwen4 de Qwen que no se distribuye oficialmente en la información disponible.

Sobre ese base, el autor añade componentes propios del runtime Phylotic: un contenedor `.jane` sin reprecintado (zero-repack) que agrupa pesos y configuración de ejecución; una tabla PLE (per-layer embeddings) sin pérdidas comprimida con DFloat11 de 16,048 GiB; un gestor de caché KV configurable con K8V8 por defecto (etiquetado como sin pérdidas), K4V4 para 768K–1M de contexto y una cola rodante en FP16; y un borrador especulativo on-policy de 5 capas, DMTP con tamaño de lote B=16, que produce muestras exactas (TVD=0) para decodificación especulativa. No se documenta información sobre el conjunto de datos de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; el término "Abliterated" sugiere un proceso de modificación de comportamiento sobre el modelo base, pero no se detalla.

## Capacidades

- Generación de texto con contexto largo: hasta 512K tokens por defecto y 1M con K4V4 + Rolling FP16 Tail.
- Decodificación especulativa exacta mediante el borrador 5L DMTP B=16 (TVD=0), incluida la edición de código (3.228,7 tokens por segundo con SAM K=63 según el autor).
- Recuperación de agujas (needle-in-a-haystack) a 1M de contexto: 3/3 aciertos según los resultados publicados.
- Prefill con caché de prefijo: TTFT de 4,5–7,8 ms con el 100% de la caché caliente.
- Ejecución en una sola GPU consumer Blackwell (sm_120a, RTX 5090) con un presupuesto de 24 GB.
- Cuantización NVFP4 + FP8 para reducir el peso de los pesos en memoria.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistentes con contexto largo en una sola RTX 5090: el paquete permite mantener hasta 512K tokens en K8V8 y 1M en K4V4 dentro de 24 GB de VRAM, lo que habilita conversaciones y análisis sobre repositorios o documentos extensos sin necesidad de clústeres ni GPUs de datacenter.
- Edición de código a velocidad interactiva: la decodificación especulativa con el borrador 5L DMTP B=16 alcanza 3.228,7 tokens por segundo en ediciones de código (SAM K=63), una cifra adecuada para bucles de revisión de parches o generación de diffs en herramientas de desarrollo local.
- Procesado de documentos extensos con prefill rápido: con 61.244 tokens por segundo a 64K y 47.177 tokens por segundo a 1M (21,8 s para un contexto completo), resulta utilizable para ingerir contratos, informes o bases de conocimiento en una sola pasada.
- Extracción de información con caché de prefijo: el TTFT de 4,5–7,8 ms con caché caliente del 100% favorece patrones de consulta repetida sobre el mismo documento, como preguntas encadenadas sobre un mismo expediente.
- Búsqueda de agujas a 1M: la prueba de recuperación (3/3 needles PASS) lo hace apto para sistemas de pregunta-respuesta sobre corpus muy grandes cuando no se dispone de bases vectoriales.
- Evaluación de modelos con presupuesto de memoria reducido: sirve como entorno de pruebas para comparar configuraciones de cuantización de caché KV (K8V8 frente a K4V4) sobre el mismo modelo base, midiendo el impacto en calidad con el ledger de 154 elementos.

## Benchmarks y rendimiento

Los datos siguientes los publica el autor del paquete y corresponden a una RTX 5090 con `--loop-depth 1` y `c=1`:

| Métrica | Valor |
|---|---|
| Decodificación especulativa sin caché (media / mediana) | 1.053,4 / 1.048,6 tokens por segundo; pico de 1.439,5; 4,64 ms por token con 5L DMTP B=16 |
| Edición de código (SAM K=63) | 3.228,7 tokens por segundo |
| Decodificación simple (T=1) | 420,1 tokens por segundo |
| 1M de contexto en K4V4 | 458–483 tokens por segundo; 3/3 needles PASS |
| Prefill en frío a 64K | 61.244 tokens por segundo |
| Prefill en frío a 256K | 56,9K tokens por segundo |
| Prefill en frío a 512K | 53,0K tokens por segundo |
| Prefill en frío a 1M en K4V4 | 47.177 tokens por segundo (21,8 s) |
| TTFT con prefijo caliente | 4,5–7,8 ms de 1K a 1M (100% en caché) |
| Calidad, ledger de 154 elementos, K8V8 | 131/154 (85,1%); 98/114 en el subconjunto |
| Calidad, ledger de 154 elementos, K4V4 | 123/154 (79,9%); 94/114 en el subconjunto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco se han publicado comparativas frente a modelos similares en dicha información.

## Requisitos de hardware

- VRAM: aproximadamente 24 GB para el contexto completo de 1M con K4V4 + Rolling FP16 Tail, según el autor; 19,559 GiB de pesos más 16,048 GiB de tabla PLE en disco (la PLE puede residir en memoria gestionada o mapeada, no se detalla).
- GPU objetivo: Blackwell con capacidad de cómputo sm_120a y soporte NVFP4, es decir, RTX 5090 (el autor verifica resultados en 1× RTX 5090).
- GPUs de datacenter: A100 y H100 no están indicadas en la documentación; el paquete está orientado a sm_120a, por lo que no se garantiza la ejecución en Ampere, Hopper ni en anteriores arquitecturas consumer.
- Opciones de despliegue: únicamente la herramienta propia Phylotic (`pip install -e ".[hf]"`, `phylotic pull`, `phylotic run --preset 32gb --open-ui`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.jane` es propietario, por lo que estos motores no son compatibles a priori.
- Latencia y throughput: 4,64 ms por token en decodificación especulativa, 1.053,4 tokens por segundo de media, 3.228,7 tokens por segundo en edición de código y TTFT de 4,5–7,8 ms con caché caliente, todo en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MDD | 35B totales / 3B activos | Hasta 1M | Apache-2.0 | Repo HF, contenedor `.jane` propietario, runtime Phylotic | Resultados solo del autor; orientado a RTX 5090 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Repo HF original | Pesos estándar; no requiere runtime propietario |
| Qwen4-35B-A3B-Abliterated-v3 | 35B totales / 3B activos | No disponible | Apache-2.0 | Repo HF (variante de terceros) | Origen de los pesos empaquetados en este paquete |
| Qwen4-35B-A3B-MDD-DMTP (borrador) | No disponible | No disponible | No disponible | Repo HF del mismo autor | Borrador especulativo 5L DMTP B=16 |

## Limitaciones y advertencias

- Resultados sin verificación independiente: las cifras de throughput, prefill y calidad provienen únicamente de la model card del autor; el repositorio tiene 0 descargas y 0 likes y fue creado cuatro días antes de esta ficha.
- Dependencia total de un runtime propietario: el formato `.jane` y la herramienta Phylotic son necesarios para ejecutar el modelo; no hay evidencias de exportación a GGUF, safetensors estándar ni integración con vLLM o llama.cpp.
- Restricción de hardware: los pesos están empaquetados para sm_120a con NVFP4, por lo que no se espera compatibilidad con GPUs Ampere, Hopper o consumer anteriores.
- Degradación de calidad con K4V4: el ledger de 154 elementos cae de 85,1% (K8V8) a 79,9% (K4V4), una diferencia de 5,2 puntos porcentuales que conviene tener en cuenta si se extiende el contexto a 1M.
- Base modificada: los pesos proceden de una variante independiente "Abliterated", no del Qwen4 oficial; los efectos de ese proceso sobre sesgos, seguridad y capacidades multilingües no están documentados.
- Idiomas no especificados: no se indica qué idiomas soporta el modelo ni su calidad en castellano.
- Riesgo de alucinación: no documentado; el único indicador es la prueba de agujas a 1M (3/3 PASS), insuficiente para caracterizar el comportamiento en producción.
- Licencia Apache-2.0: permite uso comercial con atribución, pero conviene revisar las obligaciones del modelo base Qwen4 y del derivado Abliterated que no se detallan aquí.
- Soporte de tool calling y agentes: no confirmado, lo que limita su uso directo en pipelines de orquestación.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Borrador especulativo DMTP: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD-DMTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Abliterated-v3: no disponible (referenciado en la model card sin enlace directo)
