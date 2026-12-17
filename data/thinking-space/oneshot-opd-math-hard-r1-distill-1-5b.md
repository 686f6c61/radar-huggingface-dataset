# Thinking-Space/OneShot-OPD-Math-Hard-R1-Distill-1.5B

## Resumen

OneShot-OPD-Math-Hard-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros (aproximadamente 1,78 B) obtenido por destilacion on-policy (On-Policy Distillation, OPD) sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B, que a su vez deriva de la familia Qwen2. Lo desarrolla el grupo Thinking-Space y se publica bajo licencia MIT en Hugging Face.

El planteamiento del modelo es inusual: en lugar de entrenar con un corpus amplio de destilacion, se realiza un unico paso de destilacion on-policy usando un solo prompt dificil (`t56`) extraido del dataset DAPO-Math-17k, con el modelo JustRL-DeepSeek-1.5B actuando como profesor. El objetivo es demostrar que un ejemplo de entrenamiento bien elegido puede transferir capacidades de razonamiento matematico de forma medible en un modelo pequeno, reduciendo el coste computacional frente a pipelines de destilacion convencionales.

Es relevante ahora porque propone una metodologia de destilacion de bajo coste para modelos de razonamiento en el rango de 1-2 B de parametros, un tamano que puede desplegarse en GPU de consumo y en entornos con VRAM limitada. El modelo esta orientado a matematicas y razonamiento paso a paso en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (etiqueta `qwen2` en el Hub), fine-tune de DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 (aproximadamente 1,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; durante el entrenamiento se usaron 1.024 tokens de prompt y 7.168 de respuesta como maximos |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estandar de transformers (por ejemplo, 8 bits y 4 bits via bitsandbytes) al ser safetensors de transformers |
| Idiomas soportados | Ingles (`en` declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de DeepSeek-R1-Distill-Qwen-1.5B, es decir, un transformer denso de la familia Qwen2 con 1,777 millones de parametros. No se introduce ningun cambio arquitectonico: el trabajo se centra exclusivamente en el procedimiento de destilacion.

El entrenamiento consiste en una destilacion on-policy (OPD, en la variante de sampled-token) en la que el estudiante es DeepSeek-R1-Distill-Qwen-1.5B y el profesor es JustRL-DeepSeek-1.5B. Se utiliza un unico prompt dificil identificado como `t56`, extraido de DAPO-Math-17k y exportado en el paso 300. La configuracion reportada es de 300 pasos, 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y longitudes maximas de 1.024 tokens para el prompt y 7.168 para la respuesta. El articulo asociado es "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172).

La innovacion tecnica destacable es metodologica: demostrar que la destilacion on-policy con un unico ejemplo de entrenamiento puede mejorar de forma sustancial el rendimiento en benchmarks de matematicas respecto al estudiante base, acercandolo al profesor sin necesidad de un dataset de destilacion grande.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico paso a paso, con salida de la respuesta final en formato `\boxed{}` segun el ejemplo de uso de la model card.
- Resolucion de problemas de competicion matematica (MATH-500, AMC, AIME segun la evaluacion publicada).
- Razonamiento de tipo "thinking" heredado de la familia DeepSeek-R1; la model card no detalla el formato exacto de las etiquetas think, pero el modelo base las utiliza.
- Generacion con muestreo configurable (temperatura 0,6 y top-p 0,95 en el ejemplo oficial).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el razonamiento paso a paso en matematicas esta cubierto.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision y audio: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de competicion en entornos educativos: el modelo puede recibir enunciados de algebra, calculo o combinatoria y generar una solucion razonada paso a paso con la respuesta final en `\boxed{}`, aprovechando su entrenamiento especifico en problemas duros de DAPO-Math-17k.
- Tutoria automatica de matematicas en ingles: integrado en una interfaz conversacional mediante la plantilla de chat, puede explicar la resolucion de ejercicios a estudiantes, con la ventaja de que su tamano de 1,78 B permite ejecutarlo en hardware modesto.
- Generacion de soluciones de referencia para bancos de problemas: util para crear borradores de soluciones que luego se revisan, dado su rendimiento en MATH-500 (88,35) y AMC 2023 (85,31).
- Evaluacion de pipelines de destilacion: el modelo sirve como caso de estudio reproducible para investigar OPD con un solo ejemplo, comparando su comportamiento frente al estudiante base y al profesor.
- Despliegue en GPU de consumo para prototipos de razonamiento: al ser un modelo denso de 1,78 B en safetensors (3,6 GB de repo), puede cargarse en tarjetas como RTX 4090 o incluso GPUs con 8-12 GB de VRAM usando cuantizacion de 8 o 4 bits.
- Filtrado y clasificacion de problemas matematicos: puede usarse para generar cadenas de razonamiento que permitan etiquetar la dificultad o verificar soluciones candidatas en un pipeline de datos.
- Investigacion academica sobre razonamiento en modelos pequenos: referencia para experimentos que comparen tecnicas de destilacion con presupuestos de entrenamiento minimos.

## Benchmarks y rendimiento

| Benchmark | Estudiante base (DeepSeek-R1-Distill-Qwen-1.5B) | OneShot-OPD-Math-Hard-R1-Distill-1.5B | Profesor (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83,93 | 88,35 | 91,47 |
| AMC 2023 | 70,31 | 85,31 | 88,43 |
| AIME 2025 | 22,92 | 27,08 | 38,33 |
| Media | 59,05 | 66,91 | 72,74 |

Los datos provienen de la tabla de evaluacion de la model card. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 3,5-4 GB solo para pesos, mas memoria para el contexto; con 8 GB de VRAM es viable con contexto moderado.
- Cuantizacion de 8 bits: aproximadamente 1,8-2 GB de pesos, cabe en GPUs de 6-8 GB.
- Cuantizacion de 4 bits: aproximadamente 1-1,2 GB de pesos, cabe en GPUs de consumo con 4-6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo e inferencia en consumer; GPUs de 8 GB como RTX 3060 Ti o RTX 4060 son suficientes en cuantizacion.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` en el Hub), y en principio llama.cpp, Ollama o vLLM si se convierten los pesos a GGUF o se sirve el checkpoint safetensors; no se documenta en la model card una receta especifica para estas herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ejemplo oficial sugiere `max_new_tokens=16384`, lo que implica respuestas largas y coste de generacion proporcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| OneShot-OPD-Math-Hard-R1-Distill-1.5B | 1,78 B | No disponible | 88,35 | 85,31 | 27,08 | MIT | Hugging Face (Thinking-Space) |
| DeepSeek-R1-Distill-Qwen-1.5B (estudiante base) | 1,78 B | No disponible | 83,93 | 70,31 | 22,92 | MIT (segun el modelo base) | Hugging Face (deepseek-ai) |
| JustRL-DeepSeek-1.5B (profesor) | 1,5 B (segun nombre) | No disponible | 91,47 | 88,43 | 38,33 | No disponible | Hugging Face (hbx) |

La comparativa se limita a los tres modelos implicados en el pipeline de destilacion, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Entrenado con un unico prompt (`t56`) de DAPO-Math-17k: el modelo puede estar sobreajustado a ese tipo de problema y no generalizar a dominios ajenos a las matematicas.
- Idioma limitado al ingles segun los metadatos; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion en razonamientos largos: al ser un modelo de 1,78 B, la coherencia de cadenas de razonamiento muy extensas (hasta 7.168 tokens de respuesta en entrenamiento) puede degradarse.
- La model card no documenta sesgos conocidos, datos de preentrenamiento ni evaluaciones de seguridad.
- El contexto maximo no se especifica de forma explicita; el uso de `max_new_tokens=16384` en el ejemplo oficial sugiere respuestas muy largas, lo que incrementa el coste de inferencia y el riesgo de divagacion.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del modelo base DeepSeek-R1-Distill-Qwen-1.5B, ya que la licencia del derivado no anula las obligaciones heredadas del modelo original.
- El modelo esta orientado a investigacion en destilacion; no se han publicado evaluaciones de robustez, toxicidad ni comportamiento en produccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Hard-R1-Distill-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Articulo (arXiv): https://arxiv.org/abs/2609.04172
- PDF del articulo: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.04172
- Coleccion de modelos: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Anuncio en X/Twitter: https://x.com/HBX_hbx/status/2095716853196747175
