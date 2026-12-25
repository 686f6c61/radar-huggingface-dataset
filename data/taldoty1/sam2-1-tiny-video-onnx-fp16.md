# taldoty1/sam2.1-tiny-video-onnx-fp16

## Resumen

`taldoty1/sam2.1-tiny-video-onnx-fp16` es un espejo sin modificaciones del modelo de segmentacion de video SAM 2.1 en su variante tiny (`facebook/sam2.1-hiera-tiny`, desarrollado por Meta), exportado a formato ONNX con pesos en fp16 por Diffusion Studio. El repositorio lo publica el usuario `taldoty1` con el proposito explicito de mantener disponible la direccion desde la que la herramienta Crate Digger descarga los ficheros, ya que el repositorio original puede no estar accesible.

SAM 2.1 es un modelo de segmentacion de imagenes y video "promptable": dado un punto, una caja o una mascara de entrada, produce mascaras de segmentacion precisas y las propaga a lo largo de fotogramas de video mediante memoria. La variante tiny usa un backbone de vision jerarquico Hiera de baja capacidad, pensada para inferencia rapida y despliegue en entornos con recursos limitados. El formato ONNX fp16 lo hace adecuado para ejecucion en CPU o GPU consumer mediante ONNX Runtime, sin necesidad de PyTorch.

El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento. Su relevancia radica en ser una alternativa ligera y portable para pipelines de segmentacion de video en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer jerarquico Hiera (SAM 2.1) con encoder de memoria para video |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

SAM 2.1 sigue la arquitectura de Segment Anything Model 2: un encoder de imagen basado en Hiera (en la variante tiny, la de menor capacidad de la familia), un encoder de memoria que almacena caracteristicas de fotogramas previos y un decoder de mascaras que combina las caracteristicas de imagen, las de memoria y los prompts del usuario. La innovacion principal frente a SAM 1 es la memoria de video, que permite propagar mascaras a traves de fotogramas sin re-prompt por fotograma.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo original fue entrenado por Meta; este repositorio es una copia byte a byte de la exportacion ONNX realizada por Diffusion Studio, sin cambios en los pesos.

## Capacidades

- Segmentacion de imagenes a partir de prompts (puntos, cajas, mascaras).
- Segmentacion y propagacion de mascaras en video con memoria entre fotogramas.
- Seguimiento de objetos a lo largo de secuencias de video.
- Inferencia en formato ONNX fp16, ejecutable con ONNX Runtime en CPU o GPU.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Segmentacion de video en pipelines de edicion: el modelo permite aislar objetos en secuencias de video con un solo prompt inicial y propagar la mascara, integrándose en herramientas de postproduccion como las que usa Crate Digger.
- Procesamiento en el borde (edge): al estar en ONNX fp16 y ser la variante tiny, puede ejecutarse en dispositivos con recursos limitados sin GPU dedicada, por ejemplo en tareas de analisis de video en tiempo real.
- Automatizacion de recortes de objetos: en flujos de trabajo de comercio electronico o catalogacion, se usa para extraer productos de fondos de video de forma consistente entre fotogramas.
- Analisis de video de vigilancia: seguimiento de personas u objetos mediante mascaras propagadas, con la ventaja de que el modelo no requiere re-prompt en cada fotograma.
- Anotacion asistida de datasets: generacion de mascaras de referencia para entrenar otros modelos de segmentacion o deteccion, reduciendo el trabajo manual.
- Integracion en aplicaciones web o moviles: el formato ONNX permite ejecutar el modelo en navegador (ONNX Runtime Web) o en dispositivos moviles para funciones de recorte o seleccion de objetos en video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de mIoU, latencia ni comparativas con otras variantes de SAM 2.1.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser la variante tiny en fp16 y con un tamano de repo de 0,1 GB, es previsible que quepa en GPUs consumer de gama media, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano reducido del modelo, aunque no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), ONNX Runtime Web para navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sam2.1-tiny-video-onnx-fp16 (este) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (espejo) |
| facebook/sam2.1-hiera-tiny | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (original) |
| diffusionstudio/sam2.1-tiny-video-onnx-fp16 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (fuente de la copia) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con otras variantes de SAM 2.1 (small, base, large) ni con modelos de segmentacion alternativos.

## Limitaciones y advertencias

- Este repositorio es una copia no oficial: no esta hecho ni respaldado por Meta ni por Diffusion Studio, y su permanencia depende del autor del espejo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, y no tiene capacidades multilingues.
- No hay datos publicados de rendimiento, latencia ni precision en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo original de Meta y de la exportacion de Diffusion Studio.
- Al ser la variante tiny, la precision de segmentacion sera inferior a la de las variantes mayores de SAM 2.1; no se dispone de cifras concretas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la segmentacion puede producir mascaras incorrectas en escenas complejas o con objetos poco contrastados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo de disponibilidad y no un modelo mantenido activamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/taldoty1/sam2.1-tiny-video-onnx-fp16
- Repositorio fuente de la copia: https://huggingface.co/diffusionstudio/sam2.1-tiny-video-onnx-fp16
- Modelo original: https://huggingface.co/facebook/sam2.1-hiera-tiny
