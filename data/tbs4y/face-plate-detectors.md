# Tbs4y/Face-Plate-Detectors

## Resumen

Face-Plate-Detectors es un paquete de tres modelos ONNX publicados por el usuario Tbs4y en Hugging Face, pensados para localizar rostros y matrículas de vehículo en imágenes. No son modelos de lenguaje ni de generación: son detectores de objetos cuyo único objetivo es indicar dónde está una cara o una matrícula para poder taparla o difuminarla, sin identificar personas ni leer caracteres. Se distribuyen en un repositorio de 0,2 GB bajo licencia MIT y con pesos almacenados en coma flotante de 16 bits.

El paquete incluye un detector de rostros basado en RetinaFace con backbone MobileNetV2 y dos detectores de matrículas basados en YOLOv9, en variantes t y s. Los tres están adaptados para ejecutarse en el navegador mediante ONNX Runtime Web, lo que permite procesar imágenes localmente en el cliente sin enviarlas a un servidor. Los modelos de matrículas se recortaron antes de su decodificación de cajas integrada, de modo que aceptan entradas de cualquier tamaño múltiplo de 32 y la decodificación y la eliminación de solapamientos se hacen fuera del grafo.

La relevancia práctica es la privacidad: se trata de una alternativa de código abierto, verificable (la model card incluye hashes SHA-256 de cada fichero) y ejecutable en el lado del usuario, orientada a herramientas de anonimización de imágenes y vídeo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaFace con backbone MobileNetV2 (rostros) y YOLOv9-t / YOLOv9-s (matrículas), en formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | pesos en fp16 convertidos a fp32 al cargar; no se indican otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp16 en disco); repositorio de 0,2 GB |
| Entrada (rostros) | `input` [1,3,H,W], BGR 0–255 menos media (104, 117, 123) |
| Entrada (matrículas) | `images` [1,3,H,W], RGB normalizado a 0–1; tamaño múltiplo de 32 |
| Salida (rostros) | `loc`, `conf`, `landmarks` con anclas RetinaFace (16/32, 64/128, 256/512 a strides 8/16/32, varianzas 0,1 y 0,2) |
| Salida (matrículas) | `raw` [1,65,N]: 64 valores de caja (4 lados × 16 bins) y score pre-sigmoid en strides 8, 16 y 32 |

## Arquitectura y entrenamiento

No se entrenó ningún modelo nuevo durante la publicación: el repositorio contiene únicamente conversiones. El detector de rostros deriva de `yakhyo/retinaface-pytorch` (release v0.0.1, licencia MIT), un RetinaFace con backbone MobileNetV2 entrenado por su autor sobre WIDER FACE; RetinaFace procede de Deng et al. (arXiv:1905.00641). RetinaFace predice, además de la caja, puntos de referencia faciales (landmarks), lo que se refleja en la salida `landmarks` del ONNX.

Los detectores de matrículas derivan de `ankandrew/open-image-models` (release `assets`, licencia MIT), con arquitectura YOLOv9 (Wang et al., arXiv:2402.13616) en dos escalas: t (entrada de 640 px en el original) y s (608 px). Respecto a los originales se aplicaron dos cambios explícitos: los pesos grandes se guardan como fp16 y se reconvierten a fp32 al cargar, y los modelos se recortaron antes de la decodificación de cajas integrada, de modo que la salida es la `raw` con 64 valores por celda y la decodificación (distribución por bins) más la supresión de solapamientos se realizan fuera del modelo. Los scripts de conversión (numpy y onnx) están en la carpeta `conversion/` y reproducen los ficheros.

## Capacidades

