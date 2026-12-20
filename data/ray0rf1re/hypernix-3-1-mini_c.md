# ray0rf1re/hyperNix-3.1-mini_c

## Resumen

hyperNix-3.1-mini_c es un ajuste fino conversacional (chat-tune) del modelo base Compactbot/hypernix-3.1-mini, desarrollado por el usuario ray0rf1re. Se trata de un modelo de lenguaje pequeno (SLM) de unos 48,7 millones de parametros, entrenado desde cero con la libreria propietaria HyperNix y afinado sobre el conjunto de datos HuggingFaceTB/smol-smoltalk (440.871 ejemplos) con perdida calculada solo sobre las respuestas del asistente.

El modelo esta disenado para generar respuestas breves y sencillas en ingles, con una ventana de contexto maxima de 512 tokens. Su relevancia es principalmente experimental: demuestra el uso de la libreria HyperNix y de la arquitectura hypernix0x-v2 para entrenar modelos conversacionales desde cero con recursos muy limitados. La perdida de validacion bajo de 6,9494 (modelo sin ajustar) a 2,6645 tras el ajuste.

Por su tamano y su contexto reducido, no compite con modelos de proposito general, sino que sirve como caso de estudio de entrenamiento de SLMs personalizados y como base para experimentos de ajuste conversacional en entornos con pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hypernix0x-v2), 8 capas |
| Parametros totales | 48.706.048 (~48,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Detalles arquitectonicos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| d_model | 512 |
| Cabezas de atencion / cabezas KV | 8 / 2 (GQA) |
| RoPE theta | 100000 |
| Vocabulario | 32000 |
| Libreria | hypernix |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 8 capas con dimension de modelo 512, 8 cabezas de atencion y 2 cabezas KV (atencion con query grouping), posiciones codificadas con RoPE (theta = 100000) y un vocabulario de 32.000 tokens. La cabeza de salida (lm_head) esta atada a los embeddings y no se almacena por separado en el fichero de pesos.

El entrenamiento se realizo en dos fases: un preentrenamiento desde cero del modelo base Compactbot/hypernix-3.1-mini y un ajuste fino conversacional posterior sobre HuggingFaceTB/smol-smoltalk (440.871 ejemplos), con perdida aplicada unicamente a los turnos del asistente. El resultado del ajuste se refleja en la reduccion de la perdida de validacion de 6,9494 a 2,6645. Los datos de preentrenamiento, el numero total de tokens vistos y el uso de tecnicas como RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con respuestas cortas y simples, coherente con su tamano de ~49 M de parametros.
- Conversacion de un solo turno o multi-turno corto mediante el formato de prompt `User: <texto>\nAssistant: <texto>`, con EOS como fin de turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de pensamiento (etiquetas think).
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Prototipado de asistentes conversacionales minimos: el modelo puede servir como base para experimentar con pipelines de chat en ingles donde las respuestas cortas sean suficientes, gracias a su formato de prompt simple y a su tamano reducido.
- Educacion e investigacion sobre entrenamiento desde cero: util para estudiar el efecto del ajuste conversacional con perdida solo en el asistente sobre un modelo base de ~49 M de parametros, comparando la perdida de validacion antes y despues (6,9494 frente a 2,6645).
- Pruebas de la libreria HyperNix: el snippet de carga incluido en la model card permite integrar el modelo en flujos de evaluacion propios de la libreria `hypernix.training.brewer`.
- Generacion de respuestas breves en entornos con recursos muy limitados: al ocupar 0,2 GB en safetensors, puede ejecutarse en CPU o en GPU de gama baja para tareas de demostracion y pruebas de integracion.
- Evaluacion de tecnicas de cuantizacion y despliegue en modelos pequenos: sirve como banco de pruebas para medir latencia y calidad en inferencia local antes de escalar a modelos mayores.
- Generacion de texto de relleno o completado de dialogos sinteticos en ingles: adecuado para crear datos de ejemplo en pipelines de pruebas donde no se requiere alta calidad linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perdida de validacion tras el ajuste: 2,6645, frente a 6,9494 del modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (48,7 M de parametros, ~0,2 GB de pesos en safetensors); aun menor con cuantizacion, aunque no se documentan formatos de cuantizacion soportados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: la model card solo documenta la carga mediante la libreria `hypernix` (`BrewerModel` y `BrewerConfig`) y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo tiene ~48,7 M de parametros y 512 tokens de contexto, lo que lo situa en la categoria de SLMs experimentales muy por debajo de modelos conversacionales de proposito general. No se indican alternativas comparables concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyperNix-3.1-mini_c | ~48,7 M | 512 | Apache 2.0 | Hugging Face (68 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tamano muy reducido (~49 M de parametros): el propio autor advierte que deben esperarse respuestas cortas y simples.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Entrenado y documentado unicamente en ingles; no hay evidencia de capacidades multilingues.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas de razonamiento, codigo o matematicas, dado el tamano y los datos de ajuste.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion detallada del dataset de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la libreria HyperNix son de terceros; conviene revisar sus condiciones.
- Dependencia de la libreria `hypernix` para la carga del modelo; no hay pesos en formatos estandar como GGUF.
- No apto para produccion en tareas que requieran fiabilidad, precision factual o contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix-3.1-mini_c
- Modelo base: https://huggingface.co/Compactbot/hypernix-3.1-mini
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset adicional: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Banner del modelo: https://huggingface.co/ray0rf1re/hyperNix-3.1-mini_c/resolve/main/banner.png
