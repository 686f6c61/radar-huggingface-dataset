# Skywalker0410/ZoomLynx

## Resumen

ZoomLynx es un agente de razonamiento visual de 4.400 millones de parametros (4.437.815.808 segun los pesos en safetensors) desarrollado por el autor Skywalker0410 y presentado en el paper arXiv:2611.40816. Se construye mediante ajuste fino supervisado (SFT) sobre Qwen3-VL-4B-Instruct y esta especializado en el analisis de imagenes de alta resolucion mediante una estrategia de percepcion activa: el modelo aprende a decidir cuando inspeccionar un detalle, donde mirar y cuando detenerse.

La innovacion central es el llamado Selective Zoom Training. El modelo dispone de una unica herramienta, `zoom_and_super_resolve`, que recibe una imagen visible y una caja delimitadora y devuelve un recorte sin perdida (Raw Crop) y, para regiones pequenas elegibles, un recorte reescalado 2x o 4x mediante Real-ESRGAN. Asi, el agente puede responder directamente desde la imagen completa, ampliar para reunir evidencia o abstenerse si la imagen no permite resolver la pregunta.

El checkpoint publicado, ZoomLynx-M2, es el punto de partida comun de dos experimentos posteriores del autor (M3 con DPO y M4 con GSPO) que no se distribuyen en este repositorio. El modelo se distribuye bajo licencia Apache 2.0, con 209 descargas y 2 likes en el momento de la consulta, y esta pensado para tareas de lectura de letreros, comparacion de posiciones de objetos y recuperacion tras un recorte fallido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_vl) con percepcion activa y tool calling |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

ZoomLynx parte de Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL, y se entrena con Selective Zoom Training, un proceso de ajuste fino supervisado que produce el checkpoint completo en BF16. Los ejemplos de entrenamiento cubren respuestas directas, zooms necesarios, comparaciones entre regiones, recuperacion tras un recorte fallido y absto (abstencion). En las trayectorias reparadas, la llamada fallida y la imagen que el modelo realmente vio permanecen en el contexto; un profesor continua desde esa observacion y la continuacion corregida proporciona la supervision.

El mecanismo de interaccion se articula en torno a la herramienta `zoom_and_super_resolve`, que recibe un indice de imagen y una caja `bbox_2d` en coordenadas enteras 0-1000 relativas a la vista seleccionada. El ejecutor devuelve un Raw Crop sin perdida y, para regiones pequenas elegibles, un SR Crop reescalado 2x o 4x con Real-ESRGAN. Los detalles facticos, como letras, deben sustentarse en los pixeles crudos. Cada pregunta permite tres intentos de herramienta, incluidas las llamadas rechazadas. M2 es la base comun de M3 (DPO) y M4 (GSPO), ramas experimentales no publicadas en este repositorio.

## Capacidades

- Razonamiento visual sobre imagenes de alta resolucion mediante zooms selectivos.
- Percepcion activa: decide cuando inspeccionar, donde mirar y cuando detener la exploracion.
- Uso de una herramienta de zoom con superresolucion (`zoom_and_super_resolve`) con recortes crudos y reescalados 2x/4x.
- Recuperacion ante recortes fallidos: puede volver a la imagen original y seleccionar otra region.
- Abstencion explicita cuando la evidencia visual es insuficiente (accion `stop` con razon `insufficient_visual_evidence`).
- Comparacion de posiciones de objetos y lectura de letreros o senalizacion.
- Salida estructurada en JSON con `action` (`answer` o `stop`) y `answer`; el scorer lee el texto dentro de las etiquetas answer.
- Soporte multilingue limitado a ingles y chino, seleccionable con `--lang en` o `--lang zh`.
- Capacidad de razonamiento multi-paso acotada a tres intentos de herramienta por pregunta.

## Casos de uso

