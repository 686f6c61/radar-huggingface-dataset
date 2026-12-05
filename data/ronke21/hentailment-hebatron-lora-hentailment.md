# ronke21/HEntailment-Hebatron-lora-hentailment

## Resumen

HEntailment-Hebatron-lora-hentailment es un adaptador LoRA para el modelo base Hebatron (HebArabNlpProject/Hebatron), desarrollado por Ron Keinan y Reut Tsarfaty en el contexto de una investigación académica sobre inferencia de lenguaje natural (NLI) en hebreo. El adaptador se entrena sobre el corpus HEntailment, que agrega cinco fuentes de datos de NLI hebreo en un conjunto equilibrado de 15.000 filas, y permite clasificar la relación lógica entre dos frases (premise e hypothesis) en una de tres categorías: implicación (היסק), contradicción (סתירה) o neutralidad (ניטרלי).

El modelo resuelve un problema concreto: la escasez de recursos y modelos especializados para NLI en hebreo, un idioma con menor cobertura en la investigación de PLN. En lugar de entrenar un modelo desde cero, el adaptador aprovecha los pesos del modelo base Hebatron y añade una capa LoRA de rango 16, lo que reduce drásticamente el coste computacional del ajuste fino y el tamaño del artefacto resultante.

La relevancia actual del adaptador radica en su enfoque de "repurposing" de benchmarks: el paper asociado (EACL 2027) estudia la transferencia cruzada entre tareas para NLI, demostrando que un adaptador entrenado sobre un conjunto agregado de datos hebreos puede alcanzar un rendimiento alto en los test sets propios del corpus (macro-F1 entre 0,935 y 0,987) y un rendimiento más moderado en benchmarks traducidos (0,656 en HebNLI y 0,411 en LCHAIM). El adaptador se distribuye con licencia Apache 2.0, aunque los pesos del modelo base conservan su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo base Hebatron; el adaptador es un conjunto de pesos de bajo rango, no una arquitectura completa |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16 y alpha 32; el número total de parámetros del adaptador no se especifica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se usa con el modelo base en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 (los pesos del modelo base conservan su propia licencia) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA (Low-Rank Adaptation) con rango 16, alpha 32 y dropout 0,05, aplicada sobre el modelo base Hebatron. El entrenamiento se realizó con un learning rate de 1e-4, hasta 3 épocas, usando el optimizador paged AdamW de 8 bits y seleccionando el mejor checkpoint según la pérdida de validación, con semilla 42. El adaptador se distribuye como un artefacto PEFT que debe combinarse con los pesos del modelo base Hebatron en tiempo de carga.

Los datos de entrenamiento provienen del corpus HEntailment, que agrega las cinco fuentes de NLI hebreo en un conjunto equilibrado por clases de 15.000 filas. La salida del modelo es una de tres palabras de etiqueta en hebreo (היסק, סתירה, ניטרלי), y la evaluación se realiza mediante generación greedy de 8 tokens nuevos seguida de una normalización de la etiqueta. No se especifica en la información disponible si hubo fases de RLHF o DPO; el ajuste es supervisado sobre el corpus de NLI.

## Capacidades

