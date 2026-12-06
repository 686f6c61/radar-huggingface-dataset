# tachara-ai/Decisio-12b-tuned-commit

## Resumen

Decisio-12b-tuned-commit es un ajuste fino del modelo google/gemma-4-12B-it orientado a un uso muy concreto: responder preguntas tipadas sobre un estado devolviendo una probabilidad para cada opción posible. Lo desarrolla tachara-ai y se sirve mediante la herramienta decisio, un motor de decisión que aplica una plantilla de prompt, una lectura de letras de opción y unas temperaturas calibradas por tipo de pregunta. El repositorio es uno de los dos que comparten exactamente los mismos pesos: este (commit) y Decisio-12b-tuned-calibrated, que solo difieren en el fichero `decision_config.json`.

El modelo parte de una arquitectura transformer de tipo Gemma 4 con 11.959.730.224 parámetros (unos 12 mil millones) y se distribuye en bf16 con safetensors, ocupando el repositorio 24 GB. La adaptación consiste en un adaptador LoRA fusionado en los pesos base en fp32 y redondeado una sola vez a bf16 de forma estocástica con semilla 0; el resto de tensores son los del modelo base byte a byte. Su relevancia está en que convierte un LLM generativo en un estimador de probabilidades calibradas para decisiones con opciones discretas, con una regla de commit específica para preguntas de sí/no.

La licencia es Apache 2.0, heredada del modelo base, y el entrenamiento no revela los datos utilizados, aunque el autor declara que se descontaminaron los conjuntos de test públicos de los benchmarks Decision Index y JevBench. El modelo requiere decisio 0.31.0 o superior para funcionar correctamente; vLLM por sí solo carga los pesos como un Gemma 4 corriente pero no aplica la lógica de decisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino con LoRA fusionado |
| Parámetros totales | 11.959.730.224 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un Gemma 4 de 12B parámetros ajustado mediante un adaptador LoRA que se fusionó en los pesos base. La fusión se realizó en fp32 y se redondeó una única vez a bf16 de forma estocástica con semilla 0 mediante `python -m decisio.hub_bf16 merge`; según el autor, la fusión conserva 0.999996 del cambio del adaptador en el espacio de pesos y el resto de tensores son los del base byte a byte. El repositorio incluye `decision_config.json`, que lista cada fichero por sha256 junto con los datos de la fusión, y `SHA256SUMS` con los ficheros del repositorio.

No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados. El autor indica que no se usaron ítems de evaluación del Decision Index ni de JevBench en entrenamiento ni en la selección de checkpoints, y que los datos se descontaminaron contra los conjuntos de test públicos de ambos benchmarks. También se incluyeron los splits oficiales de entrenamiento de algunos benchmarks públicos bajo sus licencias. Las temperaturas por tipo de pregunta se ajustaron por mínima log loss sobre la lectura plana: sí/no 3.314, score 2.1109, choice 1.8222, y por número de opciones 2.1317 (2-10), 1.8766 (11-26) y 1.7181 (27-255).

