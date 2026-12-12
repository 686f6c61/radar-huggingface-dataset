# somnathdas9733/adaption_multilingual_ecommerce_support

## Resumen

El modelo `somnathdas9733/adaption_multilingual_ecommerce_support` es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT (Supervised Fine-Tuning) sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`. Lo desarrolla el usuario somnathdas9733 utilizando la plataforma AutoScientist de Adaption Labs, que automatiza el proceso de ajuste fino sobre datasets específicos de dominio. El adaptador está pensado para tareas de soporte en comercio electrónico multilingüe, aunque el reparto de datos de entrenamiento revela un sesgo claro hacia el dominio corporativo y empresarial.

El modelo no es un modelo completo, sino un conjunto de pesos LoRA de rango 32 que se aplican sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del Mixtral-8x7B-Instruct. Esto significa que hereda toda la arquitectura, contexto y capacidades del modelo base: un transformer MoE con 46,7 mil millones de parámetros totales y unos 12,9 mil millones activos por token, con una ventana de contexto de 32.768 tokens. El adaptador añade un ajuste de comportamiento orientado a conversaciones de soporte y contenido empresarial, pero no modifica la arquitectura subyacente.

La relevancia de esta ficha es limitada en términos de impacto: se trata de un adaptador con cero descargas y cero likes en el momento de su publicación, sin pipeline declarado y con una licencia genérica "other" que no especifica condiciones de uso comercial. Resulta útil, eso sí, como ejemplo de flujo de trabajo con AutoScientist y como caso práctico de cómo un adaptador LoRA puede especializar un modelo grande para un dominio concreto con un coste de entrenamiento reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | 46,7B (modelo base); el adaptador LoRA es una fracción de estos |
| Parametros activos | Aproximadamente 12,9B por token (MoE del modelo base, no confirmado en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador se distribuye en safetensors y puede combinarse con cuantizaciones del base (GGUF, GPTQ, AWQ) |
| Idiomas soportados | Ingles (segun la model card); el nombre del adaptador sugiere multilingue, pero solo se declara "en" |
| Licencia | other (no especificada) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Mixtral-8x7B-Instruct-v0.1, un transformer con arquitectura Mixture-of-Experts (MoE) de 8 expertos, de los cuales se activan 2 por token. El ajuste fino se realiza exclusivamente mediante LoRA con rango `r=32`, `alpha=64`, dropout 0 y aplicado a las cuatro proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`). No se ajustan las capas MLP ni los routers del MoE. El entrenamiento es SFT (supervised fine-tuning) en formato chat, con 3 épocas, learning rate 1e-4, scheduler coseno con `min_lr_ratio` 0,1, warmup del 3 %, weight decay 0,05 y `max_grad_norm` 1. Se realizaron 5 evaluaciones intermedias y `train_on_inputs` está desactivado, por lo que la pérdida se calcula solo sobre las respuestas.

El conjunto de datos de entrenamiento contiene 19.554 filas adaptadas con una distribución por dominio muy marcada: corporate-business (47 %), writing-editing-communication (10 %), technology (7 %), code (5 %), how-to (5 %), data-analysis-visualization (5 %), language (3 %), math (2 %), legal (2 %), culture (2 %), science (2 %), marketing (2 %), career-workplace (2 %) y academic-education (2 %). A pesar del nombre "multilingual_ecommerce_support", el dominio de comercio electrónico no aparece como categoría explícita y el idioma declarado es únicamente inglés. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; el pipeline declarado es SFT puro.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Mixtral-8x7B-Instruct.
- Razonamiento y respuesta a preguntas sobre dominios corporativos y empresariales, reforzado por el sesgo del dataset de entrenamiento (47 % corporate-business).
- Redacción y edición de comunicación escrita (10 % del dataset).
- Soporte técnico básico y explicaciones de tecnología (7 %).
- Generación y explicación de código (5 % del dataset), aunque sin ajuste específico en las capas MLP.
- Análisis de datos y visualización a nivel conceptual (5 %).
- Matemáticas elementales (2 %) y razonamiento legal básico (2 %).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada; el modelo base Mixtral lo soporta de forma nativa, pero el adaptador no lo declara.
- Capacidades de agente y razonamiento multi-paso: no declaradas explícitamente; dependen del modelo base.
- Capacidades multilingües: el nombre del adaptador lo sugiere, pero la model card solo declara inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Atención al cliente en comercio electrónico: el adaptador puede gestionar conversaciones multi-turno sobre pedidos, devoluciones y políticas de empresa, aprovechando los 32.768 tokens de contexto del modelo base para mantener el historial completo de la conversación.
- Redacción de comunicaciones corporativas: gracias al 10 % del dataset dedicado a writing-editing-communication, es adecuado para generar correos, respuestas formales y documentación interna con tono empresarial.
- Asistencia en soporte técnico de nivel 1: el 7 % de datos de tecnología permite responder consultas sobre productos, configuración y resolución de incidencias básicas.
- Generación de documentación de producto: puede redactar fichas, descripciones y guías de uso a partir de especificaciones, apoyándose en el sesgo corporativo del entrenamiento.
- Explicación de conceptos de negocio y análisis: útil para formar a equipos internos o generar resúmenes de informes, aunque sin capacidad de análisis de datos real (no ejecuta código).
- Prototipado de asistentes verticales: al ser un adaptador LoRA, se puede combinar con el base cuantizado para desplegar un asistente especializado en entornos con recursos limitados, y sustituir el adaptador por otro según el dominio.
- Experimentación con AutoScientist: sirve como referencia para evaluar el flujo de entrenamiento automático de Adaption Labs y comparar con adaptadores propios.

