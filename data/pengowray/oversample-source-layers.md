# pengowray/oversample-source-layers

## Resumen

Oversample source layers (v1) es un modelo ONNX de 11,2 millones de pesos desarrollado por pengowray como componente del modo "Source layers (beta)" de Oversample, una aplicacion de analisis de sonidos de murcielagos y fauna silvestre. El modelo no es un modelo de lenguaje: recibe muestras de audio en bruto y devuelve mapas de brillo que representan capas graficas para superponer sobre un espectrograma (lineas tonales, transitorios y eco), ademas de una estimacion de la proporcion de energia directa, ruido, transitoria y de eco.

La relevancia de esta ficha es limitada para el publico habitual de evaluacion de LLM: se trata de un modelo de vision por computador aplicado a audio (analisis de escenas acusticas) empaquetado en ONNX opset 17, disenado para ejecutarse en el navegador mediante onnxruntime-web. No dispone de pipeline declarado en Hugging Face, no tiene descargas ni likes y su model card no documenta benchmarks cuantitativos.

El modelo se entrena exclusivamente con escenas sinteticas (tonos, barridos, clics y ruido) convolucionadas con respuestas al impulso medidas en espacios reales, sin grabaciones de animales. Es, por tanto, una herramienta de preprocesado y visualizacion para bioacustica, no un modelo generativo ni un sistema de clasificacion de especies.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (no especificada en detalle) con filtros de espectrograma fijos integrados en el grafo; ONNX opset 17 |
| Parametros totales | 11,2 millones de pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 49.152 muestras (384 columnas x 128 muestras), con 64 columnas de contexto a cada lado |
| Tipos de cuantizacion | no disponible (pesos en el fichero ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT o Apache 2.0, a eleccion del usuario |
| Formato de pesos | ONNX (`oversample-source-layers-v1.onnx`, 55.378.485 bytes) |
| Entrada | `audio`: float32 (1, 49152) |
| Salidas | `layers`: uint8 (3, 1024, 384); `shares`: uint8 (4, 256, 384) |
| Frecuencia de muestreo | la propia de la grabacion (los filtros de espectrograma son fijos respecto a la tasa de entrada) |
| Hash | sha256 `fe3e23eedabf1d9c50be05cf2d93acd92c30de1348c6c6e6f690117838d2d212` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card no describe la topologia interna mas alla de indicar que las caracteristicas de espectrograma estan integradas en el fichero como filtros fijos, de modo que la entrada es audio PCM en bruto y no un espectrograma precalculado. La salida `layers` tiene resolucion (3, 1024, 384): tres canales de brillo (lineas, transitorios, eco) sobre 1024 bins de frecuencia y 384 columnas temporales, donde la fila r corresponde a la frecuencia r/1024 de la mitad de la tasa de muestreo. La salida `shares` reduce la resolucion frecuencial a 256 bins y reparte la energia entre cuatro clases: directo, ruido, transitorio y eco.

El entrenamiento se realizo exclusivamente con escenas sinteticas: tonos, barridos, clics y ruido generados por ordenador, reproducidos a traves de salas simuladas y de respuestas al impulso medidas en lugares reales. Las respuestas al impulso proceden de OpenAIR (13 espacios, CC BY 4.0), BUT Speech@FIT Reverb Database (solo RIR, CC BY 4.0), Aachen Impulse Response Database 1.4 (MIT), Canyon Soundings de Cthonophonic (CC0), Butternut Lodge (Freesound pack 35821, CC0) y 20 respuestas al impulso adicionales de Freesound (CC0). No se usaron grabaciones de animales en el entrenamiento, lo que constituye una decision de diseno deliberada para evitar dependencia de datasets bioacusticos etiquetados.

No se documenta el numero de tokens ni de ejemplos de entrenamiento, ni el uso de RLHF, DPO u otras tecnicas de alineacion (no aplicables a este tipo de modelo).

## Capacidades

- Separacion de capas visuales sobre espectrograma: genera tres mapas de brillo (lineas tonales, transitorios o clics, y eco) para superponer sobre la representacion tiempo-frecuencia.
- Estimacion de proporciones de energia: reparte el sonido entre componente directa, ruido, transitorio y eco en una rejilla de 256 x 384.
- Procesamiento de audio en bruto: incorpora los filtros de espectrograma en el propio grafo ONNX, sin necesidad de preprocesado externo.
- Ejecucion en navegador: compatible con onnxruntime-web, lo que permite inferencia local en el cliente.
- Contexto temporal: la ventana de entrada incluye 64 columnas de contexto a cada lado de las 256 columnas de interes, lo que mitiga artefactos de borde.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No realiza clasificacion de especies ni deteccion semantica de eventos; solo descompone la senal en capas y proporciones.

## Casos de uso

- Visualizacion de grabaciones de murcielagos en Oversample: el modelo alimenta la capa "Source layers (beta)" de la aplicacion, superponiendo lineas y clics sobre el espectrograma para que el analista distinga llamadas tonales de chasquidos de ecolocalizacion.
- Analisis de eco y reverberacion en campo: la salida `shares` permite estimar que fraccion de la energia recibida es eco, util para evaluar la calidad de una grabacion en entornos con rebotes (cuevas, tuneles, bosques densos).
- Preprocesado para pipelines de bioacustica: las capas generadas pueden usarse como caracteristicas intermedias o como mascaras para separar transitorios del ruido de fondo antes de un clasificador de especies.
- Herramientas web de analisis de sonido sin servidor: al ejecutarse con onnxruntime-web, permite desplegar analisis de espectrograma directamente en el navegador del usuario, sin enviar audio a un backend.
- Investigacion en acustica de espacios: las respuestas al impulso medidas usadas en entrenamiento hacen que el modelo sea sensible a la firma de salas reales, lo que puede aprovecharse para estudiar reverberacion en grabaciones pasivas.
- Educacion y divulgacion: la superposicion de capas facilita explicar visualmente la diferencia entre sonido directo, ruido, transitorios y eco en grabaciones de fauna.
- Prototipado rapido en bioacustica: al ser un ONNX pequeno (55 MB) con licencia permisiva, se puede integrar en prototipos de investigacion sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el modelo se evaluo sobre escenas sinteticas y se reviso visualmente con grabaciones reales de murcielagos, aves e insectos, sin cifras cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 11,2 millones de pesos y fichero de 55 MB, la huella de memoria es muy reducida (del orden de decenas de MB en float32, menos aun si se cuantiza).
- GPU recomendadas: no se documentan; por tamano, cualquier GPU consumer moderna es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU y en el navegador.
- Opciones de despliegue: onnxruntime-web (caso de uso documentado), ONNX Runtime nativo, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (descomposicion de capas de espectrograma para bioacustica). Se trata de un modelo de nicho sin alternativas documentadas en la fuente.

## Limitaciones y advertencias

- Estado beta: el autor lo marca explicitamente como version beta, evaluada solo sobre escenas sinteticas y con revision visual subjetiva en grabaciones reales.
- Entrenamiento sin datos reales de animales: el modelo puede comportarse de forma inesperada ante vocalizaciones que no se parezcan a las escenas sinteticas usadas en entrenamiento.
- Limitacion de banda en parte del dataset: las respuestas al impulso del conjunto BUT estan muestreadas a 16 kHz, por lo que esas salas no aportan informacion por encima de 8 kHz.
- Sin benchmarks cuantitativos: no hay metricas publicadas que permitan estimar la precision de las capas o de las proporciones estimadas.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.
- Licencia permisiva (MIT o Apache 2.0) que permite uso comercial, pero el modelo depende de respuestas al impulso de terceros con licencias CC BY 4.0, MIT y CC0; las respuestas al impulso no forman parte del fichero, aunque conviene revisar las atribuciones si se redistribuye.
- Riesgo de alucinacion en sentido figurado: al ser un modelo de regresion visual, puede generar capas espurias en grabaciones con ruido o interferencias no representadas en el entrenamiento sintetico.
- Sin soporte declarado de idiomas ni de texto: la fila de idiomas no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pengowray/oversample-source-layers
- Aplicacion Oversample: https://app.oversample.com
- Codigo fuente de Oversample: https://github.com/pengowray/oversample
- Licencia MIT del modelo: https://huggingface.co/pengowray/oversample-source-layers/blob/main/LICENSE-MIT
- OpenAIR (Open Acoustic Impulse Response Library, University of York): https://www.openairlib.net
- BUT Speech@FIT Reverb Database: https://speech.fit.vut.cz/software/but-speech-fit-reverb-database
- Referencia BUT (Szöke et al., IEEE JSTSP, 2019): https://doi.org/10.1109/JSTSP.2019.2917582
- Aachen Impulse Response Database (AIR): no disponible enlace directo en la informacion proporcionada
- Canyon Soundings de Cthonophonic (Freesound): no disponible enlace directo en la informacion proporcionada
- Butternut Lodge, Freesound pack 35821: no disponible enlace directo en la informacion proporcionada
