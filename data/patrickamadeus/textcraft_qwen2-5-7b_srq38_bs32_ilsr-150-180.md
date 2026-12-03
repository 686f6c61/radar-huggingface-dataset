# patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.150.180

## Resumen

`textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.150.180` es un ajuste fino completo (full fine-tune) del modelo `Qwen/Qwen2.5-7B-Instruct` orientado a actuar como agente en el entorno TextCraft, un benchmark de planificacion y crafteo basado en texto. Lo publica el usuario patrickamadeus en Hugging Face bajo licencia Apache 2.0 y forma parte de una linea de experimentos sobre "early experience", la metodologia descrita por Zhang et al. en el articulo arXiv 2510.08558, que combina trayectorias expertas con datos de auto-reflexion generados a partir de resultados reales del modelo base.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros en formato safetensors y un repositorio de 15,2 GB. El ajuste se realizo con LlamaFactory en precision bf16, con checkpointing de gradientes y DeepSpeed ZeRO-3 sobre 4 GPU A100 de 40 GB, con un tamano de lote de 32 filas por actualizacion y una longitud maxima de 4096 tokens.

La relevancia de esta publicacion es acotada y muy especifica: no es un modelo de proposito general, sino un checkpoint intermedio (actualizacion 150 de 180) de un experimento de investigacion sobre aprendizaje de agentes. Su interes esta en el pipeline de datos (2.992 pasos expertos mas 2.752 filas de reflexion generadas por Qwen3.8-27B) y en el resultado reportado de 48,8% de tasa de exito en 170 objetivos de test reservados de TextCraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens de longitud maxima durante el entrenamiento; la ventana nativa de Qwen2.5-7B-Instruct no se detalla en la informacion disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos safetensors en bf16) |
| Idiomas soportados | no disponibles (el ajuste se centra en tareas de agente en ingles dentro de TextCraft) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-7B-Instruct original: un transformer denso con atencion por rotacion posicional (RoPE), normalizacion RMSNorm y capas de atencion con proyecciones QKV sesgadas, tal como corresponde a la familia Qwen2.5. El ajuste fino es completo (todos los parametros), no LoRA ni adaptadores, en bf16 con checkpointing de gradientes y DeepSpeed ZeRO-3 en modo data parallel sobre 4 A100 de 40 GB. Se uso el optimizador paged AdamW de 8 bits con tasa de aprendizaje 5e-06, schedule coseno con 3% de warmup y semilla 0. El lote es de 32 filas por actualizacion (8 por GPU) y la longitud maxima de secuencia es de 4096 tokens. La perdida se calcula sobre cada turno del asistente, de modo que en las filas multiturno cada respuesta es un objetivo.

El dataset combina dos fuentes. Por un lado, 2.992 pasos expertos liberados del conjunto `osunlp/early-experience` (carpeta `textcraft/`), derivados de 374 trayectorias expertas de AgentTraj-L de AgentGym, con una fila de entrenamiento por paso. Por otro, 2.752 filas de reflexion escritas por Qwen3.8-27B (con etiquetas think desactivadas) a partir de resultados reales de acciones alternativas propuestas por el modelo base y ejecutadas en el entorno. Cada reflexion se conservo solo si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la accion experta; se uso la primera valida y se descarto el estado si ninguna lo era. El total asciende a 5.744 filas, lo que corresponde a 0,84 epocas en el checkpoint publicado. El checkpoint liberado es la actualizacion 150 de una agenda de 180 y no incluye el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento en el dominio de TextCraft: el modelo esta especializado en descomponer objetivos de crafteo en pasos de recoleccion y combinacion de recursos dentro del entorno.
- Planificacion multi-paso: entrenado sobre trayectorias con hasta 20 rondas por episodio, con perdida en cada turno del asistente.
- Auto-reflexion: los datos de entrenamiento incluyen reflexiones sobre acciones alternativas ejecutadas, lo que refuerza la correccion de planes fallidos.
- Seguimiento de instrucciones heredado de Qwen2.5-7B-Instruct, incluyendo formato conversacional y plantillas de chat.
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada; el modelo hereda las capacidades del base, pero el ajuste no las refuerza explicitamente.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a trayectorias en ingles de TextCraft.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en este checkpoint.

