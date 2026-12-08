# Sultang116/Qwen3-0.6B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-0.6B-AWQ-W8A16-PTQ-LSS es una version cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el usuario Sultang116. Se trata de un checkpoint de investigacion creado para estudiar como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje utilizados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. No es un modelo afinado ni evaluado para otros usos.

El modelo aplica cuantizacion AWQ de solo pesos en 8 bits (W8A16), manteniendo las activaciones en bfloat16. El modelo base Qwen3-0.6B es un transformer denso de aproximadamente 596 millones de parametros, con una ventana de contexto de 32.768 tokens segun la documentacion de Qwen3, aunque esta ficha no dispone de confirmacion directa del autor sobre ese dato. La relevancia de esta publicacion es metodologica: demuestra que una cuantizacion W8A16 bien calibrada puede preservar la perplejidad del modelo original con una degradacion de apenas el 0,06 %.

El checkpoint se distribuye en formato compressed-tensors pack-quantized, esta pensado para servirse con vLLM (verificado con la version 0.25.0 y el kernel Marlin) y hereda la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con AWQ weight-only |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no confirmada por el autor; el modelo base Qwen3-0.6B declara 32.768 tokens |
| Tipos de cuantizacion | AWQ W8A16: pesos int8 con group size 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido (bfloat16) |
| Idiomas soportados | no disponible (calibrado con C4 en ingles; el modelo base Qwen3 es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 596 millones de parametros. Sobre el checkpoint original en bfloat16 se aplico cuantizacion AWQ de solo pesos: los pesos lineales se almacenan en int8 con agrupacion de 128 elementos y escala simetrica, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la distribucion de salida. La receta AWQ usa `duo_scaling: true`, `n_grid: 20` y los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en el fichero `recipe.yaml`.

La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (ventanas aleatorias, siguiendo el cargador del paper de GPTQ). El proceso se llevo a cabo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, e incluye un cambio en memoria del modificador AWQ para conservar solo `output[0]` durante la ejecucion de muestras, registrado en `agent30_build.json`. El autor publica ademas un fingerprint del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS` para verificar la integridad.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3-0.6B.
- Generacion de codigo y resolucion de problemas matematicos basicos, limitada por el tamano del modelo.
- Soporte de modo pensamiento con etiquetas think, segun la familia Qwen3 (no verificado especificamente en este checkpoint cuantizado).
- Capacidades multilingues del modelo base (el calibrado se hizo solo en ingles).
- No se documenta soporte de tool calling, function calling ni uso agentico especifico en esta publicacion.
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre cuantizacion post-entrenamiento: servir como punto de comparacion W8A16 frente al modelo base bf16 y frente a variantes RTN, GPTQ y AWQ de 4 bits para medir el impacto en tareas de simulacion social.
- Prediccion de respuestas a encuestas: usar el modelo para generar distribuciones de respuesta en escenarios simulados y comparar la fidelidad frente al original sin cuantizar.
- Estimacion de efectos de tratamiento en experimentos simulados: ejecutar el modelo sobre textos de entrada controlados y analizar si la cuantizacion altera la direccion o magnitud del efecto estimado.
- Despliegue de bajo coste en vLLM: el formato compressed-tensors con kernel Marlin permite servir el modelo con requisitos de memoria reducidos en entornos de investigacion.
- Prototipado rapido de pipelines de generacion de texto: util para validar infraestructura vLLM y flujos de evaluacion antes de escalar a modelos mayores de la familia Qwen3.
- Reproducibilidad de estudios de cuantizacion: los hashes publicados y la receta `recipe.yaml` permiten reconstruir y auditar el checkpoint en trabajos academicos.

## Benchmarks y rendimiento

El autor solo publica perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens, segun la metodologia de los papers de GPTQ y AWQ).

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Este modelo (AWQ W8A16) | 20,962 | +0,06 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB para los pesos int8 mas el overhead de activaciones y cache KV en bfloat16; en la practica, menos de 2 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe holgadamente en GPU consumer.
- Opciones de despliegue: vLLM es la opcion verificada por el autor (version 0.25.0, kernel Marlin). Otros motores compatibles con compressed-tensors podrian funcionar, pero no estan verificados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-AWQ-W8A16-PTQ-LSS | 596 M | no confirmada (base: 32.768) | AWQ W8A16 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B | 596 M | 32.768 | bf16 | Apache-2.0 | Hugging Face, ampliamente usado |
| Variantes AWQ/GPTQ de 4 bits de Qwen3-0.6B | 596 M | 32.768 | W4A16 | Apache-2.0 | Multiples repositorios de la comunidad |

La ventaja principal de este checkpoint frente a las cuantizaciones de 4 bits es la menor degradacion de perplejidad (+0,06 %), a costa de un mayor tamano en disco (0,8 GB). Frente al modelo base bf16, reduce el uso de memoria con una perdida de calidad practicamente nula, pero carece de la validacion y el soporte de la comunidad que tiene el original.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social con PTQ.
- Riesgo de alucinacion inherente a un modelo de 0,6 mil millones de parametros; la cuantizacion puede amplificar ligeramente este comportamiento.
- Calibrado exclusivamente con C4 en ingles, por lo que el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Sin datos publicados sobre sesgos; se heredan los del modelo base Qwen3-0.6B.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- Solo verificado con vLLM 0.25.0 y kernel Marlin; otros motores de inferencia pueden no cargar el formato pack-quantized correctamente.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no garantiza idoneidad para produccion.
- La longitud de contexto no esta confirmada por el autor para este checkpoint cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
