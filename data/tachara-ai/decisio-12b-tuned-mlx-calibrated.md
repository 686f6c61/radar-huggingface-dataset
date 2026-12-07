# tachara-ai/Decisio-12b-tuned-mlx-calibrated

## Resumen

Decisio-12b-tuned-mlx-calibrated es una variante cuantizada a 6 bits en formato MLX del modelo tachara-ai/Decisio-12b-tuned-calibrated, desarrollado por tachara-ai sobre la base de google/gemma-4-12B-it. No es un modelo de propósito general: ha sido ajustado para responder preguntas tipadas sobre un estado con una probabilidad calibrada para cada opción, es decir, para tareas de decisión con salida probabilística en lugar de generación libre de texto. La variante "calibrated" aplica temperaturas ajustadas por tipo de pregunta y banda de elección para que la confianza declarada coincida con la frecuencia real de acierto.

Con 11.907.350.272 parámetros totales y un repositorio de 9,7 GB, esta versión está pensada específicamente para Apple Silicon mediante la librería MLX, con cuantización afín de 6 bits por peso en grupos de 64. Requiere el paquete decisio 0.34.0 o superior para aplicar correctamente el diseño de prompt, la lectura de letras de opción y las temperaturas; mlx-lm por sí solo carga los pesos pero no reproduce el comportamiento esperado.

Su relevancia actual radica en que ofrece un modelo de decisión calibrado ejecutable en un Mac de 32 GB de RAM, con una precisión medida del 69,5 % frente al 69,9 % de la versión bf16 en 1.894 preguntas no vistas durante el entrenamiento, y una coincidencia de respuesta principal del 95,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B, tag gemma4_unified) |
| Parametros totales | 11.907.350.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta 32k tokens de estado) |
| Tipos de cuantizacion | MLX affine, 6 bits por peso en grupos de 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizacion afín de 6 bits) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer de 12B parámetros, y se ajusta como modelo de decisión: recibe preguntas tipadas sobre un estado y devuelve una distribución de probabilidad sobre las opciones disponibles. Sobre los pesos bf16 de Decisio-12b-tuned-calibrated se fusionó el adaptador en fp32, se redondeó una sola vez a bf16 de forma estocástica (semilla 0) y después se convirtió a cuantización afín MLX de 6 bits con mlx-lm 0.32.2. La conversión no es la nativa de decisio; el archivo decision_config.json lista cada fichero por sha256 y lo indica explícitamente, y SHA256SUMS recoge los ficheros del repositorio.

Las temperaturas se ajustaron por mínima log loss por tipo de pregunta y banda de elección sobre la lectura directa del modelo bf16, y se usan sin cambios en esta versión. Los datos de entrenamiento no se han divulgado. El autor declara que no se usaron ítems de evaluación del Decision Index ni de JevBench en entrenamiento ni en selección de checkpoints, y que los datos se descontaminaron contra los conjuntos de test públicos de ambos boards. El entrenamiento incluyó los splits oficiales de entrenamiento de algunos benchmarks públicos bajo sus licencias, sin usar ítems de test o evaluación y verificando cada fila contra los test públicos de ambos boards.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado con una probabilidad calibrada por opción (tipos yes/no, choice y score).
- Calibración de confianza: las temperaturas ajustadas hacen que la confianza declarada coincida con la frecuencia de acierto.
- Soporte de aritmética exacta en la rama `calculator` del repositorio (mismos pesos y defaults, requiere decisio 0.50.2 o superior).
- Sin regla de compromiso sí/no, sin doble lectura y sin modo de razonamiento (thinking): la respuesta es una distribución de probabilidad directa.
- Integración con el servidor decisio mediante `python -m decisio.serve.vllm_engine --backend mlx`.
- Endpoints `/health`, `systemone.repository_defaults` y `systemone.flavor` para consultar los defaults del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Clasificación binaria calibrada en producción: el modelo responde preguntas de tipo yes/no con una probabilidad que refleja la tasa real de acierto, lo que permite fijar umbrales de decisión con garantías estadísticas en lugar de confiar en la confianza bruta de un LLM.
- Enrutamiento y triaje de casos: dado un estado y un conjunto de opciones, se obtiene una distribución sobre las categorías posibles; útil para derivar tickets, solicitudes o incidencias al equipo adecuado con un umbral de abstención cuando la probabilidad máxima es baja.
- Puntuación y ranking de alternativas: el tipo de pregunta score permite asignar probabilidades comparables entre opciones, aplicable a priorización de colas de trabajo o selección de candidatos en pipelines de decisión.
- Decisión sobre números con aritmética exacta: usando la rama `calculator` y decisio 0.50.2 o superior, se pueden plantear decisiones que dependen de cálculos numéricos sin que el modelo tenga que hacer la aritmética de forma aproximada.
- Ejecución local en Apple Silicon: con 12,0 GB de pico a 8k tokens de estado y 15,6 GB a 32k en un M5 Pro de 64 GB, cabe en un Mac de 32 GB, lo que permite desplegar el modelo de decisión en estaciones de trabajo sin GPU dedicada ni conexión a la nube.
- Evaluación de incertidumbre en investigación: al estar calibrado por tipo de pregunta, sirve para estudiar cómo se comporta la confianza de un LLM ajustado en tareas de decisión y comparar contra la versión bf16 (69,9 % de precisión) o la de 8 bits.
- Servicio interno de decisiones vía API: el servidor decisio expone el modelo con su diseño de prompt y reglas de lectura, de modo que otros sistemas pueden consultar probabilidades por opción sin reimplementar el formato.

