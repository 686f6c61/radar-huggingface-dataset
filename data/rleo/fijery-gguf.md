# rleo/Fijery-GGUF

## Resumen

Fijery-GGUF es un paquete de cuatro modelos de vision de pequeno tamano empaquetados en un unico archivo GGUF de 25,7 MB, orientado a la eliminacion de fondo y la deteccion de objetos en dispositivos moviles sin conexion. Lo publica el autor rleo bajo la libreria `fijery-rs`, junto a un motor de inferencia escrito en Rust, y no esta pensado para llama.cpp: el archivo usa una arquitectura propia (`general.architecture = fijery`) en la que el grafo de cada modelo se almacena como JSON en los metadatos.

El paquete integra cuatro redes de segmentacion y deteccion de proposito general: `u2netp` (eliminacion de fondo de cualquier sujeto, 320 x 320), `modnet` (matte de retrato de una persona, 512 x 512), `sinet` (mascara rapida de retrato, 256 x 256) y `efficientdet` (deteccion sobre las 80 clases COCO, 320 x 320). El conjunto de pesos asciende a 11.017.717 parametros.

Es relevante para desarrolladores que necesitan capacidades de vision basica (recorte de fondos, matting de retratos, deteccion de objetos) en Android o en entornos edge sin dependencias pesadas ni conexion, con una huella de 25,7 MB y tiempos de decenas de milisegundos a segundo y medio en CPU de movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro redes convolucionales independientes empaquetadas en un contenedor GGUF con grafo propio en JSON (`general.architecture = fijery`): U2Netp, MODNet, SINet y EfficientDet-Lite0 |
| Parametros totales | 11.017.717 (suma de los cuatro modelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entradas fijas de 256 x 256, 320 x 320 y 512 x 512) |
| Tipos de cuantizacion | Principalmente F32; algunas capas escaladas y almacenadas en F16 (con factor de escala `.e` para canales pequenos) |
| Idiomas soportados | No disponible |
| Licencia | `other`, declarada como Apache-2.0-and-MIT en `LICENSE.md` (pesos de sus autores originales, solo cambia el formato) |
| Formato de pesos | GGUF (un unico `fijery.gguf`, 25,7 MB) |

## Arquitectura y entrenamiento

El archivo no contiene un unico modelo, sino cuatro redes de segmentacion y deteccion con entrada de imagen de resolucion fija. Cada una se describe en los metadatos como un grafo de operaciones en JSON (`fijery.<modelo>.graphe` con `ops` y `sorties`), junto a su tarea (`fond`, `portrait`, `apercu`, `objets`), lado de la entrada (`cote`), media y desviacion estandar sobre RGB 0-255 (`moyenne`, `ecart`), el formato de lectura de la salida (`fin`), la licencia y la fuente. Los tensores se nombran como `<modelo>.<w>` y existe un tensor `<modelo>.<w>.e` cuando es necesario reescalar los canales antes de almacenarlos en F16 para evitar que los valores muy pequenos se anulen.

Los modelos provienen de fuentes publicas: U2Netp de U-2-Net (Apache-2.0), MODNet (Apache-2.0), SINet (MIT, exportado por Qualcomm) y EfficientDet-Lite0 de MediaPipe (Apache-2.0 segun litert-community). No se ha realizado entrenamiento propio: solo una conversion de formato. No hay informacion sobre numero de tokens, datasets, RLHF o DPO porque no son modelos de lenguaje. La ejecucion se delega en `fijery-rs`, un motor Rust con soporte para Android mediante JNI y una clase Java.

## Capacidades

- Eliminacion de fondo para cualquier sujeto con `u2netp` (salida en rango 0 a 1).
- Matting de retrato en primer plano con `modnet` (entrada 512 x 512, salida 0 a 1).
- Generacion rapida de mascara de retrato con `sinet` (entrada 256 x 256, salida en logits hasta 11,7).
- Deteccion de objetos de las 80 clases COCO con `efficientdet` (entrada 320 x 320, salida en puntuaciones y desplazamientos de caja).
- Ejecucion completamente offline en CPU, sin GPU, orientada a telefonos.
- Interfaz de linea de comandos (`fijery <gguf> fond|portrait|apercu|objets ...`) y API para Android via JNI y Java.
- Inferencia con imagenes en formato PPM y salidas en PGM.
- No soporta tool calling, agentes ni razonamiento en multiples pasos: es un conjunto de modelos de vision estatico.

## Casos de uso

