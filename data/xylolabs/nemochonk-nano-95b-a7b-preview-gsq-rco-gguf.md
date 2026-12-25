# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF es una redistribución cuantizada en formato GGUF del modelo Mistral 5 Nano (familia NemoChonk) de Mistral AI, publicada por Xylolabs para su uso con `llama.cpp`. El modelo base es un mixture-of-experts (MoE) de 95.200 millones de parámetros totales con 6.700 millones activos por token, lo que permite servir inteligencia de clase frontera con un coste de inferencia bajo y en una sola GPU.

La versión de Xylolabs aplica una asignación de precisión no uniforme por tensor (denominada GSQ-RCO) con refinamiento discreto de pesos sobre los 56 tensores de expertos MoE enrutados, ofreciendo distintos niveles de cuantización desde MXFP4_MOE (4,49 bpw) hasta IQ2_XXS (2,37 bpw) para ajustarse a presupuestos de memoria variables. El modelo base soporta 1M de tokens de contexto, entrada multimodal (texto e imagen) y esfuerzo de razonamiento configurable, y fue el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 95B con contexto de un millón de tokens en hardware de una sola GPU mediante cuantización agresiva, manteniendo una fidelidad alta respecto a la referencia BF16/MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 56 tensores de expertos enrutados |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_S, IQ3_XXS, IQ2_M, IQ2_XS, IQ2_XXS (formato GGUF, 2,37-4,49 bpw) |
| Idiomas soportados | Aproximadamente 50 (tokenizer n4-v6, vocabulario ~262k) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF para llama.cpp (repo de 327 GB con todos los niveles); base original en MXFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B de parámetros totales y 6,7B activos, entrenado por Mistral AI en colaboración con NVIDIA dentro de la Nemotron Coalition. Utiliza precisión MXFP4 en el modelo original, un tokenizer n4-v6 con vocabulario de aproximadamente 262.000 tokens y una ventana de contexto de 1M de tokens. Soporta entrada multimodal (texto e imagen) con salida de texto y un mecanismo de esfuerzo de razonamiento ajustable por petición (low, high por defecto, max).

La cuantización de Xylolabs aplica asignación de precisión por tensor no uniforme (GSQ-RCO) para igualar niveles exactos de tamaño, con refinamiento discreto de pesos en los 56 tensores de expertos MoE enrutados. El nivel MXFP4_MOE conserva cada experto enrutado en el formato MXFP4 original y refina los tensores de 8 bits circundantes; se distribuye en dos archivos dentro de la carpeta `MXFP4_MOE/`. El resto de niveles (Q3_K_XL, IQ3_S, IQ3_XXS, IQ2_M, IQ2_XS, IQ2_XXS) están pensados para entornos con memoria limitada. Las asignaciones por tensor están documentadas en `tensor-allocation/`.

## Capacidades

- Generación de texto conversacional y razonamiento con esfuerzo configurable (low, high, max).
- Capacidad multimodal: entrada de texto e imagen, salida de texto.
- Ventana de contexto de 1M de tokens para documentos largos y sesiones agénticas extendidas.
- Generación de código y tareas de ingeniería (el autor recomienda su uso con agentes de programación).
- Multilingüe: aproximadamente 50 idiomas soportados.
- Flujos agénticos y razonamiento multi-paso.
- Integración con `llama.cpp` mediante plantilla de chat Jinja (`chat_template.jinja`) y soporte de `reasoning_effort` por petición.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Copilotos y chat de alto volumen: con solo 6,7B de parámetros activos, el coste por token es bajo, adecuado para despliegues de atención al cliente o asistentes conversacionales con muchas peticiones concurrentes.
- Generación de código en producción: el autor indica uso con agentes de programación; puede integrarse en pipelines mediante `llama-server` con plantilla Jinja y esfuerzo de razonamiento ajustable según la tarea.
- Procesamiento de documentos largos: la ventana de 1M de tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento extensas sin trocear.
- Sesiones agénticas extendidas: el contexto de 1M tokens y el razonamiento multi-paso lo hacen apto para agentes que mantienen estado durante tareas largas.
- Análisis de imágenes con salida de texto: descripción, extracción de datos o moderación de contenido visual en flujos automatizados.
- Traducción multilingüe: cobertura de aproximadamente 50 idiomas para localización y traducción de documentación técnica.
- Investigación y ajuste fino local: al ser un modelo abierto con pesos GGUF, investigadores pueden ejecutarlo y experimentar en hardware propio.
- Despliegue en entornos con VRAM limitada: los niveles IQ2/IQ3 permiten ejecutar el modelo en configuraciones de memoria reducida sacrificando fidelidad de forma controlada.

