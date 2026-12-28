# Sentovara/Sentinel-214M-RGLL-Clean-Instruct

## Resumen

Sentinel-214M-RGLL-Clean-Instruct es un modelo de lenguaje pequeno (SLM) de 213,9 millones de parametros desarrollado por Sentovara. Parte del modelo base Sentinel-214M-Base y se ha afinado mediante RGLL (Retention-Gated Learning Loops), un metodo de aprendizaje continuo disenado para mejorar capacidades concretas sin provocar olvido catastrofico del conocimiento previo. Usa la arquitectura Qwen3, se carga con la libreria estandar `transformers` y dispone de una ventana de contexto de 2.048 tokens con tokenizador propio.

El modelo esta orientado a generacion de texto conversacional de un solo turno en ingles. Su relevancia radica en que demuestra que un modelo de ~214M de parametros puede mejorar de forma sustancial en tareas de razonamiento y matematicas basicas cuando se afina con un metodo de aprendizaje continuo que protege el rendimiento previo: en la evaluacion zero-shot con lm-evaluation-harness 0.4.13, el indice agregado pasa de 30,9 (Sentinel-214M-Instruct) a 43,6 (este modelo). Todo el entrenamiento se realizo sin usar ninguna pregunta de los conjuntos de test como material de practica.

Se distribuye bajo licencia CC-BY-4.0, en safetensors y en dos builds GGUF (BF16 y Q8_0), lo que facilita su despliegue en entornos de bajos recursos y en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 |
| Parametros totales | 213.945.344 (~213,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF BF16 y Q8_0 (publicados); cuantizaciones adicionales de llama.cpp no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors) y GGUF (BF16, Q8_0) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer denso, con tokenizador propio disenado por Sentovara. Comparte diseno y tokenizador con Sentinel-214M-Base, del que deriva. Es un modelo "from scratch": no parte de pesos preentrenados de terceros, sino de un entrenamiento propio desde cero.

El entrenamiento tiene dos fases diferenciadas. Primero, un entrenamiento dirigido con RGLL (Retention-Gated Learning Loops), una tecnica de aprendizaje continuo que entrena una habilidad cada vez sobre datasets externos, matematicas generadas por el propio autor y lecciones redactadas por un modelo profesor. RGLL actua como puerta de retencion para evitar que el ajuste en una habilidad degrade las ya aprendidas, mitigando el olvido catastrofico. En esta fase no se utilizo ninguna pregunta de HellaSwag, ARC, PIQA ni ArithMark como material de practica. Despues se aplico la misma etapa instruct que en Sentinel-214M-Instruct. El metodo RGLL fue creado por Jonathan Harriss, que superviso todas las decisiones del modelo, con ejecucion a cargo de Claude (Anthropic).

## Capacidades

- Generacion de texto en ingles en modo conversacional de un solo turno (una pregunta, una respuesta).
- Razonamiento comun y sentido comun basico (evaluado en HellaSwag y PIQA).
- Razonamiento cientifico y escolar de nivel elemental (ARC-Easy y ARC-Challenge).
- Aritmetica y matematicas basicas (ArithMark-3).
- Mejora notable en tareas de razonamiento respecto a Sentinel-214M-Instruct (+18,9% en ARC-Easy, +31,4% en ARC-Challenge, +71,0% en ArithMark-3).
- No dispone, segun la informacion disponible, de soporte documentado de tool calling, function calling, modo agente, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.
- No se menciona modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Asistente conversacional local de bajo coste: con 213,9M de parametros y builds GGUF Q8_0, puede ejecutarse en CPU o en GPUs de consumo para responder consultas simples de un turno en ingles sin depender de la nube.
- Prototipado rapido de pipelines de generacion de texto: al cargarse con `transformers` estandar y ser compatible con text-generation-inference y endpoints, sirve como modelo de prueba en entornos de desarrollo antes de escalar a modelos mayores.
- Experimentacion en aprendizaje continuo: es un caso de estudio reproducible para investigadores que quieran evaluar RGLL y comparar el efecto del ajuste dirigido frente a Sentinel-214M-Instruct.
- Educacion y tutoria basica en ingles: su mejora en ARC y ArithMark-3 lo hace adecuado para responder preguntas escolares sencillas de ciencias y aritmetica en aplicaciones de refuerzo educativo.
- Evaluacion comparativa de SLMs: util como linea base de ~214M de parametros en benchmarks de razonamiento (HellaSwag, ARC, PIQA) para medir el impacto de tecnicas de entrenamiento.
- Despliegue en dispositivos con recursos muy limitados: los GGUF BF16 y Q8_0 permiten inferencia offline en equipos sin GPU dedicada, con un consumo de memoria reducido.
- Generacion de respuestas cortas en pipelines de clasificacion o etiquetado asistido: dada su ventana de 2.048 tokens, es apto para tareas de entrada-salida acotada.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, precision normalizada:

