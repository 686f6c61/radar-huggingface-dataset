# tomfl/obscura-models

## Resumen

Obscura models es un repositorio de pesos en formato ONNX publicado por el desarrollador tomfl que agrupa los modelos de vision por computador que consume la aplicacion Obscura (https://obscura.tomfl.dev). No es un modelo unico, sino una coleccion de conversiones a ONNX de tres familias de modelos de imagen y video: NAFNet para eliminacion de ruido en imagen, SAM 2.1 para segmentacion y rotoscopia de video, y SAM 3 para segmentacion guiada por texto y seguimiento en video.

El repositorio esta orientado a la inferencia local y al consumo desde aplicaciones cliente: todos los grafos se exportan en ONNX opset 17 y se acompanan de hashes SHA-256 por archivo. NAFNet se ofrece en FP32 y FP16, mientras que SAM 2.1 se publica en cuatro tamanos (tiny, small, base_plus y large) y SAM 3 en un unico conjunto encoder/tracker complementado por un detector y un codificador de texto.

Su relevancia practica reside en que empaqueta modelos de referencia (Megvii NAFNet, Meta SAM 2.1 y Meta SAM 3) en artefactos ONNX listos para ejecutar con cualquier runtime compatible, evitando al desarrollador la exportacion manual. La licencia agregada del repositorio es MIT, pero los archivos derivados de SAM 2.1 y SAM 3 quedan sujetos a Apache 2.0 y a la SAM License respectivamente, un detalle critico para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (image restoration) y SAM 2.1 / SAM 3 (segmentacion y tracking de video, vision transformer con memoria) |
| Parametros totales | 1.881.825.088 (suma de pesos en el Hub); NAFNet-SIDD-width32 FP32: 117.085.438 bytes; SAM 2.1 tiny/small/base_plus/large encoders: 109.379.440 / 137.926.054 / 277.379.432 / 852.356.147 bytes; SAM 3 encoder 921.077.026 bytes, tracker 59.294.821 bytes, detector 95.827.175 bytes, text encoder 706.762.467 bytes |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelos de vision, sin contexto textual; SAM 3 acepta como maximo 32 tokens BPE de CLIP para la frase de texto) |
| Tipos de cuantizacion | FP32 y FP16 (NAFNet); FP32 y FP16 con cast a FP32 en carga (SAM 2.1 y SAM 3) |
| Idiomas soportados | no disponible; el detector de SAM 3 consume frases cortas en ingles segun los ejemplos de la model card |
| Licencia | MIT para el repositorio y NAFNet; Apache 2.0 para SAM 2.1; SAM License (version de 19 de noviembre de 2025) para SAM 3 |
| Formato de pesos | ONNX (opset 17), tambien etiquetado como GGUF en los tags del Hub; sin safetensors |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network) es una red de restauracion de imagen presentada en el paper "Simple Baselines for Image Restoration" (Chen, Chu, Zhang y Sun, ECCV 2022). El modelo incluido es la variante NAFNet-SIDD-width32 entrenada por Megvii sobre el dataset SIDD para eliminacion de ruido, convertida sin modificaciones desde el checkpoint oficial `NAFNet-SIDD-width32.pth` a ONNX opset 17. La variante FP16 usa onnxconverter-common con entradas y salidas en FP32. La entrada es un tensor `input` en formato NCHW RGB normalizado en el rango 0..1, con altura y anchura multiples de 16; el padding interno de la red se omite y el llamante debe aplicar tiling.