## Benchmarks y rendimiento

La model card reporta únicamente una métrica de win rate frente al modelo base en un conjunto de test held-out dentro de la distribución:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 80 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se detallan métricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa unos 0,1 GB. El modelo base Mixtral-8x7B-Instruct requiere aproximadamente 90-100 GB en fp16, 45-50 GB en 8 bits y 24-28 GB en 4 bits.
- GPU recomendadas: para fp16, un nodo con 2×A100 80GB o 1×H100 80GB no es suficiente (se necesitan al menos 2 GPU); para 8 bits, 1×A100 80GB; para 4 bits, 1×RTX 4090 24GB o 1×A6000 48GB.
- ¿Cabe en GPU consumer? Sí, en cuantización 4 bits (GGUF o GPTQ) cabe en una RTX 4090 de 24 GB, aunque con contexto reducido.
- Opciones de despliegue: el adaptador se puede fusionar con el base mediante `merge_and_unload()` y desplegar con vLLM, TGI o llama.cpp (tras convertir a GGUF). También se puede cargar con PEFT + transformers, aunque con menor throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_multilingual_ecommerce_support (este) | 46,7B (LoRA sobre Mixtral) | 32.768 | other | Hugging Face, 0 descargas | Adaptador SFT para dominio corporativo/soporte |
| Mixtral-8x7B-Instruct-v0.1 (base) | 46,7B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo generalista, sin especialización |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | Hugging Face | Alternativa más ligera, menor calidad en tareas complejas |
| Llama-3-70B-Instruct | 70B | 8.192 | Llama 3 Community License | Hugging Face | Mayor tamaño y calidad general, contexto menor |

La comparación directa con el base es la más relevante: el adaptador gana un 80 % de win rate en el test in-distribution, pero no hay datos sobre rendimiento fuera de dominio ni sobre benchmarks estándar, por lo que no se puede afirmar que supere al base en tareas generales.

## Limitaciones y advertencias

- Sesgo de dominio: el 47 % del dataset es corporate-business, lo que puede producir respuestas excesivamente orientadas a ese registro y degradar el rendimiento en otros dominios.
- Idioma: aunque el nombre indica "multilingual", la model card solo declara inglés; no hay evidencia de soporte real multilingüe.
- Alucinación: al ser un ajuste SFT sobre un modelo generativo, mantiene el riesgo de alucinación del base, especialmente en dominios con pocos datos (legal, math, science, cada uno con un 2 %).
- Licencia: "other" sin especificar condiciones; no se puede asumir uso comercial sin consultar al autor. El modelo base Mixtral es Apache 2.0, pero el adaptador añade una capa de licencia no definida.
- Sin benchmarks estándar: no hay resultados en MMLU, HumanEval ni GSM8K, por lo que la comparación con alternativas es limitada.
- Sin soporte declarado de tool calling ni agentes: aunque el base lo soporta, el adaptador no lo garantiza y el ajuste solo afecta a las proyecciones de atención.
- Repositorio sin tracción: 0 descargas y 0 likes, sin pipeline declarado, lo que reduce la confianza en su mantenimiento y validación por la comunidad.
- Contexto: los 32.768 tokens son del base; el adaptador no los amplía, y en cuantización 4 bits el contexto efectivo puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/somnathdas9733/adaption_multilingual_ecommerce_support
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs: https://adaptionlabs.ai
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de Mixtral (Mistral AI): https://github.com/mistralai/mistral-src
