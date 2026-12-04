# VictorYeste/self-transcendence-self-enhancement-deberta-baseline

## Resumen

El modelo `VictorYeste/self-transcendence-self-enhancement-deberta-baseline` es un clasificador multilabel de valores humanos de orden superior (Self-Transcendence y Self-Enhancement) desarrollado por Victor Yeste, con la colaboracion de Paolo Rosso, en el marco del corpus ValueEval'24 / ValuesML. Se trata de un fine-tuning de DeBERTa-base (138,6 millones de parametros) que recibe una unica frase en ingles y devuelve una probabilidad independiente para cada uno de los dos valores de orden superior, colapsando las etiquetas "attained" y "constrained" en una unica etiqueta binaria por valor.

El modelo es relevante porque sirve como linea base reproducible para la investigacion en deteccion de valores schwartzianos en texto, un area con escasez de artefactos publicos y con problemas conocidos de desequilibrio de clases. Acompana a dos articulos: uno sobre reglas de decision, sesgo y comparaciones de grupo, y otro sobre el efecto del gating duro en la deteccion de valores de orden superior. Su valor practico esta en la investigacion y no en produccion de alto riesgo.

Arquitectonicamente es un transformer encoder estandar (DeBERTa-base) con una cabeza de clasificacion personalizada (`EnhancedDebertaForSequenceClassification`) que admite entradas de caracteristicas adicionales. La licencia Apache 2.0 y su reducido tamano (0,6 GB de repositorio) lo hacen facil de desplegar en CPU o GPU consumer, aunque su ventana de contexto y su cobertura linguistica (solo ingles) limitan su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-base) con cabeza de clasificacion personalizada |
| Parametros totales | 138.603.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-base |
| Tarea | Clasificacion multilabel (2 etiquetas) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-base`, un transformer encoder con atencion desacoplada (disentangled attention) que combina contenido y posicion relativa en dos vectores separados. Sobre este backbone, el autor anade una cabeza de clasificacion personalizada denominada `EnhancedDebertaForSequenceClassification`, que admite entradas de caracteristicas adicionales ademas de los tokens de entrada. Esta personalizacion impide cargar el modelo mediante `pipeline("text-classification")` y obliga a usar `AutoModelForSequenceClassification` con `trust_remote_code=True`.

El entrenamiento se realizo sobre la porcion en ingles, traducida automaticamente, del corpus ValueEval'24 / ValuesML, compuesto por articulos de noticias y manifiestos politicos. La unidad de analisis es una unica frase. Las 19 etiquetas del continuo refinado de Schwartz se colapsan en dos etiquetas de orden superior: Self-Transcendence (que agrupa Humility, Benevolence y Universalism) y Self-Enhancement (que agrupa Hedonism, Achievement, Power y Face). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual seria un ajuste supervisado con funcion de perdida de entropia cruzada binaria por etiqueta, pero este extremo no se confirma.

## Capacidades

- Clasificacion multilabel de valores humanos de orden superior: devuelve una probabilidad independiente para Self-Transcendence y Self-Enhancement a partir de una frase en ingles.
- Deteccion de lenguaje moral y valores schwartzianos en texto de noticias y discurso politico.
- Umbral configurable: permite ajustar el umbral global o por etiqueta para equilibrar precision y recall.
- Colapso de etiquetas "attained" y "constrained" en una unica etiqueta binaria por valor.
- Entrada de una sola frase (unidad de analisis oracional), no documentos completos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Investigacion en teoria de valores de Schwartz: el modelo permite etiquetar frases de corpus con Self-Transcendence y Self-Enhancement para estudiar la distribucion de valores en discurso publico.
- Analisis de discurso politico: procesar manifiestos y discursos parlamentarios frase a frase para medir la presencia relativa de valores de auto-trascendencia (universalismo, benevolencia) frente a auto-mejora (poder, logro, hedonismo).
- Linea base en experimentos de NLP: sirve como punto de partida reproducible para comparar nuevas arquitecturas, reglas de decision o estrategias de gating en deteccion de valores.
- Estudio de sesgos y comparaciones de grupo: al ser una linea base del articulo sobre reglas de decision y sesgo, permite replicar analisis de equidad entre grupos en la deteccion de valores.
- Filtrado y enriquecimiento de datasets: clasificar grandes volumenes de frases en ingles para anadir metadatos de valores morales antes de entrenar otros modelos.
- Analisis de contenido editorial: ayudar a editores a revisar si un texto enfatiza valores de auto-trascendencia o de auto-mejora, con supervision humana y umbrales conservadores.
- Docencia y divulgacion: ejemplo practico de clasificacion multilabel con desequilibrio de clases y de uso de `trust_remote_code` en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una lista de resultados vacia, por lo que no hay cifras de F1, precision ni recall que presentar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB para los pesos (138,6 M de parametros), mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU con 2 GB o mas.
- En fp16 o bf16, el peso se reduce a unos 0,28 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; no es compatible con `pipeline("text-classification")` estandar. Para servir en produccion se puede envolver en FastAPI o TorchServe; llama.cpp y Ollama no aplican porque el modelo no esta en formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia por frase en el orden de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VictorYeste/self-transcendence-self-enhancement-deberta-baseline | 138,6 M | no disponible | Clasificacion multilabel de 2 valores de orden superior | apache-2.0 | Hugging Face |
| microsoft/deberta-base | 139 M | 512 tokens (estandar DeBERTa) | Modelo base encoder | MIT | Hugging Face |
| Clasificadores ValuesML / ValueEval'24 de referencia | no disponible | no disponible | Deteccion de 19 valores Schwartz | no disponible | no disponible |

No se dispone de informacion sobre otros clasificadores publicos equivalentes de valores de orden superior con los que comparar directamente; la comparativa con DeBERTa-base es solo a nivel de backbone, no de tarea.

## Limitaciones y advertencias

- Entrenado unicamente con la porcion en ingles, traducida automaticamente, del corpus ValueEval'24 / ValuesML; la traduccion automatica puede introducir ruido y sesgos de traduccion.
- Solo cubre dos valores de orden superior (Self-Transcendence y Self-Enhancement); no predice las 19 etiquetas finas de Schwartz de forma directa.
- Colapsa "attained" y "constrained" en una unica etiqueta binaria, perdiendo la distincion entre valor expresado y valor restringido.
- Unidad de analisis de una sola frase: no modela contexto documental ni dependencias entre frases.
- Desequilibrio de clases conocido en el corpus; el umbral por defecto de 0,5 puede no ser optimo y conviene ajustarlo en un conjunto de validacion propio.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion; el modelo no fue auditado para decisiones de alto riesgo.
- No apto para uso en seguridad critica ni para decisiones que afecten a personas sin supervision humana.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo no fue entrenado ni auditado para fines de alto riesgo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene revisar el codigo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/VictorYeste/self-transcendence-self-enhancement-deberta-baseline
- Articulo 1: *Measuring Human Values in Text With Classifiers: Decision Rules, Bias, and Group Comparisons*, Victor Yeste y Paolo Rosso (2026), arXiv:2601.14172
- Articulo 2: *Do Schwartz Higher-Order Values Help Sentence-Level Human Value Detection? When Hard Gating Hurts*, Victor Yeste y Paolo Rosso (2026), arXiv:2602.00913
- DOI: 10.57967/hf/8488
- Modelo base: https://huggingface.co/microsoft/deberta-base
- Corpus ValueEval'24 / ValuesML: no disponible en la informacion proporcionada
