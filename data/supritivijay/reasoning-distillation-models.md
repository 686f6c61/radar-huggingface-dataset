# SupritiVijay/reasoning-distillation-models

## Resumen

Reasoning Distilled Models es una coleccion de modelos de lenguaje pequenos obtenidos por destilacion supervisada (SFT) sobre trazas de razonamiento generadas por diez modelos profesor de gran tamano. La desarrolla la usuaria SupritiVijay y se publica en Hugging Face bajo licencia Apache 2.0. El objetivo no es desplegar un modelo unico de proposito general, sino proporcionar un banco experimental controlado para estudiar como se transfiere la "senal de linaje" (lineage signal) de un profesor a un alumno segun el dominio, el volumen de datos y la mezcla de profesores.

El repositorio agrupa 946,3 GB de checkpoints organizados por modelo base: Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct, Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct y Qwen2.5-Coder-1.5B-Instruct. Sobre cada base se entrena con trazas de cuatro dominios (matematicas, ciencia, if_chat y codigo) procedentes de profesores como DeepSeek-R1-Distill-Llama-70B, DeepSeek-R1-Distill-Qwen-32B, Qwen3-235B-A22B, QwQ-32B, gpt-oss-120b, gpt-oss-20b, EXAONE-4.0-32B, GLM-4.7-Flash, Olmo-3.1-32B-Think y DeepSeek-V3.2.