- Clasificación de inferencia de lenguaje natural (NLI) en hebreo: determina si una hipótesis se sigue lógicamente de una premisa (implicación), la contradice o es neutral.
- Generación de texto condicionada a un prompt de NLI con formato específico en hebreo.
- Salida controlada a tres etiquetas en hebreo, con normalización posterior para mapear a etiquetas en inglés.
- Capacidad multilingüe limitada: el adaptador está entrenado y evaluado exclusivamente en hebreo.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Evaluación de sistemas de PLN en hebreo: el adaptador sirve como componente de referencia para medir la coherencia lógica entre pares de frases en pipelines de evaluación de NLI hebreo, gracias a su alto macro-F1 en los test sets propios del corpus (0,935-0,987).
- Detección de contradicciones en bases de conocimiento: se puede usar para filtrar pares de afirmaciones contradictorias extraídas de documentos en hebreo, aprovechando la etiqueta de contradicción (סתירה) y el rendimiento de 0,987 en HeQ.
- Verificación de hechos en hebreo: dado un par premisa-hipótesis, el adaptador clasifica la relación lógica y puede integrarse en un pipeline de fact-checking como primer filtro de consistencia.
- Anotación asistida de corpus NLI: el adaptador permite pre-etiquetar pares de frases en hebreo para acelerar la anotación humana, con una salida restringida a tres clases que simplifica la revisión.
- Investigación en transferencia cruzada entre tareas: el adaptador y su paper asociado permiten reproducir experimentos de transferencia entre benchmarks de NLI hebreo, incluyendo los traducidos HebNLI y LCHAIM.
- Clasificación de relaciones textuales en atención al cliente: en un sistema que compara la consulta del usuario con la respuesta del agente, el adaptador puede señalar si la respuesta implica, contradice o es neutral respecto a la consulta, siempre que el contenido esté en hebreo.

## Benchmarks y rendimiento

Resultados de macro-F1 en test sets, según la model card (semilla 42 frente a la media ± desviación estándar del paper sobre semillas 42/43/44):

| Test set | Este modelo (semilla 42) | Paper: media ± SD (semillas 42/43/44) |
|---|---:|---:|
| HeQ | 0,987 | 0,987 ± 0,002 |
| QASem | 0,935 | 0,938 ± 0,009 |
| HeSum | 0,953 | 0,956 ± 0,005 |
| HebSummaries | 0,946 | 0,952 ± 0,006 |
| Hebrew-Paraphrase | 0,985 | 0,986 ± 0,003 |
| HebNLI (traducido) | 0,656 | 0,712 ± 0,055 |
| LCHAIM (traducido) | 0,411 | 0,460 ± 0,049 |

Los cinco primeros conjuntos son test sets propios de HEntailment; HebNLI y LCHAIM son benchmarks traducidos. El rendimiento cae de forma notable en los benchmarks traducidos, lo que sugiere una brecha de transferencia entre dominios y una mayor variabilidad entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador LoRA es pequeño (el repo ocupa 1,8 GB), pero requiere cargar el modelo base Hebatron completo en memoria; la VRAM dependerá del tamaño y la cuantización del modelo base, no del adaptador.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de uso emplea `device_map="auto"` y `torch_dtype=torch.bfloat16`, lo que permite distribuir el modelo base entre GPUs disponibles.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño del modelo base Hebatron, que no se especifica en la información proporcionada.
- Opciones de despliegue: carga mediante `transformers` + `peft` (PeftModel) según el ejemplo de la model card. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El adaptador es específico para NLI en hebreo sobre el modelo base Hebatron, y no se detallan alternativas de la misma categoría (mismo tamaño o misma tarea) con las que comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado exclusivamente en hebreo; no se debe esperar un rendimiento fiable en otros idiomas.
- El rendimiento en benchmarks traducidos es notablemente inferior (0,656 en HebNLI y 0,411 en LCHAIM) y presenta alta varianza entre semillas (±0,055 y ±0,049), lo que indica fragilidad en dominios fuera del corpus de entrenamiento.
- La salida está restringida a tres etiquetas en hebreo y requiere un proceso de normalización posterior; no es un modelo generativo de propósito general.
- Riesgo de alucinación en la generación libre: aunque el prompt fuerza una respuesta de una palabra, el modelo base podría generar texto no esperado en entradas fuera de distribución.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: el adaptador es Apache 2.0, pero los pesos del modelo base Hebatron conservan su propia licencia, que debe verificarse antes de un uso comercial.
- Para producción, es necesario validar el rendimiento en el dominio concreto de despliegue, dado que los resultados en benchmarks traducidos sugieren una transferencia limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-Hebatron-lora-hentailment
- Modelo base Hebatron: https://huggingface.co/HebArabNlpProject/Hebatron
- Paper (arXiv): https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset HEntailment: https://huggingface.co/datasets/ronke21/HEntailment
