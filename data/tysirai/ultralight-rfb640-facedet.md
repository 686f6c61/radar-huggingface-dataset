# tysirai/UltraLight-RFB640-FaceDet

## Resumen

UltraLight-RFB640-FaceDet es un modelo de deteccion de rostros publicado por el usuario tysirai en Hugging Face bajo el formato de modelo alojado (hosted) de la libreria tysirai. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un detector facial ultraligero derivado del proyecto Ultra-Light-Fast-Generic-Face-Detector-1MB de Linzaer, concretamente la variante ONNX version-RFB-640. El modelo recibe imagenes y devuelve cajas delimitadoras, puntuaciones de confianza y una mascara de validez por cada rostro detectado.

La relevancia de esta ficha es limitada en el contexto de IA generativa: el modelo no genera texto, no razona y no soporta tool calling. Su interes reside en que ejemplifica el nuevo formato de empaquetado hosted de tysirai, que envuelve pesos externos (descargados y verificados por SHA-256) en una interfaz estandarizada con slots de entrada y salida tipados. El repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB y fue creado en diciembre de 2026.

Conviene subrayar que la model card indica explicitamente que las salidas de landmarks son ceros (no hay puntos faciales reales) y que los pesos no se copian al repositorio, sino que se cargan desde el repositorio original de Linzaer en un commit concreto. La licencia declarada es MIT para los pesos, Apache-2.0 para el codigo y CC-BY-NC-ND-4.0 para los datos de entrenamiento, una combinacion que merece atencion para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector facial ultraligero tipo SSD (red convolucional, variante RFB-640); no es un transformer |
| Parametros totales | no disponible (el nombre del proyecto original alude a ~1 MB de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX (version-RFB-640) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT (pesos), Apache-2.0 (codigo), CC-BY-NC-ND-4.0 (datos de entrenamiento) |
| Formato de pesos | ONNX externo, cargado desde Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB en el commit dffdddda; el repo propio contiene safetensors de empaquetado |

## Arquitectura y entrenamiento

El modelo subyacente es Ultra-Light-Fast-Generic-Face-Detector-1MB, un detector facial basado en una red convolucional estilo SSD con modulos RFB (Receptive Field Block) en su variante de 640 pixeles de entrada. Esta disenado para ser extremadamente ligero (del orden de 1 MB de pesos en su version original) y ejecutable en CPU, lo que lo hace adecuado para deteccion en tiempo real en dispositivos con recursos limitados. No emplea atencion, ni mecanismos de lenguaje, ni decodificacion especulativa.

El entrenamiento se realizo sobre el split de entrenamiento del dataset WIDER FACE (CUHK-CSE/wider_face), segun la model card con licencia CC BY-NC-ND 4.0. La configuracion de inferencia declarada replica el script del repositorio original: imagen redimensionada a 640 x 480, umbral de puntuacion 0.1, 800 candidatos y un maximo de 400 rostros. Los pesos ONNX se descargan desde el repositorio de Linzaer en el commit dffdddda9794a50607cba8f318507a28c1c27cab y se verifican contra su SHA-256; no se copian al repositorio de tysirai. No se dispone de informacion sobre numero de tokens (no aplica), composicion detallada del dataset ni fases de RLHF o DPO.

## Capacidades

- Deteccion de rostros en imagenes: devuelve cajas delimitadoras en formato x, y, w, h en pixeles de la imagen de entrada.
- Puntuacion de confianza por deteccion (tensor `scores`).
- Mascara de validez por rostro (`valid`), util para lotes con distinto numero de caras.
- Salida de landmarks faciales: la model card advierte que son ceros (no hay puntos faciales reales).
- Procesamiento por lotes: las salidas se rellenan (padding) al mayor numero de rostros del lote y se ordenan por puntuacion.
- Ejecucion en CPU: la model card indica que las salidas de fidelidad se produjeron en CPU sobre escenas dibujadas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Preprocesado en pipelines de vision: detectar y recortar rostros antes de pasarlos a un modelo de reconocimiento facial o de analisis de emociones; su ligereza permite ejecutarlo como etapa previa barata.
- Moderacion de contenido en imagenes: localizar rostros para aplicar desenfoque o censura automatica en plataformas que suben fotos de usuarios.
- Analitica de aforo y presencia: contar personas o rostros en imagenes de videovigilancia o retransmisiones, usando la mascara `valid` para descartar detecciones espurias.
- Aplicaciones moviles y embebidas: al ser un detector de ~1 MB y ejecutable en CPU, encaja en apps de fotografia que necesitan encuadre o enfoque automatico sobre caras.
- Etiquetado y curacion de datasets: generar cajas iniciales sobre grandes volumenes de imagenes para revision humana posterior, reduciendo el coste de anotacion.
- Prototipado rapido en investigacion: servir como linea base de deteccion facial antes de adoptar detectores mas pesados, gracias a su interfaz estandarizada de tysirai.
- Verificacion de integridad en pipelines: usar el commit fijado y la comprobacion SHA-256 de los pesos para garantizar reproducibilidad en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una tabla de fidelidad frente a una implementacion de referencia, no metricas de precision como mAP sobre WIDER FACE:

| Salida | atol | rtol |
|---|---|---|
| `boxes` | 0.05 | 0 |
| `landmarks` | 0.05 | 0 |
| `scores` | 0.001 | 0 |
| `valid` | 0 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo original (~1 MB de pesos) es previsible que quepa en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecucion ligera, incluida CPU.
- Cabe en GPU consumer: si, con margen amplio, dado el caracter ultraligero del detector.
- Opciones de despliegue: el formato nativo es ONNX; puede ejecutarse con ONNX Runtime, y la via documentada es la libreria tysirai (`tysirai.load("hf://tysirai/UltraLight-RFB640-FaceDet@v1")`). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo de categoria, el modelo pertenece a la familia de detectores faciales ultraligeros junto a variantes como RetinaFace (mas pesada y con landmarks reales) o MTCNN (pipeline multi-etapa), pero no se aportan numeros para contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UltraLight-RFB640-FaceDet | no disponible (~1 MB segun proyecto original) | no aplica | no disponible | MIT / Apache-2.0 / CC-BY-NC-ND-4.0 | Hugging Face (hosted) |
| RetinaFace | no disponible | no aplica | no disponible | no disponible | no disponible |
| MTCNN | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en ese sentido es inviable.
- Los landmarks devueltos son ceros; no deben usarse para alineacion facial ni para tareas que requieran puntos faciales reales.
- La licencia de los datos de entrenamiento es CC-BY-NC-ND-4.0, lo que restringe el uso comercial y la creacion de obras derivadas sobre esos datos; conviene revisar la compatibilidad con un despliegue comercial.
- Riesgo de sesgos: al entrenarse sobre WIDER FACE, puede heredar sesgos de representacion del dataset (demografia, iluminacion, poses), aunque no se documentan analisis especificos.
- Riesgo de falsos positivos y negativos: la configuracion usa umbral de puntuacion 0.1 y hasta 400 rostros, lo que puede generar detecciones espurias en escenas complejas.
- Dependencia de pesos externos: el modelo carga los pesos desde el repositorio de Linzaer en un commit fijado; si ese repositorio cambia o desaparece, la carga puede fallar.
- Repositorio sin traccion: 0 descargas y 0 likes, sin pipeline declarado y con tamano de repo de 0.0 GB; no hay evidencia de uso en produccion.
- Idiomas y contexto: no aplica, pero conviene no confundir esta ficha con la de un modelo generativo multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UltraLight-RFB640-FaceDet
- Codigo original: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Pesos originales (ONNX): https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB/tree/dffdddda9794a50607cba8f318507a28c1c27cab/models/onnx
- Repositorio de pesos en Hugging Face: https://huggingface.co/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
