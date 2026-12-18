# nostlab/NPT-8M-Base

## Resumen

NPT-8M-Base es un modelo de lenguaje de tipo decoder-only desarrollado por nostlab y entrenado desde cero sobre el dataset NPT-WebMath-Preview. Con 8.196.928 parámetros, representa un ejercicio de pretraining a muy pequeña escala orientado a experimentación en modelado de lenguaje y experimentos educativos o de investigación sobre arquitecturas compactas.

El modelo adopta la arquitectura Qwen3 (Qwen3ForCausalLM) con 6 capas de decodificación, tamaño oculto de 320, 5 cabezas de atención y 5 cabezas KV (MHA), vocabulario de 4.096 tokens mediante un tokenizador BPE a nivel de byte personalizado y una longitud de contexto de 1.024 tokens. Se distribuye bajo licencia Apache 2.0 en formato safetensors y está etiquetado únicamente para inglés.

Su relevancia radica en servir como referencia reproducible de un pipeline completo de pretraining desde cero con un presupuesto de cómputo mínimo (3.025.186.041 tokens vistos), útil para estudiar dinámicas de escalado, tokenizadores pequeños y comparativas en el Open SLM Leaderboard. No es un modelo destinado a producción ni a tareas de razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (decoder-only transformer) |
| Parametros totales | 8.196.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas de decodificacion | 6 |
| Tamano oculto | 320 |
| Tamano intermedio | 768 |
| Cabezas de atencion / KV | 5 / 5 (MHA) |
| Vocabulario | 4.096 (BPE a nivel de byte personalizado) |
| Embeddings | entrada/salida atados (tied) |
| Tokens vistos en entrenamiento | 3.025.186.041 |
| Etapa de entrenamiento | pretraining |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only estandar con normalizacion y atención multi-cabeza (MHA) con 5 cabezas de consulta y 5 cabezas KV, sin compartición de KV. Cuenta con 6 capas, dimensión oculta de 320 y dimensión intermedia de 768, con embeddings de entrada y salida atados, lo que reduce el recuento total de parámetros. El tokenizador es un BPE a nivel de byte personalizado con un vocabulario de 4.096 tokens, deliberadamente pequeño para un modelo de este tamaño.

El entrenamiento consistió exclusivamente en una etapa de pretraining sobre el dataset NPT-WebMath-Preview, con un total de 3.025.186.041 tokens procesados. La model card no documenta el uso de RLHF, DPO, SFT ni técnicas de alineación posteriores; se trata de un modelo base puro. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas. La composición detallada del dataset (proporción de texto web frente a contenido matemático) no está disponible en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva y completado de texto corto en inglés.
- Continuación de prompts matemáticos sencillos, como se ilustra en el ejemplo de la model card (cálculo del área de un rectángulo).
- Modelado de lenguaje a nivel de token para experimentos de investigación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma declarada.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Experimentación académica en pretraining: el modelo sirve como banco de pruebas reproducible para estudiar el efecto del tamaño del tokenizador (4.096 tokens), la profundidad (6 capas) y el presupuesto de tokens (unos 3.000 millones) en el rendimiento de modelos de menos de 10 millones de parámetros.
- Comparativas en el Open SLM Leaderboard: permite evaluar zero-shot en PIQA, HellaSwag, ARC-Easy y ARC-Challenge frente a otros modelos de tamaño similar, útil para validar metodologías de evaluación en modelos muy pequeños.
- Docencia y formación: adecuado para explicar de forma práctica el ciclo completo de entrenamiento de un LLM (tokenización BPE a nivel de byte, arquitectura decoder-only, embeddings atados) con requisitos de cómputo mínimos.
- Completado de texto corto en dominios matemáticos simples: con un contexto de 1.024 tokens, puede generar continuaciones de enunciados y operaciones aritméticas básicas, como muestra el ejemplo de la model card.
- Investigación sobre datos sintéticos o curados: al estar entrenado sobre NPT-WebMath-Preview, sirve para analizar cómo influye una mezcla concreta de contenido web y matemático en el comportamiento de un modelo base.
- Prototipado de pipelines de inferencia: su reducido tamaño permite probar integraciones con transformers y text-generation-inference en entornos sin GPU dedicada antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card indica que se comparó la métrica zero-shot `acc_norm` en PIQA, HellaSwag, ARC-Easy y ARC-Challenge con las puntuaciones publicadas de cinco modelos de tamaño similar en el Open SLM Leaderboard. Sin embargo, los valores numéricos concretos no están disponibles en la información proporcionada (solo se incluye una imagen de referencia no transcrita).

| Benchmark | NPT-8M-Base | Modelos comparables |
|---|---|---|
| PIQA (acc_norm) | no disponible | no disponible |
| HellaSwag (acc_norm) | no disponible | no disponible |
| ARC-Easy (acc_norm) | no disponible | no disponible |
| ARC-Challenge (acc_norm) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 33 MB solo para pesos (8,2 M de parámetros × 4 bytes), más overhead de activaciones y del runtime de PyTorch; en fp16/bf16 rondaría los 16-17 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 Ti o incluso en CPU; también en GPUs de gama alta como RTX 4090, A100 o H100, aunque estas estarían enormemente sobredimensionadas.
- Despliegue: compatible con la librería transformers y con text-generation-inference según las etiquetas del Hub (`text-generation-inference`, `endpoints_compatible`). No se documentan variantes GGUF para llama.cpp ni soporte explícito en Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

La model card menciona una comparación con cinco modelos de tamaño similar del Open SLM Leaderboard, pero no identifica sus nombres ni sus resultados numéricos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| NPT-8M-Base | 8,2 M | 1.024 | Apache 2.0 | Hugging Face (nostlab) | no disponible |
| Alternativas del Open SLM Leaderboard | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin alineación: solo recibió pretraining, por lo que sus continuaciones pueden ser repetitivas, incoherentes o factualmente incorrectas, tal como advierte el propio autor.
- Riesgo elevado de alucinación y de deriva textual debido al reducido número de parámetros y al limitado presupuesto de entrenamiento (unos 3.000 millones de tokens).
- Contexto muy corto (1.024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Soporte exclusivo de inglés; no se declaran capacidades multilingües.
- No apto para uso en producción ni para tareas de razonamiento, código o agentes; el autor lo destina explícitamente a experimentos de modelado de lenguaje y completado de texto corto.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un dataset web-matemático concreto, puede heredar sesgos de esa fuente.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios, aunque el propio modelo no está recomendado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nostlab/NPT-8M-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/nostlab/NPT-WebMath-Preview
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
