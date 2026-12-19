# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct desarrollado por el usuario reaperdoesntknow, que se presenta como parte del portfolio de Convergent Intelligence LLC: Research Division. El modelo se distribuye en formato safetensors con arquitectura Qwen2 y 494.032.768 parametros totales (aproximadamente 0,5B), lo que lo situa en la categoria de modelos ultraligeros para generacion de texto y razonamiento.

El ajuste se ha realizado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, lo que sugiere un entrenamiento orientado a preferencias humanas (DPO) para mejorar la naturalidad y el estilo conversacional de las respuestas. El autor lo etiqueta con los descriptores "reasoning" y "conversational", y lo enmarca dentro de un marco teorico propio denominado Discrepancy Calculus (DISC), descrito en documentacion asociada.

Su relevancia practica radica en su tamano reducido (menos de 500 millones de parametros, repo de 1,0 GB), lo que permite ejecutarlo en hardware muy modesto, incluso en CPU, y desplegarlo con herramientas estandar como transformers o text-generation-inference. No obstante, la informacion publicada sobre el modelo es escasa y no incluye datos de rendimiento ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial listado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, disenado por el equipo de Qwen (Alibaba). Al tratarse de un fine-tune, la arquitectura y el tokenizador son los del modelo base; no se documentan modificaciones estructurales ni cambios en la ventana de contexto.

El entrenamiento se ha realizado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, lo que indica un ajuste por optimizacion directa de preferencias (DPO) orientado a alinear el estilo de respuesta con preferencias humanas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si hubo fases adicionales de SFT o RLHF. El autor vincula el modelo al marco Discrepancy Calculus (DISC), una propuesta teorica propia sobre el analisis de discrepancias durante el entrenamiento, pero no se aportan detalles tecnicos verificables sobre como se aplico dicho marco a este fine-tune concreto.

## Capacidades

- Generacion de texto conversacional en el estilo del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a preguntas, segun la etiqueta "reasoning" declarada por el autor.
- Capacidad multilingue heredada del modelo base (Qwen2.5 soporta varios idiomas), aunque no se documenta el conjunto exacto de idiomas en la ficha del modelo.
- Soporte de conversacion multi-turno mediante plantilla de chat de Qwen2.5 (heredada del base).
- Compatible con text-generation-inference y endpoints de Hugging Face, segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: al tener menos de 500M de parametros y pesar 1 GB en safetensors, puede cargarse en un portatil o en una maquina sin GPU para iterar sobre prompts y plantillas de chat antes de pasar a un modelo mayor.
- Clasificacion y etiquetado de texto en pipelines ligeros: el modelo puede generar etiquetas o resumenes breves en entornos con recursos limitados, como funciones serverless o contenedores pequenos.
- Educacion y demostraciones de fine-tuning: sirve como ejemplo practico de ajuste DPO sobre un modelo base pequeno, util para cursos o talleres donde se quiera mostrar el flujo completo con un dataset de preferencias.
- Generacion de respuestas en aplicaciones de bajo consumo: chatbots embebidos, asistentes de documentacion o herramientas internas donde el coste por inferencia y la huella de memoria son criticos.
- Experimentacion en investigacion sobre alineacion: al estar entrenado con un dataset DPO publico, puede usarse como linea base para comparar tecnicas de preferencia en modelos de menos de 1B.
- Despliegue en CPU con text-generation-inference o transformers: adecuado para entornos sin GPU donde se prioriza disponibilidad sobre latencia, por ejemplo tareas por lotes nocturnas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 (494M de parametros x 2 bytes) mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits (si se genera con herramientas externas) podria reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (GTX 1050 Ti, RTX 3050, RTX 4090, etc.); tambien funciona en GPU de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no hay GGUF oficial publicado por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, en CPU moderna se esperan decenas de tokens por segundo, y en GPU consumer cientos, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepReasoning_1R | 494M | no disponible | no disponible | Hugging Face (safetensors) |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | Apache 2.0 (segun Qwen2.5) | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun documentacion de SmolLM2) | Apache 2.0 (segun SmolLM2) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540M | 32.768 tokens (segun documentacion de Qwen2.5) | Apache 2.0 (segun Qwen2.5) | Hugging Face |

La comparativa se basa en datos publicos de los modelos de referencia; para DeepReasoning_1R no hay datos de contexto ni licencia en la informacion disponible. Al ser un fine-tune de Qwen2.5-0.5B-Instruct, sus capacidades base son equivalentes a las del modelo original, con el matiz del ajuste DPO sobre Human-Like-DPO-Dataset.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor o consultar el repositorio antes de usarlo en produccion.
- Idiomas no documentados: aunque el modelo base Qwen2.5 es multilingue, no se especifica que idiomas conserva tras el fine-tune.
- Longitud de contexto no documentada: no se puede asumir la ventana de 32.768 tokens del base sin verificacion empirica.
- Riesgo de alucinacion: al ser un modelo de 0,5B, la tasa de errores factuales y de coherencia en tareas complejas es alta; no es adecuado para tareas que requieran precision factual sin verificacion.
- Sesgos: el dataset Human-Like-DPO-Dataset puede introducir sesgos de estilo y preferencia; no se documenta analisis de sesgos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base; el ajuste DPO podria degradar capacidades previas (catastrophic forgetting) sin datos que lo confirmen o descarten.
- Marco teorico no verificado: las referencias a Discrepancy Calculus y a los DOI asociados provienen del propio autor y no han sido validadas de forma independiente en la informacion disponible.
- Repositorio con pocos likes (1) y sin GGUF oficial: la adopcion es limitada y las opciones de cuantizacion dependen de conversiones de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Documento Structure Over Scale (DOI): https://doi.org/10.57967/hf/8165
- Documento Discrepancy Calculus (DOI): https://doi.org/10.57967/hf/8194
- Documento Three Teachers to Dual Cognition (DOI): https://doi.org/10.57967/hf/8184
- Repositorio Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Repositorio Structure-Over-Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Repositorio DualMind_Methodolgy: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