| Metrica | Sentinel-214M-RGLL-Clean-Instruct | Sentinel-214M-Instruct | Variacion |
|---|---|---|---|
| HellaSwag | 46,1 | 45,5 | +1,4% |
| ARC-Easy | 70,5 | 59,3 | +18,9% |
| ARC-Challenge | 43,2 | 32,9 | +31,4% |
| PIQA | 70,1 | 69,9 | +0,2% |
| ArithMark-3 | 77,8 | 45,5 | +71,0% |
| Index (formula Open_SLM_Leaderboard, ejecucion propia) | 43,6 | 30,9 | +41,3% |

El indice se calcula con la formula de Open_SLM_Leaderboard en una ejecucion propia del autor; el modelo no ha sido enviado a la leaderboard. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP16/BF16 para los 213,9M de parametros (sin contar overhead del runtime); en GGUF Q8_0 el peso de los pesos ronda los 0,22 GB, con overhead adicional de contexto y runtime.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU con al menos 1-2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 ejecutarian el modelo sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna, e incluso en CPU razonablemente rapida con los builds GGUF.
- Opciones de despliegue: `transformers`, llama.cpp (via los GGUF BF16 y Q8_0), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles. No se menciona soporte especifico de vLLM u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento disponible |
|---|---|---|---|---|---|
| Sentinel-214M-RGLL-Clean-Instruct | 213,9M | 2.048 | CC-BY-4.0 | Ingles | Index 43,6 (benchmarks del autor) |
| Sentinel-214M-Instruct | ~213,9M (misma familia) | 2.048 | CC-BY-4.0 (segun familia) | Ingles | Index 30,9 (benchmarks del autor) |
| Sentinel-214M-Base | ~213,9M (modelo base) | 2.048 | CC-BY-4.0 (segun familia) | Ingles | No disponible |
| Otros SLM equivalentes (~200M-500M) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible en la informacion es con los modelos de la misma familia Sentinel-214M. No se proporcionan datos de modelos de terceros de tamano comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al ser un modelo entrenado desde cero sobre datos propios y datasets externos, puede heredar sesgos de esos corpus.
- Riesgo de alulcinacion: presente, como en cualquier SLM de ~214M de parametros; su fiabilidad factual es limitada y no debe usarse para tareas que requieran precision factual critica.
- Idioma: solo soporta ingles. No hay garantia de comportamiento en castellano u otros idiomas.
- Contexto muy corto: 2.048 tokens, lo que limita conversaciones multi-turno largas, documentos extensos y razonamiento multi-paso.
- Uso conversacional: solo disena para chat de un solo turno (una pregunta, una respuesta); no hay soporte documentado de tool calling, agentes ni integracion con funciones externas.
- Licencia: CC-BY-4.0 permite uso comercial, pero exige atribucion al autor; revisar las condiciones de atribucion antes de redistribuir o integrar en productos.
- Advertencia de evaluacion: los resultados del indice son de una ejecucion propia del autor y el modelo no ha sido validado en la Open_SLM_Leaderboard; tomar los numeros con la cautela de una evaluacion no auditada externamente.
- Estado del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo muy reciente y de un proyecto independiente, sin ecosistema de comunidad establecido.
- Enlace de busqueda web: el resultado de busqueda proporcionado (Babylist, "How to Wash Cloth Diapers") no guarda relacion con el modelo y se descarta como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Sentinel-214M-RGLL-Clean-Instruct
- Modelo base: https://huggingface.co/Sentovara/Sentinel-214M-Base
- Modelo de referencia de la etapa instruct: https://huggingface.co/Sentovara/Sentinel-214M-Instruct
- Paper de RGLL, blog del autor, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