## Casos de uso

- Investigacion en aprendizaje de agentes: servir como checkpoint de referencia para reproducir o comparar el metodo de early experience en TextCraft, ya que el autor documenta el pipeline de datos y las condiciones de entrenamiento con detalle.
- Evaluacion de tecnicas de auto-reflexion: el modelo permite medir el efecto de mezclar reflexiones generadas por un modelo mayor (Qwen3.8-27B) con trayectorias expertas en la tasa de exito de un agente de 7B.
- Generacion de datos sinteticos para agentes: usar el modelo para proponer acciones alternativas en estados del entorno y filtrar las que alcanzan el objetivo experto, replicando el pipeline descrito en la model card.
- Baseline en benchmarks de planificacion textual: comparar el 48,8% de exito con otros agentes sobre los 170 objetivos reservados de TextCraft.
- Estudio de sensibilidad a hiperparametros: al liberarse checkpoints cada 50 actualizaciones y el ultimo, se puede analizar la evolucion de la tasa de exito a lo largo del entrenamiento.
- Fine-tuning posterior en dominios de agente similares: partir de este checkpoint para tareas de planificacion con recursos y recetas, aprovechando que los pesos estan en safetensors y la licencia Apache 2.0 permite uso comercial.
- Analisis de robustez y alucinacion en entornos simulados: examinar como el modelo maneja estados no vistos y si inventa acciones no disponibles en el entorno.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft (170 objetivos reservados) | Tasa de exito | 48,8% | 1 episodio por objetivo, maximo 20 rondas, temperatura 0,4, top-p 1,0, checkpoint 150/180 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para secuencias de 4096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4,5 GB, aunque el repositorio no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40 GB u 80 GB para entrenamiento o inferencia por lotes; H100 para mayor throughput; RTX 4090 (24 GB) suficiente para inferencia en bf16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) o GPUs con 16 GB si se cuantiza a 8 bits, siempre que se genere una version GGUF a partir de los safetensors.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF; el repositorio solo incluye safetensors, por lo que la conversion es responsabilidad del usuario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TextCraft (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.150.180 | 7,6B | 4096 (entrenamiento) | 48,8% | Apache 2.0 | Hugging Face, 36 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints de la misma familia textcraft_Qwen2.5-7B | 7,6B | 4096 (entrenamiento) | no disponible | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos publicados de otros agentes comparables sobre los mismos 170 objetivos de TextCraft en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado es intermedio (actualizacion 150 de 180), no el modelo final de la agenda; el autor no garantiza que sea el mejor de la serie.
- No hay conjunto de validacion separado: la tasa de exito del 48,8% es optimista porque los checkpoints se seleccionan sobre el mismo test.
- El protocolo de evaluacion (temperatura 0,4, top-p 1,0, 20 rondas) no proviene del articulo original, que no incluye TextCraft, por lo que la comparacion con otros trabajos requiere cautela.
- Especializacion estrecha: el ajuste se limita a trayectorias en ingles de TextCraft y puede degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinacion en entornos: el modelo puede proponer acciones o recursos inexistentes, especialmente en estados no cubiertos por las 5.744 filas de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el base Qwen2.5-7B-Instruct, arrastra los sesgos de sus datos originales, no auditados en esta publicacion.
- Idiomas: no hay evidencia de rendimiento fuera del ingles en tareas de agente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion exige validacion propia.
- El estado del optimizador no se incluye, lo que impide reanudar el entrenamiento exactamente desde este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.150.180
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de early experience: https://huggingface.co/datasets/osunlp/early-experience
- Articulo de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno AgentGym / AgentTraj-L: https://github.com/WooooDyy/AgentGym
