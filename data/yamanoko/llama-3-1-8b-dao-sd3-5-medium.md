# yamanoko/Llama-3.1-8B-DAO-SD3.5-Medium

## Resumen

Llama-3.1-8B-DAO-SD3.5-Medium es un adaptador LoRA (PEFT) sobre meta-llama/Llama-3.1-8B-Instruct desarrollado por el usuario yamanoko. Implementa un Diffusion-specific Activation Oracle (DAO): un modelo de lenguaje que responde preguntas abiertas sobre la imagen final que producirá Stable Diffusion 3.5 Medium a partir de las activaciones intermedias de un bloque del transformer de difusión. El repositorio acompaña al artículo arXiv:2611.28621, "Interpreting Diffusion Model Activations in Natural Language".

La pieza técnica central es un módulo de proyección convolucional G_phi que convierte las activaciones de un bloque (1.024 tokens de imagen x 1.536 dimensiones) en 64 tokens en el espacio de embeddings del LLM, que sustituyen a tokens marcadores de posición en el prompt de la pregunta. Se publican tres checkpoints, uno por paso de denoising del sampler de 28 pasos de SD3.5 Medium (pasos 6, 13 y 21), cada uno leyendo los bloques 8, 14 y 20.

Es relevante para investigación en interpretabilidad de modelos generativos: permite auditar qué información sobre la imagen final está codificada en activaciones intermedias del proceso de difusión, sin necesidad de decodificar la imagen completa. No es un modelo de propósito general para generación de texto en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Llama-3.1-8B-Instruct) + módulo de proyección convolucional G_phi |
| Parametros totales | No disponible (adaptador LoRA sobre un backbone de 8B; rango r = 64, alpha = 128 en todas las proyecciones de atención y MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Llama-3.1-8B-Instruct; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (pesos LoRA en formato PEFT; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (LoRA PEFT) + adapter.pt (state dict PyTorch de G_phi) + oracle_config.json |

## Arquitectura y entrenamiento

El modelo combina un backbone Llama-3.1-8B-Instruct con un adaptador LoRA (r = 64, alpha = 128, aplicado a todas las proyecciones de atención y MLP) y un módulo G_phi que proyecta activaciones de SD3.5 Medium al espacio de embeddings del LLM. Las activaciones leídas son las salidas de tokens de imagen de los bloques 8, 14 y 20 en el paso de denoising correspondiente (6, 13 o 21 de los 28 pasos del sampler, con imágenes de 512 x 512 y CFG 4.5). G_phi transforma 1.024 tokens de imagen de 1.536 dimensiones en 64 tokens que reemplazan marcadores de posición en el prompt de la pregunta.

El entrenamiento usa activaciones de 500.000 generaciones, una por prompt, cada una con cinco pares pregunta-respuesta (dos PromptQA y tres ImplicitQA). Se optimiza durante dos épocas con batch efectivo de 16, learning rate de 1e-4 para LoRA y 2e-4 para G_phi (G_phi solo durante los primeros 1.000 pasos), warm-up sobre el 0,3 % de los pasos y decaimiento coseno posterior. La composición detallada del conjunto de entrenamiento se describe en el artículo.

## Capacidades

- Interpretación en lenguaje natural de activaciones intermedias de Stable Diffusion 3.5 Medium.
- Respuesta a preguntas PromptQA sobre contenido especificado en el prompt de generación.
- Respuesta a preguntas ImplicitQA sobre contenido no especificado en el prompt pero presente en la imagen final.
- Inyección de activaciones mediante tokens marcadores de posición en el prompt de la pregunta.
- Evaluación por paso de denoising: tres checkpoints independientes (pasos 6, 13 y 21).
- Decodificación greedy con hasta 128 tokens nuevos para DAO y hasta 64 para el baseline VLM.
- Capacidad multilingüe: limitada al inglés según la ficha.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Auditoría de interpretabilidad en investigación: analizar qué información sobre la imagen final está codificada en los bloques 8, 14 y 20 de SD3.5 Medium en distintos pasos del sampler, comparando las respuestas del DAO con las de baselines como VLM (x̂0) o activación barajada.
- Evaluación de fidelidad de activaciones: usar el baseline "Shuffled activation" y "No activation" para medir cuánto de la respuesta del DAO depende realmente de las activaciones inyectadas y no de sesgos del LLM.
- Estudio de la evolución temporal de la representación: comparar los checkpoints de los pasos 6, 13 y 21 para trazar cómo cambia la información disponible sobre el contenido implícito (ImplicitQA) a lo largo del proceso de difusión.
- Detección de contenido no solicitado en prompts: las preguntas ImplicitQA permiten identificar elementos que aparecen en la imagen final sin estar especificados en el prompt, útil para estudiar sesgos de generación.
- Análisis comparativo frente a modelos de visión-lenguaje: usar el DAO como referencia frente a Llama-3.2-11B-Vision-Instruct que responde desde la imagen decodificada del latente limpio predicho en el mismo paso.
- Reproducción de resultados del artículo: ejecutar scripts/60_eval_oracle.py y scripts/61_eval_baseline_vlm.py con el conjunto de datos yamanoko/DAO-SD3.5-Medium-data para replicar las tablas de precisión publicadas.
- Investigación sobre alineación entre representaciones de difusión y LLM: estudiar cómo el módulo G_phi traduce 1.024 tokens de imagen en 64 tokens del espacio de embeddings del LLM.

## Benchmarks y rendimiento

Precisión (%) en el conjunto de evaluación retenido. Cada DAO se evalúa en el paso para el que fue entrenado.

| Método | PromptQA paso 6 | PromptQA paso 13 | PromptQA paso 21 | ImplicitQA paso 6 | ImplicitQA paso 13 | ImplicitQA paso 21 |
|---|---:|---:|---:|---:|---:|---:|
| DAO | 51,7 | 51,6 | 51,5 | 58,4 | 64,9 | 69,0 |
| VLM (x̂0) | 21,2 | 37,6 | 46,6 | 38,0 | 54,2 | 63,3 |
| Shuffled activation | 20,7 | 20,5 | 20,0 | 33,3 | 35,2 | 34,8 |
| No activation | 11,3 | 11,9 | 11,4 | 31,3 | 30,6 | 27,9 |

Baselines que reciben el prompt de generación (referencia superior para PromptQA):

| Método | PromptQA paso 6 | PromptQA paso 13 | PromptQA paso 21 | ImplicitQA paso 6 | ImplicitQA paso 13 | ImplicitQA paso 21 |
|---|---:|---:|---:|---:|---:|---:|
| VLM (prompt + x̂0), Llama-3.2-11B-Vision-Instruct | 84,3 | 86,2 | 86,4 | 44,1 | 56,2 | 65,4 |
| LLM (prompt only), Llama-3.1-8B-Instruct | 92,6 | 92,6 | 92,6 | 24,9 | 24,9 | 24,9 |

Detalles de evaluación: 1.000 prompts retenidos (512 generados por LLM, 369 de DiffusionDB, 119 de PartiPrompts); 3.000 preguntas PromptQA y 3.000 ImplicitQA; juez GPT-5.6 Luna. Falta un juicio para VLM (prompt + x̂0) en PromptQA paso 6 (2.999 de 3.000 preguntas).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. El adaptador LoRA y G_phi ocupan parte del repositorio de 2,4 GB; el backbone Llama-3.1-8B-Instruct (no incluido) requiere aproximadamente 16 GB en fp16, menos con cuantización.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del backbone (8B) y el pipeline de difusión SD3.5 Medium, se requiere una GPU con VRAM suficiente para ambos modelos.
- Compatibilidad con GPU de consumo: no disponible; depende de la cuantización y de la memoria necesaria para SD3.5 Medium simultáneamente.
- Opciones de despliegue: el código de referencia es yamanoko/dao (Python, gestión con uv). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (PromptQA / ImplicitQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-DAO-SD3.5-Medium | LoRA sobre 8B + G_phi | No disponible | 51,5-51,7 % / 58,4-69,0 % | llama3.1 | Adaptador PEFT + G_phi en Hugging Face |
| VLM (x̂0): Llama-3.2-11B-Vision-Instruct | 11B | No disponible | 21,2-46,6 % / 38,0-63,3 % | No disponible | No disponible |
| LLM (prompt only): Llama-3.1-8B-Instruct | 8B | No disponible | 92,6 % / 24,9 % | llama3.1 | Hugging Face |

El DAO supera al VLM (x̂0) en PromptQA en todos los pasos y en ImplicitQA en los pasos 6 y 13, mientras que el VLM se acerca en ImplicitQA paso 21 (63,3 % frente a 69,0 %). El LLM solo con prompt es una referencia superior para PromptQA pero no aporta información sobre la imagen.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para interpretabilidad de SD3.5 Medium; no es un modelo de propósito general para generación de texto.
- Solo soporta inglés según la ficha.
- Requiere el backbone meta-llama/Llama-3.1-8B-Instruct, cuyos pesos no se incluyen y cuya licencia debe aceptarse por separado.
- Licencia llama3.1: restricciones de uso comercial sujetas a los términos de la licencia de Llama 3.1.
- Riesgo de alucinación inherente al LLM subyacente; las respuestas deben interpretarse como aproximaciones a la información codificada en las activaciones.
- El rendimiento depende del paso de denoising y del bloque leído; los checkpoints están especializados por paso (6, 13, 21).
- La evaluación usa un juez automático (GPT-5.6 Luna), lo que introduce dependencia de un modelo externo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 20 de diciembre de 2026) y no ha sido validado por la comunidad.
- El contenido de la model card menciona etiquetas think en el contexto de preguntas; no se documenta un modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/yamanoko/Llama-3.1-8B-DAO-SD3.5-Medium
- Artículo: https://arxiv.org/abs/2611.28621
- Código: https://github.com/yamanoko/dao
- Conjunto de datos: https://huggingface.co/datasets/yamanoko/DAO-SD3.5-Medium-data
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
