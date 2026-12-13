# noMushroom/samrpo-figure4_corrupted_length-saw_p0.3_s44

## Resumen

samrpo-figure4_corrupted_length-saw_p0.3_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de un experimento de aprendizaje por refuerzo sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo de proposito general, sino de un artefacto reproducible de un estudio sobre SA-MRPO (un esquema de optimizacion de politicas con multiples recompensas) aplicado a tareas de razonamiento matematico. El nombre del repositorio codifica las condiciones exactas del experimento: recompensa de longitud cuadratica corrupta con probabilidad 0,3, metodo SAW y semilla 44.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.397.103.616 parametros en float32 y una ventana de contexto heredada del base (hasta 32.768 tokens en la familia Qwen2.5, aunque el entrenamiento de este checkpoint se realizo con un limite de respuesta de 4.096 tokens). Su relevancia es fundamentalmente metodologica: permite reproducir la figura 4 del articulo asociado y comparar el comportamiento de la politica cuando la senal de recompensa de longitud esta corrupta.

Al estar orientado a experimentacion, no dispone de model card con datos de rendimiento, idiomas o benchmarks, y su licencia (Qwen Research License) restringe el uso comercial. Cualquier evaluacion practica debe hacerse contra el modelo base para aislar el efecto del entrenamiento por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, y el entrenamiento uso un limite de respuesta de 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; admite cuantizacion estandar via transformers/bitsandbytes o conversion a GGUF, no documentada por el autor) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5, sin confirmacion del autor) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y normalizacion RMSNorm, sin mecanismos MoE ni atencion lineal. Sobre esa base se aplico un ciclo de aprendizaje por refuerzo con multiples recompensas (multi-reward RL) bajo el metodo SAW, con una recompensa compuesta por correccion de la respuesta y una recompensa de longitud cuadratica definida en el intervalo (L_min, L_max) = (1000, 4000) tokens. En este checkpoint concreto, la recompensa de longitud se corrompe con probabilidad 0,3, lo que constituye la variable experimental de la figura 4.

El entrenamiento duro una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de respuesta de 4.096 tokens. La semilla utilizada fue 44. El repositorio contiene la politica final en float32 y se acompana de un release de codigo con el fichero de configuracion `samrpo/configs/figure4_corrupted_length.yaml` y un modulo de evaluacion (`python -m samrpo.evaluate`). No se documentan tecnicas adicionales como decodificacion especulativa, RLHF con preferencias humanas ni DPO.

## Capacidades

- Generacion de texto conversacional y de razonamiento, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico y resolucion de problemas de varios pasos, reforzado durante el entrenamiento sobre DeepScaleR-Preview.
- Generacion de codigo basica, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del base (no revalidado tras el RL).
- Capacidad de seguir instrucciones en formato chat (plantilla de Qwen2.5).
- Control de longitud de respuesta influido por la recompensa de longitud del entrenamiento (comportamiento objeto de estudio, no una funcionalidad de producto).
- Capacidades multilingues: no documentadas especificamente para este checkpoint.

## Casos de uso

- Reproduccion de experimentos de RL con multiples recompensas: sirve para replicar la figura 4 del estudio SA-MRPO y verificar el efecto de corromper la recompensa de longitud con probabilidad 0,3.
- Investigacion sobre reward hacking y robustez de senales de recompensa: permite analizar como una politica de 3B parametros degrada o mantiene la correccion matematica cuando la recompensa de longitud es ruidosa.
- Baseline en estudios de control de longitud de respuesta: util para comparar tecnicas de calibracion de longitud (L_min, L_max) frente a otros checkpoints del mismo release.
- Evaluacion de metodologias de RLHF/RL sin preferencias humanas: el checkpoint se puede usar como referencia en pipelines de evaluacion automatizada con verificación de respuestas matematicas.
- Docencia y formacion en aprendizaje por refuerzo: su tamano (3,4B parametros) y su publicacion en float32 permiten inspeccionar pesos y trayectorias de entrenamiento en entornos academicos.
- Pruebas de infraestructura de evaluacion: el comando `python -m samrpo.evaluate` y la configuracion YAML facilitan validar pipelines de evaluacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos, mas KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- VRAM estimada en bfloat16: alrededor de 7 GB para pesos; en cuantizacion de 8 bits, unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion en float32 sin cuantizar; RTX 4090 (24 GB) para float32 con margen ajustado o bfloat16; RTX 3090, RTX 4080 y GPUs con 16 GB o mas para bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bfloat16 o cuantizado; en GPUs de 8-12 GB solo con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no documentada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-saw_p0.3_s44 | 3,4B | no disponible (base: 32.768 tokens) | RL multi-reward (SA-MRPO/SAW) sobre DeepScaleR-Preview | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | SFT + preferencias del base | qwen-research | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 4.096 tokens | Especializado en matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,8B | 32.768 tokens | Destilacion de razonamiento | MIT | Hugging Face |

La comparacion con el base es la mas relevante: este checkpoint anade el efecto del RL con recompensa de longitud corrupta, pero no se han publicado metricas que cuantifiquen la diferencia.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluacion publica: no hay benchmarks, evaluaciones de seguridad ni datos de idiomas en la model card.
- Riesgo de alucinacion y de reasoning espurio: el entrenamiento con recompensa de longitud corrupta puede favorecer respuestas largas o mal calibradas; es precisamente el fenomeno que estudia el experimento.
- Sesgos: heredados del corpus de Qwen2.5 y de DeepScaleR-Preview, sin auditoria especifica para este checkpoint.
- Contexto: aunque el base soporta ventanas largas, el entrenamiento limita la respuesta a 4.096 tokens; no se garantiza buen comportamiento mas alla de ese regimen.
- Licencia Qwen Research License: restringe el uso comercial; es imprescindible revisar los terminos del base antes de cualquier despliegue.
- Reproducibilidad: depende de la semilla 44, de la configuracion YAML y del release de codigo; pequenas variaciones en el pipeline pueden alterar los resultados.
- No apto para produccion: sin garantias de calidad, sin version cuantizada oficial y con cero descargas e interacciones en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-saw_p0.3_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: DeepScaleR-Preview (referenciado en la model card, sin enlace directo)
- Codigo del experimento: release `samrpo` con configuracion `samrpo/configs/figure4_corrupted_length.yaml` (sin URL publica en la informacion disponible)
