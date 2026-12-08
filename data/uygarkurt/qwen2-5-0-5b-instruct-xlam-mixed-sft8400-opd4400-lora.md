# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd4400-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd4400-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen/Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases sobre el dataset uygarkurt/xlam-tool-calling-mixed: primero 8.400 actualizaciones de supervised fine-tuning (SFT) y despues 4.400 actualizaciones de on-policy distillation (OPD) usando como profesor congelado Qwen/Qwen2.5-3B-Instruct. El resultado es un adaptador pequeno (repo de 0,0 GB) que se carga sobre el modelo base original y que no requiere el adaptador SFT intermedio por separado.

La relevancia de esta ficha es doble. Por un lado, demuestra una receta de post-entrenamiento reproducible en una GPU de consumo (2,9 horas de entrenamiento total) para dotar a un modelo de 0,5B parametros de capacidades de function calling. Por otro lado, expone de forma transparente el compromiso entre precisión de llamadas a herramientas y calibracion de la relevancia: la fase OPD mejora la precisión de function calling (BFCL single-turn del 46,24% al 58,19%) y la deteccion de relevancia (del 55,56% al 100%), pero degrada drasticamente la deteccion de irrelevancia (del 88,59% al 12,75%), lo que constituye un caveat critico para produccion.

El modelo esta pensado para experimentacion e investigacion en agentes y tool calling con recursos limitados, no como solucion lista para produccion. Su contexto, parametros y arquitectura heredan las del Qwen2.5-0.5B-Instruct original, sobre el que se aplica el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5B (modelo base) + parametros del adaptador LoRA (no disponible el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Profesor (OPD) | Qwen/Qwen2.5-3B-Instruct (congelado) |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo con Post-Training Lab (repositorio del autor) en dos etapas secuenciales sobre el mismo dataset mixto de tool calling. La primera etapa consistio en 8.400 actualizaciones de SFT (1,3 horas). La segunda etapa continuo el adaptador SFT con 4.400 actualizaciones de on-policy distillation (1,6 horas), en la que el estudiante aprende a partir de las probabilidades por token que el profesor Qwen2.5-3B-Instruct asigna a las respuestas generadas por el propio estudiante. El tiempo total de bucle de entrenamiento fue de 2,9 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion tecnica destacable es la combinacion de SFT y OPD en un modelo de 0,5B para tool calling estructurado, incluyendo el entrenamiento explicito de la abstencion ante herramientas irrelevantes. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas adicionales como DPO o RLHF. La evaluacion se realizo con scripts propios del autor, lo que limita la comparabilidad directa con resultados publicados por terceros.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado (function calling) con formato de llamadas a herramientas.
- Capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes (entrenada explicitamente, aunque con calibracion deficiente segun la evaluacion).
- Razonamiento basico y matematicas (nivel limitado por el tamano de 0,5B: MATH-500 del 17%).
- Conocimiento general (MMLU del 38,52%).
- Seguimiento de instrucciones (IFEval del 29,02% en precision estricta a nivel de prompt).
- Soporte multilingue limitado al ingles segun la model card.
- No se documentan capacidades de vision, audio, thinking mode ni agentes multi-paso complejos.

## Casos de uso

- Prototipado de agentes con tool calling en entornos de investigacion: el adaptador permite experimentar con function calling estructurado en una GPU de consumo, sirviendo como banco de pruebas antes de escalar a modelos mayores.
- Educacion y docencia sobre post-entrenamiento: la receta SFT + OPD con profesor congelado y tiempos de entrenamiento documentados (2,9 horas) es un ejemplo reproducible para ensenar tecnicas de destilacion on-policy.
- Evaluacion de calibracion de relevancia: el contraste entre Relevance (100%) e Irrelevance (12,75%) lo convierte en un caso de estudio util para investigar el sesgo de sobre-llamada a herramientas.
- Asistentes de linea de comandos experimentales: puede integrarse en pipelines de desarrollo para invocar funciones simples (busqueda, calculo, consultas a APIs) en ingles, siempre con validacion externa de las llamadas.
- Generacion de datos sinteticos de tool calling: dado su entrenamiento en formato xLAM, puede usarse para generar ejemplos etiquetados que alimenten el entrenamiento de modelos mayores.
- Benchmarking de infraestructura de inferencia: por su tamano reducido, es adecuado para medir latencia y throughput de frameworks como vLLM, llama.cpp u Ollama con adaptadores PEFT antes de desplegar modelos grandes.
- Filtrado de consultas con herramientas: con supervision adicional y umbrales de confianza, podria usarse para decidir si una consulta requiere una herramienta, aunque el bajo rendimiento en irrelevancia exige cautela.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Todas las puntuaciones son porcentajes. La primera fila corresponde al adaptador SFT inicial; la segunda, al adaptador SFT + OPD actual.

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT inicial | SFT 8.400 | 37,91% | 18,00% | 29,21% | 74,51% | 88,18% | 46,24% | 55,56% | 88,59% | 1,3 |
| SFT + OPD (este adaptador) | OPD 4.400 | 38,52% | 17,00% | 29,02% | 69,05% | 87,75% | 58,19% | 100,00% | 12,75% | 2,9 |

Notas: xLAM ETC es la precision exacta de llamada a herramienta; xLAM FNA es la precision del nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3 single-turn; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios del autor, por lo que no son directamente comparables con cifras oficiales de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5B parametros mas un adaptador LoRA, cabe holgadamente en GPUs de consumo; en precision FP16 se estima en torno a 1-2 GB, y en cuantizaciones de 4 bits por debajo de 1 GB (estimacion basada en el tamano del modelo base, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs consumer modernas e incluso en CPU.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo (SFT + OPD) se realizo en 2,9 horas en una GPU de consumo, lo que sugiere que la inferencia es muy rapida, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | No disponible | Si (BFCL single-turn 58,19%) | No disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en esta ficha | Parcial (no especializado) | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | No disponible en esta ficha | Si (nativo) | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptador SFT inicial del mismo autor | 0,5B | No disponible | Si (BFCL single-turn 46,24%) | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible. No se dispone de datos de benchmarks de terceros para contrastar de forma independiente el rendimiento de este adaptador frente a otras alternativas de tool calling de tamano similar.

## Limitaciones y advertencias

- Degradacion severa de la deteccion de irrelevancia: cae del 88,59% (SFT) al 12,75% (SFT + OPD), lo que implica que el modelo tiende a invocar herramientas aunque no sean relevantes. Es un riesgo critico en produccion.
- Precision exacta de tool calling (xLAM ETC) inferior a la del adaptador SFT inicial: 69,05% frente a 74,51%.
- Rendimiento general bajo por el tamano del modelo: MMLU 38,52%, MATH-500 17%, IFEval 29,02%.
- Solo soporta ingles segun la model card.
- Limite de 640 tokens de prompt en la evaluacion xLAM, con 743 ejemplos omitidos; el comportamiento en prompts mas largos no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Evaluaciones realizadas con scripts propios del autor, no con harness oficiales, lo que limita la comparabilidad.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Fecha de creacion y actualizacion en 2026, con solo 50 descargas y 0 likes: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd4400-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor OPD: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
