# ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s125

## Resumen

`ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s125` es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicado por el usuario ronke21 en Hugging Face. El identificador sugiere un experimento de aprendizaje continuo con regularizacion tipo RLCL (Replay-based Learning with Contrastive/LoRA Constraints, segun la nomenclatura habitual en este tipo de trabajos) orientado al idioma igbo, con un paso o escala de entrenamiento denotado como `s125`, y con los adaptadores LoRA ya fusionados en los pesos finales (`lora-merged`).

El modelo conserva la arquitectura Qwen2 de 7.615.616.512 parametros y el pipeline de generacion de texto conversacional del modelo base. Su interes practico radica en que ejemplifica el patron de adaptacion linguistica de un LLM generalista a un idioma de bajos recursos (igbo, hablado principalmente en Nigeria) mediante tecnicas de mitigacion del olvido catastrofico, un problema central en el ajuste continuo de modelos de lenguaje.

No obstante, la ficha publica en el Hub es minima: no declara licencia, no lista idiomas soportados ni incluye resultados de evaluacion. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que limita su uso directo en produccion sin revision previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (modelo base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles declarados; por el identificador, orientado a igbo ademas de los idiomas del modelo base |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 15.2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.6 mil millones de parametros con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, entrenado originalmente por Alibaba Qwen con un pipeline que incluye preentrenamiento masivo, ajuste supervisado y optimizacion por preferencias. Sobre esa base, ronke21 aplica un ajuste fino con LoRA que posteriormente fusiona en los pesos (`lora-merged`), lo que explica que el repositorio contenga pesos completos en safetensors en lugar de adaptadores separados.

Los tags `rlcl` y `forgetting` apuntan a una metodologia de aprendizaje continuo disenada para reducir el olvido catastrofico al introducir un nuevo idioma (igbo) en el modelo. El sufijo `s125` probablemente identifica una configuracion experimental concreta (semilla, paso o escala de regularizacion), pero no se documenta en la informacion disponible. No se publican detalles sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se especifica si se empleo decodificacion especulativa, atencion lineal u otras innovaciones.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste instructivo de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media, con soporte del modo de pensamiento del modelo base.
- Generacion de codigo en lenguajes habituales (Python, JavaScript, C++, etc.), segun las capacidades del modelo base.
- Matematicas y calculo simbolico basico, limitado por el tamano de 7B.
- Soporte de tool calling y function calling, heredado del formato instruct de Qwen2.5.
- Capacidad de agentes y razonamiento multi-paso, sujeta a la ventana de contexto efectiva.
- Capacidades multilingues del modelo base (chino, ingles y otros idiomas), presumiblemente reforzadas en igbo por el ajuste, aunque no se documenta el alcance.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Procesamiento de texto en igbo para investigacion linguistica: el modelo puede emplearse para generar, completar o normalizar textos en igbo en corpus de bajos recursos, aprovechando el ajuste especifico y comparando su salida con el modelo base para medir la retencion de conocimiento.
- Evaluacion academica de tecnicas anti-olvido: sirve como objeto de estudio para reproducir experimentos de aprendizaje continuo con RLCL, midiendo la degradacion en tareas generales (MMLU, GSM8K) frente a la mejora en igbo.
- Asistentes conversacionales locales para comunidades igbo-parlantes: el modelo puede gestionar dialogos multi-turno en igbo con un despliegue en GPU de consumo, siempre que se acepte la licencia y se valide la calidad real de las respuestas.
- Traduccion asistida igbo-ingles en pipelines de preprocesamiento: integrado via API de transformers o TGI, puede servir como primer paso de traduccion automatica en flujos de datos multilingues.
- Generacion de codigo en entornos de desarrollo con requisitos de privacidad: al ser un modelo de 7B desplegable en local, encaja en escenarios donde no se puede enviar codigo a APIs externas, manteniendo las capacidades de tool calling del base.
- Prototipado de agentes con function calling: el soporte de llamadas a herramientas permite construir agentes que consulten APIs o bases de datos en flujos de razonamiento multi-paso, con la ventaja de un coste de inferencia bajo.
- Fine-tuning posterior como punto de partida: al estar los LoRA fusionados, el modelo puede servir de inicializacion para nuevos ajustes en otros idiomas de bajos recursos, reutilizando la receta RLCL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB, suficiente para una A100 40GB, H100, L40S o RTX 4090 (24 GB) con margen limitado para el contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB, cabe en RTX 4080, RTX 3090 o RTX 4070 Ti.
- VRAM estimada en cuantizacion de 4 bits (si se genera con herramientas externas, ya que el repo no publica GGUF): aproximadamente 5-6 GB, compatible con RTX 3060 12GB, RTX 4060 Ti 16GB y GPUs Apple Silicon con 16 GB unificados.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con la API de Hugging Face; vLLM, llama.cpp y Ollama son viables tecnicamente pero requieren conversion previa a los formatos correspondientes, no incluidos en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s125 | 7,6B | No disponible | No disponible | Gated | Ajuste en igbo con RLCL, LoRA fusionado |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | Apache 2.0 (segun el modelo base) | Publico | Modelo base sin ajuste en igbo |
| Meta Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | Gated | Alternativa generalista, sin especializacion en igbo |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 tokens | Apache 2.0 | Publico | Contexto menor, sin soporte especifico de igbo |

La comparativa se limita a modelos de tamano equivalente; no se dispone de datos de rendimiento del modelo ajustado que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- La ficha del Hub no declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face, y no se garantiza disponibilidad continua del repositorio.
- No se publican evaluaciones de calidad en igbo ni de retencion en tareas generales, por lo que el efecto real del ajuste sobre el olvido catastrofico es desconocido.
- El ajuste en un idioma de bajos recursos puede degradar el rendimiento en tareas de razonamiento, codigo y matematicas respecto al modelo base; se recomienda validar con benchmarks propios.
- Riesgo de alucinacion inherente a los modelos de 7B, potencialmente mayor en igbo por la escasez de datos de entrenamiento de alta calidad.
- El sufijo `s125` no esta documentado, lo que dificulta la reproducibilidad del experimento.
- No se incluyen variantes cuantizadas en el repositorio; la conversion a GGUF o AWQ corre a cargo del usuario y puede introducir perdida adicional de calidad.
- El contexto efectivo del ajuste no esta confirmado; si se reduce respecto al modelo base, los casos de uso con documentos largos pueden verse afectados.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
