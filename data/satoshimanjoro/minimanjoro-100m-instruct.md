# SatoshiManjoro/MiniManjoro-100M-Instruct

## Resumen

MiniManjoro-100M-Instruct es un modelo de lenguaje causal compacto de aproximadamente 100 millones de parametros desarrollado por SatoshiManjoro, construido sobre la arquitectura recurrente RWKV-7 (codenombre "Goose", variante x070). Esta disenado para generar texto coherente en ruso, con enfasis en jerga de internet contemporanea, dialogos informales, humor y contexto tecnico. A pesar del sufijo "Instruct" en el identificador, la model card describe la version como un modelo base preentrenado que requiere ajuste por instrucciones (SFT) para uso conversacional pleno.

La arquitectura RWKV-7 combina la eficiencia de inferencia de los modelos recurrentes (estado de tamano constante, coste O(1) por token) con mecanismos de mezcla de tokens y canales comparables a los de un transformer. El modelo tiene 12 capas, dimension oculta de 768, 12 cabezas de 64 dimensiones y un vocabulario de 16 384 tokens con tokenizador Byte-Level BPE propio. Se entreno desde cero sobre el corpus ruso OWLv1Set (aproximadamente 1,57 mil millones de tokens efectivos) en 2x NVIDIA Tesla T4 de 16 GB.

Su relevancia radica en ser un ejemplo de SLM (Small Language Model) ruso entrenado con recursos muy limitados (dos T4) y una arquitectura no-transformer, lo que lo hace interesante para investigacion sobre eficiencia, modelos recurrentes modernos y generacion de texto en ruso con huella de VRAM minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (x070), red recurrente lineal con mezcla de tokens y canales |
| Parametros totales | 103 004 160 (segun metadatos del Hub); la model card indica ~98-102M con weight tying |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento; teoricamente ilimitada en inferencia por estado recurrente O(1) |
| Tipos de cuantizacion | no disponible de forma explicita; el autor menciona FP16 en entrenamiento e inferencia y conversion a GGUF como opcion |
| Idiomas soportados | Ruso (con soporte basico de latin/terminologia IT) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el Hub; la model card menciona tambien checkpoint PyTorch `.pt` y posible conversion a GGUF |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Dimension oculta (C) | 768 |
| Numero de capas (L) | 12 |
| Head size | 64 (12 cabezas) |
| Vocabulario | 16 384 tokens (Byte-Level BPE) |
| Weight tying | Si (embeddings de entrada y cabeza de salida compartidos) |
| Tokens especiales | `<|eos|>`, `<|pad|>` |
| Kernel CUDA | `rwkv7_clampw` adaptado para FP16 en sm_75 (Turing) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

MiniManjoro-100M emplea RWKV-7 en su variante x070, una red recurrente lineal que sustituye la atencion cuadratica por un mecanismo de estado recurrente con control dinamico. Cada bloque combina `RWKV_Tmix_x070` (mezcla temporal entre tokens) y `RWKV_CMix_x070` (mezcla de canales), con 12 capas y dimension oculta de 768. El vocabulario de 16 384 tokens con weight tying concentra aproximadamente el 88 % de los parametros en las capas de logica, segun la model card. El kernel CUDA `rwkv7_clampw` fue adaptado a FP16 para GPUs Turing (sm_75), lo que condiciona el entorno de ejecucion recomendado.

El preentrenamiento se realizo desde cero sobre el corpus OWLv1Set, con una mezcla aproximada de: 25-30 % IT, ciencia y articulos largos (Habr, Pikabu); 22-25 % habla viva y jerga (treads y comentarios); 22-25 % dialogos; 18-20 % Wikipedia en ruso; 12-15 % noticias y medios; y hasta un 10 % literatura. El pipeline de filtrado elimina URLs, HTML, menciones, spam y repeticiones, exige una proporcion minima de cirilico (45 % en textos IT, 65 % en el resto) y deduplica con hash Blake2b de 64 bits. El tokenizador Byte-Level BPE propio logra una compresion de 2,5-3,5 bytes por token y codifica jerga actual como tokens completos.

El entrenamiento uso 2x NVIDIA Tesla T4 (16 GB) con DDP y AMP en FP16, optimizador AdamW (beta1=0,9, beta2=0,99, epsilon=1e-18, weight decay 0,1 en matrices 2D y LR duplicado para `att.w0`), warmup lineal de 500 pasos hasta 6e-4 y decaimiento coseno hasta 1e-5. Con micro-batch 8 por GPU, acumulacion de gradiente 8 y contexto 512, el batch efectivo fue de 65 536 tokens por paso, con 24 000 pasos en total (~1,57 mil millones de tokens) y grad clipping de 1,0. No se documenta RLHF, DPO ni SFT en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ruso, orientada a continuacion de texto y dialogos.
- Manejo de jerga de internet contemporanea rusa ("вайб", "кринж", "скуф", "база") gracias a un vocabulario BPE que los codifica como tokens completos.
- Generacion de dialogos informales, humor e ironia propios de fuentes como Pikabu.
- Texto tecnico y de divulgacion IT en ruso, con soporte basico de terminos en latin.
- Contexto teoricamente ilimitado en inferencia por estado recurrente O(1), aunque el entrenamiento solo cubrio 512 tokens.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta ajuste por instrucciones efectivo: la model card indica que la version es base preentrenada y requiere SFT para uso conversacional.