Su relevancia es metodologica: las variantes de cardinalidad (1,5k, 4,5k, 9k, 18k trazas) y las de mezcla de profesores (54k y 90k trazas) permiten aislar variables de forma limpia. Todos los modelos estan en ingles, con recetas de entrenamiento identicas salvo la variable estudiada, lo que facilita comparaciones reproducibles en investigacion sobre destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base: Qwen2.5 y Llama-3.2) |
| Parametros totales | 1B (Llama-3.2-1B), 1.5B (Qwen2.5-1.5B y Qwen2.5-Coder-1.5B), 3B (Qwen2.5-3B), 7B (Qwen2.5-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa max length de 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada checkpoint es un ajuste fino completo (no adaptadores) de un modelo base instruct mediante SFT. La receta es uniforme: 3 epocas, learning rate de 1e-4 con 10 % de warmup, longitud maxima de 32.768 tokens, precision bf16 y loss calculada solo sobre los tokens del asistente (completion-only loss). El entrenamiento se ejecuto en 8 GPU H100 con torchrun, usando DeepSpeed ZeRO-2 para los modelos de 1,5B y ZeRO-3 con offload a CPU para los de 7B.

Las trazas de los profesores se generaron con vLLM en modo thinking, manteniendo el razonamiento dentro de etiquetas think. Los conjuntos de datos abarcan cuatro dominios (math, science, if_chat y code), con aproximadamente 18.000 muestras por dominio y profesor en la configuracion estandar. El diseno experimental incluye dos ejes: la cardinalidad de datos (1,5k, 4,5k, 9k y 18k trazas de codigo) y la mezcla de profesores (54k trazas de 3 profesores y 90k de 5 profesores), lo que permite medir por separado el efecto del volumen de datos y el de la diversidad de linaje.

## Capacidades

- Generacion de texto y razonamiento paso a paso en los dominios de matematicas, ciencia e instrucciones generales (if_chat).
- Generacion de codigo, con variantes especificas entrenadas sobre trazas de codigo de cada profesor.
- Razonamiento explicito: los modelos aprenden a producir cadenas de razonamiento delimitadas por etiquetas think, heredadas de las trazas de los profesores.
- Capacidades multilingues limitadas al ingles, segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el formato de trazas de razonamiento es compatible con ese uso, pero no se documenta.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Investigacion sobre destilacion: comparar los checkpoints de 1,5k, 4,5k, 9k y 18k trazas de codigo para medir como escala la transferencia de conocimiento con el volumen de datos, manteniendo fija la base y el dominio.
- Estudio de linaje de modelos: entrenar o evaluar clasificadores que detecten que profesor genero una traza, usando los pares alumno-profesor como conjunto etiquetado controlado.
- Analisis de mezcla de profesores: utilizar los modelos mixed_parent de 54k (3 profesores) y 90k (5 profesores) para estudiar si la diversidad de profesores diluye o refuerza la senal de cada linaje.
- Evaluacion de bases especializadas frente a generales: comparar Qwen2.5-1.5B-Instruct con Qwen2.5-Coder-1.5B-Instruct bajo la misma receta de 18k trazas de codigo y aislar el efecto del preentrenamiento en codigo.
- Generacion de codigo en entornos con recursos limitados: los modelos de 1B y 1,5B caben en GPU de consumo y pueden servir para autocompletado o generacion de scripts en prototipos, aceptando la perdida de calidad frente a modelos mayores.
- Razonamiento matematico y cientifico de baja latencia: las variantes math y science de 1,5B permiten experimentar con cadenas de razonamiento en tareas acotadas donde el coste por inferencia es critico.
- Docencia y experimentacion reproducible: la receta publicada (epocas, learning rate, warmup, max length, hardware) permite replicar el pipeline con presupuesto modesto en 8 H100 o equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los modelos de 1B, 3 GB para los de 1,5B, 6 GB para los de 3B y 14-15 GB para los de 7B (pesos mas overhead de KV cache).
- En cuantizacion de 8 bits, los modelos de 1B y 1,5B quedan por debajo de 2 GB; los de 7B, en torno a 8 GB. En 4 bits, los de 7B caben en unos 4-5 GB. Estos valores son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: los modelos de 1B, 1,5B y 3B caben en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090. Los de 7B requieren al menos 16 GB en bf16 (RTX 4080/4090, A10, L4) o cuantizacion para tarjetas de 8-12 GB. Para entrenamiento, la receta original uso 8 H100.
- Opciones de despliegue: al ser pesos safetensors de arquitecturas estandar (Qwen2.5 y Llama-3.2), son compatibles con vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama y transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Reasoning Distilled Models (Qwen2.5-1.5B) | 1,5B | no disponible (entrenado a 32.768) | Apache 2.0 | Hugging Face | Destilado de 10 profesores, 4 dominios |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face | Base general sin destilacion de razonamiento |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face | Base especializada en codigo; incluida en el repositorio como punto de comparacion |
| Llama-3.2-1B-Instruct | 1B | 128.000 tokens (modelo base) | Llama 3.2 Community License | Hugging Face | Base general; en el repositorio solo con variantes de codigo y mixtas |

La comparacion de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la model card declara exclusivamente el idioma en, sin datos sobre calidad en otros idiomas.
- Riesgo de alucinacion: al ser modelos de 1B a 7B destilados de profesores mucho mayores, pueden reproducir razonamientos plausibles pero incorrectos, especialmente en matematicas y ciencia.
- Sesgos: no se documenta ninguna evaluacion de sesgos; los sesgos de los profesores (DeepSeek, Qwen, GPT-OSS, GLM, Olmo, EXAONE) pueden propagarse a los alumnos.
- Contexto efectivo incierto: aunque el entrenamiento usa secuencias de hasta 32.768 tokens, la model card no declara la ventana de contexto final de cada checkpoint; conviene validarla antes de usos con contexto largo.
- Trazas con etiquetas think: los modelos pueden generar etiquetas think en las respuestas; los pipelines de produccion deben filtrarlas o parsearlas explicitamente.
- Licencia Apache 2.0 en el repositorio, pero los modelos base (Llama-3.2) arrastran su propia licencia comunitaria, lo que puede imponer restricciones adicionales a las variantes Llama.
- Orientacion a investigacion: el repositorio esta disenado como banco experimental (multiples checkpoints por variable), no como un unico modelo listo para produccion; no hay pipeline declarado ni evaluaciones publicadas.
- Sin datos de benchmarks: no es posible estimar la calidad absoluta ni comparar con alternativas sin evaluar los checkpoints.
- Repositorio de 946,3 GB: la descarga completa es costosa; conviene seleccionar solo los subdirectorios necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SupritiVijay/reasoning-distillation-models
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Profesor DeepSeek-R1-Distill-Llama-70B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Profesor DeepSeek-R1-Distill-Qwen-32B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Profesor EXAONE-4.0-32B: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-32B
- Profesor GLM-4.7-Flash: https://huggingface.co/zai-org/GLM-4.7-Flash
- Profesor gpt-oss-120b: https://huggingface.co/openai/gpt-oss-120b
- Profesor gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Profesor Olmo-3.1-32B-Think: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Profesor Qwen3-235B-A22B: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Profesor QwQ-32B: https://huggingface.co/Qwen/QwQ-32B
