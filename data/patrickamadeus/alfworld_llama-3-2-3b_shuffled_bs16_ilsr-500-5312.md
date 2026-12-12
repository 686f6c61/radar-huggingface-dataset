# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.500.5312

## Resumen

alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.500.5312 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre tareas del entorno ALFWorld (TextWorld, tareas domesticas). El modelo esta disenado para resolver tareas de agente embodied en texto: el agente recibe observaciones del entorno y debe emitir acciones validas para completar objetivos del tipo "coloca la taza en el microondas". No es un modelo de proposito general, sino un checkpoint intermedio de un entrenamiento de comportamiento de agente.

El checkpoint publicado corresponde al paso 500 de un schedule de 5.312 pasos (aproximadamente 0,19 epocas sobre 42.482 filas), entrenado con SFT en LlamaFactory con lr 1e-5, cosine schedule con 3% de warmup, bf16 y paged AdamW de 8 bits, longitud maxima de 4.096 tokens. Solo se publican los pesos, no el estado del optimizador.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3B parametros puede alcanzar un 82,8% de exito en el split seen de ALFWorld (128 episodios, 50 pasos, temperatura 0,4) mediante una receta de SFT que combina filas expertas de osunlp/early-experience con filas de reflexion generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base. Es un artefacto de investigacion para reproducir y estudiar recetas de entrenamiento de agentes, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 500 de 5.312 (snapshot intermedio) |
| Batch efectivo | 16 filas por paso |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Llama-3.2-3B-Instruct original: transformer decoder-only con atencion por grupos (GQA), RoPE y tokenizador Llama 3. El ajuste es completo (todos los pesos actualizados), no LoRA ni adaptadores. El entrenamiento se realizo con LlamaFactory en precision bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5 y schedule cosine con 3% de warmup por etapa, semilla 0.

La receta de datos es el elemento diferencial. La etapa 1 (ILSR) combina 21.335 filas expertas liberadas de osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.147 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y resultados reales, mezcladas (shuffled) entre estados y filtradas con el modelo base segun las referencias D-108, D-128 y D-148 de la model card. En total, 42.482 filas, lo que supone 0,19 epocas al paso 500. El checkpoint publicado es, por tanto, un snapshot a mitad del schedule y no el modelo final.

## Capacidades

- Ejecucion de tareas de agente en ALFWorld: interpretar observaciones textuales del entorno y emitir acciones validas (ir, coger, colocar, abrir, etc.).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos, segun la configuracion de evaluacion declarada.
- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad de reflexion aprendida de las filas de entrenamiento: el modelo ha visto trayectorias con reflexiones sobre alternativas y resultados reales.
- Soporte de tool calling / function calling: no disponible de forma especifica; hereda lo que ofrezca el modelo base, sin garantia en este checkpoint.
- Capacidades multilingues: no disponibles de forma declarada; el entrenamiento se ha realizado sobre un benchmark en ingles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en aprendizaje por imitacion para agentes: el checkpoint permite estudiar el efecto del paso 500 frente al modelo final y analizar la curva de aprendizaje en ALFWorld con la receta ILSR.
- Reproduccion de experimentos de SFT con LlamaFactory: sirve como punto de comparacion para validar recetas propias con el mismo dataset (osunlp/early-experience) y los mismos hiperparametros.
- Generacion de trayectorias sinteticas para ALFWorld: el modelo puede producir episodios de agente que se filtren y reutilicen como datos de entrenamiento de otros modelos.
- Evaluacion de agentes en entornos TextWorld: util como baseline de 3B parametros en pipelines de evaluacion tipo verl-agent con 128 episodios y 50 pasos.
- Estudio de destilacion de reflexiones: permite analizar como un modelo de 3B absorbe reflexiones generadas por un modelo mayor (Qwen3.8-27B-FP8) filtradas por el modelo base.
- Docencia y prototipado de agentes embodied en texto: su tamano (7,2 GB en bf16) permite ejecutarlo en una unica GPU consumer para experimentos docentes sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split seen, 128 episodios, 50 pasos, temperatura 0,4) | Tasa de exito | 82,8 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para inferencia comoda con contexto de 4.096 tokens.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits, alrededor de 2 GB, aunque el repo no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40 GB, H100 o L40S para evaluacion por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia individual en bf16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 12 GB o mas en bf16; en 8 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: vLLM o TGI para servir en bf16; llama.cpp u Ollama solo si se generan cuantizaciones GGUF a partir de los safetensors, ya que el repo no las incluye.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.500.5312 | 3,6B | 4.096 | 82,8 | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face, safetensors |
| Modelos de agente ALFWorld de referencia (p. ej. variantes de early-experience) | variable | variable | no disponible en la informacion proporcionada | variable | variable |

La comparativa con alternativas especificas de agente en ALFWorld no puede completarse con los datos disponibles; no se han publicado en la informacion proporcionada resultados comparables de otros checkpoints de la misma receta.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.312): su rendimiento puede no reflejar el del modelo al final del schedule.
- Entrenado exclusivamente para ALFWorld; fuera de ese dominio su comportamiento es el del Llama-3.2-3B-Instruct base, sin garantias adicionales.
- Riesgo de alucinacion de acciones no validas en el entorno: el modelo puede emitir comandos que el simulador rechace, lo que degrada la tasa de exito frente al 82,8% declarado en condiciones controladas.
- Sin datos declarados sobre sesgos; al heredar el modelo base, arrastra los sesgos de Llama 3.2.
- Idiomas: el entrenamiento es en ingles; el soporte multilingue no esta verificado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse la licencia de Llama 3.2 antes de cualquier despliegue en produccion.
- No se publican cuantizaciones ni versiones GGUF; el despliegue en hardware limitado requiere generarlas.
- El estado del optimizador no esta incluido, lo que impide reanudar el entrenamiento desde el paso 500 sin reconstruirlo.
- No es un modelo de proposito general: no debe emplearse como asistente conversacional ni como generador de codigo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.500.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- verl-agent (evaluacion ALFWorld): https://github.com/langfengQ/verl-agent
- ALFWorld (benchmark): https://alfworld.github.io/
