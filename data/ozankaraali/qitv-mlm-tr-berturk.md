# ozankaraali/qitv-mlm-tr-berturk

## Resumen

QiTV Turkish spelling model es un export en ONNX de 8 bits del modelo BERTurk (`dbmdz/bert-base-turkish-cased`), desarrollado por el equipo de MDZ Digital Library en la Biblioteca Estatal de Baviera y empaquetado por el usuario ozankaraali para su uso dentro de la aplicacion QiTV. No es un modelo entrenado desde cero: se trata de una conversión del checkpoint original de BERTurk (revision `b6e1de16c983e0f2c70664591ea3f22810072608`) a un grafo ONNX con cuantizacion dinamica de 8 bits, manteniendo la cabeza de masked language modeling (MLM).

El proposito concreto del artefacto es resolver un problema de posprocesado en transcripcion de voz en turco: determinar si una secuencia como "muhtaçta" se pronuncio como una sola palabra o como "muhtaç da" (palabra mas particula). Para ello, el grafo puntua la verosimilitud de cada pieza en contexto mediante pseudo-log-likelihood y QiTV compara la hipotesis escrita frente a la separada. Es, por tanto, un modelo auxiliar de correccion ortografica y desambiguacion morfologica, no un modelo generativo de proposito general.

Su interes tecnico esta en el empaquetado: un BERT base turco en 136 MB con pesos en 8 bits, vocabulario WordPiece de 32.000 piezas y una lista auxiliar de 8.266 formas verbales turcas que terminan en locativo y nunca deben dividirse. La licencia MIT y el formato ONNX lo hacen directamente desplegable en entornos de inferencia ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base) con cabeza de masked language modeling |
| Parametros totales | no disponible (BERTurk base, aproximadamente 110 M segun la arquitectura, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERTurk base admite 512 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | int8 dinamica (onnxruntime dynamic quantization, unsigned) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, 136 MB); vocabulario en `vocab.txt` |
| Tamano del repo | 0,1 GB |
| Vocabulario | 32.000 piezas WordPiece, cased |
| Entradas del grafo | `input_ids` [n, length] int64, `positions` [n] int64, `targets` [n] int64 |
| Salida del grafo | `logp` [n] float32 (log-probabilidad de la pieza objetivo en su posicion) |

## Arquitectura y entrenamiento

El modelo subyacente es BERTurk en su variante base cased, un transformer encoder bidireccional preentrenado con objetivo de masked language modeling sobre texto turco. La model card indica explicitamente que QiTV no entrena nada: se limita a exportar el checkpoint `dbmdz/bert-base-turkish-cased` en la revision `b6e1de16c983e0f2c70664591ea3f22810072608`. Los detalles de corpus, numero de tokens y composicion del dataset de entrenamiento no se recogen en la informacion disponible y remiten a la model card original de BERTurk.

La innovacion del artefacto es el formato de exportacion. El grafo ONNX recibe `n` copias de las piezas de una linea, cada una con una posicion enmascarada (`input_ids` y `positions`), junto con la pieza que ocupaba esa posicion (`targets`), y devuelve la log-probabilidad de esa pieza en ese lugar (`logp`). Sumando `logp` sobre todas las posiciones de una linea se obtiene su pseudo-log-likelihood, que QiTV emplea para comparar la hipotesis con la particula "de/da" unida frente a la separada. Los pesos se cuantizan a 8 bits con cuantizacion dinamica de onnxruntime (unsigned), lo que reduce el modelo a 136 MB.

El paquete incluye ademas `keep.txt`, con 8.266 formas verbales turcas terminadas en locativo que nunca deben dividirse (por ejemplo "evde", "üzerinde"), contadas sobre el texto turco de OPUS OpenSubtitles v2024. Este fichero no contiene texto de subtitulos, solo formas lexicas.

## Capacidades

- Puntuacion de verosimilitud de piezas en contexto mediante masked language modeling (salida `logp`).
- Calculo de pseudo-log-likelihood de una linea completa sumando las log-probabilidades de sus posiciones.
- Desambiguacion de la particula "de/da" en turco: decidir si se pronuncio como sufijo locativo unido a la palabra o como palabra independiente.
- Correccion ortografica asistida en turco en el contexto de transcripcion de voz.
- Uso de una lista de 8.266 formas verbales con locativo para evitar divisiones incorrectas.
- Inferencia en ONNX Runtime con cuantizacion int8.
- No soporta generacion de texto libre, tool calling, razonamiento multi-paso, vision ni audio: es un encoder MLM, no un modelo conversacional.

## Casos de uso

