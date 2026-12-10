# ya9919/qwen3.5-9b-finance-lora-head-200k

## Resumen

YN-9b (publicado originalmente como `qwen3.5-9b-finance-lora-head-200k`) es un adaptador LoRA con una cabeza de decisión escalar compartida, construido sobre el backbone post-entrenado Qwen3.5-9B. Lo desarrolla el autor `ya9919` en el marco del proyecto S²-MAS, un framework de simulación multiagente a escala social para estudiar decisiones financieras de hogares. El modelo no es un generador de texto conversacional, sino un clasificador de decisión: recibe el estado de un hogar, una pregunta de elección financiera y un menú completo de candidatos, y puntúa cada opción para seleccionar una respuesta.

Su relevancia radica en que forma parte de un benchmark comparativo de rutas de decisión (encoder scoring, cabezas aprendidas sobre LLM, SFT de siguiente token, clasificación dinámica, encoders multimodales e interfaces de proveedor) sobre un test held-out común de 240.458 registros. Este checkpoint representa la ruta "LLM más cabeza de decisión aprendida" bajo un protocolo fijo de 200.000 filas de entrenamiento, lo que permite una comparación directa frente a la variante de 4B con el mismo presupuesto.

El paquete incluye el adaptador LoRA y la cabeza de decisión en FP32, y requiere descargar el backbone oficial Qwen/Qwen3.5-9B por separado. El repositorio ocupa 0,1 GB y la licencia es de investigación controlada, no de uso comercial abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) + adaptador LoRA + cabeza de decisión escalar |
| Parametros totales | No disponible (backbone 9B; adaptador LoRA de tamaño no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia reportada en BF16 backbone + FP32 scoring) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `s2-mas-controlled-research-v1.2` (other) |
| Formato de pesos | safetensors (adaptador) + `head.pt` (cabeza de decisión) |

## Arquitectura y entrenamiento

El modelo parte del backbone oficial post-entrenado Qwen/Qwen3.5-9B, al que se le aplica un adaptador LoRA (método seleccionado en desarrollo sobre el modelo de 4B y fijado antes de la ejecución independiente del 9B) junto con una cabeza de decisión escalar compartida que puntúa cada candidato del menú. La inferencia combina el backbone en BF16 con el scoring de candidatos en FP32, evaluando el estado completo, la pregunta y el menú íntegro de opciones.

El entrenamiento utiliza 200.000 filas distintas de la partición fija de decision-QA, en un protocolo de una pasada (200k one-pass) que permite comparación directa con el modelo de 4B adaptado bajo el mismo esquema. La selección del checkpoint se realizó con un conjunto de desarrollo fijo de 20.000 ejemplos; la partición de desarrollo completa (412.873 ejemplos) sirvió para elegir el método LoRA sobre Qwen4B. El aprendizaje de decisiones emplea datos de encuestas reales. La comparación 4B/9B varía tanto la escala como la historia de entrenamiento upstream de los backbones.

## Capacidades

- Clasificación de decisión financiera: responde preguntas de elección con menús de candidatos discretos (por ejemplo, sí/no sobre uso de tarjetas de crédito, cuentas de depósito a la vista, cuentas de valores o depósitos a plazo no vencidos).
- Scoring de candidatos: puntúa el estado completo del hogar, la pregunta y todas las opciones del menú, no genera texto libre.
- Integración con estados de hogar: requiere proporcionar un estado de hogar en la inferencia para producir la decisión.
- Interfaz de inferencia: el script `qwen_decision.py` expone la API de candidate-scoring.
- Idioma: únicamente inglés.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Investigación en simulación multiagente: integrar el checkpoint como política de decisión de hogares sintéticos dentro del motor S²-MAS para estudiar cómo las decisiones afectan consumo, reservas de efectivo y pagos.
- Benchmark de rutas de decisión: usar el checkpoint como referencia de la ruta "LLM + cabeza aprendida" frente a encoders, SFT de siguiente token y clasificadores dinámicos bajo el mismo test held-out.
- Modelado de elección binaria financiera: clasificar respuestas sí/no sobre tenencia de productos bancarios (tarjetas activas, cuentas de depósito, cuentas de valores, depósitos a plazo) a partir de un estado de hogar.
- Evaluación de escalado 4B vs 9B: comparar el efecto de la escala del backbone y de la historia de entrenamiento upstream bajo un protocolo de 200.000 filas idéntico.
- Estudio de adaptación con presupuesto fijo: analizar el rendimiento de LoRA con una sola pasada de 200k filas frente a métodos alternativos en un dominio de decisión tabular-textual.
- Reproducción de resultados del paper S²-MAS: ejecutar el checkpoint con el test común de 240.458 registros para verificar las cifras de accuracy y F1 reportadas.