SAM 2.1 y SAM 3 son segmentadores y rastreadores de video de Meta. En ambos casos la exportacion divide el modelo en dos grafos: un encoder que se ejecuta una vez por fotograma y un paso de tracking cuyo banco de memoria es entrada y salida, de modo que la aplicacion conserva el estado. Para SAM 2.1 se exportan las cuatro variantes Hiera (tiny, small, base_plus y large) en float32 sin cambios; la exportacion escribe RoPE con coseno y seno y proyecta las claves de memoria en dos partes para mantener dinamico el numero de memorias, y se valido contra `SAM2VideoPredictor` sobre un clip de DAVIS con IoU de 1.0000 y logits de borde con diferencia inferior a 0.002. Para SAM 3 el encoder trabaja con fotogramas de 1008 x 1008, caracteristicas de 72 x 72 y mascaras de 288 x 288; el backbone se almacena en float16 y se convierte a float32 al cargar (desviacion media de caracteristicas de 0.0003) y los grafos coinciden con PyTorch dentro de 4e-4, con 0.014 para el encoder en float16. El detector SAM 3 parte de la salida `trunk` del encoder y el codificador de texto acepta 32 ids BPE de CLIP. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Eliminacion de ruido en imagen (denoising) con NAFNet entrenado sobre SIDD, con entrada y salida RGB en el rango 0..1.
- Segmentacion de instancias y rotoscopia de video con SAM 2.1 en cuatro tamanos, con banco de memoria persistente gestionado por la aplicacion.
- Seguimiento de objetos en video con SAM 3, incluyendo un detector que localiza instancias a partir de frases cortas como "the dog" o "wheel".
- Segmentacion guiada por texto (text-prompted segmentation) mediante el detector y el codificador de texto de SAM 3.
- Ejecucion en ONNX opset 17 compatible con runtimes ONNX y con el tag `endpoints_compatible` del Hub.
- Ejecucion en dispositivo local: el diseno de descarga bajo demanda y el tiling de NAFNet apuntan a inferencia en cliente.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: el pipeline es `image-to-image`.

## Casos de uso

- Eliminacion de ruido en fotografia de movil o web: NAFNet-SIDD-width32 procesa imagenes RGB en NCHW con dimensiones multiplos de 16; en FP16 ocupa unos 59 MB, lo que permite integrarlo en un navegador o en una app de escritorio con ejecucion local.
- Limpieza previa a OCR o a pipelines de vision: aplicar NAFNet reduce el ruido de capturas con poca luz antes de pasar la imagen a un motor de reconocimiento de texto, mejorando la relacion senal-ruido sin salir del dispositivo.
- Rotoscopia y borrado de fondo en video: SAM 2.1 separa encoder (una vez por fotograma) y tracking (con banco de memoria persistente), lo que permite mantener la mascara de un sujeto entre fotogramas sin reprocesar el video completo.
- Edicion de video con seleccion por palabra: SAM 3 permite lanzar una frase corta en ingles (hasta 32 tokens BPE) y obtener las instancias correspondientes, util para seleccionar vehiculos, personas o animales y aplicar recortes o efectos.
- Herramientas de anotacion de datasets de segmentacion: el par encoder/tracker de SAM 2.1 y 3 permite propagar mascaras anotadas manualmente a lo largo de un clip, reduciendo el coste de etiquetado de datasets de video.
- Procesado de video en el borde (edge): SAM 2.1 tiny necesita apenas 109 MB para el encoder y 57 MB para el tracker, de modo que puede ejecutarse en un portatil o en hardware embebido compatible con ONNX.
- Aplicaciones de privacidad: ofuscar caras o matricula mediante deteccion por texto con SAM 3 y mascara posterior, ejecutando todo en local sin enviar fotogramas a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta validaciones de equivalencia numerica entre los grafos ONNX y los modelos PyTorch de origen:

| Validacion | Resultado |
|---|---|
| SAM 2.1 ONNX frente a SAM2VideoPredictor (clip DAVIS) | IoU 1.0000; logits de borde con diferencia < 0.002 |
| SAM 3 ONNX frente a PyTorch (atencion de memoria, mascara, pointer, score) | coincidencia; grafos dentro de 4e-4 |
| SAM 3 encoder con pesos float16 | diferencia de 0.014 frente a PyTorch |
| SAM 3 encoder float16 -> float32 en carga | desviacion media de caracteristicas de 0.0003 |

## Requisitos de hardware