## Benchmarks y rendimiento

Datos de fidelidad respecto a la referencia BF16 + OCP MXFP4, medidos en NVIDIA H200 con `llama.cpp` (`MODEL_ARCH.NEMOCHONK`, `-ngl 99 -fa on -fit off`), sobre WikiText-2 (80x512), Mistral v15 chat (40x512) y texto reservado (40x512):

| Cuantizacion | Tamano | bpw | Mean KL | Mean top-1 |
|---|---:|---:|---:|---:|
| GSQ-RCO MXFP4_MOE | 53,383 GB | 4,49 | 0,001923 | 98,24% |
| GSQ-RCO Q3_K_XL | 49,795 GB | 4,18 | 0,008326 | 96,32% |
| GSQ-RCO IQ3_S | 44,179 GB | 3,71 | 0,024837 | 93,91% |
| GSQ-RCO IQ3_XXS | 41,379 GB | 3,48 | 0,036265 | 92,66% |
| GSQ-RCO IQ2_M | 37,031 GB | 3,11 | 0,078835 | 90,31% |
| GSQ-RCO IQ2_XS | 32,437 GB | 2,73 | 0,117522 | 88,34% |
| GSQ-RCO IQ2_XXS | 28,207 GB | 2,37 | 0,165314 | 85,60% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores miden fidelidad de la cuantización, no rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~28 GB (IQ2_XXS) y ~53 GB (MXFP4_MOE) solo para pesos, más overhead de contexto KV; con 1M de tokens el KV cache puede ser considerable.
- GPU recomendadas según el modelo base: 1x H100 o 1x H200 en FP8 para el modelo original.
- En hardware consumer: los niveles IQ2/IQ3 (28-44 GB) pueden caber en GPUs de 24-48 GB combinando descarga parcial a CPU; no cabe completo en una RTX 4090 de 24 GB.
- Opciones de despliegue: `llama.cpp` (requiere build b13439 o superior), `llama-server` con `--jinja --chat-template-file chat_template.jinja -ngl 99 -fa on -c 8192`.
- Nota importante: los archivos GGUF no incluyen plantilla de chat; sin los flags de plantilla las respuestas no terminan correctamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GSQ-RCO GGUF) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Pesos originales MXFP4 en HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card del modelo base indica explícitamente que no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas específicas.
- La cuantización introduce degradación: incluso el nivel más alto (MXFP4_MOE) tiene Mean KL de 0,001923 y top-1 del 98,24% frente a la referencia; los niveles IQ2 reducen el top-1 hasta el 85,60%.
- Los GGUF no incluyen plantilla de chat; es obligatorio descargar `chat_template.jinja` y pasar los flags correspondientes o las respuestas no terminan.
- Licencia Mistral 5 Ecosystem Open-Weight: revisar `LICENSE.md` antes de uso comercial; no es una licencia permisiva estándar.
- El repo completo ocupa 327 GB; descargar solo el nivel de cuantización necesario.
- El modelo es una preview; puede cambiar en versiones futuras.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/LICENSE.md
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
- Plantilla de chat: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/chat_template.jinja
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
