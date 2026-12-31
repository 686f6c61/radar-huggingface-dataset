# osmund-os/obuntu-screen-vision-v2

## Resumen

OSmund Screen Vision v2 es un paquete de dos modelos pequenos disenados para ejecutarse en CPU y analizar capturas de pantalla: un detector de controles de interfaz (Detector 0.2.0) y un lector de texto (OCR v2). Lo desarrolla OSmund (antes Obuntu) y forma parte de su stack de "computer use", orientado a automatizar la interaccion con entornos de escritorio sin enviar datos fuera del equipo. El problema que resuelve es localizar elementos de UI (botones, campos de texto, pestanas, enlaces, iconos) y extraer su texto con latencia muy baja en cualquier CPU, incluida hardware antiguo sin instrucciones VNNI.

El Detector 0.2.0 es un modelo de 6,2 MB en fp32 con arquitectura estilo CenterNet, ReLU y una cabeza compartida depthwise-separable que clasifica 10 tipos de elemento. El OCR v2 es una red CRNN con CTC de 1,44 M de parametros y 3,19 MB en int8 QDQ de 7 bits, lo que garantiza resultados identicos entre CPUs con y sin AVX-VNNI. Ambos se distribuyen en formato ONNX para onnxruntime.

Es relevante ahora porque la automatizacion de escritorio basada en agentes necesita percepcion visual barata y determinista; estos modelos ocupan menos de 10 MB en disco, procesan una pantalla en 73 ms con 4 hilos y un recorte OCR en 1,65-2,45 ms con un hilo. Su estado es experimental y su alcance queda limitado a capturas de escritorio en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: detector estilo CenterNet (ReLU, cabeza depthwise-separable compartida) y OCR CRNN + CTC |
| Parametros totales | OCR: 1,44 M; detector: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | Detector en fp32; OCR en int8 QDQ de 7 bits |
| Idiomas soportados | Ingles (incluye ingles britanico y letras acentuadas en el OCR) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime); JSON de metadatos asociados |

## Arquitectura y entrenamiento

El detector sigue un diseno tipo CenterNet con activaciones ReLU y una cabeza compartida de convoluciones depthwise-separable, que predice cajas y clases para 10 categorias de elementos de interfaz: button, text field, toggle, list item, tab, link, icon, text, image y other. El OCR es una CRNN con decodificacion CTC que reconoce ASCII imprimible, simbolos comunes, ingles britanico y caracteres acentuados. La cuantizacion a 7 bits en formato QDQ se eligio para evitar desbordamientos de int8 y mantener coincidencia exacta entre CPUs con AVX-VNNI y sin el (5.226 de 5.226 recortes identicos).

Los datos de entrenamiento proceden de capturas de escritorio en ingles: GroundCUA, OS-Atlas Linux, instantaneas de Ubuntu GNOME de serie y renders sinteticos de UI Linux. La evaluacion del detector se hizo sobre 1.322 pantallas retenidas (F1 0,8316; tipo correcto en el 71,2 % de las coincidencias). La del OCR, sobre 5.226 recortes de 1.302 pantallas no vistas, con un conjunto filtrado por acuerdo con un motor OCR maestro. No se informa de RLHF, DPO ni de numero total de tokens o imagenes de entrenamiento.

## Capacidades

- Deteccion de controles en capturas de pantalla en 10 clases de elementos de interfaz.
- Reconocimiento de texto en recortes de UI: ASCII imprimible, simbolos comunes, ingles britanico y letras acentuadas.
- Ejecucion 100 % local en CPU, sin dependencias de GPU ni envio de datos a la nube.
- Inferencia determinista entre arquitecturas x86 con y sin VNNI gracias a la cuantizacion de 7 bits.
- Integracion con el runtime de OSmund mediante `obuntu-model-fetch vision` y `obuntu-computer vision status`.
- No dispone de generacion de texto, razonamiento, tool calling, agentes, vision general ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Automatizacion de escritorio en agentes "computer use": el detector localiza botones y campos y el OCR lee sus etiquetas, de modo que un agente puede decidir clics y entradas de texto a partir de la captura sin salir del equipo.
- RPA ligera en entornos Ubuntu GNOME: localizar controles y extraer su texto a 73 ms por pantalla con 4 hilos permite bucles de interaccion casi en tiempo real en maquinas sin GPU.
- Extraccion de texto de interfaces en servidores sin acelerador: el OCR a 1,65-2,45 ms por recorte con un hilo hace viable procesar miles de recortes por minuto para auditar o indexar pantallas.
- Verificacion visual en pipelines de pruebas de UI: tras cada paso de un test de integracion se ejecuta el detector para comprobar que los botones esperados aparecen en pantalla.
- Accesibilidad y transcripcion de pantallas: leer etiquetas de controles y texto visible para generar descripciones o guias de uso de una aplicacion.
- Procesamiento de datos en equipos con requisitos de privacidad: al no salir nada del ordenador y ocupar menos de 10 MB, encaja en entornos con restricciones de red o de residencia de datos.
- Despliegue en hardware antiguo: la coincidencia exacta entre CPUs con y sin VNNI y la ausencia de int8 con desbordamiento permiten usarlo en flotas heterogeneas sin recalibrar.