- Eliminacion de fondo en apps de retrato o productos: `u2netp` procesa una imagen a 320 x 320 y genera una mascara alfa que se aplica sobre el original; la huella de 25,7 MB cabe en cualquier APK sin modelos adicionales ni red.
- Recorte de retratos en videollamadas o editoras de fotos: `modnet` ofrece un matte mas fino para una persona cercana a la camara, adecuado para fondos virtuales en conversaciones o en apps de tirar fotos.
- Mascara facial rapida en tiempo real: `sinet` responde en 40-50 ms por fotograma en CPU de movil (SM7150), lo que permite previsualizacion de recorte antes de aplicar un matte completo.
- Deteccion de objetos generica en camara: `efficientdet` devuelve cajas y clases COCO en 160-260 ms, suficiente para contar objetos, avisar sobre elementos de una escena o etiquetar automaticamente galerias fotograficas.
- Pipeline de clasificacion y recorte en servidores sin GPU: un servicio en Rust puede cargar el GGUF una vez y servir las cuatro tareas por CLI o API embebida, evitando dependencias de ONNX Runtime o LiteRT.
- Aplicaciones Android offline (modo avion): las cuatro redes corren en dispositivo, algo util en escenarios de campo o privacidad donde no se debe subir la imagen a la nube.
- Herramientas de escritorio Linux/macOS para preparacion de datasets: generacion masiva de mascaras y cajas para preetiquetado antes de entrenar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision en la informacion disponible. El autor indica explicitamente que no se ejecuto ninguna evaluacion de exactitud sobre el archivo convertido.

Si se han publicado mediciones de tiempo y el error maximo frente a ONNX Runtime (LiteRT en el caso de EfficientDet) en un telefono Snapdragon SM7150 usando solo CPU y computo F32:

| Modelo | Tiempo (ms) | Error maximo de salida | Rango de salida |
|---|---|---|---|
| `u2netp` | 1100 a 1800 | 0,0001 | 0 a 1 |
| `modnet` | 1100 a 1700 | 0,009 | 0 a 1 |
| `sinet` | 40 a 50 | 0,00002 | logits, hasta 11,7 |
| `efficientdet` | 160 a 260 | 0,002 | puntuaciones y desplazamientos, hasta 2,4 |

No hay datos de throughput en GPU, ni benchmarks comparativos con todas las metricas habituales (IoU, mAP) porque el autor no los ha publicado.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 25,7 MB en disco; dado que usa F32 mayoritariamente, en memoria rondara 40-50 MB incluyendo tensores F32 y estado intermedio, aunque no se da una cifra exacta.
- GPU recomendadas: no es necesaria; el diseno es CPU-first para moviles.
- Cabe en GPU consumer con holgura sobrada (RTX 4090, RTX 3060, etc.) pero el runtime `fijery-rs` del autor no documenta uso de GPU.
- Opciones de despliegue: `fijery-rs` (Rust) en escritorio y Android via JNI/Java. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia medida en CPU de movil (SM7150, dos nucleos rapidos, F32): 40-50 ms (`sinet`), 160-260 ms (`efficientdet`), 1,1-1,8 s (`u2netp` y `modnet`).

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Tiempo en movil | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fijery-GGUF (este) | Fondo, retrato, mascara y deteccion en un solo archivo | 11 M (4 redes) | 256, 320 y 512 px fijos | 40 ms a 1,8 s (CPU) | Apache-2.0-and-MIT (other) | Hugging Face y GitHub |
| U-2-Net / U2Netp original | Eliminacion de fondo | ~1,1 M (U2Netp) | 320 x 320 | No disponible | Apache-2.0 | GitHub y ONNX |
| MODNet | Portrait matting | No disponible | 512 x 512 | No disponible | Apache-2.0 | GitHub |
| EfficientDet-Lite0 (MediaPipe) | Deteccion COCO | No disponible | 320 x 320 | ~160-260 ms (referencia LiteRT) | Apache-2.0 | MediaPipe/LiteRT |

No hay equivalencias unicas porque Fijery reune cuatro tareas en un mismo archivo GGUF; la comparacion se hace modelo a modelo.

## Limitaciones y advertencias

- `modnet` y `sinet` esperan una sola persona cerca de la camara; escenas con varias personas o de calle fallan.
- Las fotos se estiran a un cuadrado antes de pasar por la red, lo que deforma imagenes no cuadradas.
- No es compatible con llama.cpp ni con herramientas basadas en GGUF generico: solo el runtime `fijery-rs`.
- No hay metricas de precision publicadas; los datos son de error numerico frente a las referencias, no de calidad de segmentacion.
- La licencia es `other` (Apache-2.0-and-MIT segun el archivo de licencia), con pesos que pertenecen a sus autores originales; conviene revisar `LICENSE.md` antes de uso comercial.
- Cinco redes menores y el catalogo de objetos solo cubre las 80 clases COCO, sin clases adicionales.
- El modelo no traduce ni genera texto: solo devuelve mascaras y cajas.

## Enlaces

- Hugging Face: https://huggingface.co/rleo/Fijery-GGUF
- Motor fijery-rs: https://github.com/rzafiamy/fijery-rs
- U-2-Net (fuente de `u2netp`): https://github.com/xuebinqin/U-2-Net
- MODNet (fuente de `modnet`): https://github.com/ZHKKKe/MODNet
- SINet exportado por Qualcomm: https://huggingface.co/qualcomm/SINet
- ext_portrait_segmentation: https://github.com/clovaai/ext_portrait_segmentation
- EfficientDet-Lite0 en MediaPipe: https://developers.google.com/edge/mediapipe/solutions/vision/object_detector
- EfficientDet en litert-community: https://huggingface.co/litert-community/efficientdet
