# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El autor del artefacto es Xylolabs, que publica los pesos en formato block floating point (BFP8 y BFP4) empaquetados como tensores Tensix para su uso con el stack tt-metal, ttnn y tt-transformers.

El modelo base es un transformer decoder de 7.248 millones de parámetros con licencia Apache 2.0, orientado a generación de texto e instrucciones. Esta versión no cambia la arquitectura ni el entrenamiento: aplica cuantización post-entrenamiento con el método tensix-bfp-gptq del propio autor, manteniendo en bf16 las capas no cuantizadas (embeddings, normalizaciones, cabezal de salida) y cuantizando atención y MLP.

Su relevancia radica en que permite desplegar un modelo de 7B en hardware NPU de Tenstorrent con una degradación de calidad medida (KL medio de 0,00070 frente a bf16 para BFP8 y 0,03221 para BFP4), reduciendo el peso empaquetado a 7,953 GB (BFP8) y 4,463 GB (BFP4). Es un artefacto de nicho, pensado para entornos con aceleradores Tensix y no para GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b), BFP4 (bfloat4_b), bf16 para capas no cuantizadas |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |
| Tamano del repo | 40,1 GB |
| Tamano empaquetado por carpeta | bfp4: 4,463 GB; bfp4-packed: 4,466 GB; bfp8: 7,953 GB; bfp8-packed: 7,956 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria | transformers (carga en bf16); tt-metal v0.81.1 y tt-transformers para ejecucion en NPU |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-7B-Instruct-v0.3 original: un transformer decoder denso con atención de múltiples cabezas y ventana deslizante, entrenado por Mistral AI. Esta ficha no aporta detalles nuevos sobre el preentrenamiento ni el ajuste por instrucciones del modelo base; esa información debe consultarse en la model card de mistralai/Mistral-7B-Instruct-v0.3.

La innovación de este artefacto está en la cuantización. Xylolabs aplica su método tensix-bfp-gptq, que cuantiza las matrices de atención y MLP a block floating point (bfloat8_b o bfloat4_b) y deja el resto de tensores en bf16. Los pesos se ofrecen en dos variantes por formato: una "grid" (tensores normales) y una "packed" que almacena los bytes de tile Tensix directamente, cargable con tensix-runner 1cd8d64 o posterior. Según el autor, los valores de las versiones empaquetadas son idénticos a los de las carpetas grid salvo el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión son las mismas.

La evaluación de calidad se mide con divergencia KL sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat, con un límite de KL medio de 1,5 veces la referencia Q4_K_M. Para BFP8 el KL medio es 0,00070 y para BFP4, 0,03221.

## Capacidades

- Generación de texto e instrucciones en inglés y otros idiomas, heredadas del modelo base Mistral-7B-Instruct-v0.3.
- Razonamiento y respuesta conversacional multi-turno mediante la plantilla de chat de Mistral.
- Generación de código y tareas de matemáticas básicas, según las capacidades del modelo base.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal y tt-transformers.
- Carga estándar en transformers con dtype bf16 para inspección o uso en GPU/CPU.
- Soporte de las variantes empaquetadas con tensix-runner para despliegue directo en NPU.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión o audio específicas de esta versión; deben asumirse las del modelo base.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Mistral-7B-Instruct-v0.3 sobre tarjetas Wormhole o Blackhole usando tt-transformers y los pesos BFP8, reduciendo el peso a 7,953 GB y manteniendo un KL medio de 0,00070 frente a bf16.
- Inferencia de bajo consumo en entornos con NPU: usar la variante BFP4 (4,463 GB) cuando el espacio en memoria del acelerador sea limitado y se tolere un KL medio de 0,03221.
- Evaluación de cuantización: comparar BFP4 y BFP8 frente a bf16 y Q4_K_M usando las métricas de KL publicadas y BENCHMARKS.md para decidir el formato adecuado.
- Integración en pipelines de tt-metal: cargar los pesos empaquetados con tensix-runner y ejecutar el demo simple_text_demo.py de tt-transformers para pruebas de rendimiento y batch-1.
- Servicio de chat en inglés: aplicar la plantilla de chat de Mistral para asistentes conversacionales en despliegues con aceleradores Tensix.
- Investigación en formatos block floating point: usar los pesos y los scripts pack_tensix.py y verify_grid.py para estudiar el impacto de bfloat8_b y bfloat4_b en la calidad de un modelo de 7B.
- Validación de precisión: reproducir la verificación tensor a tensor entre las carpetas grid y packed con verify_grid.py y la opción --device.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 4,463 | 7,953 |
| Tamano packed (GB) | 4,466 | 7,956 |
| KL medio a BF16 | 0,03221 | 0,00070 |
| Posiciones evaluadas | 16.288 | 16.288 |
| Corpus de evaluacion | WikiText-2 test y Wikipedia coreana | WikiText-2 test y Wikipedia coreana |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparacion completa con modelos rivales.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- VRAM o memoria del acelerador estimada: aproximadamente 7,953 GB para BFP8 y 4,463 GB para BFP4 en pesos empaquetados, mas memoria para cache KV y activaciones.
- GPU convencionales: la carga en transformers se hace con dtype bf16, lo que implica unos 14,5 GB en memoria para los pesos; cabe en GPU de 24 GB como RTX 4090, A10G o L4, y en A100/H100 con holgura.
- Despliegue en NPU: tt-metal v0.81.1, tt-transformers con --use_hf_rope y tensix-runner 1cd8d64 o posterior para las variantes packed.
- Despliegue en GPU/CPU: transformers con device_map="auto"; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor incluye un demo de rendimiento (simple_text_demo.py con batch-1) pero no publica cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 | 7.248.023.552 | no disponible | safetensors BFP8/BFP4 | Apache 2.0 | Hugging Face, 187 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7.248.023.552 | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M citada por el autor | no disponible | no disponible | GGUF | no disponible | no disponible |

El autor usa una cuantizacion Q4_K_M como referencia de calidad (límite de KL medio de 1,5 veces su valor), pero no se detallan sus especificaciones en la informacion disponible. No se dispone de comparativas con otros modelos de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de nicho: los pesos están pensados para NPU Tenstorrent Tensix; su uso en GPU o CPU requiere cargarlos en bf16 con transformers, perdiendo la ventaja de tamano.
- La cuantización BFP4 introduce una degradación medible (KL medio de 0,03221 frente a bf16), superior a la de BFP8 (0,00070); no se recomienda BFP4 en tareas sensibles a la precisión sin evaluacion previa.
- La evaluación de calidad se limita a inglés y coreano; no hay datos para castellano ni otros idiomas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto específicas de esta versión; deben asumirse los del modelo base Mistral-7B-Instruct-v0.3.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (tt-metal, tt-transformers, tensix-runner).
- Requiere versiones concretas del stack (tt-metal v0.81.1 y tensix-runner 1cd8d64 o posterior); versiones distintas pueden no cargar los pesos empaquetados.
- Las variantes packed solo difieren de las grid en el signo del cero; no deben tratarse como modelos distintos en cuanto a precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal: https://github.com/tenstorrent/tt-metal
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