- Lectura de letreros y senalizacion en imagenes de alta resolucion: el modelo amplia la region relevante con `zoom_and_super_resolve` y valida los caracteres sobre el Raw Crop, lo que resulta adecuado para tareas de OCR en escenas no controladas.
- Inspeccion de documentos y capturas densas: ante una pregunta sobre un detalle concreto, el agente localiza la region, solicita un recorte 2x o 4x y responde solo cuando la evidencia es suficiente, abstiniendose en caso contrario.
- Comparacion de posiciones de objetos entre regiones: util en analisis de imagenes tecnicas o de inventario, donde el agente alterna entre vistas para contrastar ubicaciones.
- Verificacion visual en pipelines de control de calidad: el modelo puede integrarse como paso de inspeccion que decide si necesita ampliar una zona antes de emitir un veredicto, con traza completa en `trace.json`.
- Asistentes de accesibilidad que describen detalles de una imagen: el agente amplia la zona solicitada por el usuario y responde con la evidencia recogida, registrando el numero de llamadas y turnos.
- Evaluacion y benchmarking de percepcion activa: con el dataset Aperture-580 (580 preguntas anotadas con herramientas para descargar las imagenes) se pueden medir tanto las respuestas como las observaciones que el modelo elige realizar.
- Investigacion en agentes visuales: al ser M2 el punto de partida de las ramas DPO (M3) y GSPO (M4), sirve como baseline reproducible para experimentos de alineamiento con preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.437.815.808 parametros en BF16 se requiere aproximadamente 8,9 GB solo para los pesos, mas memoria para el procesador de vision, el contexto y los crops generados.
- Acelerador: se indica un acelerador con capacidad BF16; el runner de referencia usa Transformers sobre Linux y Python 3.10.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU con al menos 16 GB de VRAM en BF16 resulta el minimo razonable, aunque el dato no esta confirmado por el autor.
- Cabe en GPU de consumo: no confirmado; el modelo base Qwen3-VL-4B es de gama media, pero no se aportan medidas.
- Opciones de despliegue: Transformers (runner local oficial), endpoints compatibles (tag `endpoints_compatible`) y servicio via el codigo del repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZoomLynx-M2 | 4.437.815.808 | no disponible | Agente visual con zoom y superresolucion | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3-VL-4B-Instruct | no disponible en la informacion | no disponible | VLM generalista (modelo base) | no disponible en la informacion | Hugging Face |
| ZoomLynx-M3 (DPO) | no disponible | no disponible | Variante con DPO | no disponible | No publicada |
| ZoomLynx-M4 (GSPO) | no disponible | no disponible | Variante con GSPO | no disponible | No publicada |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declara soporte de castellano.
- La longitud de contexto no se especifica, lo que impide planificar cargas con imagenes de gran tamano o conversaciones largas.
- El agente esta limitado a tres intentos de herramienta por pregunta, incluidas las llamadas rechazadas; esto acota la profundidad de exploracion.
- Los detalles facticos como letras deben validarse sobre los pixeles crudos; el recorte con superresolucion (Real-ESRGAN) es solo de apoyo a la inspeccion y no debe usarse como fuente de verdad.
- Riesgo de alucinacion en la lectura de texto pequeno o en regiones de baja calidad; el modelo puede abstenerse, pero no se documentan tasas de error.
- Las variantes M3 (DPO) y M4 (GSPO) no se distribuyen; el checkpoint publicado es solo M2 (SFT).
- La licencia Apache 2.0 cubre los pesos y el codigo del proyecto, pero el modelo base y los pesos de superresolucion descargados por separado conservan sus avisos upstream.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible comparar su rendimiento de forma cuantitativa con alternativas.
- El modelo tiene un volumen de adopcion bajo (209 descargas, 2 likes) y no cuenta con validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Skywalker0410/ZoomLynx
- Dataset Aperture-580: https://huggingface.co/datasets/Skywalker0410/Aperture-580
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/zoomlynx
- ModelScope: https://www.modelscope.ai/models/Skywalker0410/ZoomLynx
- ModelScope Aperture-580: https://www.modelscope.ai/models/Skywalker0410/Aperture-580
- Project page: https://skywalker-yqz.github.io/ZoomLynx/
- GitHub: https://github.com/Skywalker-yqz/ZoomLynx
- Paper arXiv: https://arxiv.org/abs/2611.40816
- PDF: https://arxiv.org/pdf/2611.40816
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
