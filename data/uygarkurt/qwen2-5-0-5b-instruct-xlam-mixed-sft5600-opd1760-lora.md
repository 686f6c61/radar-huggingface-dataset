# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd1760-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd1760-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo de lenguaje de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El entrenamiento se realizo en dos fases: 5.600 actualizaciones de supervised fine-tuning (SFT) seguidas de 1.760 actualizaciones de on-policy distillation (OPD), usando un modelo profesor congelado Qwen2.5-3B-Instruct.

El interes del modelo reside en su enfoque metodologico: demuestra que es posible especializar un modelo pequeno en una tarea concreta con un coste computacional minimo (1,5 horas de entrenamiento en una GPU de consumo) y obtener mejoras medibles en la precision de llamadas a funciones frente a la version SFT. El adaptador forma parte de un estudio mas amplio publicado como preprint en Research Square sobre post-entrenamiento de modelos pequenos en GPU de consumo.

El adaptador se distribuye como pesos PEFT (safetensors) que deben cargarse sobre el modelo base original. El repositorio es de tamano minimo (0,0 GB reportados), lo que es coherente con un adaptador LoRA de rango bajo sobre un modelo de 0,5B. La licencia no esta declarada explicitamente en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) + adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, aunque no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF, AWQ, GPTQ, pero no se especifica en la informacion) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros con atencion causal estandar. El adaptador LoRA modifica las capas del modelo base con matrices de bajo rango, manteniendo congelados los pesos originales. El entrenamiento se realizo con la libreria Post-Training Lab del autor y se divide en dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed.

La primera etapa consistio en 5.600 actualizaciones de SFT (0,9 horas). La segunda etapa aplico on-policy distillation durante 1.760 actualizaciones (0,6 horas), donde el estudiante (el adaptador SFT) genera respuestas y aprende de las probabilidades por token del profesor congelado Qwen2.5-3B-Instruct. El objetivo declarado es entrenar tool calling estructurado y la abstencion cuando las herramientas ofrecidas son irrelevantes. El tiempo total de entrenamiento fue de 1,5 horas, excluyendo carga de modelos, preparacion de datos y evaluacion externa. No se especifica el rango del adaptador LoRA, el optimizador, la tasa de aprendizaje ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado a partir de herramientas ofrecidas.
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando ninguna es adecuada.
- Razonamiento basico y matematicas (evaluado en MMLU y MATH-500, con rendimiento limitado por el tamano del modelo).
- Seguimiento de instrucciones (evaluado en IFEval).
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo thinking.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Clasificacion y enrutamiento de consultas con function calling: el adaptador puede decidir si una consulta debe activar una herramienta disponible o abstenerse, lo que resulta util en sistemas de enrutamiento donde la precision de la decision de invocar o no es critica. La metrica de Relevance del 100% en el conjunto evaluado sugiere buen comportamiento en esta tarea.
- Prototipado rapido de asistentes con herramientas en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,5B, puede ejecutarse en CPU o en GPU de gama baja para validar flujos de tool calling antes de escalar a modelos mayores.
- Filtrado de llamadas en pipelines de agentes: como primera etapa de un sistema multi-modelo, el adaptador puede descartar consultas que no requieren herramientas y derivar solo las relevantes a un modelo mayor, reduciendo coste.
- Educacion e investigacion sobre post-entrenamiento: el modelo sirve como caso de estudio reproducible de SFT + OPD en GPU de consumo, con hiperparametros y tiempos documentados.
- Integracion en asistentes de dominio acotado: para APIs con un conjunto fijo y pequeno de funciones, el adaptador puede generar las llamadas estructuradas necesarias con bajo coste de inferencia.
- Evaluacion de abstención en produccion: util para medir y calibrar la tasa de falsos positivos en sistemas donde invocar una herramienta incorrecta tiene coste alto (por ejemplo, operaciones financieras o de control).

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el adaptador SFT previo y la segunda el adaptador SFT + OPD actual.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT (5.600) | 39,42% | 18,00% | 31,24% | 78,99% | 96,86% | 53,04% | 83,33% | 49,46% |
| SFT + OPD (1.760) | 39,60% | 17,20% | 31,42% | 70,66% | 88,18% | 56,99% | 100,00% | 7,93% |

Notas: xLAM ETC es precision exacta de llamada a herramienta; xLAM FNA es precision del nombre de funcion. Las evaluaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. IFEval usa precision estricta a nivel de prompt. Los resultados son agregados especificos del estudio. Se observa un empeoramiento notable en Irrelevance (de 49,46% a 7,93%) y en xLAM ETC (de 78,99% a 70,66%) tras la etapa OPD, mientras que Relevance y BFCL mejoran.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 requiere aproximadamente 1 GB; en cuantizacion de 4 bits, menos de 0,5 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, vLLM y TGI tras fusionar pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (SFT + OPD) requirio 1,5 horas en una GPU de consumo segun el estudio citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B | no disponible | Si, especializado con abstencion | no disponible | Hugging Face (PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun documentacion del modelo base) | Generico, no especializado | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens (segun documentacion del modelo base) | Generico | Apache 2.0 (modelo base) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible | Si, sin OPD | no disponible | Hugging Face (PEFT) |

La comparativa con modelos de la misma categoria (0,5B especializados en tool calling) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en Irrelevance cae drasticamente tras la etapa OPD (de 49,46% a 7,93%), lo que indica que el adaptador puede invocar herramientas incluso cuando no son relevantes en muchos casos. Esto contradice parcialmente el objetivo declarado de abstencion y es un caveat importante para produccion.
- La precision exacta de llamada a herramienta (xLAM ETC) empeora tras OPD (de 78,99% a 70,66%), aunque la precision del nombre de funcion tambien baja (de 96,86% a 88,18%).
- El modelo base de 0,5B tiene capacidad limitada de razonamiento y conocimiento; MMLU del 39,6% y MATH-500 del 17,2% reflejan estas limitaciones.
- Solo soporta ingles segun la model card.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el adaptador no especifica licencia.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en generacion de argumentos de funciones y en consultas fuera del dominio de entrenamiento.
- El adaptador debe cargarse sobre el modelo base original; no es un modelo autonomo.
- Las evaluaciones son agregados especificos del estudio con scripts propios, no comparables directamente con resultados publicos de benchmarks estandar.
- El dataset de entrenamiento es mixto y propietario del autor; no se detalla su composicion ni su procedencia mas alla del nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd1760-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Preprint citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