## Casos de uso

- Experimentacion academica con arquitecturas recurrentes: el modelo permite estudiar el comportamiento de RWKV-7 x070 a escala de 100M con un coste de entrenamiento muy bajo (2x T4), util para replicar ablaciones sobre kernels CUDA o esquemas de tokenizacion.
- Generacion de texto creativo en ruso: continuacion de relatos, parrafos de opinion o textos de estilo informal, aprovechando el corpus de dialogos y literatura del dataset OWLv1Set.
- Prototipado de chatbots rusos de dominio acotado: tras un SFT ligero sobre un corpus de conversaciones propio, el modelo puede servir como base para asistentes de bajo coste en entornos con VRAM limitada.
- Simulacion de conversaciones y generacion de datos sinteticos en ruso: util para aumentar datasets de dialogo o jerga antes de entrenar modelos mayores.
- Investigacion sobre cuantizacion y despliegue en CPU: al ser un modelo de ~100M con estado recurrente, es un banco de pruebas para medir latencia y throughput en llama.cpp tras conversion a GGUF.
- Educacion y divulgacion tecnica: ejemplo didactico de pipeline completo (tokenizador BPE propio, filtrado de corpus, entrenamiento DDP en FP16) publicado con dataset y codigo asociado.
- Generacion de texto tecnico en ruso para borradores: articulos de divulgacion o notas de blog con terminologia IT, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2-0,3 GB para los pesos (103M parametros x 2 bytes) mas el estado recurrente y buffers de activacion; el repositorio ocupa 0,4 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,1-0,15 GB; en 4 bits, por debajo de 0,1 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con soporte FP16 y, para el kernel `rwkv7_clampw` documentado, arquitectura Turing (sm_75) o superior; el autor entreno en 2x NVIDIA Tesla T4 de 16 GB.
- Cabe holgadamente en GPUs de consumo: RTX 2060, RTX 3050, RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el autor menciona RWKV-Runner y llama.cpp tras conversion a GGUF; tambien es posible ejecutar en PyTorch con el kernel CUDA `rwkv7_clampw` compilado. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles; al ser un modelo recurrente de 100M, se espera una latencia por token muy baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas rusas de tamano comparable.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniManjoro-100M-Instruct | ~103M | 512 (entrenamiento); ilimitado teorico en inferencia | RWKV-7 (recurrente lineal) | Apache 2.0 | Hugging Face (SatoshiManjoro) |
| ruGPT-3 Small (ai-forever) | ~125M | 2 048 | Transformer GPT | Apache 2.0 (segun repositorio) | Hugging Face (ai-forever) |
| ruRoBERTa / ruBERT-tiny2 | 29M-178M | 512 | Transformer encoder (no causal) | Apache 2.0 / MIT segun variante | Hugging Face (ai-forever) |
| TinyLlama-1.1B (referencia multilingue) | 1,1B | 2 048 | Transformer Llama | Apache 2.0 | Hugging Face |

La comparativa con ruGPT-3 Small es la mas directa por tamano y enfoque generativo en ruso; las cifras de rendimiento de ambos modelos no estan disponibles en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Estado de modelo base: la model card indica explicitamente que la version es preentrenada y requiere SFT/Instruct tuning para uso conversacional; el sufijo "Instruct" del identificador no se corresponde con un ajuste documentado.
- Alucinacion: con ~100M de parametros, el modelo tiende a inventar fechas, hechos poco frecuentes y calculos matematicos complejos.
- Contexto efectivo limitado: aunque la arquitectura permite contexto teoricamente ilimitado, el entrenamiento solo cubrio 512 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Sesgos y toxicidad: el corpus incluye Pikabu y dialogos informales, por lo que el modelo puede reproducir jerga, ironia o formulaciones bruscas propias de esas fuentes.
- Idioma: soporte practico solo en ruso; el latin y la terminologia IT son basicos y no se garantiza calidad en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni filtros de seguridad; cualquier despliegue en produccion debe anadir moderacion propia.
- Dependencia de kernel CUDA especifico: el kernel `rwkv7_clampw` adaptado a FP16/sm_75 puede requerir compilacion manual o conversion a GGUF para funcionar en otros backends.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia publica de validacion por parte de la comunidad.
- Riesgo de sobreajuste al estilo del corpus: la mezcla de fuentes (jerga, dialogos) puede sesgar el registro del texto generado hacia un tono informal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SatoshiManjoro/MiniManjoro-100M-Instruct
- Dataset OWLv1Set: https://huggingface.co/datasets/SatoshiManjoro/OWLv1Set
- Repositorio de arquitectura RWKV: https://github.com/BlinkDL/RWKV-LM
- Banner del modelo: https://raw.githubusercontent.com/theryuzakii/MiniManjoro-100M/b2e21e6cfddc4853c9e5732d197b0e7c7ebdf5eb/100M_banner.svg
