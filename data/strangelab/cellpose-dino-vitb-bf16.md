# strangelab/cellpose-dino-vitb-bf16

## Resumen

Cellpose DINO ViT-B (BF16) es una conversion cuantizada a BF16 del checkpoint `cpdino-vitb` de MouseLand, el modelo de segmentacion de instancias celulares de la familia Cellpose 4 que emplea la columna vertebral DINOv3 ViT-B de Meta. Lo publica la organizacion `strangelab` en formato de state-dict nativo de Cellpose y resuelve un problema muy concreto: reducir a la mitad el peso del checkpoint (de 343,6 MB a 171,8 MB) sin alterar las mascaras de segmentacion que produce la ruta de inferencia BF16 por defecto.

Es relevante porque la segmentacion celular en microscopia se ejecuta habitualmente sobre estaciones de trabajo con GPU de consumo, portatiles con Apple Metal o entornos donde la descarga y el tiempo de carga del modelo importan. Segun las mediciones del autor, el checkpoint compacto reproduce al bit las mascaras del original en las 98 imagenes anotadas del conjunto EVICAN, con un F1 agrupado de 0,783 para IoU >= 0,5.

No es un modelo de proposito general: es un segmentador de instancias para imagenes de microscopia (celulas y nucleos), sin capacidades de texto, codigo ni lenguajes naturales. El repositorio ocupa 0,2 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B (DINOv3) con cabeza de segmentacion de instancias de Cellpose 4 (cpdino-vitb) |
| Parametros totales | no disponible (el checkpoint BF16 descargado pesa 171,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; sin ventana de contexto textual) |
| Tipos de cuantizacion | BF16 (conversion desde el checkpoint original en FP32); no se ofrecen variantes GGUF, INT8 ni INT4 |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | "other", denomida `dinov3` (DINOv3 License de Facebook Research); el paquete incluye ademas el aviso de Cellpose |
| Formato de pesos | `pytorch_model.bin` (state-dict nativo de Cellpose, cargable con `--pretrained_model`) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `mouseland/cellpose-sam` (relacion: quantized) |
| Libreria | `cellpose` (requiere `cellpose==4.2.1.1` y el paquete `dinov3`) |
| Pipeline | `image-segmentation` (segmentacion de instancias) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Cellpose 4: un backbone DINOv3 ViT-B (`cpdino-vitb`) al que se anade la cabeza de prediccion de flujos y segmentacion de instancias caracteristica de Cellpose, que permite separar celulas individuales a partir de mapas de flujo y gradientes. DINOv3 es el modelo auto-supervisado de vision de Meta presentado en agosto de 2025; su licencia se distribuye junto al checkpoint.

Esta version concreta no introduce entrenamiento nuevo: es una conversion pura de precision de los pesos originales de MouseLand a BF16. El autor indica explicitamente que "ningun entrenamiento modifico el modelo" y que conviene usar el checkpoint original si se necesitan pesos FP32 o un punto de partida para reentrenamiento (fine-tuning). No se detallan en la informacion disponible el numero de tokens o imagenes de preentrenamiento, la composicion exacta del dataset de Cellpose ni si hubo etapas de ajuste con RLHF o DPO (no aplicables a un modelo de vision). Tampoco se documenta en la model card el numero exacto de parametros del backbone.

## Capacidades

- Segmentacion de instancias de celulas y nucleos en imagenes de microscopia, con separacion de objetos individuales mediante la cabeza de flujos de Cellpose.
- Compatibilidad con la ruta de inferencia BF16 por defecto de Cellpose 4.2.1.1 sobre CUDA, Apple Metal (`--use_gpu`) y CPU.
- Reproduccion exacta, a nivel de pixel, de las mascaras del checkpoint original en el conjunto de prueba EVICAN (98/98 imagenes).
- Carga como modelo local en la CLI de Cellpose (`python -m cellpose --pretrained_model ./cpdino-vitb-bf16.bin`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, modo "thinking", audio ni capacidades multilingues.
- No es un modelo de proposito general: su unica tarea es la segmentacion de imagenes.

## Casos de uso

- Segmentacion de celulas en placas de cultivo: como modelo de segmentacion por defecto en pipelines de conteo y morfometria celular, aprovechando la ventana completa de la imagen y la cabeza de flujos de Cellpose para separar celulas solapadas.
- Analisis de alto contenido en microscopia de fluorescencia: procesar lotes de imagenes TIFF con la CLI de Cellpose y obtener mascaras PNG para extraer area, excentricidad y numero de celulas por campo.
- Despliegue en portatiles con Apple Silicon: la ruta BF16 en Apple Metal funciona con el checkpoint de 171,8 MB, lo que reduce el peso en disco y el tiempo de carga frente a los 343,6 MB del original.
- Integracion en entornos con ancho de banda o almacenamiento limitado: laboratorios que distribuyen el modelo entre nodos o contenedores se benefician de un paquete la mitad de grande sin perder fidelidad de mascaras.
- Reproduccion de resultados publicados: al ser equivalente al checkpoint de MouseLand en la ruta BF16, sirve para validar experimentos previos con Cellpose 4.2.1.1 sin cambiar el modelo de referencia.
- Evaluacion comparativa de segmentadores: util como linea base rapida frente a variantes Cellpose-SAM u otros segmentadores antes de invertir en fine-tuning con el checkpoint FP32.
- Procesado de imagenes que mezclan condiciones de adquisicion (como las de EVICAN): el F1 agrupado de 0,783 a IoU >= 0,5 da una referencia de rendimiento en ese tipo de datos heterogeneos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero). Entorno: Cellpose 4.2.1.1, ruta BF16 por defecto, Apple Metal, imagenes EVICAN.

