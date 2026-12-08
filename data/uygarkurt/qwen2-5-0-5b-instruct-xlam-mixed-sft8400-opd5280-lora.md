# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd5280-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd5280-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases sobre el dataset uygarkurt/xlam-tool-calling-mixed: primero 8.400 actualizaciones de supervised fine-tuning (SFT) y despues 5.280 actualizaciones de on-policy distillation (OPD), usando Qwen2.5-3B-Instruct como profesor congelado.

El interes del modelo no reside en su tamano (0,5 mil millones de parametros) sino en la metodologia: demuestra que es posible especializar un modelo pequeno en una tarea concreta de agentes en una GPU de consumo y en apenas 3,2 horas de entrenamiento total. La contribucion tecnica principal es la incorporacion de OPD para corregir el comportamiento de relevancia del adaptador SFT, que pasa de un 55,56% a un 100% en el subconjunto de relevancia de BFCL, a costa de degradar la deteccion de irrelevancia (de 88,59% a 13,01%).

Es un artefacto de investigacion reproducible, publicado junto al paper "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", orientado a quienes estudian tecnicas de post-entrenamiento eficiente y no tanto a despliegues de produccion generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el limite de prompt usado en evaluacion es de 640 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |
| Profesor (OPD) | Qwen/Qwen2.5-3B-Instruct (congelado) |
| Descargas / likes | 47 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador se aplica directamente sobre el modelo base original; no requiere cargar el adaptador SFT previo de forma separada, ya que el entrenamiento OPD continua desde ese checkpoint.

El entrenamiento se realizo en dos etapas con el framework Post-Training Lab. La primera consistio en 8.400 actualizaciones de SFT (1,3 horas) sobre el dataset mixto de tool calling. La segunda aplico on-policy distillation durante 5.280 actualizaciones (1,9 horas): el estudiante genera sus propias respuestas y aprende a partir de las probabilidades por token que produce el profesor Qwen2.5-3B-Instruct sobre esas respuestas. El objetivo declarado es entrenar tool calling estructurado y la abstencion cuando las herramientas ofrecidas son irrelevantes. El tiempo total de bucle de entrenamiento fue de 3,2 horas, excluyendo carga de modelos, preparacion de datos y evaluacion externa.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, evaluado con exactitud de llamada exacta (xLAM ETC) y exactitud de nombre de funcion (xLAM FNA).
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando las disponibles no aplican.
- Razonamiento basico y matematicas elementales, limitado por el tamano del modelo base (MATH-500 en torno al 17-18%).
- Seguimiento de instrucciones a nivel basico (IFEval en torno al 29%).
- Multilingue: solo ingles declarado.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Investigacion en post-entrenamiento eficiente: reproducir el pipeline SFT + OPD en una GPU de consumo para estudiar como la destilacion on-policy afecta al comportamiento de relevancia en tool calling.
- Prototipado de agentes de tool calling en local: usar el adaptador como banco de pruebas de bajo coste para validar esquemas de funciones antes de migrar a modelos mayores.
- Evaluacion de abstencion en asistentes: estudiar el trade-off entre invocar herramientas y rechazar peticiones cuando el conjunto de funciones no cubre la consulta, util para disenar politicas de fallback.
- Docencia y experimentacion: ejemplo reproducible de adaptador LoRA con metricas detalladas (xLAM, BFCL, IFEval, MMLU) para cursos de fine-tuning.
- Baseline para comparativas de destilacion: punto de referencia para medir cuanto mejora un modelo de 0,5B con OPD frente a SFT puro en tareas de function calling.
- Generacion de datos sinteticos de tool calling: el adaptador puede producir trazas de llamadas a funciones para aumentar datasets de entrenamiento de modelos mayores.
- Despliegue en entornos con recursos muy limitados: al ser un adaptador sobre un modelo de 0,5B, cabe en CPU o en GPUs de gama baja para demos interactivas.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el adaptador SFT inicial y la segunda el adaptador SFT + OPD actual):

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Adaptador SFT inicial | SFT 8.400 | 37,91 | 18,00 | 29,21 | 74,51 | 88,18 | 46,24 | 55,56 | 88,59 | 1,3 |
| SFT + OPD (este adaptador) | OPD 5.280 | 38,56 | 17,40 | 29,02 | 69,13 | 87,71 | 58,44 | 100,00 | 13,01 | 3,2 |

Notas de evaluacion segun el autor: xLAM ETC es exactitud de llamada exacta y xLAM FNA es exactitud de nombre de funcion, medidos sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el limite de prompt de 640 tokens. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM usan scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits baja a unos 0,3-0,5 GB, mas overhead de activaciones y KV cache. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el modelo base; el entrenamiento documentado se realizo en una GPU de consumo (modelo y profesor de 3B), sin especificar el modelo exacto en la informacion disponible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia en cuantizacion.
- Opciones de despliegue: transformers + peft (ruta nativa del adaptador); llama.cpp u Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI son viables tras fusionar el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Si (especializado, con abstencion) | no disponible | Hugging Face (PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en esta ficha | Parcial (capacidad general, sin especializacion) | Apache 2.0 (segun el modelo base original; verificar) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | no disponible en esta ficha | Si (generalista) | Apache 2.0 (segun el modelo base original; verificar) | Hugging Face |
| Adaptador SFT inicial (uygarkurt) | 0,5B | no disponible | Si, sin OPD | no disponible | Hugging Face |

La comparativa directa mas informativa es contra el adaptador SFT inicial del mismo autor: OPD mejora BFCL single-turn FC de 46,24% a 58,44% y Relevance de 55,56% a 100%, pero reduce Irrelevance de 88,59% a 13,01% y xLAM ETC de 74,51% a 69,13%.

## Limitaciones y advertencias

- El adaptador OPD prioriza la relevancia (100%) a costa de la irrelevancia (13,01%): tiende a invocar herramientas incluso cuando no son apropiadas, lo que supone un riesgo claro en produccion.
- La exactitud de llamada exacta (xLAM ETC) baja respecto al adaptador SFT (69,13% frente a 74,51%).
- Modelo de 0,5B: MMLU en torno al 38%, MATH-500 en torno al 17% e IFEval en torno al 29%, insuficiente para tareas de razonamiento o instrucciones complejas.
- Solo declarado para ingles; no hay evidencia de comportamiento multilingue.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base Qwen2.5-0.5B-Instruct.
- Riesgo de alucinacion elevado por el tamano reducido del modelo base; no apto para tareas factuales sin verificacion.
- Evaluacion limitada: 743 ejemplos descartados por el limite de 640 tokens de prompt; los agregados de BFCL son especificos del estudio y no directamente comparables con tablas publicas de BFCL.
- Es un artefacto de investigacion con 47 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento continuado.
- El repositorio tiene un tamano declarado de 0,0 GB, coherente con un adaptador LoRA de bajo rango, pero conviene verificar la integridad de los pesos al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd5280-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor OPD: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
