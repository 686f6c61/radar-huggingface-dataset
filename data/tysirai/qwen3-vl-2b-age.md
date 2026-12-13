# tysirai/Qwen3-VL-2B-Age

## Resumen

tysirai/Qwen3-VL-2B-Age es un modelo alojado (hosted) publicado por TysirAI que adapta Qwen/Qwen3-VL-2B-Instruct, el modelo vision-language de 2 mil millones de parametros de Alibaba, a la tarea concreta de estimacion de edad facial (face/age/real). No se trata de un fine-tuning con pesos nuevos: la model card indica explicitamente que es un uso zero-shot de los pesos originales de Qwen3-VL-2B-Instruct, cargados desde su repositorio de origen en el commit 89644892e4d8, con un prompt especifico (age_integer_v1), decodificacion greedy y un maximo de 8 tokens nuevos en bfloat16. El modelo devuelve la edad en anos como primer entero de la respuesta y una senal booleana de limpieza de texto.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de reutilizacion de un VLM generalista de 2B para una tarea de regresion numerica sobre caras alineadas, con resultados medidos en el leaderboard propio de TysirAI (version 2026.1). Por otro, permite evaluar si un modelo de este tamano, sin entrenamiento especifico de la tarea, es competitivo frente a estimadores de edad dedicados. El MAE medio declarado es de 5,08 anos y el CS@5 medio del 65,49% sobre el conjunto de datasets del board.

La licencia es Apache-2.0 tanto para el codigo como para los pesos, lo que facilita su uso comercial, aunque los datos de entrenamiento originales figuran como undisclosed. El repositorio ocupa 0,0 GB porque no copia pesos: solo contiene la definicion del grafo y la carga externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL, base Qwen/Qwen3-VL-2B-Instruct) |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; la model card indica pesos en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (carga externa desde Qwen/Qwen3-VL-2B-Instruct) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3-VL, descrita en el informe tecnico de Bai et al. (arXiv:2511.21631, 2025), un transformer multimodal que procesa imagenes y texto. En este caso no hay entrenamiento adicional: la model card califica el modelo como hosted y zero-shot, es decir, un grafo de inferencia que carga los pesos originales de Qwen3-VL-2B-Instruct en el commit 89644892e4d85e24eaac8bacfd4f463576704203 y aplica un protocolo fijo de prompting.

El protocolo es determinista: prompt age_integer_v1, decodificacion greedy, un maximo de 8 tokens nuevos y pesos en bfloat16. La entrada es el recorte de cara alineado segun el prefijo del protocolo. La edad se extrae como el primer entero de la respuesta; si la respuesta no contiene ningun numero, se cuenta como fallo y no se puntua. La salida text:clean es un tensor booleano que indica si el texto generado paso el filtro de limpieza. No se documentan datos de entrenamiento, RLHF ni DPO propios, y la composicion del dataset original de Qwen3-VL no se detalla en la informacion disponible.

## Capacidades

- Estimacion de edad facial en anos sobre recortes de cara alineados, devolviendo un entero como primer numero de la respuesta.
- Salida auxiliar text:clean (booleano) para filtrar respuestas mal formadas o sin numero.
- Procesamiento de imagen y texto (VLM) heredado de Qwen3-VL-2B-Instruct.
- Inferencia determinista mediante decodificacion greedy, reproducible entre ejecuciones.
- Ejecucion en CUDA con pesos bfloat16, segun la model card.
- No se documentan capacidades de tool calling, agentes, thinking mode, audio ni vision general mas alla de la tarea declarada.

## Casos de uso

