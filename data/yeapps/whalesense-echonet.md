# yeapps/WhaleSense-EchoNet

## Resumen

WhaleSense-EchoNet es un componente experimental de deteccion de ecos perteneciente a WhaleSense, una aplicacion de mapeo acustico. El modelo lo desarrolla el usuario yeapps y se publica en Hugging Face como un preview que documenta la integracion existente en Android y proporciona un ejemplo de inferencia local con ONNX Runtime. No es un modelo de lenguaje ni un sistema de reconstruccion de espacios, clasificacion de objetos, reconocimiento de voz o identificacion de aves: su unica funcion declarada es producir una puntuacion de eco por cada bin de entrada.

La relevancia de esta publicacion es limitada y hay que enmarcarla con precision: se trata de un repositorio de documentacion y andamiaje tecnico, no de un modelo entrenado distribuido. El autor indica explicitamente que los pesos y las mediciones de evaluacion no se incluyen en esta version. Lo que si se publica es el contrato de interfaz (tensor float32 llamado `env` con forma `[1, 1, N]`), la logica de preprocesado (normalizacion de la envolvente de correlacion respecto al pico del camino directo) y un script de inferencia que falla de forma controlada si no se le proporciona un fichero ONNX.

El contexto tecnico declarado es una senal de audio muestreada a 48.000 Hz con una ventana de correlacion de 780 bins, alineada respecto al camino directo detectado. La salida son puntuaciones de eco cuya calibracion no se ha establecido. No se aportan parametros, arquitectura, datos de entrenamiento ni resultados de rendimiento, por lo que cualquier evaluacion cuantitativa del modelo es, a dia de hoy, imposible con la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 780 bins (configuracion actual) |
| Tipos de cuantizacion | no disponible; la interfaz declara entrada float32 |
| Idiomas soportados | en (metadato de la model card) |
| Licencia | no disponible (no se ha seleccionado licencia de redistribucion) |
| Formato de pesos | ONNX (runtime); pesos no incluidos en esta version |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del modelo. La model card indica que la composicion de los datos de entrenamiento, los detalles de arquitectura, los ajustes de entrenamiento, los permisos del dataset y la procedencia de los checkpoints no han sido verificados de forma independiente para este preview, y que esos detalles deben documentarse antes de una liberacion de pesos. No hay informacion sobre numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

Lo que si se especifica es el contrato de preprocesado y la interfaz de inferencia. La entrada es una ventana de envolvente de correlacion no negativa, alineada respecto al camino directo detectado, junto con la magnitud del pico de ese camino directo. Para un valor de envolvente `e` y un pico directo positivo `d`, la aplicacion calcula `x = (log10(e / d + 0.0001) + 4) / 4`. Un pico directo invalido o no positivo genera una entrada de ceros; los valores de envolvente invalidos o negativos se convierten en cero; los valores superiores a uno se conservan para no alterar la transformacion de la aplicacion. Los calculos usan float32 con aritmetica intermedia en float64. La salida se lee como una puntuacion de eco por bin de entrada, sin umbral de deteccion impuesto por el ejemplo.

## Capacidades

- Deteccion de ecos sobre ventanas de envolvente de correlacion preprocesadas: produce una puntuacion de eco por bin de entrada.
- Inferencia local mediante ONNX Runtime a partir de un fichero de modelo proporcionado por el usuario.
- Validacion de la longitud y los valores de salida en el script de ejemplo.
- Autotest de preprocesado (`python inference.py --self-test`), que no ejecuta inferencia ni reporta metricas de precision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No incorpora vision, audio de entrada directa (no procesa PCM crudo, espectrogramas ni WAV) ni modo de razonamiento.
- No realiza clasificacion de objetos, reconstruccion de salas, reconocimiento de voz ni identificacion de aves, segun declara el autor.

## Casos de uso

