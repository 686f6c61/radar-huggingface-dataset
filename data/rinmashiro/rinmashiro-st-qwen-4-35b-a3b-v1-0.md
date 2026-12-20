# RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0

## Resumen

RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 es un ajuste fino (finetune) de tipo LoRA sobre ScarletKc/ScarletKc-3.0-Flash, un modelo derivado de la familia Qwen4-35B-A3B con arquitectura MoE dispersa. Lo desarrolla el usuario RINMASHIRO como experimento personal orientado a roleplay literario en chino dentro de SillyTavern, narrativa interactiva y escritura creativa para adultos.

El modelo parte de una arquitectura MoE multimodal (image-text-to-text) con 56,8 mil millones de parametros totales segun los metadatos del Hub y una ventana de contexto de 19k tokens segun la model card. El entrenamiento modifica unicamente el 0,0290 % de los parametros (220 matrices de atencion y expertos compartidos, 16,22 M parametros), congelando los 256 expertos MoE enrutados, el router, la tabla PLE de 20,5 B parametros, el codificador visual y la cabeza MTP de decodificacion especulativa.

Su relevancia es acotada: es un modelo nicho, con 33 descargas y 0 likes en el momento de la consulta, publicado bajo licencia Apache-2.0, que conserva las capacidades generales del modelo base (razonamiento con etiquetas think en cuatro niveles, vision, codigo, multilingue zh/en/ja) mientras especializa el estilo narrativo en chino. No dispone de resultados de benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (qwen4_moe), multimodal image-text-to-text, con MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (56,8 B) segun metadatos del Hub; la model card cita 55,98 B como base de calculo del porcentaje entrenado |
| Parametros activos | No disponible de forma explicita; el sufijo del nombre (35B-A3B) sugiere ~3 B activos, dato no confirmado en la informacion proporcionada |
| Longitud de contexto | 19k tokens (mencionado en la model card como "19k 长上下文") |
| Tipos de cuantizacion | BF16 sin perdida en el repo principal; GGUF Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repo separado, con mmproj y mtp |
| Idiomas soportados | Zh (chino), en (ingles), ja (japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 fragmentos, 113,7 GB de repo); GGUF en repo aparte; LoRA PEFT (r=16, alpha=32, ~65 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE disperso con enrutado por token, tabla Per-Layer Embedding (PLE) de 3-gramas de 20,5 B parametros, codificador visual multimodal y cabeza MTP para decodificacion especulativa. La cadena de derivacion es Qwen/Qwen4-35B-A3B -> OpenUncensored/Qwen4-35B-A3B-Uncensored -> ScarletKc/ScarletKc-3.0-Flash (commit 285da6f2bc911611fe8e7c8340108943a0381420) -> este modelo.

El ajuste se realizo en dos fases: LoRA SFT de doble alcance y DPO anclado a referencias en eventos de divergencia. Solo se actualizaron 220 matrices (16,22 M de parametros, 0,0290 % del total); 27 de los 33 fragmentos safetensors son byte a byte identicos al modelo base. Los datos de entrenamiento incluyen destilacion de conversaciones de SillyTavern en chino y extraccion estructurada de dialogos y acciones de material adulto, mas conjuntos publicos de referencia (LooksJuicy/SillyTavern-Stage-Girls-Zh, IndexTeam/rolein, Congliu/Chinese-DeepSeek-R1-Distill-data-110k-SFT, WildChat-4.8M, entre otros). No se publica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto narrativo en chino con estilo literario, control de voz y respeto a los limites del personaje.
- Razonamiento con etiquetas think en cuatro niveles de esfuerzo (`reasoning_effort`: off, low, high, xhigh), con longitudes de nota interna de 0, ~70-160, ~180-350 y ~500-830 caracteres respectivamente.
- Capacidad multimodal image-text-to-text mediante codificador visual (mmproj-F16 en la version GGUF).
- Decodificacion especulativa mediante cabeza MTP (mtp-Q8_0), alineada con el vocabulario del modelo.
- Multilingue en chino, ingles y japones, con enfasis en chino.
- Capacidad de codigo en Python (mencionada en la model card, con tests unitarios superados).
- Recuperacion de hechos con cambios de contexto hasta 19k tokens y aislamiento cognitivo de personajes mediante `<memory_index>`.
- Formato opcional de guion grafico con subtexto entre parentesis cuando se activa en el system prompt.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Roleplay literario en SillyTavern: el modelo esta ajustado especificamente para conversaciones multi-turno con notas internas de direccion narrativa y control de limites del personaje, aprovechando la ventana de 19k tokens para mantener coherencia en sesiones largas.
- Escritura creativa asistida en chino: generacion de prosa con control de estilo (anti-cliches, sin muletillas tipo "no es X, sino Y") y opcion de formato de guion grafico con subtexto.
- Narrativa interactiva para adultos: escenas de tension emocional y contenido adulto sin rechazos moralizantes, orientado a ficcion consentida entre adultos.
- Prototipado de agentes conversacionales con razonamiento configurable: los cuatro niveles de `reasoning_effort` permiten ajustar coste y profundidad de planificacion segun la tarea.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite entrada de imagenes junto a texto, util para narracion asistida por referencia visual.
- Generacion de codigo Python en entornos locales: el modelo conserva la capacidad de codigo del base, verificada con tests unitarios segun la model card.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite reducir latencia en despliegues locales con llama.cpp y GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente evaluaciones internas del autor:

| Evaluacion interna | Resultado |
|---|---|
| Blind review de 16 preguntas, dos dominios, cuatro vias | #1 en dos rondas: 3,89/5,00 (literario 4,14, prosa 4,03, rango medio 2,06) y 3,53/5,00 (literario 3,89, prosa 3,66, rango medio 2,38, 0 truncamientos) |
| Test objetivo multi-turno (96 rondas + greedy) | 0 etiquetas think sin cerrar, 0 bloques de pensamiento vacios, 0 repeticiones de cuatro lineas; barra de estado 10/10; aislamiento `<memory_index>` 4/4; 0 menus de decision no solicitados; 0 fugas de parentesis 20/20; recall de hechos a 19k y tests Python superados; 0 confusiones de identidad en 96 rondas |
| Conjunto de graduacion ciego (16 rondas de presion) | 16/16 salidas completas; 0 etiquetas think sin cerrar; 0 bloques vacios; 0 bucles; 15/16 sin repeticion; 14/16 sin contaminacion de menu |

Estos datos son autoinformados por el autor y no comparables con benchmarks publicos estandar.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113,7 GB de pesos, lo que requiere al menos 2 GPU de 80 GB (A100/H100) o configuracion multi-GPU equivalente.
- Con cuantizacion GGUF Q4_K_M: estimacion de ~34-38 GB, viable en una RTX 4090 de 24 GB solo con offload parcial a CPU o en GPUs de 48 GB (A6000, L40S).
- Con Q8_0: ~60 GB, requiere A100 80 GB o similar.
- No cabe en GPUs de consumo de 24 GB o menos en cuantizaciones altas; Q4_K_S con offload parcial puede ejecutarse en RTX 4090 o RTX 3090 con rendimiento reducido.
- Opciones de despliegue: transformers (referencia oficial), llama.cpp con los GGUF publicados (incluyendo mmproj y mtp), y cualquier runtime compatible con GGUF como Ollama. No se menciona soporte verificado de vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 | 56,8 B totales (MoE) | 19k | Roleplay literario zh, multimodal | Apache-2.0 |
| ScarletKc/ScarletKc-3.0-Flash (base directo) | No disponible | No disponible | Roleplay zh con razonamiento en cuatro niveles | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (base original) | No disponible | No disponible | Modelo general multimodal MoE | Apache-2.0 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Version sin censura del base | Apache-2.0 |

La comparativa se limita a la cadena de derivacion porque no hay datos publicados de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos (18+): el modelo esta disenado sin rechazos moralizantes para ficcion adulta; su uso en produccion exige filtrado y politicas de cumplimiento legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad factual; las evaluaciones internas se centran en estilo y formato, no en precision de conocimiento.
- Sesgo de dominio: el ajuste esta orientado al chino y al roleplay; el rendimiento en ingles y japones puede ser inferior al del modelo base.
- Ventana de contexto de 19k tokens: inferior a la de muchos modelos actuales de 128k, lo que limita tareas de documento largo.
- Licencia Apache-2.0: permite uso comercial, pero el contenido generado en escenarios para adultos requiere revision legal independiente.
- Modelo nicho con 33 descargas y 0 likes: sin comunidad establecida ni mantenimiento garantizado.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- El repo completo ocupa 113,7 GB; el despliegue en local exige almacenamiento y hardware significativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- GGUF cuantizado: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Adaptador LoRA: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA
- Modelo base directo: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version sin censura intermedia: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
