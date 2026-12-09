# ya9919/qwen3.5-4b-base-finance-lora-head-50k

## Resumen

El modelo `ya9919/qwen3.5-4b-base-finance-lora-head-50k`, denominado por su autor YN-4b-lora-50k, es un checkpoint de adaptación de bajo rango (LoRA) más una cabeza de decisión escalar compartida, entrenado sobre el backbone Qwen3.5-4B-Base. Lo desarrolla el usuario ya9919 en el marco del proyecto S²-MAS, una infraestructura de simulación multiagente a escala de sociedad para estudiar decisiones financieras de hogares. No es un modelo conversacional generalista: es un componente de un benchmark de clasificación de decisiones financieras, donde el modelo puntúa cada opción de un menú de candidatos a partir de un estado del hogar y una pregunta de encuesta.

El problema que resuelve es la selección de respuestas en encuestas financieras de hogar (uso de tarjetas de crédito, cuentas de depósito, cuentas de valores, depósitos a plazo). El checkpoint se entrena con 50.000 filas distintas de un conjunto de decisión-QA y se compara con una variante head-only con el mismo backbone congelado y el mismo presupuesto de ejemplos. Su relevancia es metodológica: forma parte de un diseño experimental que agrupa doce sistemas en seis rutas de modelado de decisión y sirve como referencia de la ruta "modelo de lenguaje más cabeza de decisión aprendida".

