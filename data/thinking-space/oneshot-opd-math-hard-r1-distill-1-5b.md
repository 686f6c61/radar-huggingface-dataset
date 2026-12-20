# Thinking-Space/OneShot-OPD-Math-Hard-R1-Distill-1.5B

## Resumen

OneShot-OPD-Math-Hard-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el grupo Thinking-Space. Se trata de un ajuste fino obtenido mediante destilacion on-policy (OPD) en un unico paso, usando como profesor el modelo JustRL-DeepSeek-1.5B y un unico prompt dificil (`t56`) extraido del dataset DAPO-Math-17k.

El modelo esta especializado en razonamiento matematico y resuelve problemas de competicion (MATH-500, AMC, AIME) mediante cadenas de razonamiento extensas. Su relevancia radica en que demuestra que la destilacion on-policy puede producir mejoras sustanciales en un estudiante de 1.5B con tan solo un ejemplo de entrenamiento, lo que reduce drasticamente el coste computacional frente a pipelines de destilacion tradicionales.

La arquitectura subyacente es Qwen2 (transformer decoder-only) heredada del modelo base, con licencia MIT y pesos en formato safetensors, lo que facilita su uso comercial y su despliegue en entornos de investigacion y produccion ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; el entrenamiento usa max prompt 1.024 y max response 7.168 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en fp/bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parametros. Sobre esa base se aplica destilacion on-policy (sampled-token) usando como profesor JustRL-DeepSeek-1.5B. El entrenamiento emplea un unico prompt dificil (`t56`) del dataset DAPO-Math-17k, exportado en el paso 300, con 300 pasos de optimizacion, 64 rollouts por paso, tasa de aprendizaje 1e-6 con AdamW y limites de 1.024 tokens de prompt y 7.168 tokens de respuesta.

La innovacion clave es el metodo One-Shot OPD: en lugar de requerir un dataset amplio de destilacion, un solo ejemplo dificil con rollouts on-policy basta para transferir capacidades de razonamiento matematico del profesor al estudiante. El modelo conserva el modo de razonamiento del linaje DeepSeek-R1, con etiquetas think para separar el razonamiento interno de la respuesta final.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con cadenas de pensamiento extensas.
- Resolucion de problemas de competicion matematica (MATH-500, AMC, AIME).
- Modo de razonamiento con etiquetas think, heredado de la familia DeepSeek-R1.
- Formato de respuesta con `\boxed{}` para extraer la respuesta final.
- Soporte de chat multi-turno mediante `apply_chat_template`.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas paso a paso y explicar el razonamiento, adecuado para plataformas educativas que necesitan cadenas de pensamiento detalladas en problemas de algebra y calculo.
- Generacion de soluciones para olimpiadas y competiciones: su rendimiento en AMC 2023 (85,31) y MATH-500 (88,35) lo hace util para generar borradores de soluciones que un humano revisa.
- Investigacion en destilacion on-policy: sirve como caso de estudio reproducible para validar que un unico ejemplo dificil puede transferir capacidades de razonamiento, con hiperparametros y datos publicados.
- Pipeline de evaluacion de modelos matematicos: al ser ligero (1,78B) y con licencia MIT, puede desplegarse como baseline en harnesses de evaluacion de razonamiento.
- Generacion de datos sinteticos de razonamiento: el modelo puede producir trazas de razonamiento matematico para aumentar datasets de entrenamiento de modelos mayores.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en una unica GPU consumer para prototipos de asistencia matematica en local.
- Fine-tuning posterior: al estar bajo licencia MIT y en safetensors, puede servir como punto de partida para ajustes especificos en dominios matematicos concretos.

## Benchmarks y rendimiento

| Benchmark | Student Base (DeepSeek-R1-Distill-Qwen-1.5B) | OneShot-OPD-Math-Hard-R1-Distill-1.5B | Teacher (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83,93 | 88,35 | 91,47 |
| AMC 2023 | 70,31 | 85,31 | 88,43 |
| AIME 2025 | 22,92 | 27,08 | 38,33 |
| Promedio | 59,05 | 66,92 | 72,74 |

Las cifras proceden de la model card del autor. El modelo supera al estudiante base en los tres benchmarks y se acerca al profesor, con la mayor ganancia en AMC 2023 (+15 puntos).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,6 GB de pesos mas overhead de activaciones y KV cache; en la practica se recomienda al menos 6-8 GB para contextos largos.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 2 GB de pesos; con 4 bits, aproximadamente 1-1,5 GB (no se publican checkpoints cuantizados oficiales).
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4, A100 y H100 para mayor throughput; tambien cabe en GPUs consumer de 8 GB o superiores en cuantizacion.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en 8 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM no se documentan oficialmente pero son compatibles al ser arquitectura Qwen2 en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La generacion recomendada usa `max_new_tokens=16384`, `temperature=0.6`, `top_p=0.95` y muestreo activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia |
|---|---:|---|---:|---:|---:|---|
| OneShot-OPD-Math-Hard-R1-Distill-1.5B | 1,78B | No disponible (entrenamiento hasta 8.192 tokens) | 88,35 | 85,31 | 27,08 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | 32.768 tokens (segun model card del base) | 83,93 | 70,31 | 22,92 | MIT |
| JustRL-DeepSeek-1.5B (profesor) | ~1,5-1,8B | No disponible | 91,47 | 88,43 | 38,33 | No disponible |

El modelo se situa entre el estudiante base y el profesor en los tres benchmarks, con una mejora media de casi 8 puntos respecto al base. Frente a alternativas de mayor tamano (7B o superiores) no se aportan datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con un unico prompt (`t56`); el riesgo de sobreajuste a ese ejemplo y de generalizacion limitada a otros dominios matematicos es alto.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion en problemas fuera de la distribucion de entrenamiento, especialmente en matematicas no escolares o de nivel superior.
- El modo de razonamiento con etiquetas think puede generar respuestas muy largas (hasta 7.168 tokens), lo que incrementa coste y latencia.
- No se documentan capacidades de tool calling ni de agente; no es adecuado para flujos que requieran llamadas a funciones.
- Licencia MIT: permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que conviene revisar.
- No hay checkpoints cuantizados oficiales publicados; las cuantizaciones deben generarse manualmente.
- El modelo es una destilacion de investigacion (186 descargas, 0 likes en el momento de la consulta); no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Hard-R1-Distill-1.5B
- Paper: https://arxiv.org/abs/2609.04172
- PDF del paper: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- HF Paper page: https://huggingface.co/papers/2609.04172
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
