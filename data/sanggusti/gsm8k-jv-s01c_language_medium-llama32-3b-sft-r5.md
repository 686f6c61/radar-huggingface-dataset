# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino (LoRA) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de preference tuning nativo centrado en idiomas de bajos recursos. El entrenamiento se realizó con el método RFT-SFT sobre el conjunto de datos `sanggusti/gsm8k-jv-rft`, una adaptación al javanés (código `jv`) del benchmark matemático GSM8K, con 395 filas utilizadas y una cobertura del 0,395. La semilla empleada fue 55 y la configuración de la serie es `s01c_language_medium`.

El modelo está pensado como artefacto de investigación para evaluar cómo el ajuste fino con preferencias (RFT-SFT) mejora el razonamiento aritmético en un idioma de bajos recursos como el javanés. Se apoya en la arquitectura Llama 3.2 de 3B parámetros, un transformer decoder-only con ventana de contexto de 128 000 tokens en el modelo base. Su relevancia radica en que documenta de forma reproducible una receta concreta de LoRA (r=16, alpha=32, todos los módulos lineales) y reporta una precisión de 0,3359 en la evaluación `jv` con un scorer de coincidencia numérica sensible a la configuración regional.

El checkpoint se distribuye bajo licencia MIT, aunque hereda las restricciones de la licencia Llama 3.2 del modelo base. El tamaño del repositorio es de 6,5 GB y cuenta con 141 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, adaptado con LoRA) |
| Parámetros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (el modelo base Llama 3.2 3B Instruct soporta 128 000 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Javanés (`jv`); el modelo base soporta multilingüe, pero la ficha solo declara `jv` |
| Licencia | MIT (hereda restricciones de la licencia Llama 3.2 del modelo base) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con normalización RMSNorm, atención con RoPE y activación SwiGLU. Sobre esta base se aplicó un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32` y `lora_dropout=0.05` sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó con el método RFT-SFT (rejection fine-tuning seguido de supervisión) y `train_on_inputs=True`.

Los hiperparámetros documentados incluyen `batch_size=4`, `learning_rate=2e-4`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y 3 épocas. El conjunto de datos `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`) aporta 395 filas con una cobertura del 0,395. La evaluación se realizó con el scorer `numeric_match_locale` (coincidencia numérica sensible a la configuración regional), temperatura de decodificación 0,0 y un máximo de 2048 tokens.

## Capacidades

- Generación de texto en javanés orientada a la resolución de problemas matemáticos de tipo GSM8K.
- Razonamiento aritmético de varios pasos en un idioma de bajos recursos.
- Formato conversacional heredado del modelo base instruct.
- Ajuste fino con preferencias (RFT-SFT) orientado a mejorar la precisión en el dominio matemático.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct lo soporta, pero la ficha no lo declara para este checkpoint).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el modelo base es multilingüe, pero la ficha solo declara `jv`.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Evaluación de técnicas de preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible dentro del estudio `s01c_language_medium`, permitiendo medir el impacto de RFT-SFT sobre la precisión en GSM8K en javanés (0,3359).
- Investigación sobre razonamiento matemático multilingüe: se puede emplear para analizar cómo un modelo de 3B parámetros generaliza problemas aritméticos cuando la instrucción y el enunciado están en javanés.
- Generación de tutores o asistentes educativos en javanés: el modelo puede resolver problemas de aritmética escolar paso a paso, aunque con una precisión limitada (en torno al 33,6 % en la evaluación reportada).
- Benchmarking de cuantización y despliegue: al ser un checkpoint LoRA sobre Llama 3.2 3B, permite probar pipelines de inferencia (vLLM, llama.cpp, TGI) y medir el efecto de la cuantización en tareas de razonamiento en javanés.
- Estudio de sesgos y cobertura lingüística: útil para investigar el rendimiento desigual de modelos pequeños en idiomas con pocos datos, comparando la precisión en `jv` frente a otros idiomas del modelo base.
- Base para ajustes posteriores: al estar bajo licencia MIT y con la receta LoRA documentada, puede servir como punto de partida para nuevos ajustes en javanés u otros idiomas de bajos recursos.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3359 [0,311; 0,362] (Wilson 95 %) | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer empleado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. No se dispone de referencia del modelo base en la matriz de evaluación (`No base reference available`), por lo que no se puede calcular la mejora respecto al base. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia orientativa del modelo base Llama 3.2 3B, en FP16 rondaría los 6-7 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible en la ficha.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el checkpoint es compatible con `transformers` y `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`). No se documentan otras opciones (vLLM, llama.cpp, Ollama) en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5` | No disponible (base 3B) | No disponible | 0,3359 en `jv` (GSM8K adaptado) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | 128 000 tokens | No disponible en la ficha | Llama 3.2 | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT | No disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría (ajustes en idiomas de bajos recursos o modelos de 3B para matemáticas en javanés).

## Limitaciones y advertencias

- Artefacto de investigación: la propia ficha indica "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Precisión limitada: 0,3359 en la evaluación `jv`, con un intervalo de confianza Wilson del 95 % de [0,311; 0,362], lo que implica que aproximadamente dos tercios de los problemas evaluados no se resuelven correctamente.
- Sin referencia del modelo base: no se puede medir la mejora real aportada por el ajuste fino.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no documentado en la ficha; en tareas matemáticas, el scorer de coincidencia numérica no detecta razonamientos incorrectos que casualmente acierten el resultado.
- Cobertura lingüística: la ficha solo declara `jv`; el comportamiento en otros idiomas no está documentado.
- Restricciones de licencia: aunque la ficha declara MIT, el modelo deriva de Llama 3.2, cuya licencia impone condiciones adicionales para uso comercial (política de uso aceptable, atribución y umbrales de usuarios mensuales). Debe revisarse antes de cualquier uso comercial.
- Tamaño del repositorio: 6,5 GB, lo que sugiere que se distribuyen pesos completos o múltiples artefactos; no se detalla la composición.
- Datos de entrenamiento reducidos: 395 filas con cobertura del 0,395, lo que limita la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Conjunto de datos de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