El repositorio es pequeño (0,1 GB), contiene únicamente el adaptador LoRA (`adapter_model.safetensors`), la configuración del adaptador y la cabeza `head.pt`. El backbone Qwen3.5-4B-Base y el tokenizador deben obtenerse por separado. La licencia es una licencia de investigación controlada, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) con adaptador LoRA y cabeza de decisión escalar compartida |
| Parametros totales | 4B en el backbone base; el adaptador LoRA y la cabeza no reportan recuento propio en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia reportada en BF16 para el backbone y FP32 para el scoring de candidatos) |
| Idiomas soportados | Inglés (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (uso científico no comercial) |
| Formato de pesos | `adapter/adapter_model.safetensors` (LoRA), `adapter/adapter_config.json`, `head.pt` (cabeza de decisión) |

## Arquitectura y entrenamiento

El modelo sigue la ruta "modelo de lenguaje más cabeza de decisión aprendida" del benchmark S²-MAS. Sobre el backbone Qwen3.5-4B-Base, en su release oficial preentrenada (Base, sin instrucciones), se entrenan conjuntamente adaptadores LoRA y una cabeza escalar compartida que puntúa cada candidato de un menú. La inferencia puntúa el estado completo del hogar, la pregunta y el menú completo de candidatos, y la decisión se toma sobre esas puntuaciones; el paquete incluye `qwen_decision.py` como interfaz de scoring y `decision_config.json` para la configuración.

El entrenamiento usa 50.000 filas distintas del conjunto de entrenamiento de decisión-QA, dentro de un diseño anidado 50k/200k. El checkpoint seleccionado acumula 50.000 exposiciones a filas, seleccionado mediante un conjunto de desarrollo fijo de 20.000 ejemplos; la partición de desarrollo completa (412.873 ejemplos) se reserva para comparar los dos métodos de adaptación Qwen4B a 200k. El aprendizaje de decisión se basa en datos de encuesta reales. No se documenta en la información disponible el uso de RLHF o DPO, ni el volumen de tokens de preentrenamiento del backbone.

## Capacidades

- Clasificación de decisiones financieras de hogar mediante scoring de candidatos: responde preguntas de encuesta con menús de opciones (por ejemplo, sí/no sobre uso de tarjetas de crédito, cuentas de depósito a la vista, cuentas de valores o depósitos a plazo no vencidos).
- Puntuación de menús completos de candidatos, no generación libre de texto: la salida es una puntuación por candidato.
- Condicionamiento en estado del hogar: requiere proporcionar un estado de hogar en la inferencia para producir la decisión.
- Adaptación de la representación del backbone mediante LoRA, además de la cabeza de decisión.
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling, function calling, razonamiento multi-paso, modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de métodos de decisión: usar el checkpoint como referencia de la ruta "LM más cabeza de decisión" frente a la variante head-only y a las demás rutas del benchmark, con la misma partición de test y las mismas métricas (accuracy y F1 macro por pregunta).
- Simulación de decisiones de hogar en estudios de consumo: integrar el scoring de candidatos en el motor de transición de estados de S²-MAS para generar decisiones de consumo, reservas de efectivo y pagos de hogares sintéticos, condicionadas al estado del hogar.
- Investigación sobre encuestas financieras: predecir respuestas a preguntas de tenencia de productos financieros a partir de estados de hogar, para estudiar patrones de inclusión financiera en datos sintéticos.
- Análisis de sensibilidad al presupuesto de entrenamiento: comparar este checkpoint de 50k filas con las variantes de 200k para medir el retorno marginal de datos en la ruta LoRA más cabeza.
- Reproducción de experimentos: cargar el adaptador y la cabeza con `qwen_decision.py` sobre el backbone oficial para reproducir las métricas reportadas en el test común de 240.458 registros.
- Estudio de calibración de menús de candidatos: analizar la distribución de puntuaciones por clase dentro de cada versión de pregunta, útil para diagnosticar el F1 macro bajo (36,62 %) pese a una accuracy razonable (73,73 %).

## Benchmarks y rendimiento

Test común retenido: 240.458 registros de QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar. Checkpoint seleccionado con datos de desarrollo antes del test.

| Checkpoint / referencia | Accuracy (%) | F1 macro por pregunta (%) | Decisiones inválidas |
|---|---:|---:|---:|
| Este checkpoint | 73,7289 | 36,6225 | 0 |
| Qwen4B head only, mismas 50k QA únicas | 67,3369 | 31,0166 | 0 |

La accuracy pondera por igual cada registro del test; las decisiones inválidas cuentan como incorrectas. El F1 macro por pregunta promedia sobre cada clase candidata definida dentro de cada versión de pregunta y luego pondera las 119 versiones por igual. La referencia head-only usa el mismo backbone preentrenado, los mismos ejemplos únicos y el mismo test común, con el backbone congelado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con backbone de 4B en BF16 se requiere aproximadamente 8 GB solo para pesos, más memoria para el scoring de candidatos en FP32 y el estado del hogar.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del backbone, una GPU con 16-24 GB (por ejemplo, RTX 4090, A10, L4) sería suficiente para BF16, aunque no está confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente sí con cuantización del backbone, pero no se documenta soporte de cuantización para este checkpoint.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la interfaz oficial es `qwen_decision.py` con el paquete local, el backbone y el tokenizador oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (YN-4b-lora-50k) | 4B + LoRA + cabeza | No disponible | Accuracy 73,73 %; F1 macro 36,62 % en test común | S²-MAS Controlled Research v1.2 (no comercial) | Hugging Face, 24 descargas |
| Qwen4B head only, 50k | 4B con backbone congelado + cabeza | No disponible | Accuracy 67,34 %; F1 macro 31,02 % | No disponible | Referencia interna del mismo proyecto |
| Variantes Qwen 200k del mismo benchmark | 4B + LoRA + cabeza | No disponible | No disponible en la información proporcionada | No disponible | Entradas del mismo conjunto de 17 repositorios |

No se dispone de comparación con modelos externos al proyecto (por ejemplo, otros clasificadores financieros o LLM generalistas) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en clasificación de decisiones con menú de candidatos: no es un modelo de chat ni de generación libre; usarlo fuera de esa interfaz produce resultados no válidos.
- Requiere el estado del hogar en la inferencia; sin él, las respuestas no son interpretables.
- Solo inglés; no hay soporte multilingüe documentado.
- El F1 macro por pregunta (36,62 %) es notablemente bajo frente a la accuracy (73,73 %), lo que indica un rendimiento desigual entre clases y versiones de pregunta; conviene revisar el rendimiento por clase antes de usarlo en producción.
- Riesgo de sesgo: entrenado con datos de encuesta reales y con una partición de desarrollo específica; no se documentan análisis de sesgo demográfico o geográfico.
- Riesgo de alucinación: limitado por el formato de scoring cerrado, pero las puntuaciones pueden favorecer clases mayoritarias; las decisiones inválidas se contabilizan como incorrectas en la métrica reportada.
- Licencia restrictiva: S²-MAS Controlled Model Research License v1.2, solo para uso científico no comercial; el uso comercial requiere revisar los términos del enlace de licencia.
- La implementación del motor GENESE/MAS es privada, lo que limita la reproducibilidad completa del pipeline.
- El repositorio solo contiene el adaptador y la cabeza; hay que obtener el backbone y el tokenizador por separado y verificar la compatibilidad de versiones de PEFT.
- El autor indica que el nombre anterior del repositorio era `ya9919/sharp-4b-lora-50k`; las etiquetas de experimento antiguas pueden aparecer en la documentación y confundir la trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/qwen3.5-4b-base-finance-lora-head-50k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio GitHub del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-4b-lora-50k/blob/main/LICENSE
- Ejemplos de QA en JSON: https://huggingface.co/ya9919/qwen3.5-4b-base-finance-lora-head-50k/qa_examples.json
