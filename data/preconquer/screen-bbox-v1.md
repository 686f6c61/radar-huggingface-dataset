# preconquer/screen-bbox-v1

## Resumen

`screen-bbox-v1` es un detector de regiones de interfaz (UI region proposals) desarrollado por `preconquer`, disenado especificamente para tareas de computer use. Recibe una captura de pantalla y devuelve hasta 48 cuadros delimitadores ordenados por objectness. No lee instrucciones, OCR, DOM ni datos de accesibilidad: trabaja exclusivamente sobre pixeles de la captura.

El modelo esta construido sobre arquitectura YOLOX y cuenta con 8.072.591 parametros, lo que lo situa en el rango de detectores ligeros. Se integra en el proyecto Self-Improving Computer Use como modulo de propuesta de candidatos que alimenta a un modelo de decision posterior (`computer-use-2b-v1`). Su relevancia radica en que, pese a su tamano reducido y su latencia baja (p95 de 91,9 ms en Metal en el split de desarrollo), permite filtrar y priorizar elementos interactivos en pantallas sin depender de estructuras semanticas.

La model card es inusualmente transparente sobre el rendimiento: esta version **empeora notablemente** respecto al detector anterior con anclas en todos los splits evaluados (Recall@48 de 10,67% frente a 32,67% en desarrollo; 0,00% frente a 12,00% en extension; 0,00% frente a 66,67% en holdout). Se trata, por tanto, de un release experimental que reduce la latencia (p95 de 91,9 ms frente a 209,1 ms) a costa de una perdida severa de recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX (detector de objetos, backbone convolucional) |
| Parametros totales | 8.072.591 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

`screen-bbox-v1` utiliza una arquitectura YOLOX, un detector de objetos monoeetapa basado en convoluciones y sin anchors (en su variante estandar). El modelo procesa una captura de pantalla y produce hasta 48 bounding boxes ordenados por objectness, sin acceso a OCR, DOM, arboles de accesibilidad ni instrucciones de usuario. La libreria declarada es `sicu`, propia del autor.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes utilizadas, el proceso de anotacion, ni sobre si se aplicaron tecnicas de refinamiento como DPO o RLHF (no aplicables en este caso, al no ser un modelo de lenguaje). Tampoco se documenta ninguna innovacion tecnica destacable mas alla del hecho de ser un detector disenado para propuestas de regiones UI en el dominio de computer use. La model card indica que esta version sustituye al detector anterior basado en anchors, pero no detalla que cambios arquitectonicos concretos motivan el cambio.

## Capacidades

- Deteccion de regiones UI en capturas de pantalla, devolviendo hasta 48 bounding boxes ordenados por objectness.
- Funcionamiento exclusivamente por pixeles: no requiere OCR, DOM ni datos de accesibilidad.
- Propuesta de candidatos para pipelines de computer use, pensado para alimentar un modelo de decision posterior (`computer-use-2b-v1`).
- No soporta tool calling, function calling ni agentes de forma autonoma: es un modulo de vision, no un modelo de lenguaje.
- No tiene capacidades multilingues ni de generacion de texto.
- Inferencia en Apple Metal con p95 de 91,9 ms en desarrollo y 98,8 ms en extension.
- Peak RSS de 144 MiB (desarrollo), 253 MiB (extension) y 153 MiB (holdout); asignacion Metal de 86 MiB.

## Casos de uso

- **Agentes de computer use**: integrar el detector como primera etapa de un pipeline que propone regiones candidatas sobre la pantalla; un modelo de decision (como `computer-use-2b-v1`) selecciona el elemento objetivo. Aunque el recall es bajo en esta version, la latencia (p95 < 100 ms) permite iterar rapidamente y repetir la consulta con distintos encuadres.
- **Automatizacion de tareas GUI offline sin acceso al DOM**: al depender solo de pixeles, el modelo funciona en aplicaciones nativas, escritorios remotos, VNC o maquinas virtuales donde no hay arbol de accesibilidad disponible.
- **Preprocesado rapido de capturas en pipelines de evaluacion**: usar los 48 bounding boxes como shortlist para un modelo de grounding/verificacion posterior, que decide cual corresponde al objetivo.
- **Modulo de propuesta de regiones para data augmentation**: generar propuestas de bounding boxes sobre capturas para construir datasets de deteccion UI o para entrenar modelos de seleccion.
- **Integracion en entornos de escritorio con recursos limitados**: el peso (8M de parametros) y el uso de memoria (144-253 MiB RSS, 86 MiB Metal) permiten ejecutarlo en portatiles sin GPU dedicada o con GPUs integradas.
- **Prototipado rapido de asistentes visuales**: validar la viabilidad de un sistema de asistencia a usuarios que resalta elementos interactivos en pantalla sin infraestructura de servidor.
- **Screening visual en pipelines de QA de UI**: detectar si una pantalla contiene los elementos esperados comparando la lista de propuestas con especificaciones de diseno.

## Benchmarks y rendimiento

Resultados de los tres splits publicados por el autor (todos medidos en Apple Metal con predicciones selladas antes de evaluar). Recall@K cuenta pantallas cuyo elemento objetivo se solapa con alguno de los primeros K boxes a IoU >= 0,5.

