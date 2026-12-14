# Pl2f/ipip-big-five-item-classifier

## Resumen

El modelo `Pl2f/ipip-big-five-item-classifier` es un encoder `roberta-base` afinado por el usuario Pl2f para una tarea muy concreta: asignar un ítem de cuestionario de personalidad del International Personality Item Pool (IPIP) al dominio del Big Five que mide (Agreeableness, Conscientiousness, Extraversion, Neuroticism u Openness). No estima la personalidad de una persona a partir de un texto, sino que clasifica el propio ítem según la escala a la que pertenece.

Se construyó como ejemplo didáctico para un tutorial sobre evaluación computacional de validez de contenido. El conjunto de entrenamiento son 518 ítems IPIP en inglés de dominio público, procedentes de seis instrumentos, y la evaluación se realizó sobre los 50 ítems de los IPIP Big-Five Factor Markers de Goldberg (1992), reservados como conjunto de test.

Con 124,6 millones de parámetros y un contexto de entrenamiento de 32 tokens, es un modelo pequeño, de licencia MIT y con pipeline `text-classification`, útil únicamente como herramienta de clasificación de ítems psicométricos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con cabeza de clasificación de secuencias |
| Parametros totales | 124.649.477 (124,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens (longitud máxima usada en entrenamiento); límite arquitectónico de RoBERTa-base no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, pero no se documentan formatos) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base` y añade una cabeza de clasificación de secuencias con cinco etiquetas (una por dominio del Big Five). Se entrenó durante 10 épocas, con batch size 16, learning rate 3e-5, optimizador AdamW con weight decay 0,01, warm-up lineal sobre el 10 % de los pasos, longitud máxima de 32 tokens, semilla 2026 y en CPU.

Los datos de entrenamiento son 518 ítems IPIP en inglés extraídos de seis instrumentos (representaciones IPIP del NEO, NEO5-20, BFAS, BFAS-20, AB5C y escalas de siete factores), con cada faceta mapeada a su dominio Big Five. Se descartaron los ítems asignados a dominios distintos por los instrumentos y se reservaron los 50 ítems de los IPIP Big-Five Factor Markers como conjunto de evaluación. La distribución por dominio es: Agreeableness 116, Conscientiousness 114, Neuroticism 99, Extraversion 97 y Openness 92. Las escalas de estabilidad emocional se etiquetan como Neuroticism.

La elección de `roberta-base` frente a `distilroberta-base` se hizo mediante validación cruzada estratificada de 5 folds sobre los 518 ítems de entrenamiento: `roberta-base` obtuvo una precisión media de 0,71 frente a 0,68 de `distilroberta-base`. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación de ítems de cuestionario IPIP en cinco dominios del Big Five (Agreeableness, Conscientiousness, Extraversion, Neuroticism, Openness).
- Salida de probabilidades por clase mediante softmax sobre los logits de la cabeza de clasificación.
- Procesamiento de texto en inglés en formato de ítem IPIP, es decir, raíz sin sujeto gramatical ("Am always prepared.").
- Funciona con frases cortas (longitud máxima de entrenamiento: 32 tokens).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (visión, audio) ni de generación de texto.
- No detecta la dirección de keying (positivo o negativo) del ítem.

## Casos de uso

- Auditoría de validez de contenido en investigación psicométrica: el modelo permite clasificar automáticamente un banco de ítems candidatos y comprobar si cada uno se alinea con el dominio que pretende medir, acelerando la revisión previa a estudios con expertos.
- Construcción y depuración de escalas: al procesar cientos de ítems IPIP o adaptaciones, se identifican ítems ambiguos o mal asignados a un dominio antes de administrarlos a participantes.
- Docencia en psicometría y evaluación computacional: sirve como ejemplo reproducible de un flujo de clasificación de ítems con un encoder pequeño, entrenable en CPU y con código de entrenamiento incluido (`train.py`).
- Filtrado de bancos de ítems en pipelines de datos: en un catálogo grande de ítems de personalidad, el modelo puede etiquetar preliminarmente cada ítem por dominio para organizar el corpus antes de una revisión manual.
- Validación cruzada de instrumentos traducidos o adaptados: si se dispone de ítems en inglés equivalentes a una escala, el modelo ayuda a verificar que la asignación de dominio se mantiene respecto al instrumento original.
- Investigación sobre sesgo de keying: como el modelo no distingue dirección de keying, puede usarse para estudiar qué ítems negativamente keyed son más difíciles de clasificar y por qué.
- Benchmark interno de clasificadores de ítems: con los 50 marcadores de Goldberg como conjunto de evaluación público, sirve de línea base para comparar otros encoders o enfoques.

## Benchmarks y rendimiento

Evaluación sobre los 50 ítems de los IPIP Big-Five Factor Markers (Goldberg, 1992), evaluados una sola vez tras el entrenamiento. Precisión global: 46/50 (0,92); azar: 0,20.

| Dominio | Precisión |
|---|---|
| Agreeableness | 0,90 |
| Conscientiousness | 1,00 |
| Extraversion | 0,80 |
| Neuroticism | 1,00 |
| Openness | 0,90 |

Precisión por dirección de keying: 0,94 en ítems positivamente keyed y 0,89 en negativamente keyed.

Validación cruzada de 5 folds sobre los 518 ítems de entrenamiento (selección de modelo base):

| Modelo base | Precisión por fold | Media |
|---|---|---|
| `distilroberta-base` | 0,65; 0,68; 0,72; 0,69; 0,63 | 0,68 |
| `roberta-base` | 0,72; 0,72; 0,74; 0,76; 0,62 | 0,71 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,6 M de parámetros); en fp16 o bf16, alrededor de 0,25 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el entrenamiento documentado se realizó en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente; también funciona en A100, H100 o T4 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM disponible.
- Opciones de despliegue: `transformers` (biblioteca principal), `text-embeddings-inference` (según los tags del Hub), endpoints compatibles; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 32 tokens de entrada y 124,6 M de parámetros, la inferencia es de milisegundos por ítem en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Pl2f/ipip-big-five-item-classifier` | 124,6 M | 32 tokens (entrenamiento) | Clasificación de ítems IPIP en 5 dominios Big Five | MIT | Hugging Face |
| `distilroberta-base` (base) | ~82 M | No disponible | Modelo base de lenguaje, sin cabeza de clasificación de ítems | MIT | Hugging Face |
| `roberta-base` (base) | 124,6 M | No disponible | Modelo base de lenguaje, sin cabeza de clasificación de ítems | MIT | Hugging Face |