| Metrica | Valor |
|---|---|
| Peso del checkpoint compacto | 171,8 MB |
| Peso del checkpoint de referencia (MouseLand) | 343,6 MB |
| Imagenes con mascaras identicas píxel a píxel al original | 98 / 98 |
| Reduccion de descarga | 50,0 % |
| F1 agrupado de mascaras del DINO de referencia (IoU >= 0,5) | 0,783 |

No se han publicado resultados de benchmarks adicionales (tampoco MMLU, HumanEval ni GSM8K, que no aplican a un modelo de segmentacion de imagenes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 171,8 MB de pesos en BF16 el modelo cabe holgadamente en cualquier GPU con al menos 2 GB de memoria libre, sumando el espacio de las activaciones de la imagen.
- GPU recomendadas: no hay recomendaciones oficiales en la model card; el autor valido la ejecucion en Apple Metal (Mac con GPU de Apple Silicon). Se espera funcionamiento en GPU NVIDIA de gama media y alta (RTX 3060 en adelante, A100, H100) con CUDA mediante `--use_gpu`.
- GPU de consumo: si cabe en GPU de consumo por el tamano del checkpoint; no hay mediciones publicadas de latencia por modelo concreto.
- Opciones de despliegue: CLI y API de Python de `cellpose==4.2.1.1` con el paquete `dinov3`; ejecucion en CPU, CUDA o Apple Metal. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/ONNX.
- Latencia y throughput: no disponibles. El autor solo reporta el peso del archivo y la equivalencia de mascaras, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Backbone | Peso del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|
| `strangelab/cellpose-dino-vitb-bf16` | DINOv3 ViT-B (cpdino-vitb) | 171,8 MB (BF16) | DINOv3 License | Hugging Face, requiere cellpose 4.2.1.1 + dinov3 |
| `mouseland/cellpose-sam` (`cpdino-vitb`, original) | DINOv3 ViT-B (cpdino-vitb) | 343,6 MB | Cellpose / DINOv3 | Hugging Face, checkpoint de referencia |
| Cellpose-SAM con backbone SAM | SAM ViT | no disponible | Cellpose | Hugging Face / repositorio Cellpose |

No se dispone de datos comparativos de rendimiento (F1, precision, recall) entre estos modelos en la informacion proporcionada, salvo el F1 agrupado de 0,783 del DINO de referencia reportado en la medicion del autor.

## Limitaciones y advertencias

- El autor indica que la comparacion se hizo sobre EVICAN, un conjunto que mezcla condiciones de adquisicion, y que el resultado no demuestra independencia total respecto a los datos de entrenamiento originales de Cellpose.
- El modelo no fue reentrenado: cualquier sesgo o comportamiento del checkpoint de MouseLand se conserva intocado.
- Es una conversion a BF16; si se necesita fidelidad numerica en FP32 o continuar el entrenamiento, debe usarse el checkpoint original.
- Licencia `other` con nombre `dinov3`: hay que revisar la DINOv3 License y el aviso de Cellpose incluidos en el repositorio antes de usarlo comercialmente, ya que imponen condiciones distintas a una licencia MIT o Apache.
- Requiere instalar el paquete `dinov3` desde GitHub en un commit concreto (`6876159a11b4df116f30f667f8c9888617df0751`), lo que anade dependencia de un repositorio externo.
- No hay resultados de benchmarks de terceros ni verificacion independiente (`verified: false` en el model-index); los datos son mediciones del propio autor.
- No aplica a tareas fuera de la segmentacion de imagenes de microscopia; intentar usarlo como modelo general dara resultados no validos.
- Sin descargas ni "likes" registrados; comunidad de uso aun inexistente para esta publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/cellpose-dino-vitb-bf16
- Benchmark detallado (JSON): https://huggingface.co/strangelab/cellpose-dino-vitb-bf16/blob/main/benchmark.json
- Checkpoint de referencia de MouseLand: https://huggingface.co/mouseland/cellpose-sam/blob/7c61431b5fbb078f3296754bd15d9f51b320f837/cpdino-vitb
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/LICENSE.md
- Aviso de licencia de Cellpose: https://huggingface.co/strangelab/cellpose-dino-vitb-bf16/blob/0f7634bc61b51854549762686056d62086616edd/LICENSE-CELLPOSE
- Documentacion de modelos de Cellpose: https://cellpose.readthedocs.io/en/latest/models.html
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Conjunto de datos EVICAN: https://doi.org/10.17617/3.AJBV1S
