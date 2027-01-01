# obuntu-os/obuntu-screen-vision-v2

## Resumen

OSmund Screen Vision v2 es un paquete de dos modelos pequenos orientados a CPU que detectan controles de interfaz en capturas de pantalla y leen su texto. Lo desarrolla el proyecto OSmund (anteriormente Obuntu) y se distribuye con nombres de fichero que conservan el sufijo `-v1` por compatibilidad con el runtime existente. El paquete incluye un detector CenterNet (6,2 MB, fp32) y un lector OCR basado en CRNN + CTC (3,19 MB, int8 de 7 bits).

El modelo resuelve un problema concreto de automatizacion de escritorio: localizar elementos interactivos (botones, campos de texto, pestanas, enlaces, iconos) y transcribir su contenido sin enviar capturas a servidores externos. Es relevante para pipelines de *computer-use* y agentes de escritorio que necesitan ejecutarse en equipos sin GPU, con latencias de decenas de milisegundos por pantalla y sin salida de datos del equipo. El estado del proyecto es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector CenterNet-style con ReLU y cabeza compartida depthwise-separable; lector OCR CRNN + CTC |
| Parametros totales | Detector: no disponible; OCR: 1,44 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision) |
| Tipos de cuantizacion | Detector en fp32; OCR en QDQ int8 de 7 bits |
| Idiomas soportados | Ingles (incluye simbolos y letras acentuadas) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecucion via onnxruntime) |

## Arquitectura y entrenamiento

El detector (`obuntu-screen-det-v1.onnx`, 6,2 MB, fp32) es un CenterNet-style con activaciones ReLU y una cabeza depthwise-separable compartida que clasifica cada elemento en una de diez categorias: button, text field, toggle, list item, tab, link, icon, text, image y other. El lector (`obuntu-ocr-rec-v1.onnx`, 3,19 MB) es una CRNN con decodificacion CTC de 1,44 M de parametros, cuantizada en int8 de 7 bits mediante QDQ. La cuantizacion de 7 bits se eligio para evitar desbordamientos int8 en CPUs sin AVX-VNNI: segun el autor, hay coincidencia exacta en 5.226 de 5.226 muestras entre CPUs con y sin VNNI.

El entrenamiento del detector se realizo con capturas de escritorio en ingles: GroundCUA, OS-Atlas Linux, instantaneas de Ubuntu GNOME y renders sinteticos de interfaz Linux. El OCR se evaluo sobre 5.226 recortes retenidos de 1.302 pantallas no vistas. No se documenta en la model card el volumen total de tokens ni el uso de RLHF/DPO (no aplica en modelos de vision de este tipo).

## Capacidades

- Deteccion de controles de interfaz en capturas: button, text field, toggle, list item, tab, link, icon, text, image y other.
- Reconocimiento de texto en recortes de interfaz: ASCII imprimible, simbolos comunes, ingles britanico y letras acentuadas.
- Procesamiento 100 % local sin salida de datos del equipo.
- Ejecucion en CPU mediante onnxruntime, con y sin AVX-VNNI.
- Integracion con el runtime de OSmund (`obuntu-model-fetch vision`, `obuntu-computer vision status`).

## Casos de uso

- Automatizacion de escritorio con agentes: el detector localiza botones y campos de texto en cada captura para que un agente genere acciones de clic o escritura; la latencia de 73 ms por pantalla en CPU permite bucles de control sin GPU.
- Testing de interfaces de escritorio: ejecutar una suite que capture pantallas y verifique la presencia y el texto de controles concretos usando el OCR (1,65-2,45 ms por recorte).
- Asistencia de accesibilidad: transcribir el texto de menus, dialogos y campos de formulario para lectores de pantalla o resaltado de elementos en tiempo real.
- Extraccion de datos de aplicaciones de escritorio legacy: leer valores de campos y etiquetas en formularios sin API para volcar datos a un fichero o base de datos.
- Indexacion de contenido visible: generar un indice buscable del texto de ventanas y dialogos para recuperar informacion mostrada previamente.
- Navegacion automatizada de aplicaciones sin acceso al arbol de accesibilidad: usar el detector como capa de vision cuando el sistema operativo no expone elementos UI a traves de API.
- Grabacion y reproduccion de macros con verificacion semantica: comprobar tras cada paso que los controles esperados siguen presentes y con el texto correcto.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion en la model card:

| Metrica | OCR v1 | OCR v2 (7-bit QDQ) |
|---|---:|---:|
| Precision por palabra (VNNI) | 88,88 % | 90,16 % |
| CER CI (VNNI) | 2,12 % | 1,71 % |
| CER CS (VNNI) | 6,75 % | 5,93 % |
| Precision por palabra (sin VNNI) | 88,44 % | 90,16 % |

Ganancias por categoria con VNNI: multiword 82,15 % -> 85,14 % (n=1.440); punct 64,97 % -> 69,67 % (n=511); shortcut 55,56 % -> 66,67 % (n=27); numeric 98,00 % -> 100,00 % (n=50); word 96,28 % -> 96,32 % (n=3.013). Test pareado frente a v1: McNemar p = 9,68e-5 con VNNI y p = 3,60e-7 sin VNNI.

Detector: F1 0,8316 en 1.322 pantallas retenidas; F1 0,7919 en las 294 pantallas consideradas limpias. Tipo correcto en el 71,2 % de coincidencias. Tiempo de CPU: 73 ms por pantalla (4 hilos).

## Requisitos de hardware

- VRAM: no aplica; los modelos corren en CPU.
- GPU: no requerida; no se documenta soporte GPU.
- CPU: x86 con o sin AVX-VNNI; arm64 no esta medido.
- Consumo y latencia: detector 73 ms por pantalla con 4 hilos; OCR 1,65 ms por recorte con VNNI y 2,45 ms sin VNNI (1 hilo).
- Despliegue: onnxruntime, mediante el runtime de OSmund; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos ONNX de vision de este tamano).

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables publicados por otros proyectos con caracteristicas equivalentes (deteccion de controles de UI + OCR en ONNX para CPU); los modelos genericos de deteccion de elementos de interfaz como los derivados de grounding visual (por ejemplo, familias basadas en VLMs de cientos de millones de parametros) no son directamente comparables por tamano ni por formato de despliegue. Comparativa: no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con capturas de escritorio en ingles; el rendimiento en otras lenguas, alfabetos no latinos o interfaces moviles no esta medido.
- Muchas pantallas retenidas del detector se parecen a las de entrenamiento publicas (F1 0,7919 en las 294 limpias), lo que sugiere sobreajuste al dominio.
- La evaluacion del OCR solo incluye recortes donde un motor OCR docente coincidio con la etiqueta.
- La velocidad en arm64 no se ha medido.
- Estado experimental: el autor advierte de que los modelos son experimentales y la version del runtime obliga a mantener nombres de fichero `-v1`.
- Licencia MIT permite uso comercial, pero se recomienda revisar `LICENSE.txt` y `LICENSE-NOTES.txt` del archivo de release.
- No se documentan sesgos especificos; por el corpus de entrenamiento, cabe esperar peor rendimiento en temas oscuros, escalado no estandar o interfaces no GNOME.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-screen-vision-v2
- Proyecto OSmund: https://osmund.uk
- Release GitHub `model-vision-v2`: https://github.com/osmund-os/obuntu/releases/tag/model-vision-v2
