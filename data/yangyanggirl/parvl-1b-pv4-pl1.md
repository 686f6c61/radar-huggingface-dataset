# YangYangGirl/ParVL-1B-Pv4-Pl1

## Resumen

ParVL-1B-Pv4-Pl1 es un checkpoint multimodal de tipo vision-lenguaje desarrollado por YangYangGirl, derivado mediante ajuste fino supervisado del modelo base OpenGVLab/InternVL3_5-1B-Pretrained. Forma parte de la suite de asignación de cómputo ParVL descrita en el artículo "ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs". La variante Pv4-Pl1 emplea cuatro flujos de visión que comparten el backbone, cada uno con prefijos KV específicos de rama, y un único flujo de lenguaje, lo que permite escalar el cómputo dedicado a la visión sin multiplicar los parámetros del modelo.

El modelo cuenta con 1.083.971.588 parámetros en BF16 y se distribuye como un único archivo SafeTensors de aproximadamente 2,17 GB (2,2 GB de repositorio). Está pensado para tareas de image-text-to-text, extracción de características y conversación multimodal, con soporte de inglés y chino.

Su relevancia radica en que explora una arquitectura de escalado paralelo sobre un modelo pequeño de 1B, con resultados de referencia en nueve benchmarks multimodales (MMMU, MathVista, MathVision, LogicVista, WeMath, ChartQA, TextVQA, DocVQA y OCRBench) obtenidos con VLMEvalKit. La licencia Apache-2.0 facilita su uso comercial y su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en InternVL3.5, con 4 ramas de visión de backbone compartido y 1 rama de lenguaje (ParVL) |
| Parametros totales | 1.083.971.588 |
| Parametros activos | no disponible (no es un modelo MoE; el backbone es compartido entre ramas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (un único archivo, 2.168.030.280 bytes, 709 tensores en BF16) |

## Arquitectura y entrenamiento

ParVL introduce un esquema de escalado paralelo y asignación de cómputo expandible para modelos multimodales. En esta variante concreta (Pv4-Pl1) se instancian cuatro flujos de visión que comparten el backbone y emplean prefijos KV específicos de cada rama, con una longitud de prefijo KV de visión de 96, junto con un único flujo de lenguaje. La agregación de las salidas de las ramas de visión se realiza mediante un MLP token-wise en el lado de la visión. La rama original se codifica como 0, lo que corresponde a P=1 en el artículo.

El ajuste fino consistió en un schedule de SFT de una época con actualización de todos los parámetros, sobre una submuestra de 1/20 de la colección de SFT de InternVL3.5 (aproximadamente 13B tokens y 4,6M instancias). El checkpoint publicado corresponde al paso 7000 (época 0,7801). El modelo base es OpenGVLab/InternVL3_5-1B-Pretrained e incorpora componentes de Qwen3. Los datos de entrenamiento no se incluyen en el paquete y los registros de entrenamiento saneados están disponibles en el repositorio GitHub del proyecto.

## Capacidades

- Generación de texto e image-text-to-text: descripción de imágenes, respuesta a preguntas visuales y conversación multimodal.
- Razonamiento matemático multimodal: resolución de problemas con contenido visual (MathVista, MathVision, WeMath).
- Comprensión de documentos y OCR: lectura de documentos, gráficos y texto en imágenes (DocVQA, ChartQA, TextVQA, OCRBench).
- Razonamiento lógico-visual: evaluación en tareas de lógica con estímulos visuales (LogicVista).
- Extracción de características: la pipeline declarada incluye feature-extraction, apta para representaciones multimodales.
- Soporte multilingüe limitado a inglés y chino.
- Conversación multi-turno mediante la interfaz de chat personalizada (internvl_parscale_chat).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el modelo puede generar descripciones en inglés o chino para catálogos, accesibilidad o moderación de contenido, usando la interfaz de chat con una imagen y una pregunta.
- Extracción de información de documentos: con resultados de 82,2 en DocVQA y 75,5 en OCRBench, es adecuado para digitalizar facturas, formularios o informes escaneados en pipelines de procesamiento documental.
- Respuesta a preguntas sobre gráficos: su puntuación de 72,9 en ChartQA lo hace útil para consultas sobre gráficos de negocio o dashboards en inglés y chino.
- Asistencia educativa en matemáticas visuales: con 45,0 en MathVista, puede apoyar la resolución guiada de problemas con diagramas, aunque con supervisión humana por su tasa de error.
- Investigación en arquitecturas multimodales: sirve como checkpoint de referencia para reproducir y comparar el escalado paralelo ParVL frente a variantes de una sola rama.
- Prototipado de asistentes visuales de bajo coste: al tener 1B de parámetros, puede desplegarse en entornos con recursos limitados para demos y pruebas de concepto.
- Extracción de características para búsqueda multimodal: la pipeline feature-extraction permite generar embeddings de imagen-texto para sistemas de recuperación.

## Benchmarks y rendimiento

Resultados obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del artículo:

| Benchmark | Puntuación |
|---|---:|
| MMMU | 39,7 |
| MathVista | 45,0 |
| MathVision | 22,4 |
| LogicVista | 30,0 |
| WeMath | 11,3 |
| ChartQA | 72,9 |
| TextVQA | 71,5 |
| DocVQA | 82,2 |
| OCRBench | 75,5 |

| Agregado | Puntuación |
|---|---:|
| General | 39,7 |
| Math | 27,2 |
| OCR | 75,5 |
| All | 50,1 |

No se proporcionan resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos; hay que sumar activaciones y caché KV, que se incrementan por las cuatro ramas de visión con prefijos KV propios.
- El modelo cabe en GPUs de consumo con 8 GB o más de VRAM en BF16; con cuantización a 8 bits o 4 bits (no oficial) reduciría aún más el requisito, aunque no se documentan cuantizaciones.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A100 o H100 para lotes grandes o entrenamiento.
- Despliegue: la referencia usa PyTorch 2.6 y Transformers 4.55.0 con código personalizado (custom_code) y el script scripts/chat.py del repositorio. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ParVL-1B-Pv4-Pl1 | 1,08B | no disponible | Apache-2.0 | 4 ramas de visión, 1 de lenguaje; benchmarks propios en 9 tareas |
| OpenGVLab/InternVL3_5-1B-Pretrained | ~1B | no disponible | no disponible en la información | Modelo base del que deriva; sin datos de benchmarks en esta ficha |
| Alternativas de ~1B multimodales | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible resultados de benchmarks de los modelos comparables, por lo que no es posible establecer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Puede alucinar y heredar sesgos del modelo base y de los datos de SFT.
- Puede generar respuestas inseguras o incorrectas; no ha sido validado para toma de decisiones de alto riesgo.
- La inferencia multi-rama incrementa el cómputo y la memoria de activaciones y de caché KV aunque los parámetros del backbone estén compartidos.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de contexto largo.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia habituales (vLLM, llama.cpp, TGI), lo que complica el despliegue en producción.
- Requiere código personalizado (custom_code) y versiones concretas de PyTorch y Transformers.
- Licencia Apache-2.0 permite uso comercial, pero el modelo incorpora componentes de Qwen3; conviene revisar el archivo LICENSE y las obligaciones de atribución.
- El checkpoint corresponde al paso 7000 (época 0,7801), no a un entrenamiento completado; los datos de entrenamiento no se incluyen.

## Enlaces

- Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv4-Pl1
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio ParVL (GitHub): https://github.com/YangYangGirl/ParVL
- Registros de entrenamiento: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv4-Pl1/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