- Posprocesado de transcripciones de voz en turco: el modelo puntua cada linea transcrita y permite decidir si "muhtaçta" debe reescribirse como "muhtaç da", mejorando la calidad del subtitulado automatico alli donde el reconocedor de voz no distingue la frontera de palabra.
- Correccion ortografica en pipelines de subtitulos: integrado como paso posterior al ASR, compara la hipotesis original con la version con la particula separada y elige la de mayor pseudo-log-likelihood, sin necesidad de un modelo generativo pesado.
- Control de calidad de corpus turcos: la puntuacion de verosimilitud por linea sirve para detectar segmentaciones anomalas en textos ya digitalizados antes de usarlos en entrenamiento.
- Filtrado de datos para entrenamiento: descartar o marcar lineas con baja pseudo-log-likelihood como posibles errores de tokenizacion o de transcripcion.
- Desambiguacion morfologica en herramientas de edicion: asistir a un corrector ortografico turco en la decision entre sufijo locativo y particula independiente, usando `keep.txt` como lista blanca.
- Despliegue en dispositivos con recursos limitados: al ocupar 136 MB en int8 y ejecutarse en ONNX Runtime, encaja en aplicaciones de escritorio o moviles que necesiten correccion turca sin GPU.
- Servicio auxiliar en un backend de subtitulado: ejecutarse como microservicio junto al modelo de voz, ya que el coste de inferencia de un BERT base cuantizado es bajo frente a un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de la tarea de desambiguacion de "de/da"; solo remite a `services/captions/de_da.py` del repositorio de QiTV para la descripcion de la regla y lo medido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero ONNX pesa 136 MB y un BERT base en int8 requiere poca memoria adicional para activaciones.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) acelera la inferencia, pero el modelo esta pensado para CPU.
- Cabe en cualquier GPU consumer y en CPU de portatil; tambien en entornos edge.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no se distribuyen pesos en safetensors, GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de encoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| ozankaraali/qitv-mlm-tr-berturk | BERT base (aprox. 110 M, no confirmado) | no disponible | MLM turco + desambiguacion de "de/da" | MIT | ONNX int8 |
| dbmdz/bert-base-turkish-cased | BERT base | 512 tokens (segun arquitectura, no confirmado) | MLM turco general | MIT | safetensors / PyTorch |
| dbmdz/bert-base-turkish-uncased | BERT base | 512 tokens (segun arquitectura, no confirmado) | MLM turco general | MIT | safetensors / PyTorch |

La comparativa se limita al modelo original y su variante uncased, ya que no se dispone de informacion sobre otros modelos especializados en la misma tarea de desambiguacion de particulas turcas. Frente a BERTurk original, este artefacto anade la cuantizacion int8, el grafo ONNX con entradas `positions` y `targets`, y la lista `keep.txt`; el resto de capacidades son las del checkpoint base.

## Limitaciones y advertencias

- Modelo especializado: solo realiza masked language modeling y puntuacion de verosimilitud; no genera texto, no razona y no soporta tool calling ni agentes.
- Entrenado y evaluado unicamente en turco; no debe usarse con otros idiomas.
- La cuantizacion dinamica int8 puede degradar ligeramente la calidad de las log-probabilidades frente al checkpoint en punto flotante; no se han publicado mediciones de esa perdida.
- Riesgo de sesgo heredado del corpus de entrenamiento de BERTurk (no detallado en la informacion disponible).
- La lista `keep.txt` se calculo sobre OPUS OpenSubtitles v2024, por lo que su cobertura refleja el registro de subtitulos y puede no cubrir formas de otros dominios.
- La decision de "de/da" depende de un umbral de comparacion de pseudo-log-likelihood definido en el codigo de QiTV; no se documenta en la model card el criterio exacto ni su tasa de error.
- Licencia MIT: permite uso comercial y modificacion, pero se debe conservar el aviso de copyright de BERTurk y de los autores originales.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos; conviene verificar la revision del checkpoint base antes de reproducir el export.
- No hay garantia de mantenimiento: cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ozankaraali/qitv-mlm-tr-berturk
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Repositorio de QiTV: https://github.com/ozankaraali/QiTV
- Sitio de QiTV: https://qitv.app
- Script de exportacion: `scripts/export_tr_spelling.py` en el repositorio de QiTV
- Logica de la regla "de/da": `services/captions/de_da.py` en el repositorio de QiTV
- OPUS OpenSubtitles: http://www.opensubtitles.org/
- Paper de OpenSubtitles2016 (Lison y Tiedemann, LREC 2016): referencia citada en la model card
