# Vivek2259/rvm-mobilenetv3-onnx

## Resumen

Repositorio espejo del modelo ONNX `rvm_mobilenetv3_fp32.onnx`, una copia sin modificar de Robust Video Matting (RVM) con backbone MobileNetV3, desarrollado originalmente por Lin, Yang, Saleemi y Sengupta (publicado en WACV 2022). Lo sube el usuario Vivek2259 para que la aplicacion web Caption Re-timer pueda descargarlo desde un CDN con CORS y cachearlo, y sustituir fondos de video directamente en el navegador mediante onnxruntime-web (WebGPU o WASM).

El modelo resuelve el matting de video de alta resolucion con guia temporal: dado un fotograma RGB y un conjunto de estados recurrentes, predice el color de primer plano y un canal alfa, realimentando los estados en el siguiente fotograma para mantener coherencia temporal. Es relevante en 2026 porque permite segmentacion y recorte de fondo en tiempo real completamente en cliente, sin subir video a servidores, con un unico archivo de unos 15 MB en float32.

No es un modelo de lenguaje ni multimodal generativo: su tarea es `image-segmentation` aplicada a video matting. El tamano es reducido (variante MobileNetV3, frente a la variante ResNet50 del mismo proyecto) y el contexto temporal viene dado por los estados recurrentes, no por una ventana de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente de matting con backbone MobileNetV3 y modulos de refinamiento guiados temporalmente (RVM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; estado recurrente entre fotogramas (`r1`–`r4`), sin ventana de tokens |
| Tipos de cuantizacion | float32 (unico archivo distribuido: `rvm_mobilenetv3_fp32.onnx`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`rvm_mobilenetv3_fp32.onnx`, ~15 MB) |

## Arquitectura y entrenamiento

RVM combina una red encoder-decoder con un backbone MobileNetV3 y estados recurrentes (`r1i`–`r4i` en la entrada, `r1o`–`r4o` en la salida) que se propagan fotograma a fotograma para aportar guia temporal. La entrada `src` tiene forma `[1, 3, H, W]` en RGB normalizado a 0–1, junto con un escalar `downsample_ratio` que controla la resolucion de trabajo; las salidas son `fgr` (color de primer plano) y `pha` (alfa). El modelo es la variante ligera del proyecto Robust Video Matting, pensada para inferencia en tiempo real y en dispositivos con recursos limitados.

Los detalles de entrenamiento (numero de tokens o fotogramas, composicion del dataset, uso de datos sinteticos como VideoMatte240K o datasets reales) no se detallan en la informacion proporcionada; la model card remite al repositorio de GitHub del proyecto original para codigo y detalles de entrenamiento. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo de texto. El espejo ONNX no introduce modificaciones respecto al archivo original, e incluye un aviso tecnico: en el backend WebGPU de onnxruntime-web conviene crear la sesion con `preferredLayout: "NCHW"` y `graphOptimizationLevel: "disabled"`, porque los valores por defecto produjeron un alfa invertido en las pruebas del autor.

## Capacidades

- Matting de video: prediccion de canal alfa y color de primer plano por fotograma.
- Coherencia temporal mediante estados recurrentes realimentados entre fotogramas.
- Segmentacion de primer plano y eliminacion de fondo en video RGB.
- Inferencia en navegador con onnxruntime-web (WebGPU o WASM), sin backend servidor.
- Control de coste computacional mediante `downsample_ratio`.
- Ejecucion en un unico archivo ONNX de ~15 MB en float32, apto para CDN y cache.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Videollamadas y reuniones en navegador: el modelo sustituye el fondo del video capturado por la webcam en cliente, con coherencia temporal proporcionada por los estados `r1`–`r4` y sin enviar la imagen a un servidor.
- Editor de video web del proyecto Caption Re-timer: reemplazo de fondos en clips grabados, ejecutando inferencia en WebGPU o WASM directamente dentro de la aplicacion.
- Creacion de contenido para redes sociales: recorte de la persona o sujeto para superponerlo sobre plantillas, fundidos o composiciones dinamicas en la propia pagina web.
- Herramientas de accesibilidad y privacidad: ofuscar el entorno doméstico en tiempo real antes de retransmitir video, con la ventaja de que el procesamiento nunca sale del dispositivo.
- Composicion de avatar virtual en aplicaciones de streaming o docencia online: extraer al presentador y superponerlo sobre una escena digital, con el alfa ajustado por `downsample_ratio` segun los recursos del cliente.
- Prototipado de pipelines de segmentacion en investigacion: servir como linea base ligera de matting para comparar decisiones de arquitectura o evaluar despliegue ONNX antes de escalar a variantes mas pesadas.
- Demos y tutoriales interactivos en navegador: cargar un ONNX de 15 MB desde CDN y mostrar en directo la segmentacion de un fotograma o una secuencia sin instalar dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del archivo (~15 MB en float32) y la naturaleza MobileNetV3, el consumo de memoria es bajo y depende de la resolucion de entrada.
- GPU recomendadas en servidor: no disponible. El modelo esta orientado a navegador, no a despliegue en GPU de datacenter.
- GPU de consumo: puede ejecutarse con aceleracion WebGPU en navegadores compatibles (Chrome/Edge); como alternativa funciona en WASM sobre CPU, con mayor latencia.
- Opciones de despliegue: onnxruntime-web (WebGPU o WASM) en navegador; ONNX Runtime en CPU/GPU para escritorio; conversiones a otros formatos no documentadas.
- Latencia y throughput: no disponibles. El proyecto original declara el uso de la variante MobileNetV3 para inferencia en tiempo real, pero no hay cifras medidas para este espejo.
- Nota tecnica de despliegue: en WebGPU es necesario crear la sesion con `preferredLayout: "NCHW"` y `graphOptimizationLevel: "disabled"` para evitar el alfa invertido observado en pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este espejo (`Vivek2259/rvm-mobilenetv3-onnx`) | no disponible (ONNX de ~15 MB) | Estados recurrentes `r1`–`r4` | GPL-3.0 | Unico archivo ONNX |
| RVM variante ResNet50 (mismo proyecto original) | no disponible | Igual mecanismo recurrente | GPL-3.0 | Repositorio GitHub y pesos originales |
| Modelos de segmentacion por imagen (sin estado temporal) | no disponible | Ninguno | Varia | Distintos repositorios publicos |

Los modelos comparables no documentados con cifras fiables se marcan como no disponibles; el proyecto RVM original incluye una variante con backbone ResNet50 mas pesada, pero no hay datos de rendimiento suministrados para este espejo ni para la alternativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece funciones de razonamiento, texto, tool calling ni capacidades multilingues.
- La licencia GPL-3.0 impone obligaciones copyleft; su distribucion o integracion puede exigir liberar codigo fuente compatible, lo que condiciona su uso comercial.
- El espejo incluye un unico archivo float32; no se ofrecen versiones cuantizadas (INT8/FP16) en la informacion disponible.
- Aviso conocido de implementacion: con los ajustes por defecto de onnxruntime-web en WebGPU el alfa puede aparecer invertido; hay que fijar `preferredLayout: "NCHW"` y `graphOptimizationLevel: "disabled"`.
- Riesgo de artefactos en bordes y regiones de bajo contraste propios de los modelos de matting; no hay documentacion estadistica de errores en esta ficha.
- El repositorio tiene 0 descargas y 0 likes, con tamano de repo reportado de 0.0 GB pese a que la model card indica ~15 MB, lo que apunta a una publicacion reciente sin verificacion externa.
- No hay informacion sobre composicion del dataset de entrenamiento ni de sesgos especificos, por lo que no se puede evaluar su comportamiento en dominios fuera de los habituales.
- El uso en servidores de alta concurrencia no esta documentado; no hay datos de latencia ni de throughput reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vivek2259/rvm-mobilenetv3-onnx
- Proyecto original Robust Video Matting: https://github.com/PeterL1n/RobustVideoMatting
- Paper (WACV 2022): Lin, Yang, Saleemi y Sengupta, «Robust High-Resolution Video Matting with Temporal Guidance»
- Hash SHA-256 del archivo: `88d4531297118f595bf2fd60f6f566aec2e559393802d1f436c380f0cbbd2828`
- Aplicacion web Caption Re-timer: no disponible en la informacion proporcionada
