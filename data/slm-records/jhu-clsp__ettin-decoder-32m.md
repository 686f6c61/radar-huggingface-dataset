# SLM-Records/jhu-clsp__ettin-decoder-32m

## Resumen

Ettin Decoder 32M es un modelo de lenguaje de 32 millones de parámetros desarrollado por el grupo JHU-CLSP (Johns Hopkins University, Center for Language and Speech Processing) y distribuido en el repositorio SLM-Records. Forma parte de la suite Ettin, la primera colección de modelos encoder-only y decoder-only entrenados con datos, arquitectura y receta de entrenamiento idénticos, lo que permite comparaciones justas entre ambos tipos de arquitectura en múltiples escalas (17M a 1B parámetros).

La relevancia de esta versión concreta es doble: por un lado, ofrece un decodificador pequeño (32M) con licencia MIT entrenado sobre 2 billones de tokens de datos completamente abiertos; por otro, sirve como pieza de investigación para estudiar el rendimiento de decodificadores causales en el segmento de modelos ultra-pequeños, un régimen habitual en despliegue en dispositivos de borde y en entornos con restricciones severas de memoria.

El modelo emplea una arquitectura tipo ModernBERT adaptada a decodificación causal (modernbert-decoder) y está pensado para generación de texto en inglés mediante la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert-decoder (transformer decoder-only de atención causal, derivada de ModernBERT) |
| Parametros totales | 32M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión estándar; compatible con cuantización estándar de PyTorch/transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |
| Libreria | transformers (se recomienda `transformers>=4.54` o instalación desde main) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Etta Decoder 32M es un transformer de 32 millones de parámetros con arquitectura de decodificación causal derivada de ModernBERT (identificada en los tags como `modernbert-decoder`). A diferencia de los encoders Ettin, utiliza atención causal y objetivo de modelado de lenguaje causal (CLM) en lugar de modelado de lenguaje enmascarado (MLM). Todos los modelos de la suite comparten la misma mezcla de datos, la misma receta de entrenamiento y la misma configuración base, difiriendo únicamente en el patrón de atención (bidireccional frente a causal) y en el objetivo de entrenamiento.

El entrenamiento se llevó a cabo en tres fases sobre un total de 2 billones de tokens: pre-entrenamiento con 1,7 billones de tokens de mezcla diversa (`jhu-clsp/ettin-pretraining-data`), mid-training/extension con 250.000 millones de tokens filtrados de mayor calidad (`jhu-clsp/ettin-extension-data`) y una fase de decay con 100.000 millones de tokens de fuentes premium (`jhu-clsp/ettin-decay-data`). Los datos están públicos, incluyendo el orden de entrenamiento a nivel de batch (`jhu-clsp/ettin-data-order`) para los más de 250 checkpoints publicados. No se menciona en la información disponible si hubo RLHF, DPO o ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje causal para continuación y completado de secuencias.
- Base para fine-tuning supervisado en tareas generativas (resumen, preguntas y respuestas, parafraseo).
- Punto de partida para destilación y entrenamiento de modelos más pequeños.
- Uso en investigación comparativa encoder vs. decoder gracias al diseño apareado de la suite.
- Ejecución en entornos con muy pocos recursos computacionales por su tamaño (32M parámetros).
- Compatibilidad con la API de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, multimodalidad, modo de razonamiento (etiquetas think) ni multilingüismo más allá del inglés.

## Casos de uso

- Generación de texto en dispositivos de borde: con 32M parámetros el modelo cabe cómodamente en CPU y en SoCs móviles, permitiendo autocompletado o generación corta sin conexión a servidores.
- Prototipado de investigación sobre arquitecturas decoder-only: el modelo sirve para experimentos reproducibles comparando objetivo causal frente a enmascarado con datos idénticos, gracias a los checkpoints públicos y al orden de datos disponible.
- Fine-tuning para tareas generativas concretas de dominio: clasificación generativa, resumen de frases cortas o reformulación, donde el coste de entrenamiento es mínimo.
- Evaluación de pipelines de inferencia en producción: por su tamaño, se usa como modelo de humo (smoke test) para validar despliegues en vLLM, llama.cpp o TGI antes de escalar a modelos mayores.
- Aplicaciones educativas y demos: modelos pequeños de este tipo permiten mostrar conceptos de modelado de lenguaje causal sin infraestructura GPU.
- Componente en sistemas de distillación: como alumno en destilación de modelos más grandes o como base para entrenar modelos especializados con presupuesto muy limitado.
- Investigación sobre sesgos y comportamiento de modelos lingüísticos en escala reducida, con datos de entrenamiento abiertos y trazables.

