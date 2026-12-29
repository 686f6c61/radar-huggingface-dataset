# Reygriff/Volter_1.0

## Resumen

Volter 1.0 es un checkpoint intermedio de preentrenamiento de un transformer de estilo GPT desarrollado desde cero por Reygriff. El modelo tiene 21.284.352 parámetros y se entrenó con un tokenizador BPE byte-level propio y un bucle de entrenamiento en PyTorch sin pesos preentrenados de terceros. Su contexto es de 1.024 tokens y su vocabulario de 8.192 tokens.

El checkpoint corresponde al paso 250 de un calendario de 26.000 pasos, es decir, aproximadamente el 1 % del entrenamiento planificado (4,1 millones de 426 millones de tokens). En ese punto el modelo todavía no ha aprendido a secuenciar lenguaje: la model card muestra una salida literal incoherente ante el prompt `hi`. No es un modelo conversacional ni un asistente, y el propio autor lo etiqueta como `not-an-assistant`.

Su relevancia es acotada: sirve como registro reproducible de una ejecución de preentrenamiento desde cero, con arquitectura, corpus, hiperparámetros y métricas documentados. Para respuestas legibles, el autor remite a Reygriff/Volter_0.1 (5,5 millones de parámetros, preentrenado y ajustado en conversaciones). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT, bloques pre-LN, activaciones GELU, embeddings de entrada/salida atados, posiciones aprendidas |
| Parametros totales | 21.284.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt: `volter_net_stage_d.pt`, 85.183.645 bytes) + tabla de merges BPE (`volter_bpe_v2.json`, 534.573 bytes) |

Datos adicionales de arquitectura: 10 capas, d_model de 384 y 8 cabezas de atención. Vocabulario de 8.192 tokens BPE byte-level congelado (huella `dd40aabd1b838d90`).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 10 capas, dimensión de modelo 384 y 8 cabezas de atención. Usa normalización pre-LN, activaciones GELU, embeddings de entrada y salida atados y embeddings posicionales aprendidos. El tokenizador es un BPE byte-level propio con vocabulario de 8.192 tokens, congelado, cuya tabla de merges se distribuye junto a los pesos; el cargador `VolterNet.load_checkpoint` valida la huella de la tabla y reconstruye la configuración desde el propio checkpoint.

El entrenamiento sigue un calendario de 26.000 pasos por 16.384 tokens, equivalente a 426 millones de tokens (aproximadamente una época) sobre un corpus v3.2 de 1.237 MB (422.344.288 tokens). La partición en tokens es prosa 172M, código 172M y chat 86M. El optimizador es AdamW con lr 6e-4, warmup de 400 pasos, decaimiento coseno hasta 0,1x y weight decay 0,05; el batch es de 16 secuencias. La selección de checkpoints usa la media de un conjunto de validación reservado (4.076.502 tokens) y otro de validación de chat (1.337.640 tokens). El entrenamiento se ejecutó en una única Tesla T4 a 0,57 iteraciones por segundo (9,3–9,5 k tokens/s).

El corpus está compuesto de forma deliberada para que el comportamiento siga la intención: el pool de chat se agrupa por la forma de la respuesta (respuesta en prosa, conversación de código real, página HTML, hoja de estilos, script). El autor señala que una etapa anterior con 111 millones de tokens respondía `hi` con un documento HTML, y que la corrección vino de la composición de datos, no de más pasos. En el paso 250 registrado, la pérdida de validación es 4,9093 (perplejidad aproximada 135) y la métrica de selección es 5,0993.

## Capacidades

- Generación de texto: capacidad embrionaria; en el paso 250 el modelo no produce lenguaje secuenciado coherente.
- Razonamiento, código y matemáticas: no disponibles en este checkpoint.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés según la model card; sin evaluación publicada.
- Tokens de control definidos: `<|pad|>` (0), `<|user|>` (1), `<|assistant|>` (2), `<|end|>` (3), `<|doc|>` (4). El formato de turno de chat es `<|user|> {prompt}` seguido de `<|assistant|>` y `{reply}<|end|>`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de investigación en preentrenamiento desde cero: el checkpoint permite inspeccionar la curva de pérdida y la evolución de un modelo de 21M parámetros con tokenizador propio, útil para estudiar dinámicas de entrenamiento temprano.
- Validación de infraestructura de entrenamiento en una sola GPU: los datos de rendimiento en Tesla T4 (0,57 iteraciones/s, 9,3–9,5 k tokens/s) sirven como referencia para calibrar pipelines propios en hardware consumer o de gama de entrada.
- Estudio de composición de datos: la partición documentada (prosa/código/chat en proporción 172M/172M/86M) y el agrupado del pool de chat por forma de respuesta permiten diseñar experimentos controlados sobre cómo la mezcla de datos condiciona el comportamiento.
- Base para ajuste posterior: al ser un checkpoint intermedio con licencia MIT, puede usarse como punto de partida para experimentos de continuación de preentrenamiento o fine-tuning en tareas acotadas, aunque el autor recomienda Volter 0.1 para uso conversacional.
- Verificación de integridad de tokenizador: la comprobación de huella de la tabla de merges en `load_checkpoint` sirve como ejemplo de práctica de reproducibilidad para otros proyectos que distribuyan tokenizadores propios.
- Evaluación comparativa de checkpoints tempranos: permite medir perplejidad y métricas de selección en el paso 250 y contrastarlas con checkpoints posteriores del mismo run para estudiar escalado de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento en el paso 250: pérdida de validación 4,9093 (perplejidad aproximada 135) y métrica de selección 5,0993.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,3 millones de parámetros, los pesos en precisión completa ocupan del orden de 85 MB (tamaño del archivo `.pt`), y en float32 la inferencia cabe holgadamente en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: el entrenamiento se realizó en una única Tesla T4; para inferencia basta una GPU de gama de entrada o incluso CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo (21M parámetros, contexto de 1.024 tokens).
- Opciones de despliegue: el checkpoint se carga con `VolterNet.load_checkpoint` de la librería `volter.net.model` (PyTorch). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para inferencia; en entrenamiento se midió 0,57 iteraciones/s (9,3–9,5 k tokens/s) en Tesla T4.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos. Como referencia interna del mismo autor, el propio README menciona Reygriff/Volter_0.1 (5,5 millones de parámetros, preentrenado y ajustado en conversaciones) como alternativa funcional para respuestas legibles, frente a los 21,3 millones de parámetros de este checkpoint intermedio.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 250 de 26.000 (aproximadamente el 1 % del calendario, 4,1M de 426M tokens); no ha aprendido a secuenciar lenguaje y produce salidas incoherentes, como muestra la model card ante el prompt `hi`.
- No es un asistente: la etiqueta `not-an-assistant` y el aviso explícito del autor desaconsejan su uso como modelo conversacional o de producción.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que el modelo no genera texto coherente en este punto; cualquier salida debe tratarse como ruido.
- Idioma: solo inglés según la model card; sin evaluación multilingüe.
- Contexto limitado: 1.024 tokens, insuficiente para tareas que requieran ventanas largas.
- Licencia: MIT, permisiva para uso comercial, pero el estado del checkpoint hace inviable su uso en producción.
- Dependencia del tokenizador: requiere la tabla de merges `volter_bpe_v2.json` con huella `dd40aabd1b838d90`; el cargador rechaza pares con huella incorrecta.
- Sin datos de cuantización ni de despliegue en servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Reygriff/Volter_1.0
- Modelo alternativo del mismo autor: https://huggingface.co/Reygriff/Volter_0.1
- Perfil del autor: https://huggingface.co/Reygriff