La innovación principal no está en la arquitectura sino en el post-procesado: la regla de commit para preguntas de sí/no reporta una probabilidad estrictamente entre 0.20 y 0.80 en el borde de esa banda de su propio lado (0.80 por encima de un medio, 0.20 en o por debajo). La respuesta nunca cambia; lo que cambia es su calibración. Existe además una rama `calculator` con los mismos pesos y valores por defecto pero con soporte de aritmética exacta para decisiones sobre números, que requiere decisio 0.50.2 o superior.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado devolviendo una probabilidad por cada opción disponible.
- Preguntas de sí/no con regla de commit que fuerza la probabilidad al borde de la banda 0.20-0.80.
- Preguntas de tipo score con temperatura calibrada específica (2.1109).
- Preguntas de elección (choice) con temperaturas calibradas según el número de opciones (2-10, 11-26, 27-255).
- Lectura de letras de opción mediante la plantilla de prompt de decisio.
- Soporte de aritmética exacta para decisiones sobre números en la rama `calculator` (decisio 0.50.2 o superior).
- Servido mediante motor vLLM integrado en decisio (`decisio.serve.vllm_engine`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Clasificación binaria con umbral calibrado: el modelo devuelve una probabilidad de sí/no y la regla de commit la sitúa en el borde de la banda 0.20-0.80, lo que permite usar el valor directamente como score de decisión sin recalibrar.
- Puntuación de alternativas en encuestas o formularios: con preguntas de tipo score y temperatura 2.1109, se obtiene una distribución de probabilidad sobre las opciones de una escala.
- Selección entre múltiples opciones en sistemas de recomendación: la temperatura se ajusta automáticamente según el número de opciones (2-10, 11-26, 27-255), lo que mantiene la calibración al variar el conjunto de candidatos.
- Enrutamiento de decisiones en pipelines de datos: dado un estado descrito en el prompt, el modelo asigna probabilidad a cada ruta posible y el sistema elige la de mayor valor.
- Evaluación de riesgo con sí/no calibrado: la regla de commit evita probabilidades intermedias poco informativas y las empuja a los bordes de la banda, útil para umbrales operativos.
- Decisiones sobre números con aritmética exacta: la rama `calculator` permite preguntas cuyas opciones son valores numéricos, con soporte para cálculos exactos en lugar de estimación del modelo.
- Integración en servicios de decisión existentes: el servidor se arranca con `uv run python -m decisio.serve.vllm_engine --base tachara-ai/Decisio-12b-tuned-commit` y expone los valores por defecto en `/health` (`systemone.repository_defaults` y `systemone.flavor`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que los datos se descontaminaron contra los conjuntos de test públicos del Decision Index y de JevBench, pero no proporciona puntuaciones en ninguno de los dos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 24 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 32 GB para contexto moderado.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para bf16 sin cuantizar; en consumer, RTX 4090 24 GB queda muy justa y probablemente requiera cuantización.
- Cabe en GPU consumer solo con cuantización (no se publican ficheros GGUF ni cuantizados en el repositorio).
- Opciones de despliegue: vLLM a través de `decisio.serve.vllm_engine` (requiere decisio 0.31.0 o superior); vLLM por sí solo carga los pesos como un Gemma 4 corriente pero no aplica la plantilla de prompt, la lectura de letras de opción, las temperaturas ni la regla de commit.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-commit | 11.959.730.224 | no disponible | Decisión con probabilidades calibradas y regla de commit sí/no | Apache 2.0 | Hugging Face, servido con decisio |
| Decisio-12b-tuned-calibrated | 11.959.730.224 | no disponible | Mismos pesos, sin regla de commit (solo calibración) | Apache 2.0 | Hugging Face, servido con decisio |
| google/gemma-4-12B-it | ~12B | no disponible | LLM generativo instruction-tuned | Apache 2.0 | Hugging Face |

La comparación con otros modelos de decisión o clasificación calibrada no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para responder preguntas tipadas con opciones; no es un LLM generativo de propósito general.
- Requiere decisio 0.31.0 o superior; versiones anteriores no reconocen el flavor del repositorio y vLLM por sí solo no aplica la lógica de decisión.
- La rama principal no incluye soporte de aritmética exacta; para decisiones sobre números hay que usar la rama `calculator` con decisio 0.50.2 o superior.
- Los datos de entrenamiento no se revelan, lo que limita la evaluación de sesgos y de composición del dataset.
- No se publican resultados de benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- La regla de commit altera la calibración reportada (no la respuesta) en preguntas de sí/no; los consumidores deben ser conscientes de que las probabilidades entre 0.20 y 0.80 se reportan en el borde de la banda.
- Riesgo de alucinación inherente al modelo base Gemma 4, aunque el formato de salida restringido a opciones reduce la superficie de generación libre.
- Licencia Apache 2.0 heredada del base; se debe consultar `LICENSE` y `NOTICE` para los términos completos y la atribución a Google.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-commit
- Repositorio decisio: https://github.com/aminry/decisio
- Guía de la rama calculator: https://github.com/aminry/decisio/blob/v0.50.0/docs/calculator.md
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
