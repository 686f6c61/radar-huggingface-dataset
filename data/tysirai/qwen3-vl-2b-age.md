# tysirai/Qwen3-VL-2B-Age

## Resumen

`tysirai/Qwen3-VL-2B-Age` es un grafo de inferencia alojado (tipo `hosted`) publicado por TysirAI que envuelve los pesos de `Qwen/Qwen3-VL-2B-Instruct` para resolver una tarea muy concreta: la estimacion de edad a partir de rostros (tarea `face/age/real`). No redistribuye pesos propios: el repositorio declara un commit fijo del modelo base de Qwen como dependencia externa, y expone una interfaz de entrada/salida tipada (imagen de cara -> edad en anios y una senal booleana `text:clean`).

El modelo base es Qwen3-VL-2B-Instruct, un vision-language model de 2.000 millones de parametros de la familia Qwen3-VL de Alibaba, presentado en el informe tecnico arXiv:2511.21631 (2025). Sobre esa base, TysirAI publica una variante especializada que se evalua en el leaderboard propio de estimacion de edad facial (version 2026.4), con un error absoluto medio (MAE) medio de 5,09 anios y un acierto cs@5 del 65,16 % en el promedio de los conjuntos evaluados.

Su relevancia practica es doble: por un lado, ofrece un punto de partida pequeno (2B) y con licencia Apache-2.0 para tareas de analisis facial en produccion; por otro, sirve como ejemplo de publicacion de modelos "compuestos" en Hugging Face, donde el artefacto es un grafo reproducible con dependencias fijadas por commit en lugar de un volcado de pesos. El repositorio tiene un tamano declarado de 0,0 GB y acumula 1296 descargas y 0 likes desde su creacion el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Qwen3-VL-2B-Instruct; arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 2B (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo no publica pesos cuantizados; el modelo base Qwen3-VL-2B-Instruct admite las cuantizaciones habituales de la familia Qwen3-VL, pero no se detallan aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (tag del repo); los pesos se cargan desde `Qwen/Qwen3-VL-2B-Instruct` en el commit `89644892e4d85e24eaac8bacfd4f463576704203` |

## Arquitectura y entrenamiento

El artefacto publicado es un grafo de inferencia de la libreria `tysirai` (campo `kind: hosted`), no un checkpoint entrenado desde cero. La model card define una interfaz con un unico slot de entrada `images` de tipo `face` y dos salidas: `age:years` (tensor `[age.real]`, edad en anios) y `text:clean` (tensor booleano `[text.clean]`, presumiblemente un indicador de ausencia de texto sobreimpreso o de calidad de la imagen). El grafo carga los pesos del VLM Qwen3-VL-2B-Instruct desde su propio repositorio en un commit fijado, sin copiarlos, lo que garantiza reproducibilidad sin duplicar almacenamiento.

La arquitectura subyacente corresponde a Qwen3-VL, la familia de modelos vision-language de Qwen (Alibaba), documentada en el informe tecnico de Bai et al. (arXiv:2511.21631, 2025). El informe describe una familia de VLMs con encoder visual y backbone transformer de lenguaje, pero la informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en esta variante. Los datos de entrenamiento especificos de la especializacion en edad estan marcados como `undisclosed` tanto para el codigo como para los pesos. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modo thinking) en la model card.

## Capacidades

- Estimacion de edad facial sobre imagenes de rostro, con salida numerica en anios (`age:years`).
- Deteccion de una condicion binaria de limpieza de texto en la imagen (`text:clean`), orientada a filtrar imagenes con texto sobreimpreso.
- Hereda del modelo base Qwen3-VL-2B-Instruct las capacidades generales de un VLM de 2B: comprension de imagen y texto, generacion de texto y descripcion visual, aunque la model card no las documenta ni las expone en la interfaz del grafo.
- El grafo solo expone las dos salidas descritas; no se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en esta variante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, vision extendida, audio ni otras capacidades especiales.

## Casos de uso

- Triaje demografico en aplicaciones de experiencia de usuario: a partir de una foto de perfil, el modelo devuelve una edad estimada (`age:years`) que permite segmentar contenido o activar flujos de verificacion de edad sin un pipeline de vision propio; el MAE medio de 5,09 anios es suficiente para rangos amplios (por ejemplo, menores frente a adultos).
- Moderacion de contenido con filtro de texto sobreimpreso: la salida booleana `text:clean` permite descartar automaticamente imagenes con texto incrustado (memes, capturas, carteles) antes de pasarlas a un clasificador o a un sistema de publicacion, reduciendo falsos positivos en tareas de analisis visual.
- Analisis de campanas de marketing y audiencia: procesar lotes de imagenes de redes sociales para estimar la distribucion de edades del publico que interactua con una campana, con un coste de inferencia bajo al tratarse de un modelo de 2B.
- Control de acceso y verificacion de mayoria de edad en entornos regulados: como primera capa de un sistema de verificacion, combinando la estimacion con umbrales conservadores y revision humana cuando la prediccion cae en zona gris.
- Investigacion en estimacion de edad facial: el modelo se evalua en el leaderboard publico de TysirAI (version 2026.4) sobre FG-NET, UTKFace, CACD y APPA-REAL, por lo que sirve como baseline reproducible para comparar metodos propios con metricas MAE, cs@5 y epsilon error.
- Prototipado rapido de pipelines de vision: al cargarse como grafo `tysirai` con una API de una linea (`tysirai.load("hf://tysirai/Qwen3-VL-2B-Age@v1")`) y depender de pesos fijados por commit, es adecuado para entornos de investigacion que necesitan reproducibilidad sin gestionar checkpoints.
- Filtrado de datasets de imagenes: durante la curacion de un corpus facial, usar `age:years` y `text:clean` para etiquetar o descartar muestras antes de un entrenamiento posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (leaderboard TysirAI age board 2026.4). Los valores no estan verificados (`verified: false`).