## Benchmarks y rendimiento

Evaluación del autor sobre 1.894 preguntas no vistas en entrenamiento, comparando esta versión de 6 bits con el repositorio bf16 servido por decisio con los mismos ajustes:

| Metrica | 6 bits MLX | bf16 | Diferencia |
|---|---|---|---|
| Coincidencia de respuesta principal | 95,5 % | referencia | no aplica |
| Coincidencia en yes/no | 99,1 % | referencia | no aplica |
| Coincidencia en choice | 94,6 % | referencia | no aplica |
| Coincidencia en score | 94,9 % | referencia | no aplica |
| Precision | 69,5 % | 69,9 % | -0,4 puntos (intervalo pareado 90 %: -1,1 a +0,2) |

Comprobaciones adicionales del autor: un arranque nuevo del servidor responde idénticamente a una muestra de 150 preguntas; en una comprobación de 100 preguntas la mayor diferencia en una probabilidad fue de 0,27 y 96 de 100 respuestas principales coincidieron. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- Pesos: 10,8 GB en memoria con el motor MLX de decisio.
- Pico de memoria medido en un Apple M5 Pro con 64 GB y sin swap: 12,0 GB con 8k tokens de estado, 13,3 GB con 16k y 15,6 GB con 32k (13,5 GB con diez preguntas a 32k).
- Cabe en un Mac de 32 GB de RAM según el autor.
- Diseñado para Apple Silicon mediante MLX; no se documentan requisitos para GPU NVIDIA ni AMD.
- Despliegue: servidor decisio con backend MLX (`uv sync --extra mlx` o `pip install "decisio[mlx]"`, y `uv run python -m decisio.serve.vllm_engine --backend mlx --base tachara-ai/Decisio-12b-tuned-mlx-calibrated`).
- mlx-lm puede cargar los pesos, pero no aplica el diseño de prompt, la lectura de letras de opción, las temperaturas ni la regla de compromiso de decisio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Precision (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decisio-12b-tuned-mlx-calibrated | 11,9B | no disponible | 6 bits MLX | 69,5 % | Apache 2.0 | Hugging Face, 47 descargas |
| Decisio-12b-tuned-calibrated (bf16) | 11,9B | no disponible | bf16 | 69,9 % | Apache 2.0 | Hugging Face |
| Decisio-12b-tuned-mlx8-calibrated | 11,9B | no disponible | 8 bits MLX | no disponible (más cercano a bf16 según el autor) | Apache 2.0 | Hugging Face |
| Decisio-12b-tuned-mlx-commit | 11,9B | no disponible | 6 bits MLX | no disponible (difiere solo en decision_config.json) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de chat ni de generación libre: está ajustado para responder preguntas tipadas con probabilidades por opción; usarlo fuera de ese formato produce resultados no representativos.
- La cuantización a 6 bits no es idéntica al bf16: en la comprobación de 100 preguntas la mayor diferencia de probabilidad fue 0,27 y 4 de 100 respuestas principales cambiaron. Para mayor fidelidad existe la versión de 8 bits.
- Requiere decisio 0.34.0 o superior para el comportamiento correcto; mlx-lm por sí solo no aplica el diseño de prompt ni las temperaturas.
- El soporte de aritmética exacta solo está en la rama `calculator` y exige decisio 0.50.2 o superior; la rama principal se mantiene sin él para que cualquier versión de decisio la cargue.
- Los datos de entrenamiento no se han divulgado, lo que limita la auditoría independiente de sesgos y composición del dataset.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no cuantificados en la información disponible; al tratarse de un modelo de decisión, el riesgo principal es una calibración deficiente fuera de la distribución de entrenamiento.
- Las métricas de precisión y coincidencia proceden del propio autor, no de una evaluación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google (Gemma 4) y se deben respetar los términos y avisos correspondientes recogidos en LICENSE y NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx-calibrated
- Repositorio base bf16: https://huggingface.co/tachara-ai/Decisio-12b-tuned-calibrated
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía de la rama calculator: https://github.com/aminry/decisio/blob/v0.50.2/docs/calculator.md
