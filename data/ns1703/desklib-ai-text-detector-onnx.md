# ns1703/desklib-ai-text-detector-onnx

## Resumen

`ns1703/desklib-ai-text-detector-onnx` es un export en formato ONNX con cuantización int8 del modelo `desklib/ai-text-detector-v1.01`, un clasificador binario de texto disenado para detectar si un fragmento ha sido generado por inteligencia artificial. Lo publica el usuario `ns1703` como artefacto derivado, sin cambios en los pesos originales, con el objetivo de ejecutarlo directamente en el navegador mediante `onnxruntime-web` y `transformers.js`.

El modelo resuelve una tarea concreta de clasificacion de secuencia: recibe `input_ids` y `attention_mask` (int64) y devuelve un tensor `logits` de forma `[batch, 1]`, al que se aplica una sigmoide para obtener la probabilidad de que el texto sea generado por IA. Su relevancia practica radica en que permite desplegar deteccion de texto IA en cliente (sin backend) con un unico fichero de 0,9 GB de repositorio y licencia MIT.

No se dispone de datos sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada; el autor solo documenta el proceso de exportacion y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de secuencia transformer; arquitectura concreta no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base `desklib/ai-text-detector-v1.01`. Por la firma de entradas y salidas (entradas `input_ids` y `attention_mask` en int64, salida `logits` de forma `[batch, 1]` con sigmoide posterior) se trata de un clasificador binario de secuencia compatible con la libreria `transformers`, exportado a ONNX. El autor indica explicitamente que los pesos son los del modelo original sin modificar, solo convertidos a ONNX y cuantizados a 8 bits, por lo que las salidas presentan pequenas desviaciones respecto al original.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de ajuste (RLHF, DPO) ni innovaciones tecnicas. Tampoco se especifica el metodo exacto de cuantizacion (por ejemplo, QDQ estatico o dynamic quantization) ni el conjunto de calibracion empleado.

## Capacidades

- Clasificacion binaria de texto: deteccion de contenido generado por IA frente a contenido humano.
- Salida probabilistica: la sigmoide sobre `logits` proporciona una probabilidad interpretable de texto IA.
- Ejecucion en navegador: disenado para `onnxruntime-web` y `transformers.js` sin backend.
- Inferencia sobre lotes: la salida tiene forma `[batch, 1]`, por lo que admite procesamiento por lotes.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.
- No se documenta soporte multilingue ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de contenido en plataformas: filtrar automaticamente publicaciones o comentarios sospechosos de ser generados por IA antes de su publicacion, usando la probabilidad de salida con un umbral configurable.
- Verificacion en formularios y encuestas: marcar respuestas abiertas que probablemente hayan sido producidas por un modelo generativo, para revisarlas manualmente o excluirlas de analisis estadisticos.
- Deteccion en cliente sin backend: integrar el modelo en una extension de navegador o en una aplicacion web con `transformers.js`, de modo que el texto del usuario no salga del dispositivo y se preserve la privacidad.
- Revision academica preliminar: aplicar un primer filtro sobre entregas o articulos para priorizar la revision humana de los casos con mayor probabilidad de texto IA.
- Analisis de corpus y datasets: etiquetar grandes colecciones de textos antes de entrenar otros modelos, para separar muestras humanas de muestras sinteticas y evitar contaminacion del dataset.
- Monitorizacion de foros y redes sociales: procesar en lote comentarios y publicaciones para estimar la proporcion de contenido generado por IA en una comunidad a lo largo del tiempo.
- Control de calidad en generacion de contenido: verificar que textos etiquetados como humanos en un flujo editorial no hayan sido generados por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta porque no se documenta el numero de parametros. El repositorio ocupa 0,9 GB y el fichero cuantizado int8 es el artefacto de inferencia; el consumo de memoria en runtime sera del orden del tamano del fichero mas las activaciones.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion en CPU via WebAssembly (navegador) y para ONNX Runtime en CPU; no requiere GPU dedicada.
- GPU de consumo: irrelevante para el caso de uso previsto; puede ejecutarse en CPU de portatil y en navegador.
- Opciones de despliegue: `onnxruntime-web` y `transformers.js` en navegador; ONNX Runtime en Python, C++, Java o Node.js; conversiones adicionales a otros runtimes no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ns1703/desklib-ai-text-detector-onnx` | no disponible | no disponible | Deteccion de texto IA | MIT | ONNX int8, navegador |
| `desklib/ai-text-detector-v1.01` | no disponible | no disponible | Deteccion de texto IA | MIT (segun el derivado) | Pesos originales en Hugging Face |
| Otros detectores de texto IA | no disponible | no disponible | Deteccion de texto IA | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de especificaciones de alternativas en la informacion proporcionada. La diferencia principal frente al original es el formato: ONNX int8 para navegador frente a pesos originales, con pequenas desviaciones numericas introducidas por la cuantizacion.

## Limitaciones y advertencias

- La cuantizacion int8 introduce desviaciones en las salidas respecto al modelo original, segun advierte el propio autor.
- No se documenta la arquitectura, el tamano ni el contexto maximo, lo que dificulta estimar el rendimiento y los requisitos de memoria.
- No se documentan idiomas soportados; el comportamiento en castellano o en textos multilingues es desconocido.
- Los detectores de texto IA presentan falsos positivos y falsos negativos, especialmente con textos editados, traducidos o generados por modelos no vistos en entrenamiento.
- No se documenta el dataset de entrenamiento ni el conjunto de evaluacion, por lo que no hay garantias de generalizacion.
- El modelo es un clasificador: no genera texto ni admite instrucciones; cualquier uso fuera de la clasificacion binaria requiere otro artefacto.
- La licencia MIT permite uso comercial, pero los derechos del modelo original corresponden a sus autores; conviene revisar la model card de `desklib/ai-text-detector-v1.01` antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ns1703/desklib-ai-text-detector-onnx
- Modelo base: https://huggingface.co/desklib/ai-text-detector-v1.01
- Demo (Space): https://huggingface.co/spaces/ns1703/ki-detektor
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Transformers.js: https://huggingface.co/docs/transformers.js
