# sangramrout/gpt-oss-20b-Halo-BandGap

## Resumen

gpt-oss-20b Halo BandGap es un ajuste fino supervisado (LoRA SFT, fusionado a BF16) del modelo abierto gpt-oss-20b de OpenAI, desarrollado por sangramrout en el contexto de la White Circle Halo Competition (pista ft-gpt-oss). El modelo está especializado en la predicción de propiedades experimentales de materiales inorgánicos a partir únicamente de su fórmula química, cubriendo las cuatro tareas formula-only de Matbench: band gap experimental, carácter metálico, vidrio metálico y límite elástico de aceros.

La relevancia del modelo radica en que demuestra que un LLM de propósito general de 20.914 millones de parámetros puede adaptarse mediante instrucciones estructuradas a una tarea científica de regresión, reduciendo el error absoluto medio de band gap de 0,784 eV a 0,262 eV en el conjunto de test de Matbench (split 0) sin degradar de forma significativa sus capacidades generales (GSM8K 94,3% → 94,0%, IFEval 79,8% → 76,9%).

El modelo no es un predictor de propiedades puro: es un LLM conversacional que recibe en el prompt la fórmula, los band gaps calculados por DFT de Materials Project, Alexandria, SNUMAT y JARVIS, y los valores medidos de los 10 compuestos de entrenamiento más similares, y devuelve un único valor numérico (2-4 tokens). La licencia Apache 2.0 y el formato safetensors facilitan su reutilización, aunque su uso está acotado al dominio de la ciencia de materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia gpt-oss), ajuste LoRA SFT fusionado a BF16 |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible (la model card no confirma configuracion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el modelo base admite cuantizaciones habituales de la comunidad, no confirmadas aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, un checkpoint de la familia gpt-oss de OpenAI. Sobre él se aplica un ajuste fino supervisado con LoRA de rango 16 (Halo expert-LoRA) que posteriormente se fusiona en los pesos BF16, de modo que el artefacto publicado es un modelo denso estándar cargable con transformers. La plantilla de chat empleada es `chat_template.jinja`, la plantilla multiturno de gpt-oss de Halo, con la que el modelo fue entrenado y evaluado.

Los datos de entrenamiento corresponden al dataset `sangramrout/gpt-oss-20b-Halo-BandGap-data` y se limitan al split 0 de Matbench. Cada ejemplo de prompt incluye la fórmula del compuesto, los band gaps calculados por DFT procedentes de Materials Project, Alexandria, SNUMAT y JARVIS (o la marca "none found" si no hay datos) y los valores medidos de los 10 compuestos de entrenamiento más similares; la respuesta esperada es un único valor numérico. El repositorio incluye dos épocas: `main` corresponde a la época 1 (checkpoint-663) y la rama `epoch2` a la época 2 (checkpoint-1326), junto con los adaptadores LoRA y el estado del entrenador en los directorios `epoch1/` y `epoch2/`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de band gap experimental de materiales inorgánicos a partir de la fórmula y de band gaps DFT de referencia.
- Clasificación de carácter metálico (metal o no metal) de compuestos inorgánicos.
- Clasificación de vidrio metálico (metallic glass) a partir de la fórmula.
- Predicción del límite elástico (yield strength) de aceros.
- Generación de texto conversacional y razonamiento general heredados del modelo base gpt-oss-20b.
- Resolución de problemas matemáticos de nivel escolar (GSM8K 94,0% tras el ajuste).
- Seguimiento de instrucciones formato (IFEval 76,9% tras el ajuste).
- Respuesta numérica concisa (2-4 tokens) cuando se le pide un único valor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Cribado de materiales para descubrimiento: dado un catálogo de fórmulas candidatas, el modelo estima el band gap experimental esperado combinando los valores DFT disponibles y los compuestos medidos más similares, lo que permite priorizar qué composiciones sintetizar primero.
- Filtrado previo a cálculos DFT costosos: antes de lanzar un cálculo de estructura electrónica, se consulta al modelo para descartar fórmulas con band gap claramente incompatible con la aplicación objetivo (por ejemplo, aislantes para dieléctricos o semiconductores para fotovoltaica).
- Clasificación rápida de metalicidad: en pipelines de catalogación de compuestos, el modelo etiqueta fórmulas como metálicas o no metálicas con ROC AUC de 0,993 en el test de Matbench, útil para enrutar compuestos hacia modelos o experimentos específicos.
- Detección de candidatos a vidrio metálico: con ROC AUC de 0,939 en la tarea de Matbench glass, el modelo sirve como primer filtro en la búsqueda de aleaciones amorfas para aplicaciones estructurales o magnéticas.
- Asistente de laboratorio con contexto de literatura: el prompt admite los valores medidos de los 10 compuestos de entrenamiento más similares, de modo que el modelo puede integrarse en una herramienta que recupere esos vecinos desde una base de datos y devuelva una estimación con trazabilidad de las referencias usadas.
- Evaluación comparativa de modelos científicos: al conservar capacidades generales (GSM8K, IFEval) y estar publicado con adaptadores y estado del entrenador, sirve como referencia reproducible para estudiar el compromiso entre especialización científica y degradación de habilidades generales en LLMs.
- Extracción de un valor numérico en pipelines automatizados: la respuesta de 2-4 tokens facilita el parseo y la integración en flujos de CI o scripts de evaluación masiva sin necesidad de post-procesado complejo.

## Benchmarks y rendimiento

| Benchmark | Untrained (base) | Este modelo |
|---|---|---|
| Matbench expt_gap test (split 0), MAE en eV (menor es mejor) | 0,784 | 0,262 |
| Matbench expt_is_metal test, ROC AUC (mayor es mejor) | 0,948 | 0,993 |
| Matbench glass test, ROC AUC (mayor es mejor) | 0,827 | 0,939 |
| Matbench steels test, MAE en MPa (menor es mejor, 63 aceros) | 115,0 | 114,9 |
| 451 compuestos de literatura reservados, MAE de band gap en eV | 1,887 | 0,611 |
| GSM8K (precisión) | 94,3% | 94,0% |
| IFEval (precisión) | 79,8% | 76,9% |

Las cifras corresponden al mismo prompt y plantilla para ambos modelos, decodificación greedy y media de 3 ejecuciones. El autor indica que los cambios en GSM8K e IFEval no son significativos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos (20,9 B × 2 bytes), más activaciones y caché KV; en la práctica se recomienda un nodo con 80 GB o varias GPU.
- Cuantización a 8 bits: en torno a 21 GB de pesos; a 4 bits, en torno a 11 GB, aunque estas cuantizaciones no están documentadas por el autor para este checkpoint.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin particionado; en consumer GPU solo cabría mediante cuantización agresiva (por ejemplo, RTX 4090 de 24 GB con pesos a 4 bits, sujeto a verificación).
- Opciones de despliegue: transformers (librería declarada en la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque al ser un modelo denso en safetensors son candidatos habituales.
- Latencia y throughput: no disponibles. La respuesta esperada es de 2-4 tokens, lo que reduce el coste de decodificación frente a tareas generativas largas, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b Halo BandGap | ~20,9 B | no disponible | Propiedades de materiales (Matbench formula-only) | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base, unsloth/gpt-oss-20b-BF16) | ~20,9 B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelos Matbench formula-only de la comunidad | no disponible | no disponible | Propiedades de materiales | variable | Matbench leaderboard |

La comparación con los modelos del leaderboard formula-only de Matbench no es directa: el autor advierte que su evaluación usa band gaps DFT calculados y valores de literatura, por lo que las cifras no son comparables con las de esa clasificación. No se dispone de datos de otros ajustes finos comparables de la misma familia en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó únicamente con el split 0 de Matbench, lo que limita la generalización a otras particiones y aumenta el riesgo de sobreajuste a los compuestos de ese split.
- La tarea de aceros es demasiado pequeña (63 muestras) para mostrar un efecto medible: la mejora es de 115,0 a 114,9 MPa, prácticamente nula.
- No es comparable con el leaderboard formula-only de Matbench porque utiliza band gaps DFT calculados y valores de literatura en el prompt, lo que constituye una fuga de información respecto a un escenario estrictamente formula-only.
- El prompt requiere recuperar los 10 compuestos de entrenamiento más similares y los band gaps DFT de cuatro bases de datos; sin ese contexto, el rendimiento puede degradarse de forma notable.
- Riesgo de alucinación en fórmulas o compuestos poco representados en el dataset de entrenamiento; la respuesta es un único número sin intervalo de incertidumbre.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de ciencia de materiales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b y los datos de terceros (Materials Project, Alexandria, SNUMAT, JARVIS, Matbench) pueden tener sus propias condiciones de uso que deben verificarse por separado.
- Solo se publica la época 1 como modelo principal; la época 2 está en una rama separada y no se documenta cuál rinde mejor en cada tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangramrout/gpt-oss-20b-Halo-BandGap
- Dataset de entrenamiento: https://huggingface.co/datasets/sangramrout/gpt-oss-20b-Halo-BandGap-data
- Writeup: https://huggingface.co/spaces/sangramrout/gpt-oss-20b-bandgap-writeup
- Código del experimento: https://github.com/skr3178/halo/tree/ft-gpt-oss-matbench/competition/matbench_bandgap
- Repositorio Halo: https://github.com/whitecircle/halo
- Publicación en X: https://x.com/skr3178/status/2131098365740081189
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
