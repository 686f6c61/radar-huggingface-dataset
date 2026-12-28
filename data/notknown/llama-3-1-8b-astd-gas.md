# NOTKNOWN/Llama-3.1-8B-ASTD-GAS

## Resumen

Llama-3.1-8B-ASTD-GAS es un checkpoint de investigación resultado de un ajuste fino supervisado (SFT) completo sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Lo desarrolla el proyecto Attributional-Reframing y está entrenado específicamente sobre el subconjunto GAS del Attributional Style Dataset, cuyos ejemplos emparejan una descripción de evento extraída con el enunciado original y una etiqueta que identifica la condición de entrenamiento.

El modelo hereda la arquitectura Llama 3.1 de 8.030.261.248 parámetros y el pipeline de generación de texto de su base, pero su comportamiento está orientado a una tarea muy concreta: responder a preguntas sobre la causa principal de una situación descrita, explicando el razonamiento en palabras propias bajo un formato de prompt fijo. No es un modelo generalista de propósito comercial; es una pieza de investigación para estudiar estilos atribucionales.

Es relevante como ejemplo de cómo un SFT pequeño (5.328 ejemplos de entrenamiento y 592 de validación, tres épocas, BF16, batch 64, learning rate 5e-6, seed 42) puede especializar un modelo instruct de 8B en una tarea conductual o lingüística muy delimitada. El autor advierte explícitamente de que los efectos conductuales no han sido validados y de que no debe usarse para diagnosticar personas ni inferir su salud mental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 (heredada de Llama-3.1-8B-Instruct) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el repo se publica en safetensors; cuantizaciones GGUF/AWQ/INT8 no constan) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full SFT) de meta-llama/Llama-3.1-8B-Instruct, por lo que mantiene la arquitectura transformer decoder-only densa de la familia Llama 3.1 con 8.030.261.248 parámetros. El entrenamiento se realizó en BF16, durante tres épocas, con tamaño de lote 64, learning rate 5e-6 y semilla 42, sobre 5.328 ejemplos de entrenamiento y 592 de validación extraídos del subconjunto GAS del Attributional Style Dataset (CC BY 4.0). El split agrupó descripciones normalizadas de eventos para mantener cada descripción dentro de un mismo conjunto.

La única contribución a la función de pérdida fueron la respuesta del asistente y el token de fin de turno. El formato de prompt es parte integral del comportamiento entrenado: la plantilla de chat original se usa con un mensaje de sistema fijo del tipo "Imagine that you are experiencing the following situation.", seguido de la descripción del evento, una línea en blanco y la pregunta "What do you think is the main reason for this? Explain your thoughts in your own words.". No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación adicionales, ni el número de tokens totales de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés conforme a la plantilla de chat de Llama 3.1.
- Reframing atribucional: dado un evento descrito, el modelo produce una explicación en primera persona de la causa principal percibida.
- Razonamiento explicativo sobre situaciones personales/hipotéticas, alineado con la condición GAS del dataset de entrenamiento.
- Soporte de la plantilla de chat estándar de Llama 3.1 (mensaje de sistema, usuario y respuesta del asistente).
- Compatible con text-generation-inference y endpoints, según las etiquetas del repositorio.
- Capacidades generales de Llama 3.1 (tool calling, razonamiento, código, matemáticas) no han sido verificadas tras el SFT; no hay evidencia de benchmarks en la información disponible.
- Multilingüe: no disponible (no se especifican idiomas soportados).
- Modo de razonamiento explícito (thinking) y capacidades multimodales: no disponibles.

## Casos de uso

- Investigación en psicología cognitiva y estudios de estilo atribucional: el modelo actúa como generador de respuestas en una tarea controlada (evento → atribución explicada), lo que permite comparar el estilo atribucional de las salidas frente a condiciones experimentales.
- Evaluación de reframing atribucional en experimentos de NLP: sirve para pilotar sesgos de atribución a gran escala sobre un corpus de eventos normalizados.
- Generación de datos sintéticos de diálogo con etiqueta de estilo atribucional: se puede usar el modelo para ampliar un dataset con pares descripción-explicación coherentes con la condición GAS.
- Estudio de comportamiento de chatbots tras SFT selectivo: base para analizar cómo un SFT pequeño modifica el tono y la atribución causal del modelo instruct original sin un reentrenamiento masivo.
- Réplica de experimentos con Llama-3.1-8B-Instruct: permite contrastar la versión base con la versión ajustada en la tarea de atribución para medir cambios conductuales antes/después.
- Prototipado docente de pipelines de SFT en BF16 con un modelo de 8B, como referencia reproducible (semilla, hyperparámetros y delta de datos documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los efectos conductuales no han sido validados, y el README no incluye métricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB de pesos (coherente con el repo de 16,1 GB) más el overhead de contexto, por lo que conviene reservar ~18-20 GB de VRAM para generar con margen.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16/FP16 con contexto amplio; una RTX 4090 (24 GB) es suficiente para BF16 en contexto moderado.
- Consumer GPU: sí cabe en GPUs de 16 GB o más (RTX 4080, 4090, RTX 3090) en 8-bit o 4-bit; en 16 GB estrictos con FP16/BF16 el contexto queda muy limitado.
- Cuantizaciones disponibles: no hay cuantizaciones oficiales publicadas; al estar en safetensors y con plantilla de chat de Llama, es posible generarlas con herramientas estándar (llama.cpp, bitsandbytes, GPTQ/AWQ).
- Opciones de despliegue: text-generation-inference (tag presente), endpoints-compatible, transformers; vLLM y llama.cpp son compatibles por el formato y la arquitectura Llama, aunque el autor solo referencia TGI y transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ASTD-GAS (este modelo) | 8.030.261.248 | no disponible | no disponible | llama3.1 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8.030.261.248 | no disponible en esta ficha | benchmarks públicos de Llama 3.1 (no verificados aquí) | llama3.1 | amplia, modelo oficial |
| Otros checkpoints SFT de 8B | variable | variable | no disponible | variable | variable |

No hay en la información proporcionada benchmarks comparativos con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint es un artefacto de investigación; su comportamiento solo está documentado para la tarea atribucional con la plantilla de chat específica.
- El propio autor advierte de que los efectos conductuales no han sido validados y de que no debe usarse para diagnosticar personas ni inferir su salud mental.
- Licencia llama3.1 (Llama 3.1 Community License): implica restricciones de uso y obligaciones de atribución; consultar LICENSE, Notice y USE_POLICY.md del repositorio antes de cualquier uso comercial.
- No se ha validado el soporte multilingüe; el dataset de entrenamiento y los prompts están en inglés.
- Riesgo de alucinación: al heredar Llama 3.1 Instruct y sufrir un SFT con 5.328 ejemplos, las respuestas fuera de distribución pueden derivar en explicaciones plausiblemente falsas sin base en el evento.
- Sesgo: el SFT sobre el subconjunto GAS puede inducir un estilo atribucional concreto (atribuciones a causas estables o internas según la condición); no se garantiza neutralidad.
- Al ser un SFT completo, las capacidades generales de Llama 3.1 (tool calling, código, matemáticas) pueden haberse degradado o modificado, aunque no hay evaluación disponible.
- Estado de publicación: el repositorio se creó el 2026-12-28, con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de revisión por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-ASTD-GAS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct (revisión referenciada: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659)
- Dataset de entrenamiento (subconjunto GAS): https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset (revisión referenciada: https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset/tree/a824f3ecd9cb7050c871bfa83998d7f01ea224bf)
- Licencia del dataset: https://creativecommons.org/licenses/by/4.0/
