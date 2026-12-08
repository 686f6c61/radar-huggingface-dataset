# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd1760-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd1760-lora es un adaptador LoRA desarrollado por Uygar Kurt que se monta sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su objetivo es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases: primero un ajuste supervisado (SFT) de 11.200 actualizaciones y despues una destilacion on-policy (OPD) de 1.760 actualizaciones usando como profesor congelado Qwen/Qwen2.5-3B-Instruct.

La relevancia del modelo reside en su enfoque metodologico: demuestra que es posible especializar un modelo de 0,5B en una tarea concreta (function calling con abtencion) en unas 2,4 horas de entrenamiento en una GPU de consumo, segun los datos reportados por el autor. El adaptador forma parte del proyecto Post-Training Lab y del articulo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU".

El adaptador es ligero (repo de 0,0 GB), se distribuye en formato PEFT/safetensors y requiere cargarse sobre el modelo base original de Qwen2.5-0.5B-Instruct. Esta orientado exclusivamente al idioma ingles y su licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens; el adapter se evalua con prompts limitados a 640 tokens) |
| Tipos de cuantizacion | No disponible (adaptador LoRA en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 0,5 mil millones de parametros. El entrenamiento se realizo con Post-Training Lab en dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera etapa consistio en 11.200 actualizaciones de SFT (1,8 horas); la segunda continuo ese adaptador con 1.760 actualizaciones de destilacion on-policy (OPD, 0,6 horas) usando Qwen2.5-3B-Instruct como profesor congelado. En la fase OPD el estudiante aprende de las probabilidades por token que el profesor asigna a las respuestas generadas por el propio estudiante, lo que permite corregir la distribucion de salida hacia la del modelo mayor.

El objetivo declarado es doble: generar llamadas a herramientas con estructura correcta y abstenerse cuando las herramientas ofrecidas son irrelevantes. El adaptador final incorpora ambas fases, por lo que no es necesario cargar por separado el adaptador SFT previo. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: generacion de llamadas a funciones con nombre de funcion y argumentos, evaluado con las metricas xLAM ETC (exact tool-call accuracy) y xLAM FNA (function-name accuracy).
- Abtencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando ninguna de las ofrecidas es pertinente (subconjuntos Relevance e Irrelevance de BFCL).
- Razonamiento basico y matematicas elementales, limitado por el tamano del modelo base (MATH-500 en torno al 17%).
- Seguimiento de instrucciones a nivel basico (IFEval en torno al 29%).
- Capacidades multilingues: no disponibles; el adaptador esta entrenado y evaluado solo en ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de funciones en asistentes conversacionales: el adaptador puede decidir que funcion de un catalogo predefinido invocar y con que argumentos, lo que lo hace util en agentes ligeros que necesitan clasificar la intencion del usuario antes de ejecutar una accion.
- Abtencion controlada en pipelines de agentes: cuando el conjunto de herramientas ofrecido no cubre la peticion, el modelo puede declinar la llamada en lugar de inventar una funcion, reduciendo errores en produccion.
- Prototipado rapido de tool calling en hardware modesto: al ser un adaptador de 0,5B, permite iterar sobre esquemas de funciones y prompts en una GPU de consumo antes de escalar a modelos mayores.
- Educacion e investigacion en post-entrenamiento: sirve como caso de estudio reproducible de SFT + destilacion on-policy en un modelo pequeno, con codigo y dataset publicos en Post-Training Lab.
- Extraccion de parametros estructurados: dado un esquema de funcion, el modelo puede rellenar argumentos a partir de texto libre en ingles, util para formularios o APIs internas.
- Filtrado de consultas fuera de dominio: la metrica de irrelevancia permite usar el adaptador como primera capa para descartar peticiones que no encajan con las herramientas disponibles antes de llamar a un modelo mayor.
- Evaluacion comparativa de tecnicas de destilacion: el repositorio incluye checkpoints intermedios (SFT y SFT+OPD) que permiten medir el efecto aislado de la fase OPD sobre las mismas metricas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (porcentajes). La primera fila es el adaptador SFT inicial; la segunda, el adaptador final SFT + OPD.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT (11.200 updates) | 38,36% | 16,20% | 27,36% | 81,46% | 96,98% | 54,28% | 83,33% | 72,91% |
| SFT + OPD (este adaptador) | 38,54% | 17,40% | 29,57% | 74,19% | 90,34% | 59,34% | 100,00% | 13,46% |

Notas del autor: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, medidos sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt.

La fase OPD mejora BFCL Single-turn FC (54,28% a 59,34%), Relevance (83,33% a 100,00%), MATH-500 e IFEval, pero degrada xLAM ETC (81,46% a 74,19%), xLAM FNA (96,98% a 90,34%) e Irrelevance (72,91% a 13,46%). Este ultimo descenso es un caveat importante: el adaptador final es mucho mas propenso a invocar herramientas incluso cuando son irrelevantes.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA anade pocos parametros sobre el modelo base de 0,5B; la inferencia completa en fp16 requiere aproximadamente 1-2 GB de VRAM, y en cuantizacion de 4 bits puede caber en menos de 1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de portatil con 4-6 GB de VRAM.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta 2,4 horas de entrenamiento total en una GPU de consumo, lo que sugiere que la inferencia es muy rapida, pero no se ofrecen cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA) | ~0,5B + LoRA | No disponible (base hasta 32.768) | Especializado (SFT + OPD) | No disponible | Hugging Face (PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | ~0,5B | 32.768 tokens | Generico, sin especializacion | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | ~3B | 32.768 tokens | Generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptador SFT previo del mismo autor | ~0,5B + LoRA | No disponible | SFT solo | No disponible | Hugging Face (PEFT) |

La comparacion con alternativas de la misma categoria (adaptadores de tool calling sobre modelos pequenos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador final degrada notablemente la metrica de Irrelevance (72,91% a 13,46%): tiende a invocar herramientas aunque no sean pertinentes, lo que contradice parcialmente el objetivo de abtencion declarado.
- Tambien empeora la exactitud de las llamadas (xLAM ETC de 81,46% a 74,19%) y la exactitud del nombre de funcion (FNA de 96,98% a 90,34%) respecto al adaptador SFT previo.
- Modelo base de solo 0,5B: capacidades limitadas de razonamiento, matematicas (MATH-500 en torno al 17%) y seguimiento de instrucciones (IFEval en torno al 29%).
- Solo entrenado y evaluado en ingles; no hay soporte multilingue documentado.
- Las evaluaciones xLAM usan scripts propios del autor y prompts limitados a 640 tokens, con 743 ejemplos descartados; los resultados no son directamente comparables con evaluaciones estandar de terceros.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor y la licencia del modelo base.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en argumentos de funciones y en consultas ambiguas.
- Las fechas de creacion y actualizacion del repositorio (2026) y el DOI de la cita deben verificarse antes de referenciarlos en produccion.
- El adaptador requiere cargarse sobre Qwen/Qwen2.5-0.5B-Instruct; no es un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd1760-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Articulo citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
