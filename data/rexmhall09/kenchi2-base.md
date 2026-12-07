# rexmhall09/kenchi2-base

## Resumen

Kenchi 2 base es el modelo base preentrenado de la familia Kenchi 2, desarrollado por Rex Hall (usuario `rexmhall09`). Se trata de un transformer con arquitectura de bloques compartidos en bucle (looped transformer): 2 bloques de preludio, 4 bloques centrales compartidos que se aplican dos veces y 2 bloques de coda. El modelo declara 146 millones de parametros en su model card, aunque el recuento real de pesos en safetensors es de 27.474.265 parametros, una discrepancia que conviene tener presente al planificar el despliegue.

El modelo se entrena desde cero sobre texto en ingles al que se le han eliminado los hechos del mundo real con nombre propio (personas, lugares, organizaciones, eventos, obras, fechas y cantidades concretas), sustituyendolos por marcadores de posicion. Es un modelo de completado de texto puro: no sigue instrucciones ni mantiene conversaciones. Su interes radica en la arquitectura de bucles con pesos compartidos, el uso de pesos en 4 bits (grupo de 32) y un cabezal de copia que mezcla la distribucion del vocabulario con un puntero sobre tokens anteriores.

Se distribuye con licencia CC0 1.0, lo que permite uso, modificacion y redistribucion sin restricciones practicas. El repositorio ocupa 0,1 GB y esta pensado como base para el modelo de chat Kenchi 2, que es el que dispone de resultados medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (2 bloques prelude, 4 bloques core compartidos aplicados 2 veces, 2 bloques coda), atencion GQA, posiciones rotatorias, cabezal de copia |
| Parametros totales | 27.474.265 (segun safetensors); la model card declara 146 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens configurados; fiable hasta ~2.048 tokens en el modelo base |
| Tipos de cuantizacion | Pesos en 4 bits (group size 32) en el checkpoint publicado |
| Idiomas soportados | Ingles |
| Licencia | CC0 1.0 Universal |
| Formato de pesos | safetensors (model.safetensors), tokenizer SentencePiece |

## Arquitectura y entrenamiento

La arquitectura es un transformer con pesos compartidos en bucle: en lugar de apilar decenas de capas independientes, el modelo encadena 2 bloques de preludio, aplica 4 bloques centrales compartidos en dos pasadas y cierra con 2 bloques de coda. La anchura es de 1.152 dimensiones, con atencion de consultas agrupadas (18 cabezas de consulta y 3 de clave/valor), posiciones rotatorias y un cabezal de copia que combina la distribucion sobre el vocabulario con un puntero sobre tokens previos del contexto. El tokenizador es un SentencePiece de 16.384 piezas.

El preentrenamiento se realiza desde cero sobre texto en ingles con redaccion de hechos nombrados: los datos de origen proceden de documentos de licencia abierta de Common Pile v0.1 (solo registros de dominio publico, CC0 o CC BY), filtrados, redactados y reformateados. La model card no especifica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El checkpoint publicado lleva los pesos ya cuantizados a 4 bits, lo que condiciona la inferencia: no se distribuye una version en precision completa.

## Capacidades

- Completado de texto en ingles: continua documentos a partir de un prefijo, siempre que la entrada empiece por el token BOS (id 1).
- Generacion autoregresiva con decodificacion por muestreo (temperatura, top-p) o greedy.
- Mecanismo de copia: puede reproducir tokens del contexto previo mediante el cabezal de puntero.
- Uso de marcadores de posicion para hechos redactados (IDs 14 a 536), que pueden suprimirse con `suppress_tokens`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de instrucciones ni de chat.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Investigacion sobre arquitecturas con pesos compartidos: el modelo permite estudiar el efecto del bucle de bloques core sobre la calidad del completado con un presupuesto de parametros reducido.
- Generacion de texto sintetico para pruebas: sirve para producir corpus de relleno en ingles en pipelines de evaluacion, con la ventaja de que los hechos nombrados aparecen como marcadores y no como datos reales.
- Completado de texto con anonimizacion estructural: al sustituir entidades por placeholders, encaja en flujos donde se quiere generar texto sin introducir nombres reales, por ejemplo en tareas de aumento de datos.
- Base para fine-tuning: al ser un modelo base pequeno (27 millones de parametros reales) y con licencia CC0, es un punto de partida barato para ajustar tareas de completado especificas en ingles.
- Experimentos de decodificacion restringida: la posibilidad de suprimir los IDs 14 a 536 permite estudiar el comportamiento del modelo cuando se prohibe emitir marcadores de posicion.
- Docencia y prototipado: su tamano reducido permite ejecutarlo en CPU o en GPU de gama baja para demostrar conceptos de tokenizacion, atencion GQA y cabezales de copia.
- Evaluacion de robustez ante contexto corto: util para medir como degrada un modelo con contexto configurado de 32.768 tokens pero fiable solo hasta unos 2.048.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo base no ha sido evaluado por separado y que las metricas medidas corresponden al modelo de chat derivado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en 4 bits publicados (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `torch`, `numpy`, `sentencepiece` y `safetensors`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica la integracion con servidores de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kenchi 2 base | 27,5 M (declara 146 M) | 32.768 configurados, ~2.048 fiables | CC0 1.0 | Hugging Face | Looped transformer, pesos 4 bits, solo completado en ingles |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face | Transformer clasico, ampliamente soportado por herramientas |
| Pythia-70M | 70 M | 2.048 | Apache 2.0 | Hugging Face | Modelo de investigacion con checkpoints intermedios |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Hugging Face | Mayor capacidad, requiere mas recursos |

La comparacion es aproximada: no hay benchmarks publicados del modelo base de Kenchi 2 que permitan contrastar calidad frente a estas alternativas. La diferencia principal es la arquitectura con bucles y el entrenamiento sobre texto redactado, que lo aleja de los modelos de proposito general.

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 146 millones, pero el recuento real de safetensors es de 27.474.265. Conviene verificar antes de dimensionar infraestructura.
- No es un modelo de instrucciones ni de chat; no responde a peticiones en formato conversacional.
- El texto sobre el mundo real es poco fiable: la redaccion elimina hechos nombrados, pero no todo el conocimiento, y el modelo puede generar afirmaciones incorrectas.
- Riesgo de alucinacion elevado en cualquier contenido factual.
- Solo ingles; no hay soporte multilingue.
- El contexto configurado es de 32.768 tokens, pero el modelo base solo es fiable hasta unos 2.048; mas alla la calidad degrada.
- Requiere iniciar la entrada con el token BOS (id 1); sin el, la salida es ruido.
- Puede emitir marcadores de posicion (IDs 14 a 536); hay que suprimirlos explicitamente en `generate` si no se desean.
- El checkpoint se distribuye ya cuantizado a 4 bits, lo que limita la precision y puede afectar a la calidad frente a una version en punto flotante.
- El codigo personalizado (`custom_code`) obliga a usar `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- La licencia CC0 1.0 no impone restricciones de uso comercial, pero se ofrece sin garantia alguna.
- No hay benchmarks publicados del modelo base; el rendimiento medido corresponde al modelo de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rexmhall09/kenchi2-base
- Modelo de chat derivado: https://huggingface.co/rexmhall09/kenchi2
- Codigo: https://github.com/rexmhall09/kenchi2
- Coleccion Common Pile v0.1: https://huggingface.co/collections/common-pile
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
