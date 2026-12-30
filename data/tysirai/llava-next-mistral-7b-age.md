# tysirai/LLaVA-NeXT-Mistral-7B-Age

## Resumen

LLaVA-NeXT-Mistral-7B-Age es un modelo publicado por tysirai (TysirAI) sobre la base del VLM LLaVA-NeXT con backbone Mistral-7B, especializado en estimacion de edad facial sobre imagenes reales de rostros. Se distribuye como modelo *hosted* dentro del ecosistema `tysirai` con la tarea `face/age/real` y, segun la model card, no copia los pesos del backbone original sino que los carga desde `llava-hf/llava-v1.6-mistral-7b-hf` en un commit fijado.

Su relevancia practica es que convierte un VLM generico de 7B (con las capacidades de razonamiento visual de LLaVA-NeXT) en un estimador de edad con salidas estructuradas: un tensor `age:years` de numeros reales y un indicador booleano `text:clean` que marca si la imagen procesada es un rostro limpio y apto para estimacion. La evaluacion declarada por el autor cubre FG-NET, UTKFace (cinco particiones), CACD y APPA-REAL, con un MAE medio de 4.39 anos y un CS@5 medio de 71.29 %.

Licencia Apache-2.0 tanto para codigo como para pesos; los datos de entrenamiento figuran como no divulgados. El repositorio ocupa 0.0 GB y los formatos son safetensors con metadata de model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en LLaVA-NeXT con backbone Mistral-7B (transformer multimodal) |
| Parametros totales | no disponible (el backbone de referencia Mistral-7B tiene ~7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (codigo y pesos); datos de entrenamiento: no divulgados |
| Formato de pesos | safetensors; carga via `tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-Age@v1")` |

## Arquitectura y entrenamiento

El modelo parte de LLaVA-NeXT (referencia Liu et al., 2024) con backbone Mistral-7B en la variante `llava-v1.6-mistral-7b-hf`. Se trata de un transformer multimodal encoder-decoder de tipo VLM: un encoder visual preentrenado, un proyector que alinea representaciones visuales y textuales, y el LLM Mistral-7B como decodificador. Sobre esa base, tysirai publica un grafo *hosted* con la tarea especifica `face/age/real`, exponiendo una interfaz tipada: entrada `images` de tipo `face` y salidas `age:years` (tensor de reales) y `text:clean` (tensor booleano).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las tecnicas de ajuste aplicadas. La model card declara que los datos de entrenamiento son "undisclosed". Los pesos externos referenciados se cargan desde el repositorio de llava-hf en el commit `2424fdd47412fccc66...`, sin copia local en el repositorio publicado.

## Capacidades

- Estimacion de edad facial sobre imagenes reales de rosto, con salida numerica en anos (`age:years`).
- Filtrado de calidad de imagen mediante la salida booleana `text:clean`, que indica si el recorte contiene un rostro valido para la tarea.
- Razonamiento visual heredado del VLM LLaVA-NeXT sobre imagenes de rostro.
- Inferencia por lotes (los tensores de entrada y salida tienen dimension `B`).
- Integracion programatica mediante la libreria `tysirai` con carga directa desde Hugging Face.
- Capacidad de generacion de texto libre del backbone subyacente: no verificable en esta publicacion, que expone una interfaz restringida a la tarea de edad.

## Casos de uso

- Verificacion de edad en procesos de registro digital: el modelo estima la edad en anos sobre un rostro capturado por la camara y permite activar flujos de control parental o restricciones de acceso cuando la estimacion cae por debajo de un umbral. El MAE de 3.42 en APPA-REAL acota el error esperado.
- Moderacion de contenido y cumplimiento normativo: integrado en pipelines de revision de imagenes para detectar cuentas cuyos rostros parecen pertenecer a menores, combinando la estimacion numerica con el flag `text:clean` para descartar recortes no validos.
- Analisis demografico agregado en investigacion social: procesado por lotes de imagenes para caracterizar distribuciones de edad en conjuntos de datos, con el MAE y CS@5 de la model card como referencia de precision.
- Franjas publicitarias y personalizacion: estimacion de rango de edad para segmentar audiencia en campanas digitales, usando `age:years` como variable continua y definiendo buckets de edad en la capa de aplicacion.
- Control de acceso y experiencia de usuario en dispositivos: preprocesado local o en servidor para adaptar interfaces (tamano de fuente, permisos) segun la edad estimada del usuario.
- Evaluacion comparativa de modelos: el artefacto sirve como baseline reproducible en tareas de estimacion de edad porque las particiones de FG-NET, UTKFace, CACD y APPA-REAL estan publicadas como datasets de tysirai.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados: `verified: false`).