| Conjunto de evaluacion | Split | MAE (anios) | cs@5 (%) | Otras metricas |
|---|---|---|---|---|
| FG-NET (tysirai/FG-NET) | all | 4,81 | 70,16 | - |
| UTKFace split0 | folder8+folder9 | 5,27 | 63,88 | - |
| UTKFace split1 | folder0+folder1 | 5,44 | 62,13 | - |
| UTKFace split2 | folder2+folder3 | 5,46 | 62,88 | - |
| UTKFace split3 | folder3+folder4 | 5,47 | 62,55 | - |
| UTKFace split4 | folder4+folder5 | 5,42 | 62,65 | - |
| CACD | test | 5,05 | 62,49 | - |
| APPA-REAL | test | 5,83 | 64,31 | epsilon_error 0,39 |
| Promedio del leaderboard | 2026.4 | 5,09 | 65,16 | - |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales del VLM base; los unicos datos son los de la tarea de estimacion de edad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia, un modelo de 2B parametros en precision de 16 bits ocupa aproximadamente 4-5 GB de pesos; con cuantizacion de 8 bits bajaria a unos 2-3 GB y con 4 bits a unos 1,5-2 GB, si bien estos calculos son estimaciones generales para modelos de ese tamano y no cifras publicadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, cabria esperar ejecucion en GPU consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o RTX 4090 24 GB) y en aceleradores de datacenter (A100, H100) para despliegues por lotes.
- Cabe en GPU consumer: no confirmado por el autor; el modelo base de 2B es compatible con GPU consumer de 8 GB o mas en cuantizacion de 8 bits, segun estimaciones generales no verificadas.
- Opciones de despliegue: la via documentada es la libreria `tysirai` con carga desde Hugging Face (`hf://tysirai/Qwen3-VL-2B-Age@v1`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este grafo concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en edad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-Age | 2B (base) | no disponible | MAE medio 5,09; cs@5 65,16 % | Apache-2.0 (datos undisclosed) | Hugging Face (grafo hosted, 1296 descargas) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | No evaluado en tarea de edad | Apache-2.0 | Hugging Face (modelo base, pesos externos fijados por commit) |
| Alternativas especializadas en estimacion de edad facial | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos directamente comparables en la tarea `face/age/real` ni sus resultados en el leaderboard TysirAI, por lo que no se puede construir una comparativa numerica con alternativas.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados (`verified: false`); deben tratarse como orientativos hasta validacion independiente.
- La model card no documenta sesgos por edad, genero, etnia ni condiciones de iluminacion; el MAE varia entre conjuntos (4,81 en FG-NET frente a 5,83 en APPA-REAL), lo que sugiere sensibilidad al dominio de las imagenes.
- El modelo base es un VLM de 2B, con la capacidad de razonamiento limitada que corresponde a ese tamano; no se deben esperar prestaciones de modelos de mayor escala.
- La salida `text:clean` es booleana y el autor no documenta su umbral ni su definicion exacta; conviene validar su comportamiento en el dominio concreto antes de usarla como filtro duro.
- Los datos de entrenamiento estan marcados como `undisclosed`, por lo que no se puede auditar la composicion del dataset ni el cumplimiento de consentimientos sobre imagenes faciales.
- Uso de imagenes faciales: la estimacion de edad puede estar sujeta a normativa de proteccion de datos (por ejemplo, RGPD en la UE) si se aplica a personas identificables; la licencia Apache-2.0 no exime de esas obligaciones.
- La licencia Apache-2.0 se aplica a codigo y pesos, pero el autor no ofrece garantias de que el uso del grafo evite reclamaciones sobre los pesos originales mas alla de lo que cubre la licencia del repositorio Qwen/Qwen3-VL-2B-Instruct.
- El repositorio no contiene pesos (0,0 GB); la inferencia requiere acceso al commit fijado de Qwen3-VL-2B-Instruct, por lo que la disponibilidad depende de ese repositorio externo.
- No se documenta soporte de cuantizacion ni de despliegue con servidores estandar (vLLM, TGI), lo que limita la integracion en infraestructuras de produccion ya montadas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tysirai/Qwen3-VL-2B-Age
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit fijado de los pesos externos: `89644892e4d85e24eaac8bacfd4f463576704203`
- Informe tecnico: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631 (2025): https://arxiv.org/abs/2511.21631
- Leaderboard de estimacion de edad facial TysirAI (version 2026.4): https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.4
- Dataset FG-NET (tysirai): https://huggingface.co/datasets/tysirai/FG-NET
- Dataset UTKFace (tysirai): https://huggingface.co/datasets/tysirai/UTKFace
- Dataset CACD (tysirai): https://huggingface.co/datasets/tysirai/CACD
- Dataset APPA-REAL (tysirai): https://huggingface.co/datasets/tysirai/APPA-REAL
- Ejemplo de entrada facial: https://github.com/tysirai/examples/blob/samples-v1/samples/face/face.png
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
