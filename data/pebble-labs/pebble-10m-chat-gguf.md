# pebble-labs/Pebble-10M-Chat-GGUF

## Resumen

Pebble-10M-Chat-GGUF es una cuantizacion en formato GGUF del modelo Pebble-10M-Chat, desarrollado originalmente por bascilly AI y redistribuido por el usuario pebble-labs. Se trata de un modelo de lenguaje de escala muy reducida, con aproximadamente 11,07 millones de parametros totales, lo que lo situa varios ordenes de magnitud por debajo de los modelos conversacionales habituales. Su interes no reside en la capacidad bruta, sino en su utilidad como pieza minima para experimentacion, pruebas de pipelines de inferencia y despliegue en entornos con recursos extremadamente limitados.

La informacion publica disponible es muy escasa: la model card se limita a una linea de atribucion a bascilly AI y a la etiqueta "mamba2", que sugiere una arquitectura basada en space-state models en lugar de atencion transformer clasica. No se documentan datos de entrenamiento, idiomas soportados ni resultados de evaluacion.

Por su tamano, el modelo es relevante principalmente como banco de pruebas: permite validar flujos de cuantizacion, integracion con runners GGUF y despliegues en CPU o dispositivos embebidos sin coste de GPU. No debe considerarse un modelo apto para tareas de produccion con requisitos de calidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (space-state model), segun etiquetas del autor; no confirmado en detalle |
| Parametros totales | 11.068.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | bascilly-ai/Pebble-10M-Chat-GGUF |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La unica referencia arquitectonica es la etiqueta "mamba2" incluida por el autor, lo que apunta a una familia de modelos de espacio de estados (SSM) con seleccion de estado estructurada, alternativa a la atencion cuadratica de los transformers. No obstante, la model card no aporta confirmacion tecnica, ni detalla el numero de capas, dimension del estado oculto ni el mecanismo exacto de mezcla.

No se dispone de informacion sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de lo implicito en la arquitectura SSM.

## Capacidades

- Generacion de texto conversacional basica, segun el sufijo "Chat" del nombre.
- Razonamiento y matematicas: sin evidencia publicada; la escala de parametros hace improbable un rendimiento util.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Pruebas de integracion de runners GGUF: sirve para validar que llama.cpp, Ollama u otros motores cargan correctamente un GGUF de muy bajo peso antes de pasar a modelos mayores.
- Benchmarking de infraestructura: util para medir latencia y consumo de memoria de un pipeline de inferencia sin que el coste computacional del modelo enmascare los cuellos de botella del sistema.
- Desarrollo de aplicaciones en dispositivos embebidos: con unos 11 millones de parametros, el modelo puede ejecutarse en CPU o en hardware con memoria muy limitada, lo que permite prototipar interfaces conversacionales minimas.
- Educacion y divulgacion: adecuado para demostrar el ciclo completo de cuantizacion, publicacion en Hugging Face y consumo via API sin requerir GPU.
- Pruebas de regresion en CI: al ser un modelo diminuto, se puede incluir en suites de integracion continua para verificar que los cambios en el codigo de inferencia no rompen la carga de pesos.
- Experimentacion con arquitecturas SSM: dado el tag mamba2, permite explorar el comportamiento de este tipo de modelos en tareas triviales y comparar su dinamica frente a transformers pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantizacion GGUF habitual, dado el tamano de 11 millones de parametros (el repositorio figura como 0.0 GB).
- GPU recomendadas: no requiere GPU; puede ejecutarse integramente en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna, y en dispositivos de memoria reducida.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los endpoints estan marcados como compatibles segun las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma familia o escala en la documentacion proporcionada. Por tamano, los modelos conversacionales habituales superan los miles de millones de parametros y no resultan comparables directamente; no disponible.

## Limitaciones y advertencias

- Escala muy reducida: con 11 millones de parametros, la calidad conversacional y la coherencia en respuestas largas seran muy limitadas.
- Sesgos conocidos: no documentados; al no conocerse el corpus de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: elevado en cualquier tarea que requiera conocimiento factual, dada la capacidad limitada del modelo.
- Contexto e idiomas: sin datos publicados; no se puede garantizar soporte multilingue ni una ventana de contexto util.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo base y su procedencia deben verificarse antes de redistribuir.
- Model card practicamente vacia: no hay garantias del autor sobre el comportamiento, los datos de entrenamiento ni la idoneidad para produccion.
- Repositorio sin descargas ni likes en el momento de la consulta: senal de que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pebble-labs/Pebble-10M-Chat-GGUF
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-GGUF