| Dataset | Split | MAE | CS@5 | Otras metricas |
|---|---|---|---|---|
| FG-NET (tysirai/FG-NET) | all | 3.06 | 84.43 | - |
| UTKFace split0 | folder8+folder9 | 4.87 | 66.89 | - |
| UTKFace split1 | folder0+folder1 | 4.97 | 66.30 | - |
| UTKFace split2 | folder2+folder3 | 4.94 | 66.74 | - |
| UTKFace split3 | folder3+folder4 | 5.00 | 66.53 | - |
| UTKFace split4 | folder4+folder5 | 4.91 | 66.65 | - |
| CACD | test | 5.18 | 62.83 | - |
| APPA-REAL | test | 3.42 | 79.47 | epsilon_error = 0.26 |
| Age board (media) | 2026.4 | 4.39 | 71.29 | - |

Fuente declarada: TysirAI age board 2026.4, runs `10ff1a36af1f529d`, `f1f38a2114a88320`, `d5cdcdbf532a8307` y `89e28ee446a64161`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Para un VLM de 7B en precision bf16 se estima en torno a 15-16 GB de VRAM (pesos + activaciones para imagen de entrada), y en torno a 5-6 GB con cuantizacion de 4 bits. Son estimaciones basadas en el tamano del backbone, no datos confirmados por el autor.
- GPU recomendadas: GPUs de centro de datos A100 40 GB o H100 para inferencia por lotes en precision completa; RTX 4090 24 GB para servir un unico modelo en bf16 con margen.
- GPUs de consumo: cabe en una RTX 4090 24 GB en bf16 y en GPUs de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load(...)`). El backbone subyacente puede servirse con vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF, aunque la tarea de cabeza de edad no esta disponible en esos runtimes sin implementacion adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | MAE / CS@5 publicados | Licencia |
|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-Age | ~7B (backbone) | no disponible | Edad facial real | 4.39 / 71.29 (media age board) | Apache-2.0 |
| llava-hf/llava-v1.6-mistral-7b-hf | ~7B | no disponible en la informacion | VLM general | no disponible | Apache-2.0 |
| Otros estimadores de edad facial | no disponible | no disponible | Edad facial | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables extraidos de la informacion proporcionada; la comparativa con alternativas especificas de estimacion de edad queda por tanto como no disponible.

## Limitaciones y advertencias

- Los resultados del model-index estan marcados como `verified: false`: son datos declarados por el autor, no verificados de forma independiente.
- Datos de entrenamiento no divulgados: no se puede auditar la composicion del dataset ni el posible sesgo de origen.
- La estimacion de edad a partir de imagen tiene sesgos conocidos por etnia, genero, iluminacion, oclusiones y calidad del recorte; el modelo no documenta una evaluacion desagregada por subgrupos.
- El MAE medio en UTKFace (4.87-5.00) y CACD (5.18) es sensiblemente peor que en FG-NET (3.06) y APPA-REAL (3.42), lo que sugiere sensibilidad al dominio de la imagen.
- Riesgo de salida erronea en imagenes no faciales: la salida `text:clean` mitiga parcialmente este riesgo, pero su fiabilidad no esta documentada con metricas.
- No hay informacion sobre idiomas ni sobre el comportamiento del modelo con rostros parcialmente ocultos o con varias caras en la misma imagen.
- La licencia Apache-2.0 permite uso comercial, pero el uso de estimacion de edad puede quedar sujeto a normativa de proteccion de datos y a las limitaciones del Reglamento de IA de la UE en sistemas de biometria, lo que debe evaluarse antes de desplegar en produccion.
- El repositorio tiene un tamano de 0.0 GB y carga pesos externos desde el repositorio de llava-hf en un commit concreto: una indisponibilidad de ese commit rompe la carga del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-Age
- Backbone original: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Paper/blog de referencia: https://llava-vl.github.io/blog/2024-01-30-llava-next/
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.4
- Ejemplos de uso e imagen de muestra: https://github.com/tysirai/examples/blob/samples-v1/samples/face/face.png
