# tysirai/FairFace-ViT-Groups-Age

## Resumen

FairFace-ViT-Groups-Age es un modelo de clasificación de imágenes publicado por TysirAI que estima el grupo de edad de un rostro humano. Se trata de un clasificador ViT-B/16 (google/vit-base-patch16-224-in21k) afinado sobre el conjunto FairFace, originalmente entrenado por el usuario dima806, y empaquetado por TysirAI como modelo "hosted" con la librería `tysirai`. La tarea declarada es `face/age/group`.

El modelo devuelve el índice de uno de los 9 grupos de edad definidos en FairFace: 0-2, 3-9, 10-19, 20-29, 30-39, 40-49, 50-59, 60-69 y 70 o más (índices 0 a 8). Recibe como entrada un recorte facial alineado, preprocesado a 224 x 224 y escalado al rango [-1, 1]. Es relevante porque FairFace se diseñó explícitamente para mitigar el sesgo demográfico de los datasets de atributos faciales, lo que lo hace útil como referencia en pipelines de análisis demográfico o auditoría de sesgo.

Su huella es pequeña (repositorio de 0.0 GB, ya que los pesos se cargan desde el repositorio original en un commit fijado, no se copian) y la licencia es Apache-2.0 para código y pesos, con datos de entrenamiento bajo CC-BY-4.0. La precisión declarada por el repositorio original es del 58.92 % sobre 10.000 imágenes de FairFace, aunque la model card advierte que no especifica cuáles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (google/vit-base-patch16-224-in21k) |
| Parametros totales | no disponible (ViT-B/16, del orden de 86 M, dato no confirmado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 224 x 224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors; los pesos se cargan desde `dima806/fairface_age_image_detection` en el commit `4e02ab8057ea7fd74b1670940995c5dfda3e6ec0` |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer ViT-B/16 con parches de 16 x 16 sobre una entrada de 224 x 224. Se parte de un backbone preentrenado en ImageNet-21k (google/vit-base-patch16-224-in21k) y se afina sobre FairFace para clasificar en 9 clases de grupo de edad. El preprocesamiento es el del image processor del repositorio: redimensionado a 224 x 224 y escalado a [-1, 1], sobre recortes faciales alineados.

El conjunto de datos FairFace (Karkkainen y Joo, WACV 2021, arXiv:1908.04913) se construyó para equilibrar raza, género y edad en atributos faciales; se usa vía `nateraw/fairface` (CC BY 4.0). No se describe en la información disponible el número exacto de tokens, épocas, hiperparámetros ni si hubo ajuste con RLHF/DPO, ya que se trata de un clasificador supervisado, no de un modelo generativo. El autor original del checkpoint es dima806; TysirAI publica un wrapper "hosted" con la interfaz `tysirai` y salida `age:group` de forma `Tensor(B) [age.group]`.

## Capacidades

- Clasificación de grupo de edad facial en 9 clases discretas (0-2, 3-9, 10-19, 20-29, 30-39, 40-49, 50-59, 60-69, 70 o más).
- Procesamiento por lotes (`Tensor(B)`) mediante la interfaz `tysirai`.
- Carga de pesos desde el repositorio externo fijado por commit, sin copiar los pesos.
- Salida determinista verificada en un conjunto de fidelidad con `atol = 0`, `rtol = 0`.
- No soporta tool calling, agentes, generación de texto, código, matemáticas, visión general, audio ni multilingüismo: es un clasificador de imagen de una sola salida.

## Casos de uso

- Análisis demográfico agregado en estudios de mercado o encuestas: aplicar el clasificador a recortes faciales y agrupar las predicciones en los 9 intervalos de edad para estimar la distribución aproximada de edades de una muestra, con la ventaja de que FairFace se diseñó para reducir sesgos por raza y género.
- Auditoría de sesgo de otros sistemas: usar la salida `age:group` como referencia etiquetada para medir el sesgo de un detector independiente por grupo de edad y raza, aprovechando la segmentación en intervalos de FairFace.
- Validación previa de pipelines biométricos: filtrar o marcar lotes de imágenes en un pipeline de verificación de identidad cuando la edad estimada cae fuera del rango operativo permitido (por ejemplo, para controles de contenido con menores, dentro del marco legal aplicable).
- Clasificación de imágenes en aplicaciones de gestión de galerías o archivos fotográficos: asignar grupos de edad a rostros detectados y alineados para etiquetado automático y ordenación de colecciones.
- Prototipado de aplicaciones con la librería `tysirai`: el formato de interfaz `In: images (face)` / `Out: age:group` permite integrar el modelo como eslabón de una cadena de modelos hosted sin gestionar los pesos localmente.
- Verificación de fidelidad y regresión de despliegue: los valores de fidelidad `atol = 0` y `rtol = 0` sobre caras dibujadas permiten comprobar que una nueva versión del runtime reproduce exactamente las salidas del checkpoint fijado.
- Análisis de accesibilidad o experiencia de usuario en aplicaciones (por ejemplo, ajustar la interfaz a rangos de edad aproximados) manteniendo la inferencia en CPU para no depender de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Exactitud en FairFace | 58.92 % | Reportada por el repositorio original sobre 10.000 imágenes; la model card indica que no especifica cuáles, por lo que no se compara |
| Fidelidad `age:group` | atol = 0, rtol = 0 | Sobre el conjunto de fidelidad `fidelity`, con caras dibujadas en CPU |

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K, etc.) por tratarse de un clasificador de imagen, ni comparativas de exactitud por grupo demográfico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras explícitas; por la arquitectura ViT-B/16 (del orden de 86 M de parámetros) y entradas de 224 x 224, es un modelo ligero, apto para CPU. La model card indica que las salidas de fidelidad se produjeron en CPU.
- GPU recomendadas: no disponibles; al ser un ViT-B/16 de tamaño Base, cabe holgadamente en cualquier GPU consumer (RTX 3060 o superior) y también en GPU de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: sí, presumiblemente en la mayoría de tarjetas actuales, dado el tamaño reducido del backbone; no hay tabla de requisitos publicada.
- Opciones de despliegue: la interfaz oficial es la librería `tysirai` con `tysirai.load("hf://tysirai/FairFace-ViT-Groups-Age@v1")`; al tratarse de pesos ViT-B/16 estándar cargados desde `dima806/fairface_age_image_detection`, es compatible con runtimes de transformers y ONNX si el pipeline lo permite, aunque no está documentado en la información disponible. No hay referencias a vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/FairFace-ViT-Groups-Age | ViT-B/16 | no disponible | imagen 224 x 224 | Clasificacion de grupo de edad (9 clases) | Apache-2.0 | Hugging Face (hosted, pesos externos) |
| dima806/fairface_age_image_detection | ViT-B/16 | no disponible | imagen 224 x 224 | Clasificacion de grupo de edad | Apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | ViT-B/16 | no disponible | imagen 224 x 224 | Representacion general de imagen (no es clasificador de edad) | Apache-2.0 | Hugging Face |
| Modelos comparables de clasificacion de edad facial | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks comparativos en la información proporcionada para establecer diferencias cuantitativas de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Exactitud limitada: el 58.92 % reportado por el repositorio original sobre 10.000 imágenes de FairFace no está desglosado por grupo ni verificado por el publicador; no se debe asumir rendimiento equivalente en datos de producción ni en grupos de edad concretos.
- Riesgo de clasificación errónea por intervalos: los grupos de edad son amplios (por ejemplo, 20-29 o 30-39) y un rostro en el límite entre dos intervalos puede caer en cualquiera de ellos; la salida es un índice de clase, no una edad continua.
- Sesgos y cuestiones legales: la estimación de edad a partir de rostros está sujeta a normativa de protección de datos y de sistemas de IA en varios países; el modelo no es apto para decisiones que afecten a personas (selección, acceso, vigilancia) sin evaluar impacto y base legal.
- Dependencia de pesos externos: los pesos no se copian en este repositorio, se cargan desde `dima806/fairface_age_image_detection` en un commit fijado; si ese repositorio se modifica, se retira o cambia de licencia, la disponibilidad y el comportamiento del wrapper pueden verse afectados.
- Preprocesamiento obligatorio: se espera recorte facial alineado y redimensionado según el protocolo (224 x 224, escala [-1, 1]); entradas no alineadas o con otra escala degradan la salida y no hay garantía de resultados.
- Idiomas y modalidades: no procesa texto ni otros tipos de imagen; los "idiomas soportados" figuran como no disponibles y no debe asumirse ninguna capacidad de comprensión de lenguaje.
- Cifras de fidelidad verificadas solo con caras dibujadas en CPU (`atol = 0`, `rtol = 0`); no hay validación pública de fidelidad sobre fotografías reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FairFace-ViT-Groups-Age
- Pesos originales (dima806): https://huggingface.co/dima806/fairface_age_image_detection
- Codigo original del afinado: https://www.kaggle.com/code/dima806/age-group-image-classification-vit
- Paper FairFace (WACV 2021, arXiv:1908.04913): https://arxiv.org/abs/1908.04913
- Repositorio de ejemplos de TysirAI: https://github.com/tysirai/examples
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/face/face.png
- Dataset FairFace en Hugging Face (referenciado en la model card): https://huggingface.co/datasets/nateraw/fairface