| Split (n) | Modelo | Recall@8 | Recall@16 | Recall@32 | Recall@48 | Mean best IoU | Center hit | Pixel hit | p50 ms | p95 ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Desarrollo (300) | screen-bbox-v1 (este) | 0,00% | 0,33% | 8,33% | 10,67% | 0,1329 | 28,00% | 28,67% | 87,5 | 91,9 |
| Desarrollo (300) | detector anterior (anchor) | 11,00% | 18,33% | 26,00% | 32,67% | 0,3363 | 68,67% | 69,00% | 79,0 | 209,1 |
| Extension (50) | screen-bbox-v1 (este) | 0,00% | 0,00% | 0,00% | 0,00% | 0,0132 | 6,00% | 6,00% | 70,9 | 98,8 |
| Extension (50) | detector anterior (anchor) | 8,00% | 10,00% | 12,00% | 12,00% | 0,1298 | 26,00% | 26,00% | 334,0 | 623,8 |
| Holdout (6) | screen-bbox-v1 (este) | 0,00% | 0,00% | 0,00% | 0,00% | 0,0370 | 16,67% | 16,67% | 74,2 | 94,7 |
| Holdout (6) | detector anterior (anchor) | 16,67% | 33,33% | 50,00% | 66,67% | 0,5675 | 100,00% | 100,00% | 209,5 | 730,3 |

Diferencia frente al detector anterior: desarrollo -22,00 pp Recall@48 y -117,2 ms p95; extension -12,00 pp Recall@48 y -525,1 ms p95; holdout -66,67 pp Recall@48 y -635,6 ms p95.

Recall@48 por tipo de objetivo en desarrollo (n = 300):

| Tipo | Pantallas | Anterior (anchor) | screen-bbox-v1 (este) |
|---|---:|---:|---:|
| icon | 4 | 25,00% | 0,00% |
| mixed | 46 | 10,87% | 13,04% |
| text | 245 | 37,55% | 10,61% |
| unclear | 5 | 0,00% | 0,00% |

Tambien se publica una evaluacion integrada con `computer-use-2b-v1` sobre candidatos perfectos (sin deteccion): seleccion one-pass 72,19%, shortlist verification 88,00%, every candidate verified 92,86% en el split confirm de 1.050 muestras. Esa medicion corresponde al modelo de decision, no a este detector.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 86 MiB de asignacion Metal reportados por el autor. En CUDA se espera un consumo del mismo orden (menos de 1 GiB incluyendo activaciones y buffers), aunque no se publica medicion en CUDA.
- **Memoria de sistema (RSS)**: 129-367 MiB segun split y modelo.
- **GPU recomendadas**: no se indica hardware Windows/CUDA; el autor solo reporta mediciones en Apple Metal. Por tamano (8M de parametros) cualquier GPU con >= 2 GiB de VRAM es suficiente.
- **Cabida en GPU consumer**: si, en cualquier GPU consumer moderna (RTX 3050 o superior, Apple M1 o superior, Grafana integrada con soporte Metal).
- **Opciones de despliegue**: la libreria declarada es `sicu` (propia del autor). No se publica soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un LLM.
- **Latencia**: p50 70,9-87,5 ms y p95 91,9-98,8 ms en Metal segun split. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Recall@48 (desarrollo) | p95 ms | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| screen-bbox-v1 (este) | 8,07M | UI, computer use, por pixeles | 10,67% | 91,9 | Apache 2.0 | Hugging Face |
| screen-bbox-v1 anterior (anchor) | no disponible | UI, computer use | 32,67% | 209,1 | no disponible | interna (referencia en model card) |
| Detectores genericos (YOLOX-u, YOLOv8m) | ~3-25M | objetos naturales | no disponible | no disponible | GPL-3 (Ultralytics) / Apache 2.0 (YOLOX) | publicos |
| Modelos de grounding UI (ScreenSpot et al.) | miles de millones | UI, con instruccion en lenguaje natural | no comparable | no disponible | varias | varios |

No se dispone de datos publicados que permitan comparar `screen-bbox-v1` con detectores de UI por pixeles de otros autores en el mismo protocolo. La comparativa mas significativa es con su version anterior con anclas, que es mejor en recall (-22 pp) pero peor en latencia.

## Limitaciones y advertencias

- **Regresion de rendimiento**: esta version empeora el detector anterior en todos los splits (Recall@48 de 10,67% frente a 32,67% en desarrollo; 0,00% en extension y holdout). El autor lo reconoce explicitamente en la model card.
- **Recall muy bajo en elementos textuales**: 10,61% frente a 37,55% del detector anterior en el tipo `text` (245 de 300 pantallas de desarrollo), que es el tipo dominante.
- **Sin acceso a contexto semantico**: no lee instrucciones, OCR, DOM ni accesibilidad, por lo que no puede desambiguar entre elementos visualmente similares.
- **Splits pequenos**: extension (50 pantallas) y holdout (6 pantallas) son muestras muy reducidas; los porcentajes tienen alta varianza. El propio holdout de 6 muestras permite un solo acierto para saltar de 0% a 16,67%.
- **Idiomas**: no aplica, pero la ausencia de OCR implica que no procesa texto de la pantalla, por lo que el comportamiento es independiente del idioma de la interfaz.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de las dependencias de la libreria `sicu` (no documentadas en la model card).
- **Dependencia del ecosistema**: la libreria `sicu` es propia del autor y no se documenta su soporte en plataformas distintas de Apple Metal; en produccion sobre Linux/CUDA habria que verificar el port.
- **Cero descargas y un solo "like"** en el momento de la consulta: el modelo es muy reciente (creado el 18 de diciembre de 2026) y no cuenta con validacion comunitaria.
- **Alucinacion**: no aplica en sentido estricto, pero el bajo recall implica que el sistema puede omitir sistematicamente el elemento objetivo, generando falsos negativos en el pipeline de computer use.

## Enlaces

- Hugging Face: https://huggingface.co/preconquer/screen-bbox-v1
- Repositorio Self-Improving Computer Use: https://github.com/gogoymh/self-improving-computer-use
- Modelo relacionado (mencionado en la model card): `computer-use-2b-v1` (no se incluye URL directa en la informacion proporcionada).