## Benchmarks y rendimiento

Los resultados publicados en la model card a nivel de suite Ettin muestran que los decodificadores de la familia son competitivos con SmolLM2 y Llama 3.2. Los datos concretos disponibles son:

| Comparativa | Ettin Decoder | Referencia |
|---|---|---|
| Puntuación media (decoder) | 46,2 | 45,2 (SmolLM2-135M) |
| Modelo 1B | 59,0 | 56,6 (Llama 3.2-1B) |

Hallazgo destacado del paper: un encoder de 400M supera a un decoder de 1B en tareas de clasificación, mientras que un decoder de 400M supera a un encoder de 1B en tareas de generación. No se han publicado resultados específicos de benchmarks para la variante de 32M en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo, con 32M parámetros en punto flotante de 32 bits, ocupa aproximadamente 128 MB de memoria; en fp16/bf16 ronda los 64 MB; en int8 unos 32 MB. La inferencia puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no requiere GPU. Es funcional en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en iGPU; para entrenamiento o fine-tuning, una GPU con 4-8 GB de VRAM es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en dispositivos móviles y sistemas embebidos.
- Opciones de despliegue: `transformers` (con instalación desde main o `transformers>=4.54` para decoders), y previsiblemente vLLM, llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan conversiones oficiales en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo, la latencia será del orden de milisegundos por token en CPU moderna y microsegundos en GPU, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Datos de entrenamiento | Notas |
|---|---|---|---|---|---|
| Ettin Decoder 32M | 32M | no disponible | MIT | Abiertos (2T tokens, publicados) | Parte de suite apareada encoder/decoder |
| SmolLM2-135M | 135M | no disponible en esta ficha | no disponible | no disponible | Referencia de comparación citada en la model card (media 45,2 frente a 46,2 de Ettin) |
| Llama 3.2-1B | 1B | no disponible en esta ficha | Licencia Llama | no disponible | Referencia de comparación citada para la variante 1B (56,6 frente a 59,0) |
| Ettin Encoder 32M | 32M | no disponible | MIT | Idénticos a Ettin Decoder | Contraparte bidireccional de la misma suite |

No se dispone de datos de benchmarks específicos de la variante 32M frente a otros modelos de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- Al tratarse de un modelo base sin ajuste de instrucciones documentado, no está diseñado para seguir instrucciones ni para conversación directa sin fine-tuning.
- Riesgo de alucinación elevado por su tamaño reducido y por ser un modelo base: no debe usarse en tareas de alta fiabilidad sin validación posterior.
- La longitud de contexto no está especificada en la información disponible; no debe asumirse una ventana amplia.
- Sesgos heredados de los datos de entrenamiento (mezcla web y datasets abiertos): pueden aparecer sesgos de género, raza o cultura.
- La licencia MIT permite uso comercial y modificación, pero no existen garantías de rendimiento ni de idoneidad para producción sin evaluación previa.
- Requiere una versión reciente de `transformers` (desde main o `>=4.54`) para cargar los decoders; versiones anteriores pueden no soportar la arquitectura `modernbert-decoder`.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la ficha, lo que indica un modelo recién publicado y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/jhu-clsp__ettin-decoder-32m
- Paper (arXiv): https://arxiv.org/abs/2507.11412
- Repositorio GitHub: https://github.com/jhu-clsp/ettin-encoder-vs-decoder
- Organización JHU-CLSP en Hugging Face: https://huggingface.co/jhu-clsp
- Datos de pre-entrenamiento: https://huggingface.co/datasets/jhu-clsp/ettin-pretraining-data
- Datos de extensión: https://huggingface.co/datasets/jhu-clsp/ettin-extension-data
- Datos de decay: https://huggingface.co/datasets/jhu-clsp/ettin-decay-data
- Orden de datos de entrenamiento: https://huggingface.co/datasets/jhu-clsp/ettin-data-order