- NAFNet-SIDD-width32: unos 59 MB en FP16 y 117 MB en FP32 de pesos; cabe sin dificultad en cualquier GPU consumer y en CPU, e incluso en memoria de movil.
- SAM 2.1: encoders de 109 MB (tiny), 138 MB (small), 277 MB (base_plus) y 852 MB (large), mas un tracker de 57 MB comun. Las variantes tiny y small caben en GPUs consumer de 4-8 GB; base_plus en 8 GB; large en 12 GB o mas.
- SAM 3: encoder de 921 MB, tracker de 59 MB, detector de 96 MB y codificador de texto de 707 MB; el conjunto requiere del orden de 2 GB de memoria solo en pesos, con activaciones que dependen de la resolucion de 1008 x 1008. Encaja en GPUs consumer de 12-16 GB y con holgura en A100 u H100.
- GPU recomendadas: RTX 3060 o superior para SAM 2.1 y NAFNet; RTX 4090, A100 o H100 para SAM 3 a 1008 x 1008 con lotes mayores.
- Opciones de despliegue: cualquier runtime ONNX (ONNX Runtime, con ejecucion en CPU, CUDA, DirectML o TensorRT), aplicaciones de escritorio y navegador; tambien aparece el tag GGUF en el Hub.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto o resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obscura models – NAFNet-SIDD-width32 | 117 MB (FP32), 59 MB (FP16) | Cualquier tamano multiplo de 16 | Validado numericamente; sin benchmarks publicados en la ficha | MIT (NAFNet) | ONNX en Hub, repo de 15,9 GB |
| Obscura models – SAM 2.1 | 109-852 MB por encoder + 57 MB tracker | Resolucion de video; sin contexto textual | IoU 1.0000 frente a PyTorch en DAVIS | Apache 2.0 | ONNX en Hub |
| Obscura models – SAM 3 | ~1,78 GB (encoder, tracker, detector, texto) | 1008 x 1008; frases de hasta 32 tokens BPE | Grafos dentro de 4e-4 frente a PyTorch | SAM License | ONNX en Hub |
| Restauracion de imagen alternativa (por ejemplo DnCNN, Restormer) | No disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| Segmentadores de video alternativos | No disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no es un modelo unico: los resultados, la licencia y los requisitos cambian segun el archivo que se use.
- La licencia global es MIT, pero los archivos de SAM 2.1 estan bajo Apache 2.0 y los de SAM 3 bajo la SAM License, que prohibe usos militares, de guerra, nucleares, de espionaje o relacionados con armas e impone controles comerciales. Es imprescindible revisar `SAM-LICENSE.txt` antes de un uso comercial.
- El detector de SAM 3 consume frases cortas, con un maximo de 32 ids BPE de CLIP; no es un modelo de comprension de lenguaje general y su eficacia fuera de frases sencillas no esta documentada.
- NAFNet-SIDD-width32 esta entrenada sobre SIDD: otros tipos de degradacion (desenfoque, compresion, baja resolucion) no estan cubiertos por la model card y requieren validacion propia.
- NAFNet no aplica padding interno: el llamante debe asegurar dimensiones multiplos de 16 y gestionar el tiling, o se producirian artefactos en los bordes.
- Los grafos de SAM 3 almacenan el encoder y el detector en float16 y los convierten a float32 al cargar, lo que introduce una desviacion media de 0.0003 en las caracteristicas y de 0.014 en el encoder frente a PyTorch.
- Riesgo de alucinacion: no aplica en el sentido habitual al no ser un modelo generativo de texto, pero la segmentacion por texto puede devolver instancias espurias en escenas ambiguas; no hay datos publicados sobre tasas de falsos positivos.
- No se dispone de informacion sobre sesgos en los datos de entrenamiento de NAFNet, SAM 2.1 ni SAM 3 mas alla de lo publicado por sus autores originales.
- El tamano del repositorio (15,9 GB) implica una descarga considerable; el autor indica que los modelos se descargan bajo demanda, pero la operacion completa requiere planificar el almacenamiento.
- No hay informacion sobre latencia, throughput ni consumo de memoria en produccion; conviene medir en el hardware objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/tomfl/obscura-models
- Aplicacion Obscura: https://obscura.tomfl.dev
- NAFNet (paper y codigo): https://github.com/megvii-research/NAFNet
- Licencia de NAFNet: https://github.com/megvii-research/NAFNet/blob/main/LICENSE
- SAM 2 (codigo y checkpoints): https://github.com/facebookresearch/sam2
- Licencia de SAM 2: https://github.com/facebookresearch/sam2/blob/main/LICENSE
- SAM 3: https://github.com/facebookresearch/sam3
- Licencia SAM 3 (copia en el repositorio): https://huggingface.co/tomfl/obscura-models/blob/main/SAM-LICENSE.txt
- Checkpoints SAM 3: https://huggingface.co/facebook/sam3
