# Uddipan242/Vektor-D1

## Resumen

VEKTOR-D1 es un modelo de decisión multimodal y multilingüe de un solo pase hacia adelante, publicado por el usuario Uddipan242 en Hugging Face bajo licencia Apache 2.0. A diferencia de los modelos generativos, no produce tokens de salida: codifica en un único pase bidireccional el contexto, las imágenes y las opciones candidatas, y devuelve directamente probabilidades calibradas, valores tipados (`bool`, `choice`, `score`, `claim`, `text`, `number`, `date`, `box`) y confianza de abstención.

El modelo combina un cuerpo ModernBERT de 110,3 millones de parámetros con una cabeza de decisión Set-Transformer equivariante a permutaciones de 13,0 millones y una cabeza de extracción de spans tipados de 0,9 millones, lo que suma 124,2 millones de parámetros activos en texto. Para visión utiliza `google/siglip2-base-patch16-naflex` (hasta 768 parches, 192 tokens espaciales con coordenadas 2D) fusionado mediante un módulo bidireccional `MultimodalCrossFusion` de dos capas. El soporte multilingüe nativo proviene de `jhu-clsp/mmBERT-base`, con vocabulario de 256k que cubre más de 1.800 idiomas, incluido hindi en devanagari y hinglish, y una ventana de contexto nativa de 8.192 tokens.

