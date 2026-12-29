# Tbs4y/SAM2.1

## Resumen

SAM 2.1 es la version 2.1 de Segment Anything Model 2 (SAM 2) de Meta AI, un modelo de segmentacion de imagenes y videos basado en el paper "SAM 2: Segment Anything in Images and Videos" (Ravi et al., 2024). Este repositorio concreto, publicado por el usuario Tbs4y, ofrece una exportacion a ONNX Runtime Web de los modelos de imagen Base Plus y Large, pensada para ejecutar segmentacion interactiva directamente en el navegador.

La exportacion separa cada modelo en dos grafos: un encoder que procesa la imagen una sola vez (entrada de 1024x1024 píxeles) y genera embeddings multi-escala, y un decoder ligero que convierte clics o cajas del usuario en mascaras de objeto. Los pesos se almacenan en float16 para reducir el tamano del repositorio (0,6 GB en total), manteniendo el calculo en float32.

Es relevante porque permite desplegar segmentacion de objetos de alta calidad sin servidor backend, con inferencia local en el navegador mediante ONNX Runtime Web, y porque el modelo base de Meta esta bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer jerarquico (Hiera) con encoder de imagen y decoder de prompts; exportado a ONNX |
| Parametros totales | No disponible (el repositorio no declara conteo de parametros; el encoder Base Plus pesa 153.312.040 bytes y el Large 445.134.669 bytes en float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 1024x1024 píxeles) |
| Tipos de cuantizacion | Float16 en pesos (con cast a float32 en uso); sin otras cuantizaciones documentadas |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ficheros `.onnx` con pesos integrados en float16) |

## Arquitectura y entrenamiento

SAM 2.1 emplea un encoder de imagen tipo Hiera (vision transformer jerarquico) que procesa la imagen a 1024x1024 y produce tres mapas de embeddings: `[1,32,256,256]`, `[1,64,128,128]` y `[1,256,64,64]`. El decoder recibe esos embeddings junto con prompts del usuario (`input_points` en pixeles de la imagen de 1024x1024, `input_labels` con 1 para "este objeto" y 0 para "no este objeto", y `input_boxes`) y devuelve tres mascaras candidatas (`pred_masks` de forma `[1,1,3,256,256]`, donde los valores por encima de 0 indican objeto) junto con sus puntuaciones de IoU (`iou_scores` de forma `[1,1,3]`).

La exportacion ONNX une cada grafo con su fichero de pesos y almacena como float16 todo peso de 64 valores o mas, con cast a float32 en el punto de uso. La red no cambia y calcula en float32, por lo que funciona en CPU y en GPUs sin soporte de 16 bits. Frente a la exportacion en float32 (Base Plus, una foto), los embeddings difieren entre un 0,07 % y un 0,10 % de su dispersion, y las tres mascaras resultantes son identicas. No se documentan en esta ficha datos de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF/DPO); el modelo original proviene del paper de Meta.

## Capacidades

- Segmentacion interactiva de imagenes a partir de clics, etiquetas positivas/negativas y cajas delimitadoras.
- Generacion de tres mascaras candidatas por prompt con puntuaciones de IoU para seleccionar la mejor.
- Inferencia en navegador mediante ONNX Runtime Web, con encoder ejecutado una vez por imagen y decoder reutilizable para multiples prompts.
- Ejecucion en CPU y en GPUs sin soporte de 16 bits (calculo interno en float32).
- Modelos de dos tamanos: Base Plus (encoder de 153 MB) y Large (encoder de 445 MB).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Herramienta de recorte en el navegador: el usuario sube una foto, hace clic sobre un objeto y el decoder devuelve la mascara; al ejecutarse en ONNX Runtime Web no requiere backend ni subir la imagen a un servidor.
- Edicion fotografica local: seleccionar personas, productos o fondos para aplicar desenfoque, cambio de fondo o retoque, aprovechando que el encoder se ejecuta una sola vez y admite multiples prompts sobre la misma imagen.
- Anotacion asistida de datasets: generar mascaras iniciales en tareas de etiquetado de imagenes para revision humana posterior, con la puntuacion de IoU como criterio de confianza.
- Segmentacion en aplicaciones de realidad aumentada web: aislar objetos en tiempo real dentro de una pagina para superponer elementos virtuales.
- Procesamiento de imagenes medicas o industriales en entornos sin conectividad: al correr en CPU, permite segmentar en equipos sin GPU y sin acceso a la nube.
- Prototipado rapido de pipelines de vision: validar prompts y umbrales de mascara con el modelo Large antes de integrar una solucion de segmentacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el encoder Base Plus ocupa 153 MB y el Large 445 MB en disco, y los embeddings intermedios son pequenos (`[1,256,64,64]` como mayor tensor), por lo que la huella en memoria es reducida.
- GPU recomendadas: no especificadas; el modelo esta disenado para ejecutarse en CPU y en GPUs sin soporte de 16 bits, lo que incluye GPUs consumer.
- Cabe en GPU consumer: si, al estar pensado para ONNX Runtime Web y calculo en float32.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en CPU/GPU; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAM 2.1 Base Plus (esta exportacion) | No disponible (encoder 153 MB fp16) | Imagen 1024x1024 | Apache 2.0 | ONNX en HF, ejecutable en navegador |
| SAM 2.1 Large (esta exportacion) | No disponible (encoder 445 MB fp16) | Imagen 1024x1024 | Apache 2.0 | ONNX en HF, ejecutable en navegador |
| facebook/sam2.1-hiera-base-plus | No disponible | Imagen 1024x1024 | Apache 2.0 | Pesos originales en HF |
| facebook/sam2.1-hiera-large | No disponible | Imagen 1024x1024 | Apache 2.0 | Pesos originales en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision sin componente de lenguaje: no genera texto, no razona y no soporta tool calling.
- No se documentan sesgos conocidos ni evaluaciones de robustez en esta ficha.
- Riesgo de mascaras imprecisas en objetos con bordes ambiguos o en imagenes de baja resolucion; el decoder devuelve tres candidatas con IoU para mitigarlo.
- Entrada fija a 1024x1024 con normalizacion ImageNet; imagenes de otra relacion de aspecto se estiran, lo que puede afectar la precision.
- La exportacion float16 introduce una diferencia de 0,07-0,10 % en la dispersion de los embeddings respecto a float32, aunque las mascaras resultantes son identicas en la prueba documentada.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio incluye una copia sin cambios de `LICENSE.txt` del repositorio SAM 2; conviene revisarla antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una exportacion de terceros, no oficial de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/SAM2.1
- Repositorio oficial SAM 2 (codigo y checkpoints): https://github.com/facebookresearch/sam2
- Pesos oficiales Base Plus: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Pesos oficiales Large: https://huggingface.co/facebook/sam2.1-hiera-large
- Exportacion ONNX Base Plus: https://huggingface.co/onnx-community/sam2.1-hiera-base-plus-ONNX
- Exportacion ONNX Large: https://huggingface.co/onnx-community/sam2.1-hiera-large-ONNX
- Paper SAM 2 (Ravi et al., 2024): no disponible como enlace directo en la informacion proporcionada.