No se dispone de información sobre otros clasificadores públicos de ítems Big Five para una comparativa directa; la comparación con los modelos base solo refleja el punto de partida del afinado, no un rendimiento equivalente en la tarea.

## Limitaciones y advertencias

- La precisión en validación cruzada (0,71) es muy inferior a la obtenida en los 50 marcadores (0,92): los marcadores son ítems prototípicos y el conjunto de entrenamiento incluye muchos ítems de nivel de faceta que se sitúan entre dominios. En ítems nuevos cabe esperar una precisión más cercana a 0,71.
- El benchmark es la clave de la escala, no valoraciones de expertos: coincidir con la clave muestra que el modelo recupera el dominio previsto, pero no que reproduzca el juicio de especialistas.
- Solo cinco etiquetas: un ítem de cualquier otro constructo recibe igualmente una de las cinco etiquetas, a menudo con probabilidad alta. El modelo no puede responder "ninguna de estas".
- Probabilidades sobreconfiadas: en los 50 marcadores, el 95 % de las probabilidades de salida están por debajo de 0,05 o por encima de 0,95, incluidos los cuatro ítems mal asignados.
- No detecta la dirección de keying: un ítem positivamente keyed y otro negativamente keyed del mismo dominio reciben la misma etiqueta.
- Conjunto de entrenamiento pequeño, un solo idioma y un solo formato de ítem: 518 raíces IPIP en inglés. Añadir "I" al inicio de cada ítem cambia una de las 50 asignaciones.
- No debe usarse para evaluar personas: no emplear el modelo para inferir la personalidad de nadie a partir de un texto.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye como ejemplo didáctico y sin garantías de validez psicométrica en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Pl2f/ipip-big-five-item-classifier
- Paper de RoBERTa (arXiv:1907.11692): https://arxiv.org/abs/1907.11692
- Goldberg, L. R. (1992), The development of markers for the Big-Five factor structure, Psychological Assessment, 4(1), 26-42 (referencia citada en la model card; sin enlace directo proporcionado)
- Goldberg et al. (2006), The International Personality Item Pool and the future of public-domain personality measures, Journal of Research in Personality, 40(1), 84-96 (referencia citada en la model card; sin enlace directo proporcionado)
- Archivos del repositorio mencionados en la model card: `data/ipip50_big_five.csv`, `data/big_five_definitions.csv`, `data/ipip_big_five_training_pool.csv`, `train.py`, `training_results.json` (disponibles en el repositorio de Hugging Face)
