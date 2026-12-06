# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.7_rol0.5-s42

## Resumen

Este modelo es un derivado de Llama 2 de 7B parámetros publicado por el usuario unl-reset bajo el identificador `tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.7_rol0.5-s42`. Se trata de un checkpoint resultante de un proceso de *machine unlearning* aplicado sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), una metodología académica que evalúa la capacidad de un modelo para "olvidar" información concreta de su entrenamiento sin degradar su rendimiento general. El nombre codifica los hiperparámetros del experimento: partición `forget01`, regularización ReGLU, learning rate 5e-05, beta 0.7, rol 0.5 y semilla 42.

El modelo conserva la arquitectura transformer decoder-only de Llama 2 con 6.738.415.616 parámetros, heredando la ventana de contexto de 4.096 tokens y la licencia Llama 2. Su interés es fundamentalmente de investigación: sirve como artefacto reproducible para estudiar técnicas de desaprendizaje, evaluar la eficacia del olvido selectivo y comparar variantes de hiperparámetros dentro del benchmark TOFU.

No se publican datos sobre el pipeline de uso, los idiomas soportados ni resultados de evaluación en la información disponible. El repositorio ocupa 80,9 GB, lo que sugiere la presencia de múltiples checkpoints o pesos en varios formatos además del safetensors principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4.096 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atención multi-cabeza, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint parte de los pesos preentrenados de Llama 2 y se somete a un proceso de *unlearning* sobre la partición `forget01` del dataset TOFU, que contiene biografías ficticias de autores. El objetivo del desaprendizaje es que el modelo deje de reproducir esa información concreta manteniendo su utilidad general.

El nombre del checkpoint indica el uso de regularización ReGLU, un learning rate de 5e-05, un coeficiente beta de 0,7 y un parámetro rol de 0,5, con semilla 42. No se detalla en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas adicionales de alineación como RLHF o DPO. La model card es mínima y remite únicamente a `LICENSE.txt` y a un aviso de derivación de Llama 2.

## Capacidades

- Generación de texto autoregresiva, heredada de Llama 2 7B.
- Razonamiento y respuesta a instrucciones básicas propias del modelo base.
- Generación de código y matemáticas a nivel de Llama 2 7B (sin ajuste específico documentado).
- Soporte de tool calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; Llama 2 tiene cobertura limitada fuera del inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en machine unlearning: el checkpoint permite reproducir y comparar el efecto de los hiperparámetros codificados en el nombre sobre la eficacia del olvido en TOFU.
- Evaluación de robustez del desaprendizaje: sirve para medir si la información "olvidada" puede recuperarse mediante prompting adversarial o ataques de extracción.
- Baseline en experimentos académicos: útil como referencia frente a otras variantes de unlearning con distintos learning rates, betas o semillas.
- Estudio de degradación de capacidades: permite analizar el compromiso entre olvido selectivo y retención de conocimiento general en un modelo de 7B.
- Auditoría de privacidad: facilita probar si un modelo derivado de Llama 2 filtra datos de entrenamiento tras el proceso de desaprendizaje.
- Reproducibilidad de resultados: al fijar semilla e hiperparámetros, sirve para replicar experimentos publicados sobre TOFU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización 8 bits: en torno a 7 GB; en 4 bits, alrededor de 4 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con cuantización 4 bits, en GPUs de 8-12 GB como RTX 3060 o RTX 4070.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers, siempre que se conviertan o carguen los pesos safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b (este) | 6,74B | 4.096 (heredado) | llama2 | Unlearning en TOFU |
| Llama 2 7B (base) | 6,74B | 4.096 | llama2 | Modelo general preentrenado |
| Llama 2 7B Chat | 6,74B | 4.096 | llama2 | Ajuste conversacional |
| Otras variantes TOFU de Llama 2 7B | ~6,74B | 4.096 | llama2 | Unlearning con distintos hiperparámetros |

La comparación con alternativas de desaprendizaje es cualitativa: no se dispone de métricas de rendimiento publicadas para este checkpoint que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Model card mínima: no documenta datos de entrenamiento, evaluación ni limitaciones específicas.
- Riesgo de alucinación: heredado de Llama 2 7B, sin mitigaciones adicionales documentadas.
- Sesgos: los sesgos del modelo base Llama 2 persisten; el proceso de unlearning no los aborda.
- Idiomas: cobertura limitada fuera del inglés, sin datos específicos para este checkpoint.
- Licencia Llama 2: restricciones de uso comercial, obligación de incluir el aviso de licencia y límites de usuarios mensuales según los términos de Meta.
- Eficacia del olvido no verificada: no hay métricas publicadas que confirmen que la información de la partición `forget01` se haya eliminado de forma robusta.
- Tamaño del repositorio (80,9 GB): puede incluir checkpoints intermedios o duplicados; conviene revisar los archivos antes de descargar.
- No apto para producción sin evaluación previa: es un artefacto de investigación, no un modelo ajustado para tareas de usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.7_rol0.5-s42
- TOFU benchmark (referencia del dataset): https://github.com/locuslab/tofu
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Modelo base Llama 2 7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
