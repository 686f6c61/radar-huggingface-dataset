# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

Checkpoint de ajuste fino publicado por el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo (`s01c_language_medium`). Se trata de un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-2B, orientado a mejorar el razonamiento aritmetico en indonesio (idioma `id`) mediante datos del conjunto `sanggusti/gsm8k-id-rft-pairs`. El metodo empleado es DiscOpop, una combinacion de DPO con perdida SFT sobre la respuesta elegida.

El modelo resuelve un problema concreto: el rendimiento en tareas de matematicas de nivel escolar (GSM8K) en un idioma de bajos recursos como el indonesio, donde los modelos generalistas suelen degradarse respecto al ingles. La relevancia radica en que documenta una receta reproducible (hiperparametros, revisiones de datos y evaluacion) para ajuste de preferencias en idiomas de bajos recursos, con resultados medidos frente al modelo base.

Es un artefacto de investigacion con 90 descargas y 0 likes en el momento de la consulta, con licencia MIT y formato safetensors. El repositorio ocupa 3.9 GB, aunque el autor no verifica el recuento de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, tipo `qwen3_5_text`); adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (recuento sin verificar; tamano de repo 3.9 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los modulos lineales, incluyendo proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones especificas del bloque (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El metodo de ajuste es DiscOpop, que combina DPO (`beta: 0.1`, `discopop_tau: 0.05`) con una perdida SFT sobre la respuesta elegida, ambas con peso 1.0.

El entrenamiento uso 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 3 epocas, `learning_rate: 5e-06`, `batch_size: 4`, `gradient_accumulation_steps: 4`, `per_device_batch_size: 1`, `max_length: 3072`, `truncation_mode: keep_end`, `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0`, scheduler coseno con `scheduler_num_cycles: 0.5` y `min_lr_ratio: 0.0`. La semilla fue 33. No se informa del numero total de tokens de entrenamiento ni de la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en indonesio, con enfasis en razonamiento aritmetico de nivel escolar (GSM8K).
- Resolucion de problemas matematicos de varios pasos mediante razonamiento encadenado, evaluado con el scorer `numeric_match_locale`.
- Capacidad multilingue limitada: entrenado en `id` y evaluado tambien en ingles para medir regresion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de ajuste de preferencias en idiomas de bajos recursos: util como checkpoint de referencia para comparar DiscOpop frente a DPO puro o SFT en tareas de GSM8K en indonesio.
- Tutoria de matematicas escolares en indonesio: el modelo puede resolver problemas aritmeticos de varios pasos en `id` con una precision medida del 66,72 % en el conjunto de evaluacion, adecuado para prototipos de asistencia educativa.
- Generacion de datos sinteticos en indonesio: al estar ajustado con datos RFT (rejection fine-tuning) de GSM8K-id, puede usarse para ampliar conjuntos de pares de preferencia en `id`.
- Investigacion sobre regresion multilingue: el checkpoint incluye medicion de regresion en ingles (-0,15 puntos), lo que permite estudiar el compromiso entre rendimiento en `id` y en `en`.
- Punto de partida para nuevos ajustes LoRA: al ser un adaptador sobre Qwen/Qwen3.5-2B con hiperparametros documentados, sirve como baseline reproducible para experimentos de ajuste en indonesio.
- Despliegue ligero en entornos con recursos limitados: al partir de un modelo base de 2B, puede servirse con transformers en GPU de consumo, aunque no se proporcionan cifras de VRAM ni latencia.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (primario), temperatura de decodificacion 0.0, max tokens 2048. Intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7892 [0.766, 0.810] | 1319 | 0.7908 | -0.15 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DiscOpop nativo | 0.6672 [0.641, 0.692] | 1319 | 0.6619 | +0.53 | `sanggusti/gsm8k-id@4123fdb5` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el modelo base es de 2B parametros, pero no se dan cifras de VRAM ni de cuantizacion).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifican modelos de GPU probados).
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r3 | No disponible (base 2B) | No disponible (max_length 3072 en entrenamiento) | 0.6672 (n=1319) | MIT | Hugging Face, 90 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0.6619 (n=1319) | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente "Research artifact; see the study reports for scope", por lo que no esta pensado para produccion sin validacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de 2B ajustado con 388 filas, el riesgo en dominios fuera de GSM8K-id es alto.
- Limitaciones de contexto e idioma: entrenado solo en indonesio (`id`) y con ventana de entrenamiento de 3072 tokens; el rendimiento fuera de `id` no esta validado salvo la medicion de regresion en ingles.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de redistribuir o desplegar.
- Caveat de produccion: el checkpoint es un adaptador LoRA sobre el modelo base; es necesario cargar ambos y no se documentan pasos de fusion ni cuantizacion.
- El recuento de parametros no esta verificado y el tamano de repo (3.9 GB) no debe interpretarse como tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
