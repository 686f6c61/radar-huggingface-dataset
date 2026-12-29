# tysirai/CRNN-MJST-STR

## Resumen

CRNN-MJST-STR es un modelo de reconocimiento de texto en escenas (STR, scene text recognition) publicado por tysirai en Hugging Face. Resuelve la tarea image-to-text aplicada a recortes de palabras: dada una imagen de una palabra o linea de texto, predice la transcripcion textual. Esta pensado como pieza de un pipeline OCR donde un detector previo localiza las cajas de texto y este modelo las transcribe.

El modelo tiene 8.333.861 parametros y se distribuye en formato safetensors bajo licencia Apache-2.0. Se ha entrenado con los datasets sinteticos MJSynth-STR y SynthText-STR del propio autor, y se evalua en un leaderboard interno de tysirai sobre los conjuntos clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y Union14M-L).

Su relevancia es practica: ocupa menos de 9 millones de parametros, lo que permite despliegue en CPU o GPUs de gama baja, y ofrece resultados decentes en texto impreso horizontal (82,17 % de word accuracy en IIIT5K, 89,28 % en IC03) aunque cae drasticamente en escenarios dificiles como texto curvado, multi-orientacion o artistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente, segun el nombre del modelo; detalles no disponibles) |
| Parametros totales | 8.333.861 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con restricciones (ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre CRNN-MJST-STR indica una arquitectura CRNN (Convolutional Recurrent Neural Network), el esquema clasico para reconocimiento de texto en escenas: una columna convolucional extrae caracteristicas de la imagen del recorte de texto y una capa recurrente modela la secuencia de caracteres, habitualmente entrenada con CTC. La model card no detalla el numero de capas, el tipo de celda recurrente ni la resolucion de entrada.

El entrenamiento se ha realizado sobre dos datasets sinteticos alojados por el autor: MJSynth-STR y SynthText-STR. No se especifica el numero de tokens, imagenes ni epocas, ni si hubo etapas de ajuste fino con datos reales. La model card referencia el paper 1507.05717, que corresponde al trabajo de CRNN de Shi, Bai y Yao, lo que confirma la familia arquitectonica.

## Capacidades

- Reconocimiento de texto en imagenes de palabras y lineas (image-to-text), orientado a recortes de escenas naturales.
- Transcripcion de texto impreso en orientacion aproximadamente horizontal, con 82-89 % de word accuracy en los conjuntos impresos clasicos.
- Funcionamiento como modulo de un pipeline OCR junto a un detector de texto.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidad de agentes ni modo de razonamiento extendido.
- No dispone de capacidades de vision de proposito general, audio ni dialogo multilingue; los idiomas soportados no estan declarados.

## Casos de uso

- Digitalizacion de carteles y rotulos impresos: el modelo transcribe recortes de palabras horizontales con buena exactitud en texto impreso (hasta 89,28 % de word accuracy en IC03), adecuado para digitalizar inventarios de senalizacion o carteleria.
- Indexacion de documentos escaneados: usado tras un detector de lineas de texto, permite extraer el contenido textual de formularios o facturas con tipografia limpia y orientacion normal.
- Lectura de placas y etiquetas en entornos controlados: con 8,3 millones de parametros cabe en dispositivos embebidos o CPU, utile en aplicaciones de inspeccion donde la orientacion y la tipografia estan acotadas.
- Prototipado rapido de pipelines OCR: su tamano reducido permite integrarlo en pruebas de concepto de extraccion de texto en imagenes sin infraestructura GPU dedicada.
- Filtrado y moderacion de contenido visual: transcripcion preliminar de texto sobreimpreso en imagenes para clasificar contenido por palabras clave.
- Investigacion en reconocimiento de texto: util como linea base ligera para comparar tecnicas de STR sobre los benchmarks del TysirAI str board.
- Automatizacion de captura de datos de pizarras y notas: en recortes horizontales y tipografia legible, puede alimentar un formulario o base de datos tras revision humana.

No es adecuado para texto curvado, multi-orientado o artistico: los resultados en Union14M-L caen a 3,87 % de word accuracy en curvado y 0,44 % en multi-orientacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados). Metrica "1 - NED" = uno menos la distancia de edicion normalizada.

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 82,17 | 94,02 |
| SVT | test | 82,53 | 93,72 |
| IC03 | test | 89,28 | 94,58 |
| IC13 | test | 84,38 | 92,91 |
| IC15 | test | 62,25 | 82,66 |
| SVTP | test | 68,06 | 87,30 |
| CUTE80 | test | 62,85 | 80,75 |
| SVHN | test | 58,80 | 60,13 |
| COCO-Text-V2 | valid | 51,51 | 69,59 |
| TextZoom | test | 78,22 | 89,30 |
| Union14M-L curve | benchmark_curve | 3,87 | 30,85 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 0,44 | 8,49 |

El resto de resultados de Union14M-L (artistic y otros splits) aparece truncado en la informacion disponible. No se han publicado comparativas frente a otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (8,3 millones de parametros, aproximadamente 33 MB de pesos en FP32), margen amplio para batches de recortes.
- GPU recomendadas: cualquier GPU consumer o profesional; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en consumer GPU: si, en practicamente cualquier modelo, y tambien en CPU para volumenes moderados.
- Opciones de despliegue: al ser un modelo de vision de 8,3 M de parametros en safetensors, el despliegue se realiza mediante la libreria tysirai o un runtime de inferencia estandar; no hay constancia de conversiones a GGUF, ONNX ni integracion en vLLM, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, los modelos CRNN clasicos de STR se situan en el rango de 5-20 millones de parametros para tareas de reconocimiento de palabras, pero no se dispone aqui de cifras concretas de alternativas para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Comparativa |
|---|---|---|---|---|---|
| CRNN-MJST-STR | 8.333.861 | No aplica | Ver tabla de benchmarks | Apache-2.0 (pesos) | - |
| Alternativas CRNN/STR | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento solo con datos sinteticos (MJSynth-STR, SynthText-STR) puede no reflejar la distribucion de texto real.
- Riesgo de alucinacion: en OCR, el riesgo se traduce en transcripciones erroneas o plausibles pero incorrectas, especialmente en texto ruidoso, curvado o de baja resolucion.
- Limitaciones de rendimiento: caida severa fuera de texto impreso horizontal (3,87 % en Union14M-L curve, 0,44 % en multi-oriented, 58,8 % en SVHN, 51,51 % en COCO-Text-V2). No esta declarado el soporte multilingue; los idiomas no estan disponibles.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento incluyen SynthText bajo VGG Terms of Access, dataset group 2 (solo investigacion, sin uso comercial), y MJSynth con licencia desconocida. Esto puede condicionar el uso comercial del modelo entrenado con esos datos; conviene revisarlo antes de produccion.
- Caveats para produccion: los resultados de benchmark son declarados por el autor y no estan verificados (verified: false). El repositorio muestra tamano 0.0 GB, lo que sugiere que los pesos pueden no estar alojados o ser muy pequenos; verificar la disponibilidad antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CRNN-MJST-STR
- Paper de referencia CRNN (arXiv 1507.05717): https://arxiv.org/abs/1507.05717
- Resultados del leaderboard (TysirAI str board 2026.6): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset de entrenamiento MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset de entrenamiento SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