## Benchmarks y rendimiento

Test held-out común: 240.458 registros QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar. Checkpoint seleccionado con datos de desarrollo antes del test.

| Checkpoint / referencia | Accuracy (%) | Question-macro F1 (%) | Decisiones inválidas |
|---|---:|---:|---:|
| Este checkpoint | 74,0919 | 36,6622 | 0 |
| Qwen4B-Base LoRA + head, mismo protocolo 200k | 74,1435 | 36,7343 | 0 |

El paper reporta 9B menos 4B = −0,0516 puntos de accuracy (IC 95% −0,0981 a −0,0071) y −0,0721 puntos de question-macro F1 (−0,1725 a 0,0404). La accuracy pondera cada registro por igual y las decisiones inválidas cuentan como incorrectas; el question-macro F1 promedia sobre cada clase candidata definida en cada versión de pregunta y pondera las 119 versiones por igual.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone de 9B en BF16 requiere aproximadamente 18 GB solo para pesos, más el adaptador LoRA, la cabeza en FP32 y el estado de inferencia.
- GPU recomendadas: no especificadas por el autor; por tamaño del backbone, una A100 40GB, H100 o L40S son opciones razonables.
- GPU de consumo: un backbone de 9B en BF16 no cabe en GPUs de 8-12 GB; en cuantización de 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090, aunque no se documenta soporte de cuantización para este adaptador.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la interfaz prevista es el script `qwen_decision.py` con scoring de candidatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test común) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YN-9b (este) | 9B + LoRA + head | No disponible | 74,09% accuracy / 36,66% F1 | Investigación controlada | Hugging Face |
| Qwen4B-Base LoRA + head | 4B + LoRA + head | No disponible | 74,14% accuracy / 36,73% F1 | No disponible | Benchmark S²-MAS |
| Otras rutas del benchmark (encoder scoring, SFT next-token, clasificación dinámica, encoder multimodal) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Benchmark S²-MAS |

## Limitaciones y advertencias

- No es un modelo generativo conversacional: solo produce decisiones sobre menús de candidatos predefinidos; no responde preguntas abiertas.
- Solo soporta inglés; no hay soporte multilingüe declarado.
- Requiere obligatoriamente un estado de hogar en la inferencia; sin él, las respuestas no son válidas.
- Licencia `s2-mas-controlled-research-v1.2` de investigación controlada: el uso comercial está restringido y requiere revisar los términos en el enlace de licencia.
- Riesgo de sesgo: entrenado con datos de encuestas reales, puede heredar sesgos de la muestra original.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de decisiones incorrectas o mal calibradas en estados de hogar fuera de distribución.
- El checkpoint se seleccionó con un conjunto de desarrollo de 20.000 ejemplos; el rendimiento en dominios distintos al de la encuesta no está validado.
- El motor GENESE/MAS permanece privado, lo que limita la reproducibilidad completa del entorno de simulación.
- La comparación 4B/9B confunde escala y historia de entrenamiento upstream, por lo que no aísla el efecto puro del tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/ya9919/qwen3.5-9b-finance-lora-head-200k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GitHub del proyecto: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-9b/blob/main/LICENSE
- Ejemplos QA (JSON): `qa_examples.json` en el repositorio del modelo