- Documentacion de integracion en Android: el repositorio sirve como referencia del contrato de entrada (`env`, forma `[1, 1, N]`, float32) y de la logica de preprocesado para equipos que ya trabajan con la aplicacion WhaleSense.
- Andamiaje de pipelines de inferencia ONNX: el ejemplo permite validar el flujo de carga de modelo, normalizacion de entrada y escritura de salida antes de disponer de pesos, usando datos de adquisicion privados.
- Pruebas de contrato de interfaz en CI: el autotest de preprocesado y la validacion de longitud de salida pueden integrarse en un pipeline para detectar regresiones en la transformacion logaritmica de la envolvente.
- Desarrollo de la captura de audio y extraccion de la envolvente de correlacion: el repositorio delimita explicitamente que esa parte queda fuera del modelo, lo que sirve como especificacion para quien implemente la adquisicion.
- Investigacion sobre sensing acustico experimental: como punto de partida reproducible para quien quiera replicar el preprocesado descrito y comparar con sus propias mediciones una vez existan pesos.
- Revision de seguridad y gobernanza de datos: la checklist de `PUBLISH.md` y la exclusion de binarios, grabaciones, mediciones y credenciales en `.gitignore` sirven como plantilla para publicaciones de preview con datos sensibles.

En ningun caso estos casos de uso implican navegacion, asistencia a la accesibilidad o evitacion de colisiones, que el autor excluye expresamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara que no se reclaman resultados de benchmark, precision de distancia, recall de deteccion, latencia ni rango operativo soportado, y el `model-index` esta vacio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no publicarse pesos ni arquitectura no puede estimarse.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime en local, segun el ejemplo de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de componente.
- Latencia y throughput: no disponibles; el autor no reclama mediciones de latencia.
- Requisitos de software del ejemplo: Python 3.10 o superior en un entorno virtual, con las dependencias de `requirements.txt`.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables y no se dispone de datos de arquitectura, parametros ni rendimiento que permitan establecer una comparacion con alternativas de la misma categoria. El autor aclara ademas que no reclama afiliacion con otros proyectos que usen el nombre EchoNet.

## Limitaciones y advertencias

- Preview sin pesos: no se distribuyen pesos, grabaciones, paseos guardados, mediciones de evaluacion, identificadores personales ni material de firma.
- Calibracion no establecida: la integracion describe las salidas como probabilidades, pero su calibracion no se ha verificado.
- Ambiguedad de la salida: las puntuaciones de eco por si solas no establecen la direccion, la identidad ni una ruta segura de un obstaculo.
- Conversion a distancia no valida: no debe convertirse un bin de salida en metros sin coincidir con la configuracion de adquisicion y decodificacion; la aplicacion aplica desplazamientos de ventana y correccion de retardo al decodificar rangos.
- Multipath: las reflexiones pueden generar picos enganosos.
- Falsos negativos: una deteccion ausente no implica espacio libre.
- Dependencia del hardware y del entorno: el rendimiento dependera del hardware de audio, la alineacion del camino directo, las reflexiones, el ruido, el movimiento del dispositivo y el preprocesado.
- Uso safety-critical no validado: no esta validado para navegacion, asistencia a la accesibilidad, evitacion de colisiones ni otras decisiones criticas de seguridad.
- Licencia sin seleccionar: no se reclama licencia open source ni open weights; antes de distribuir pesos debe confirmarse la titularidad del modelo y de los datos de entrenamiento y anadirse una licencia y metadatos adecuados.
- Procedencia no verificada: la composicion del dataset, los ajustes de entrenamiento y la procedencia de los checkpoints no han sido verificados de forma independiente.
- Idiomas: el unico idioma declarado en los metadatos es el ingles, si bien el modelo no procesa texto.
- Trabajo futuro, no capacidades actuales: pesos revisados con checksum, firmas verificadas, documentacion de entrenamiento, procedimientos de evaluacion reproducibles y resultados medidos estan planificados, no completados.

## Enlaces

- Hugging Face: https://huggingface.co/yeapps/WhaleSense-EchoNet
