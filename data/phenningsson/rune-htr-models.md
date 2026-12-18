# phenningsson/rune-htr-models

## Resumen

Rune-HTR models es un paquete de modelos ONNX para reconocimiento de texto manuscrito (HTR) sobre manuscritos runicos medievales. Lo publica el usuario phenningsson en Hugging Face y da soporte al Space Rune-HTR, que ejecuta la inferencia completamente en el navegador del usuario mediante onnxruntime-web. El problema que resuelve es la transcripcion automatica de documentos historicos escritos en runas, un nicho con pocos recursos abiertos y donde la mayoria de los sistemas HTR estan entrenados para alfabetos latinos modernos.

El repositorio (0,1 GB) contiene cuatro artefactos: dos exportaciones ONNX de modelos YOLO26 de Riksarkivet para segmentacion de regiones y de lineas de escritura, un reconocedor Kraken VGSL LSTM entrenado desde cero sobre transcripciones diplomaticas de Menota, y un fichero `codec.json` con el codigo de 27 simbolos del reconocedor (el blank de CTC ocupa el indice 0). La arquitectura es, por tanto, un pipeline en cascada deteccion de regiones, deteccion de lineas y reconocimiento secuencial con CTC, no un unico modelo extremo a extremo.

Es relevante ahora porque demuestra un flujo HTR completo ejecutable en cliente (WebGPU, sin servidor), con licencias abiertas y con metricas de error publicadas sobre conjuntos de prueba verificados a mano, incluido un conjunto no visto en entrenamiento (SKB A 120) que permite evaluar la generalizacion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: YOLO26 (segmentacion de regiones), YOLO26 (segmentacion de lineas) y Kraken VGSL LSTM (reconocimiento con CTC) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; el reconocedor procesa lineas de altura 120 px y anchura variable W |
| Tipos de cuantizacion | no disponible (se distribuyen exportaciones ONNX sin cuantizar) |
| Idiomas soportados | no disponible como lista; cubre escritura runica medieval (27 simbolos) |
| Licencia | AGPL-3.0 para los modelos de segmentacion; reconocedor entrenado con datos CC BY-SA 4.0; Kraken es Apache-2.0 |
| Formato de pesos | ONNX (`regions.onnx`, `lines.onnx`, `recognizer.onnx`) |

## Arquitectura y entrenamiento

El pipeline combina dos detectores YOLO26 exportados a ONNX desde los modelos de Riksarkivet `yolo26s-handwritten-regions-2` y `yolo26s-handwritten-lines-within-regions-2`. Ambos reciben `images` de forma `[1,3,1024,1024]` con letterbox de Ultralytics (relleno 114) y producen detecciones end-to-end sin NMS (`output0`, `[1,300,38]`, con xyxy, confianza, clase y 32 coeficientes de mascara; filtro de confianza 0,25) mas un proto `output1` de forma `[1,32,256,256]`. Las mascaras de instancia se obtienen como sigmoid(coeficientes @ proto), recortadas a la caja, con interpolacion bilineal y umbral 0,5.

El reconocedor es una LSTM VGSL de Kraken entrenada desde cero con un pipeline de alineamiento: lineas segmentadas por los dos YOLO26, recortadas con aplanado de pergamino y estirado de contraste, y alineadas con las transcripciones diplomaticas de Menota de AM 28 8vo (Codex Runicus) y SKB A 120, ambas bajo CC BY-SA 4.0. La convencion de transcripcion es facsimil modificado con normalizacion a solo dos signos de puntuacion: `:` para cada separador de palabra y `.` para cada punto. La entrada del reconocedor es `line` de forma `[1,1,120,W]` (escala de grises, altura 120, relleno blanco de 16 px, intensidades divididas por 255 e invertidas para que la tinta valga 1) y la salida `probs` de forma `[N,28,1,W]` con softmax sobre blank de CTC mas 27 runas, decodificada de forma greedy. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO; en un modelo HTR supervisado por CTC no aplican.

## Capacidades

- Segmentacion de regiones de escritura manuscrita sobre paginas de manuscritos.
- Segmentacion de lineas de escritura dentro de cada region.
- Reconocimiento de texto runico con un codec de 27 simbolos y decodificacion CTC greedy.
- Ejecucion integra en navegador con onnxruntime-web y WebGPU, sin envio de imagenes a un servidor.
- Preprocesado especifico para pergamino: aplanado y estirado de contraste antes del reconocimiento.
- Normalizacion de la salida a dos signos de puntuacion (`:` y `.`) segun la convencion de transcripcion diplomatica.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general ni audio.

## Casos de uso