## Benchmarks y rendimiento

| Metrica | Detector 0.2.0 | OCR v1 | OCR v2 (7-bit QDQ) |
|---|---|---|---|
| Exactitud retenida | F1 0,8316; tipo correcto 71,2 % (1.322 pantallas) | 88,88 % palabra / 2,12 % CER CI / 6,75 % CER CS | 90,16 % palabra / 1,71 % CER CI / 5,93 % CER CS |
| Conjunto | 1.322 pantallas retenidas | 5.226 recortes, 1.302 pantallas no vistas | 5.226 recortes, 1.302 pantallas no vistas |
| Conjunto ruidoso completo | F1 0,7919 en 294 pantallas limpias | 64,0 % / 24,8 % CER (7.434 recortes) | 65,77 % / 24,3 % CER (7.434 recortes) |
| Sin VNNI | No aplica (fp32) | 88,44 % / 2,23 % / 6,95 % | 90,16 % / 1,71 % / 5,93 % |
| Tiempo CPU | 73 ms/pantalla (4 hilos) | No disponible | 1,65 ms/recorte (VNNI) / 2,45 ms (sin VNNI), 1 hilo |

Ganancias por categoria del OCR v2 frente a v1 con VNNI: multiword 82,15 % -> 85,14 % (+2,99 pts, n=1.440), punct 64,97 % -> 69,67 % (+4,70 pts, n=511), shortcut 55,56 % -> 66,67 % (+11,11 pts, n=27), numeric 98,00 % -> 100,00 % (+2,00 pts, n=50), word 96,28 % -> 96,32 % (n=3.013). La mejora global es significativa segun McNemar (p = 9,68e-5 con VNNI; p = 3,60e-7 sin VNNI). No se han publicado datos de MMLU, HumanEval, GSM8K ni de modelos de lenguaje, al no ser modelos de texto generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el paquete completo ocupa 6,2 MB (detector fp32) + 3,19 MB (OCR int8), menos de 10 MB en disco.
- GPU recomendadas: no aplica. Cualquier CPU x86 con onnxruntime, con o sin AVX-VNNI.
- Cabe en cualquier equipo, incluidos portatiles antiguos y mini-PC; no hay version GPU publicada.
- Despliegue: onnxruntime (unico backend documentado) con los binarios `obuntu-screen-det-v1.onnx` y `obuntu-ocr-rec-v1.onnx`; el runtime de OSmund los carga tras `obuntu-model-fetch vision`.
- Latencia: detector 73 ms por pantalla con 4 hilos; OCR 1,65 ms (VNNI) o 2,45 ms (sin VNNI) por recorte con 1 hilo; la velocidad en arm64 no esta medida.
- No se informa de throughput agregado ni de requisitos de memoria RAM mas alla de lo implicito en los modelos.

## Comparativa con modelos similares

No se han publicado benchmarks comparativos con modelos de la misma categoria en la informacion disponible. Cualquier referencia a alternativas (motores OCR como Tesseract o PaddleOCR, o detectores de UI como OmniParser) seria una comparacion no respaldada por los datos proporcionados.

## Limitaciones y advertencias

- Entrenado solo con capturas de escritorio en ingles (GroundCUA, OS-Atlas Linux, instantaneas Ubuntu GNOME y renders sinteticos Linux); no se garantiza el rendimiento en otros sistemas operativos, temas visuales ni idiomas.
- Estado experimental: la model card no garantiza estabilidad de API ni de los archivos entre versiones, aunque los nombres conservan el sufijo `-v1`.
- Riesgo de sobreajuste en la evaluacion: muchas pantallas retenidas del detector se parecen a pantallas publicas de entrenamiento; el F1 baja de 0,8316 a 0,7919 en las 294 pantallas limpias.
- El conjunto de 5.226 recortes del OCR conserva solo aquellos en los que un motor OCR maestro coincidia con la etiqueta, lo que introduce un sesgo favorable; en los 7.434 recortes de validacion con etiquetas ruidosas la exactitud cae al 65,77 % con 24,3 % de CER.
- Errores mas frecuentes del OCR: categorias como shortcuts (66,67 %) y puntuacion (69,67 %) siguen por debajo del 70 %, y numeros alcanzan el 100 % solo sobre 50 casos.
- No hay mecanismo de generacion ni de correccion contextual: la tasa de error del OCR se traslada directamente a las tareas de automatizacion.
- Licencia MIT, sin restriccion de uso comercial, pero sin garantias de soporte; el archivo `LICENSE-NOTES.txt` puede contener condiciones adicionales no detalladas en la model card.
- La velocidad en arm64 no esta medida; no hay datos de consumo de memoria ni de latencia en entornos virtualizados o compartidos.

## Enlaces

- Hugging Face: https://huggingface.co/osmund-os/obuntu-screen-vision-v2
- GitHub Release `model-vision-v2`: https://github.com/osmund-os/obuntu/releases/tag/model-vision-v2
- Sitio del proyecto OSmund: https://osmund.uk
- Archivo SHA-256 (`obuntu-model-vision-v2.tar.gz`): 78a3c3c5fb43b4572ea7f7dda06178a4320984fb12d3b6dda6bf4da99a1e5f1b
