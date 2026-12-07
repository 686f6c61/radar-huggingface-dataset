# WenjingHe/gpt2-medium-css-flex

## Resumen

gpt2-medium-css-flex es un ajuste fino supervisado (SFT) del modelo GPT-2 Medium de OpenAI, publicado por el usuario WenjingHe en Hugging Face. El modelo está especializado en la generación de fragmentos de CSS centrados y responsivos, concretamente de CSS Grid y Flexbox, según indica el autor en la model card. Se trata de un experimento de ajuste fino de pequeña escala, no de un modelo de propósito general.

La relevancia de este modelo es limitada y muy específica: sirve como ejemplo de ajuste fino de un modelo base pequeño para una tarea de dominio concreto (generación de código CSS). No está pensado para uso general, sino como prueba de concepto. El modelo base, GPT-2 Medium, cuenta con 355 millones de parámetros y una arquitectura transformer decoder-only con una ventana de contexto de 1024 tokens.

No se dispone de información sobre el conjunto de datos de ajuste fino, el número de pasos de entrenamiento, la composición del dataset ni los idiomas soportados. La única métrica publicada es una pérdida de evaluación (eval loss) de 1.05. El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 355 millones (heredados de GPT-2 Medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (heredada de GPT-2 Medium) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (se infiere safetensors/PyTorch por la libreria transformers, pero no se confirma) |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 Medium: un transformer decoder-only con 355 millones de parámetros, 24 capas, 16 cabezas de atención y una dimensión de embedding de 1024. El modelo emplea atención causal estándar y una ventana de contexto de 1024 tokens. No incorpora innovaciones arquitectónicas adicionales respecto al modelo base.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre el modelo openai-community/gpt2-medium, orientado a la generación de fragmentos de CSS Grid y Flexbox centrados y responsivos. No se especifica el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF o DPO, ni la duración del ajuste. La única métrica reportada es una pérdida de evaluación de 1.05, sin contexto sobre el conjunto de validación ni la métrica exacta empleada.

## Capacidades

- Generación de texto autoregresiva, heredada de GPT-2 Medium.
- Generación de fragmentos de CSS Grid y Flexbox, presuntamente centrados y responsivos, según el propósito declarado por el autor.
- Generación de código en un dominio muy acotado (CSS), sin evidencia de capacidades generales de programación.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base GPT-2 está entrenado principalmente en inglés.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Prototipado de maquetación CSS: el modelo puede generar snippets de Grid y Flexbox para centrar elementos o crear layouts responsivos, útil en fases exploratorias de diseño front-end.
- Asistencia en editores de código para CSS: integrado como autocompletado de fragmentos de layout en un IDE o editor, siempre con revisión humana dado el tamaño reducido del modelo.
- Generación de ejemplos didácticos: producción de fragmentos de CSS para tutoriales o documentación sobre Flexbox y Grid.
- Pruebas de concepto de ajuste fino: sirve como referencia para experimentos de SFT sobre GPT-2 Medium en tareas de dominio acotado.
- Generación de variantes de layout: a partir de una descripción breve, producir distintas alternativas de centrado o distribución de elementos.
- Evaluación de pipelines de generación de código: útil como baseline pequeño para comparar con modelos mayores en tareas de CSS.

En todos los casos, el contexto máximo de 1024 tokens y la falta de datos sobre calidad limitan su uso a entornos experimentales o con supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es una pérdida de evaluación de 1.05, sin especificar el conjunto de validación ni la métrica exacta.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB solo para pesos (355 M de parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16: aproximadamente 0,7 GB para pesos.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (PyTorch), llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI. No se ha verificado compatibilidad con vLLM para este checkpoint concreto.
- Latencia y throughput: no disponibles. Por el tamaño del modelo, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WenjingHe/gpt2-medium-css-flex | 355 M | 1024 | CSS Grid/Flexbox | MIT | Hugging Face |
| openai-community/gpt2-medium | 355 M | 1024 | Generacion de texto general | MIT | Hugging Face |
| openai-community/gpt2 | 124 M | 1024 | Generacion de texto general | MIT | Hugging Face |
| Modelos de codigo de mayor tamano (p. ej. CodeGen, StarCoder) | Cientos de millones a miles de millones | Variable | Codigo general | Variable | Hugging Face |

La comparativa se limita al modelo base y a alternativas de la misma familia, ya que no se dispone de datos de rendimiento del checkpoint ajustado que permitan una comparación cuantitativa con modelos especializados en código.

## Limitaciones y advertencias

- Modelo de muy pequeño tamaño (355 M de parámetros) con capacidad limitada para generar CSS correcto y coherente en casos complejos.
- Riesgo elevado de alucinación y de generar propiedades CSS inválidas o layouts que no funcionan; requiere validación humana.
- Contexto máximo de 1024 tokens, insuficiente para archivos CSS extensos o conversaciones multi-turno largas.
- Idiomas soportados no documentados; el modelo base está entrenado principalmente en inglés, por lo que la calidad en castellano es incierta.
- Dataset de ajuste fino no documentado: se desconoce la composición, el sesgo y la cobertura de casos.
- Sin datos de benchmarks ni de evaluación cualitativa más allá de la pérdida de evaluación de 1.05.
- Licencia MIT: permite uso comercial, pero al derivar de GPT-2 Medium conviene revisar las condiciones del modelo base (también MIT).
- No apto para producción sin evaluación previa y sin supervisión humana en la generación de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WenjingHe/gpt2-medium-css-flex
- Modelo base: https://huggingface.co/openai-community/gpt2-medium
- Paper de GPT-2 (OpenAI): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