- Detección de rostros con cajas delimitadoras, puntuaciones de confianza y landmarks faciales.
- Detección de matrículas de vehículo con decodificación de caja por bins (estilo DFL) y puntuación por celda.
- Inferencia en navegador mediante ONNX Runtime Web, sin backend adicional.
- Aceptación de tamaños de imagen arbitrarios múltiplos de 32 en los modelos de matrículas.
- Procesado offline/local: no requiere subir la imagen a un servidor.
- No realiza reconocimiento facial, identificación de personas ni lectura de caracteres de matrículas.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Difuminado de caras en fotos compartidas en redes: el detector RetinaFace puede ejecutarse en el cliente con ONNX Runtime Web y aplicar un desenfoque sobre las cajas y landmarks antes de subir la imagen, sin exponer el original a un servidor.
- Anonimización de matrículas en vídeo de tráfico o aparcamientos: el modelo YOLOv9-s con entrada múltiplo de 32 permite procesar fotogramas de resoluciones variables y tapar las matrículas detectadas antes de publicarlos.
- Herramientas web de privacidad sin backend: al ejecutarse en el navegador del visitante, encaja en servicios de edición de imágenes donde no se quiere transferir datos personales a la nube.
- Cumplimiento de RGPD en publicaciones corporativas: revisión previa de material fotográfico para localizar rostros y matrículas que deban ocultarse antes de su difusión.
- Preprocesado en pipelines de visión por computador: usar los detectores como paso previo para recortar o enmascarar regiones sensibles antes de alimentar otros modelos de análisis.
- Verificación de material antes de compartir: ejecución local en el equipo del usuario para comprobar si una imagen contiene caras o matrículas identificables, con la advertencia de que conviene revisar manualmente el resultado.
- Detección de landmarks faciales para encuadre o recorte: los puntos de referencia de RetinaFace permiten alinear o centrar rostros en aplicaciones de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repositorio completo ocupa 0,2 GB y contiene tres modelos, por lo que cada uno es de tamaño reducido (del orden de decenas de megabytes), apto para inferencia en CPU.
- GPU recomendadas: no se especifican; al ser detectores pequeños en ONNX, funcionan en CPU y en GPUs consumer. No hay datos para recomendar A100, H100 o RTX 4090 concretamente.
- Cabe en GPU consumer: sí, por el tamaño del repositorio (0,2 GB en total), aunque no hay cifras de VRAM publicadas.
- Opciones de despliegue: ONNX Runtime Web en navegador (caso de uso previsto); también ONNX Runtime en Python o C++ al ser ficheros ONNX estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos publicados en la información disponible. Como referencia de familia, los modelos de los que derivan son `yakhyo/retinaface-pytorch` (RetinaFace/MobileNetV2) y `ankandrew/open-image-models` (YOLOv9-t y YOLOv9-s para matrículas), ambos bajo licencia MIT; el valor añadido de este repositorio es la conversión a fp16, el recorte de la decodificación y el empaquetado para ONNX Runtime Web.

| Modelo | Tipo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| este paquete (Tbs4y) | RetinaFace + YOLOv9-t/s | MIT | ONNX fp16 | Hugging Face |
| yakhyo/retinaface-pytorch v0.0.1 | RetinaFace MobileNetV2 | MIT | PyTorch | GitHub |
| ankandrew/open-image-models (release assets) | YOLOv9-t/s matrículas | MIT | no disponible | GitHub |

## Limitaciones y advertencias

- Los propios autores advierten de que ningún detector encuentra todo: caras y matrículas pequeñas, giradas, cubiertas, oscuras o borrosas pueden pasar desapercibidas.
- Pueden producirse falsos positivos: objetos que no son caras ni matrículas pueden marcarse por error.
- Recomendación explícita de revisar siempre el resultado antes de compartir una imagen o un vídeo.
- La model card no proporciona métricas de precisión, recall ni mAP, por lo que no se puede cuantificar su rendimiento.
- Los pesos están en fp16 en disco y se convierten a fp32 al cargar: hay que verificar compatibilidad con el runtime antes de desplegar.
- Los modelos de matrículas no incluyen la decodificación de cajas: el integrador debe implementar la decodificación por bins (64 valores por celda) y la supresión de solapamientos fuera del grafo.
- Licencia MIT: permite uso comercial y modificación manteniendo el aviso de copyright; conviene conservar los ficheros de licencia de las fuentes originales incluidos en el repositorio.
- El repositorio no registra descargas ni likes y su fecha de creación es reciente; no hay evidencia de uso en producción.

## Enlaces

- https://huggingface.co/Tbs4y/Face-Plate-Detectors
- https://lumipixai.com (herramientas Face & Plate Blur)
- https://github.com/yakhyo/retinaface-pytorch (fuente del modelo de rostros, v0.0.1)
- https://github.com/ankandrew/open-image-models (fuente de los modelos de matrículas, release `assets`)
- https://arxiv.org/abs/1905.00641 (RetinaFace, Deng et al.)
- https://arxiv.org/abs/2402.13616 (YOLOv9, Wang et al.)