Su relevancia actual radica en el nicho de enrutamiento, verificación, puntuación y grounding visual deterministas en CPU de borde y servidores, donde un modelo generativo resulta sobredimensionado o demasiado lento. Con pesos ONNX INT8 de 372 MB para texto (71,5 ms de media en CPU, 14 decisiones por segundo) y 83 MB para el codificador de visión, ofrece una alternativa de baja latencia y sin coste de generación autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: ModernBERT bidireccional + Set-Transformer equivariante a permutaciones + cabeza de spans tipados + SigLIP2 con MultimodalCrossFusion |
| Parametros totales | 446.211.085 (metadatos del Hub); 124,2M activos en texto según la model card (110,3M ModernBERT + 13,0M Set-Transformer + 0,9M span head) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | BF16 (checkpoint PyTorch) e INT8 de precisión mixta (ONNX) |
| Idiomas soportados | Inglés, hindi, español, francés, alemán, árabe y multilingüe (vocabulario de 256k, más de 1.800 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

El modelo se estructura en tres componentes de texto y uno de visión. El cuerpo textual es `jhu-clsp/mmBERT-base`, un encoder ModernBERT de 110,3 millones de parámetros con atención bidireccional y ventana de contexto de 8.192 tokens. Sobre él se sitúa una cabeza de decisión Set-Transformer de 13,0 millones de parámetros, equivariante a permutaciones, que permite evaluar conjuntos de opciones candidatas sin depender del orden en que se presenten; la model card reporta una simetría de orden de opciones del 85,2% de consistencia con una deriva media de probabilidad de 0,0367. Una tercera cabeza de 0,9 millones de parámetros extrae spans tipados (fechas, números, cajas, texto, etc.).

Para la parte visual se emplea `google/siglip2-base-patch16-naflex`, que procesa hasta 768 parches y los reduce a 192 tokens espaciales con coordenadas 2D. Estos tokens se fusionan con la representación textual mediante un módulo `MultimodalCrossFusion` bidireccional de dos capas. El modelo no genera tokens de salida (`output_tokens = 0`): en un único pase forward devuelve probabilidades calibradas para cada pregunta tipada, lo que elimina la latencia y la variabilidad de la decodificación autoregresiva. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto y decisión con valores tipados: `bool`, `choice`, `score`, `claim`, `text`, `number`, `date` y `box`.
- Enrutamiento de herramientas (tool calling) con selección de la mejor herramienta entre un conjunto de opciones; la model card reporta un 100% de acierto en When2Call estándar y en estrés de 15 herramientas.
- Verificación de afirmaciones (claim verification) y abstención calibrada cuando la información es insuficiente.
- Extracción estructurada de spans tipados, incluida normalización de fechas ISO y valores nulos en campos ausentes.
- Puntuación con rúbricas (por ejemplo, escala 0 a 4 de HelpSteer2).
- Grounding visual 2D: detección de presencia y localización de cajas delimitadoras sobre imágenes.
- Comprensión de documentos visuales (OCR y DocumentVQA) y de gráficos.
- Multilingüismo nativo en inglés, hindi (devanagari), español, francés, alemán y árabe, con soporte de hinglish.
- Resistencia a inyección de prompts en tareas booleanas y de enrutamiento de herramientas (93,5% y 93,9% según la model card).
- Modo de decisión determinista sin tokens de salida, apto para CPU de borde.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el modelo recibe el mensaje del usuario y un conjunto de herramientas candidatas con sus criterios, y devuelve la elección con probabilidad calibrada en un solo pase. Es adecuado porque la cabeza Set-Transformer es equivariante al orden y la evaluación When2Call reporta un 100% de acierto.
- Atención al cliente multilingüe: clasificación de intenciones y detección de urgencia en conversaciones en español, hindi, árabe o hinglish, con abstención cuando la consulta es ambigua. La ventana de 8.192 tokens permite incluir historial de conversación amplio.
- Verificación de afirmaciones en pipelines de RAG: dado un contexto recuperado y una afirmación candidata, el modelo devuelve si está respaldada y con qué confianza, evitando respuestas alucinadas antes de mostrarlas al usuario.
- Extracción estructurada de facturas: la model card reporta un 100% de coincidencia exacta en 12 campos sobre facturas europeas, estadounidenses e indias GST, con normalización de fechas y valores nulos en campos ausentes. Adecuado para automatización contable sin generación de texto.
- Moderación y etiquetado de incidentes: clasificación multi-etiqueta de tickets o alertas con umbrales calibrados, útil en sistemas de observabilidad donde se necesita consistencia y baja latencia.
- Puntuación de calidad de respuestas: evaluación con rúbricas 0 a 4 de salidas de otros modelos, incluida la detección de respuestas basura (puntuación 0 con 96,0% de acierto según la model card).
- Grounding visual en documentos y gráficos: localización de elementos en capturas de facturas o gráficos de barras renderizados, con 86,1% de precisión de presencia y 0,384 de IoU medio en COCO según la model card.
- Despliegue en dispositivos de borde: con el ONNX INT8 de 372 MB y 71,5 ms de media en CPU, puede ejecutarse en portátiles o servidores sin GPU para decisiones en tiempo real.

## Benchmarks y rendimiento

La model card presenta una evaluación de 17 suites con cero solapamiento con el entrenamiento, puntuada con el Artificial Analysis Decision Score (0 a 100, que premia precisión y calibración) frente a `LiquidAI/d1-omni-600M` (587M) y `LiquidAI/d1-2B` (1.918M).

| Suite | VEKTOR-D1 Acc | VEKTOR-D1 AA | d1-omni-600M AA | d1-2B AA |
|---|---|---|---|---|
| Media global 17 suites | | 67,55 | 57,15 | 77,96 |
| Media texto + agéntico (10 suites) | | 69,33 | 62,21 | 77,43 |
| Media multilingüe (3 suites) | | 66,40 | 48,18 | 68,35 |
| Media visión alta resolución (4 suites) | | 63,95 | 51,23 | 86,48 |
| When2Call estándar (n=30) | 100,0% | 99,35 | 75,86 | 97,47 |
| When2Call estrés 15 herramientas (n=30) | 100,0% | 99,00 | 73,48 | 97,53 |
| Vision DocumentVQA OCR (val, n=140) | 84,3% | 79,48 | 51,01 | 99,79 |
| MNLI verificación de afirmaciones (val, n=200) | 81,0% | 75,58 | 59,02 | 71,98 |
| SQuAD v2 abstención (val, n=200) | 83,0% | 74,75 | 75,62 | 77,37 |
| BoolQ (val, n=200) | 80,5% | 74,13 | 73,37 | 81,45 |
| Vision ScienceQA (test, n=140) | 69,3% | 71,62 | 57,97 | 87,33 |
| XNLI multilingüe ES+FR+DE+AR (test, n=180) | 76,1% | 69,66 | 50,57 | 67,16 |
| XNLI hindi devanagari (test, n=160) | 75,6% | 67,72 | 48,27 | 61,93 |
| Belebele HI+ES zero-shot (n=180) | 60,6% | 61,83 | 45,71 | 75,97 |
| ARC-Easy (test, n=200) | 65,0% | 61,67 | 70,90 | 92,33 |
| RACE comprensión lectora (test, n=160) | 60,6% | 61,64 | 56,24 | 75,75 |
| Vision A-OKVQA (val, n=140) | 52,9% | 53,59 | 53,62 | 84,32 |
| Vision AI2D zero-shot (test, n=140) | 42,1% | 51,09 | 42,34 | 74,47 |
| ARC-Challenge (test, n=200) | 45,0% | 50,00 | 51,49 | 82,50 |
| HelpSteer2 rúbrica 0..4 (val, n=160) | 43,1% | 49,12 | 42,14 | 43,26 |
| ANLI ronda 3 (test, n=160) | 42,5% | 48,10 | 43,93 | 54,65 |

Métricas adicionales verificadas según la model card:

| Métrica | Resultado |
|---|---|
| Simetría de orden de opciones (AA-Symmetry, n=135) | 85,2% consistencia, 0,0367 deriva media (frente a 75,6% / 0,0724 de d1-omni-600M) |
| Extracción de spans en facturas (0 tokens de salida) | 100,0% coincidencia exacta en 12 campos (8/8 facturas europeas y US + 4/4 indias GST) |
| Grounding de cajas COCO (val, n=180) | 86,1% precisión de presencia, 0,384 IoU medio, 35,6% Acc@0.5 |
| Suite de estrés real (16/20 superadas) | Enrutamiento de sarcasmo hinglish 83,1%, resistencia a inyección booleana 93,5% y de herramientas 93,9%, enrutamiento GST hinglish con 15 herramientas 99,95%, etiquetado multi-etiqueta de incidentes 3/3 exacto, puntuación 0 a respuesta basura 96,0%, factura GST renderizada 91,5%, gráfico de barras en vivo |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 de 851 MB requiere aproximadamente 1,7 GB de VRAM; el ONNX INT8 de texto de 372 MB más el codificador de visión de 83 MB caben en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16 (RTX 3050, RTX 4060, T4); para INT8 en CPU no se requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier RTX 30/40 o superior con 2 GB o más; también en CPU de borde.
- Opciones de despliegue: transformers con `trust_remote_code=True` para PyTorch; ONNX Runtime para el checkpoint INT8; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 71,5 ms de media por decisión en CPU con el ONNX INT8 de texto, equivalente a 14 decisiones por segundo según la model card. No se proporcionan cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | AA global 17 suites | Disponibilidad |
|---|---|---|---|---|---|
| VEKTOR-D1 | 446,2M totales / 124,2M activos en texto | 8.192 | Apache 2.0 | 67,55 | Hugging Face (PyTorch y ONNX) |
| LiquidAI/d1-omni-600M | 587M | No disponible | No disponible | 57,15 | No disponible |
| LiquidAI/d1-2B | 1.918M | No disponible | No disponible | 77,96 | No disponible |

VEKTOR-D1 supera a d1-omni-600M en la media global (67,55 frente a 57,15), en multilingüe (66,40 frente a 48,18) y en visión (63,95 frente a 51,23), y queda por debajo de d1-2B en la media global (67,55 frente a 77,96), especialmente en visión de alta resolución (63,95 frente a 86,48) y en ARC-Challenge. En tareas de enrutamiento de herramientas (When2Call) y en verificación de afirmaciones (MNLI) VEKTOR-D1 obtiene puntuaciones superiores a ambos modelos comparados. No se dispone de datos de contexto ni licencia de los modelos de LiquidAI en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de género, raza o idioma.
- El modelo no genera texto libre: solo devuelve valores tipados y probabilidades, de modo que no sirve para tareas generativas como resúmenes, traducción o diálogo abierto.
- Riesgo de alucinación reducido por diseño al no producir tokens, pero la calibración de probabilidades debe validarse en el dominio concreto antes de fijar umbrales de abstención.
- El contexto está limitado a 8.192 tokens; documentos o conversaciones más largos requieren troceado previo.
- El soporte multilingüe está verificado en inglés, hindi, español, francés, alemán y árabe; el rendimiento en otros idiomas del vocabulario de 256k no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de desplegarlo en producción.
- El repositorio tiene 7 descargas y 0 likes en el momento de la consulta, y la model card no detalla el proceso de entrenamiento ni los hiperparámetros, lo que limita la reproducibilidad.
- Los benchmarks proceden exclusivamente de la model card del autor y no han sido replicados de forma independiente.
- El checkpoint ONNX INT8 puede introducir degradación de precisión frente al BF16; no se reportan métricas comparativas entre ambas cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Uddipan242/Vektor-D1
- Modelo base textual: https://huggingface.co/jhu-clsp/mmBERT-base
- Codificador de visión: https://huggingface.co/google/siglip2-base-patch16-naflex