- Digitalizacion de manuscritos runicos en archivos y bibliotecas: el pipeline segmenta regiones y lineas y transcribe cada linea con el LSTM, produciendo texto alineado por linea util para catalogacion y busqueda.
- Edicion diplomatica asistida: la salida respeta la convencion de facsimil modificado con `:` y `.`, lo que reduce el trabajo de normalizacion posterior en ediciones academicas.
- Herramienta web sin servidor para investigadores: al ejecutarse con onnxruntime-web en el navegador, permite transcribir imagenes de manuscritos sin subir material sujeto a derechos o restricciones de custodia a infraestructura externa.
- Evaluacion de calidad de digitalizaciones: la confianza de las detecciones (filtro 0,25) y las probabilidades CTC permiten marcar lineas dudosas para revision humana.
- Procesamiento por lotes en pipelines de investigacion: los ONNX pueden invocarse desde Python con onnxruntime para transcribir corpus completos de forma reproducible.
- Prototipado de nuevos alfabetos o convenciones: al ser un pipeline modular con codec externo (`codec.json`), se puede sustituir el reconocedor o reentrenar el LSTM manteniendo los segmentadores.
- Docencia y demostraciones de HTR: el coste de despliegue es nulo en cliente y el pipeline ilustra las tres etapas clasicas de un sistema HTR.

## Benchmarks y rendimiento

Resultados de CER publicados en la model card sobre conjuntos de prueba verificados a mano:

| Conjunto de prueba | Lineas | CER |
|---|---|---|
| AM 28 8vo | 240 | 1,56 % |
| SKB A 120 (no visto en entrenamiento) | 132 | 10,99 % |
| Ambos | 372 | 4,43 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, por lo que los tres ONNX caben con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en navegador con WebGPU, lo que incluye GPUs integradas y dedicadas de gama media.
- Cabe en GPU consumer: si, al tratarse de modelos de segmentacion YOLO26s y una LSTM VGSL de reconocimiento.
- Opciones de despliegue: onnxruntime-web (WebGPU) en navegador, onnxruntime en Python, y cualquier runtime compatible con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rune-HTR models (phenningsson) | Pipeline HTR runico (YOLO26 + Kraken LSTM) | no disponible | no aplica | CER 4,43 % en 372 lineas; 10,99 % en conjunto no visto | AGPL-3.0 (segmentacion), datos CC BY-SA 4.0 | Hugging Face, ONNX |
| Riksarkivet/yolo26s-handwritten-regions-2 | Segmentacion de regiones manuscritas | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| Riksarkivet/yolo26s-handwritten-lines-within-regions-2 | Segmentacion de lineas manuscritas | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| Kraken (framework HTR) | Framework con modelos VGSL/CTC | depende del modelo | no aplica | no disponible | Apache-2.0 | Codigo abierto |

Los dos primeros son, de hecho, los modelos de origen de los segmentadores exportados aqui, por lo que la comparativa relevante es con el ecosistema Kraken y con otros sistemas HTR de documentos historicos, para los que no se dispone de cifras comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El reconocedor solo cubre 27 simbolos runicos; no transcribe alfabetos latinos ni otros sistemas de escritura.
- La generalizacion fuera del dominio de entrenamiento es limitada: el CER sube del 1,56 % en AM 28 8vo al 10,99 % en SKB A 120, un conjunto no visto durante el entrenamiento.
- El entrenamiento se basa en dos manuscritos concretos (AM 28 8vo y SKB A 120); manuscritos con manos, tintas, soportes o estados de conservacion distintos pueden degradar la precision.
- La salida normaliza la puntuacion a solo `:` y `.`, por lo que se pierde informacion de otros signos presentes en el original.
- Riesgo de alucinacion en sentido HTR: el decodificador CTC puede producir secuencias plausibles pero incorrectas en lineas mal segmentadas o con bajo contraste; se recomienda revision humana.
- Los modelos de segmentacion son derivados AGPL-3.0 de modelos de Riksarkivet; el uso en productos o servicios distribuidos debe cumplir con las obligaciones de la AGPL-3.0.
- Los datos de entrenamiento del reconocedor estan bajo CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion derivadas.
- No se documentan sesgos demograficos ni linguisticos mas alla de la limitacion al corpus runico medieval.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phenningsson/rune-htr-models
- Modelo de segmentacion de regiones de origen: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2
- Modelo de segmentacion de lineas de origen: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2
- Catalogo Menota: https://clarino.uib.no/menota/catalogue/menota
- Space Rune-HTR: enlazado desde la model card, URL no disponible en la informacion proporcionada