- Moderacion de edad en plataformas: estimar la edad aparente de un recorte de cara para activar verificaciones adicionales cuando la estimacion cae por debajo de un umbral, usando el MAE de 5,08 anos como referencia de error esperado.
- Analitica demografica agregada: procesar lotes de caras alineadas y agregar las edades estimadas para informes de audiencia, aprovechando la decodificacion greedy para obtener resultados reproducibles.
- Control de calidad de datasets: detectar etiquetas de edad incoherentes en conjuntos de imagenes faciales comparando la edad anotada con la predicha por el modelo.
- Filtrado previo en pipelines de reconocimiento facial: descartar o marcar caras fuera del rango de edad de interes antes de pasarlas a un modelo biometrico mas costoso.
- Investigacion en estimacion de edad: servir como linea base zero-shot frente a estimadores dedicados, dado que el board de TysirAI publica resultados por dataset (FG-NET, UTKFace, CACD, APPA-REAL).
- Prototipado rapido de productos con VLM: al cargarse desde el repositorio de Qwen con licencia Apache-2.0, permite integrar estimacion de edad en demos sin entrenar pesos propios.
- Verificacion de sesgo por subgrupo: al evaluarse sobre splits de UTKFace (folder0 a folder9), permite analizar la variacion del MAE entre subconjuntos y detectar desviaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (board TysirAI 2026.1). No estan verificados de forma independiente.

| Dataset | Split | MAE | CS@5 |
|---|---|---|---|
| FG-NET | all | 4,77 | 71,04% |
| UTKFace split0 | folder8+folder9 | 5,28 | 63,86% |
| UTKFace split1 | folder0+folder1 | 5,47 | 62,17% |
| UTKFace split2 | folder2+folder3 | 5,47 | 62,75% |
| UTKFace split3 | folder3+folder4 | 5,46 | 62,48% |
| UTKFace split4 | folder4+folder5 | 5,43 | 62,47% |
| CACD | test | 5,05 | 62,67% |
| APPA-REAL | test | 5,82 | 64,34% (epsilon_error 0,39) |
| Media del board | 2026.1 | 5,08 | 65,49% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 4-5 GB para un modelo de 2B parametros, mas el overhead del procesador de vision; no confirmado en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o L40S para despliegue por lotes.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; no verificado.
- Opciones de despliegue: la model card solo documenta la API tysirai (tysirai.load("hf://tysirai/Qwen3-VL-2B-Age@v1")); al cargar los pesos de Qwen3-VL-2B-Instruct, serian aplicables los runners compatibles con Qwen3-VL, pero no se detallan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-Age | 2B | no disponible | Edad facial (zero-shot) | Apache-2.0 | Hugging Face (hosted) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Estimadores de edad dedicados (p. ej. basados en ResNet/ViT) | no disponible | no disponible | Edad facial | variable | variable |

La comparacion cuantitativa con estimadores dedicados no esta disponible en la informacion proporcionada; el board de TysirAI es la unica referencia de resultados.

## Limitaciones y advertencias

- No es un fine-tuning: el rendimiento depende enteramente de la capacidad zero-shot de Qwen3-VL-2B-Instruct y del prompt age_integer_v1; cambios de prompt pueden alterar los resultados.
- Sesgos conocidos no documentados; la estimacion de edad facial es sensible a etnia, genero, iluminacion y calidad de la imagen, y el modelo no declara mitigaciones.
- Riesgo de fallo silencioso: si la respuesta no contiene un entero, se cuenta como fallo y no se puntua; la salida text:clean debe comprobarse en produccion.
- Los datos de entrenamiento figuran como undisclosed, lo que limita la auditoria de sesgos y de procedencia.
- Los resultados del model-index estan marcados como no verificados (verified: false) y proceden del board del propio autor.
- La entrada debe ser un recorte de cara alineado segun el protocolo; caras sin alinear o de cuerpo completo pueden degradar la precision.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las condiciones del modelo base Qwen3-VL-2B-Instruct y la normativa de proteccion de datos (RGPD) al procesar imagenes faciales de personas.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no debe asumirse un rendimiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit de los pesos externos: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631, 2025 — https://arxiv.org/abs/2511.21631
- Leaderboard de estimacion de edad facial: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.1
- Dataset FG-NET-Age: https://huggingface.co/datasets/tysirai/FG-NET-Age
- Dataset UTKFace-Age: https://huggingface.co/datasets/tysirai/UTKFace-Age
- Dataset CACD-Age: https://huggingface.co/datasets/tysirai/CACD-Age
- Dataset APPA-REAL-Age: https://huggingface.co/datasets/tysirai/APPA-REAL-Age
