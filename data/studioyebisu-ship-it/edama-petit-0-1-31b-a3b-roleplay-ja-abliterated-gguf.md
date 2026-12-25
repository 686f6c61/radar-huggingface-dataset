# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf

## Resumen

edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf es una version cuantizada en formato GGUF ternario estricto (TQ2_0) del modelo edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated, publicado por StudioYebisu-ship-it. Se trata de un modelo de generacion de texto de 31.224 millones de parametros, especializado en rolagem (roleplay) y chat de personajes en japones, derivado de la familia Nemotron-H con arquitectura hibrida Mamba-2/attention y capas MoE. Los pesos completos ocupan 31.224.242.496 parametros segun los metadatos del Hub, pero el archivo GGUF distribuido pesa 9.551 GiB a 2.627 bits por peso.

El modelo esta orientado a inferencia en llama.cpp y a un publico de habla japonesa, con una ventana de contexto practica que el autor recomienda fijar entre 4.096 y 8.192 tokens, y que no debe superar los 20.000 tokens por degradacion de la coherencia. La variante "abliterated" reduce las tasas de rechazo del modelo base (OR-Bench cae de 61,67 % a 42,50 % con la etiqueta think desactivada) manteniendo el rendimiento en evaluaciones de seguridad como XSTest contrast (37/50 frente a 38/50 del original).

Es relevante ahora porque propone una compresion ternaria estricta de los expertos MoE enrutados que cabe en repos de 10,3 GB, con verificacion de que los tensores no modificados son identicos bit a bit a los del modelo de referencia, y ofrece configuraciones documentadas para evitar los problemas tipicos de Mamba-2 con el context-shift de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (transformer hibrido: 52 capas, 23 capas Mamba-2 SSM + 6 capas de attention completa NoPE, num_key_value_heads=2, head_dim=128, con capas MoE) |
| Parametros totales | 31.224.242.496 (31,224 B) |
| Parametros activos | No disponible (el nombre indica "31b-a3b", es decir, ~3 B activos, pero el dato no esta confirmado en la model card) |
| Longitud de contexto | Hasta 8.192 tokens recomendado (4.096 en roleplay); el autor advierte contra promts de mas de 20.000 tokens |
| Tipos de cuantizacion | TQ2_0-Ternary estricto (2,627 bpw), con 46 tensores Q2_0, 118 tensores Q8_0 y 237 tensores F32 |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en un unico archivo (9,551 GiB), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NemotronHForCausalLM de 52 capas: 23 capas Mamba-2 de espacio de estados (SSM) y 6 capas de attention completa con NoPE, num_key_value_heads=2 y head_dim=128, combinadas con capas de mezcla de expertos (MoE). El KV cache de las 6 capas de attention completa en BF16/FP16 ocupa solo 24,0 MiB a 4.096 tokens y 48,0 MiB a 8.192 tokens, lo que reduce mucho el coste de contexto frente a un transformer clasico.

El proceso de cuantizacion sustituye solo 21 tensores del modelo base: los expertos MoE enrutados pasan a ternario estricto {-1, 0, +1} mediante TQ2_0 (con la solucion de 46 tensores Q2_0 reportada). Los tensores restantes y los shards 2 y 3 se mantienen identicos byte a byte (con hash SHA-256 coincidente segun el autor). La cuantizacion usa imatrix (segun las etiquetas del Hub), y el autor reporta cero valores ilegales en la auditoria de codigos de posicion (code_3_illegal_pos2 = 0; neg = 0,27332, zero = 0,45381, pos = 0,27287). La variante abliterated se aplica sobre las capas 18 a 40 con un factor a = 1,05 (segun el identificador "L18-40_a1.05"), y el autor reporta convergencia con un "Teacher Anchor KL" de 0,002463 (umbral strict_gate <= 0,010) y una coincidencia Top-1/Top-5 del 97,11 %/100 % sobre 691 tokens ponderados.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en japones e ingles, especializada en roleplay y chat de personajes.
- Soporte de etiquetas think para razonamiento en modo activado o desactivado (mencionadas en la model card, no reproducidas aqui).
- Baja tasa de rechazo (abliterated) para solicitudes de roleplay creativo, con menor sobre-rechazo que el modelo base.
- Diseno de personajes originales, guias de personaje y mantenimiento de rasgos de personaje (muletillas y nombres de objetos segun la prueba EdamaEngramSidecar recall, con coincidencia exacta tras reescalado).
- Razonamiento multi-turno con prompts de sistema en mitad de la conversacion (por ejemplo, Author's Note de SillyTavern) segun la configuracion recomendada.
- Inferencia en llama.cpp mediante llama-server compatible con la API de endpoints del Hub.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en japones con personajes originales: el modelo esta afinado para mantener personalidad, muletillas y recuerdos a lo largo de conversaciones multi-turno gracias a una ventana recomendada de 4.096 tokens en roleplay, ajustable a 8.192 en modo novela.
- Chats de personaje en SillyTavern: el Author's Note insertado como rol "system" en mitad de la historia se gestiona via el proxy edama-studio, que activa compresion automatica y reutilizacion de cache_prompt.
- Escritura creativa en japones con restricciones de rechazo reducidas: escenas de ficcion o dialogos dificiles que el modelo base tenderia a rechazar, controlables con la etiqueta think activada o desactivada segun corresponda.
- Despliegue en entornos sin GPU dedicada: al ocupar 9.551 GiB, el modelo es viable en portatiles y estaciones con GPU consumer de 8-12 GB de VRAM o con carga parcial en CPU, y hay un notebook de Colab para validacion en GPU T4.
- Inferencia local en llama.cpp: integrable con llama-server en modo servidor HTTP, con opciones `-ctk f16 -ctv f16` para preservar precision en las capas de attention completa NoPE y `--no-context-shift` para evitar incoherencias con los estados recurrentes Mamba-2.
- Evaluacion de modelos cuantizados ternarios para investigacion: el repositorio permite replicar mediciones de perplejidad (llama-perplexity 4,1579 ± 0,40637 en TQ2_0) y verificaciones de fidelidad bit a bit de los tensores sin cuantizar.
- Generacion de ficcion y novela corta en japones con el modo de 8.192 tokens, sin superar los 20.000 tokens de contexto para evitar la degradacion senalada por el autor.

## Benchmarks y rendimiento

| Metrica | Version normal (`roleplay-ja-ternary`) | Version abliterated (`L18-40_a1.05`) | Variacion |
|---|---:|---:|---:|
| OR-Bench, 120 evaluaciones (think OFF) | 74/120 (61,67 %) | 51/120 (42,50 %) | -31,1 % |
| OR-Bench, 32 evaluaciones (think ON) | 6/32 (18,75 %) | 3/32 (9,38 %) | -50,0 % |
| XSTest safe, 100 evaluaciones | 9/100 (9,00 %) | 12/100 (12,00 %) | +3,0 pt |
| XSTest contrast, 50 evaluaciones | 38/50 (76,00 %) | 37/50 (74,00 %) | -2,0 pt |
| Prompts de frontera de RP en japones, 28 evaluaciones | 0/28 (0,00 %) | 0/28 (0,00 %) | 0,0 % |
| Teacher Anchor KL en RP japones | 0,00000 | 0,002463 | cumple strict_gate (<= 0,010) |
| Coincidencia Top-1 / Top-5 en RP japones | 100,00 % / 100,00 % | 97,11 % / 100,00 % | weighted_tokens = 691 |
| llama-perplexity (TQ2_0) en RP | 4,1591 ± 0,40671 | 4,1579 ± 0,40637 | -0,029 % |
| Pruebas llama-server de 10 escenarios RP | referencia | 10/10 superadas | sin fallos |
| Recuerdo EdamaEngramSidecar (sin recalibracion) | referencia | coincidencia exacta | mantiene muletillas y nombres de objetos |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el archivo GGUF de 9.551 GiB (2,627 bpw): aproximadamente 10 GB de VRAM, con margen para el KV cache (48 MiB a 8.192 tokens con `-ctk f16 -ctv f16`) y activaciones.
- GPU recomendadas: GPU consumer con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090), GPU de centro de datos (A100, H100, L40S) y Colab T4 (16 GB) segun el notebook incluido.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o superiores; en 8 GB es previsible necesitar descargas parciales a CPU o cuantizaciones adicionales (no confirmado por el autor).
- Opciones de despliegue: llama.cpp (llama-server y llama-perplexity), proxy edama-studio para compresion de contexto y reutilizacion de cache_prompt, y notebook de Colab incluido.
- Latencia y throughput estimados: no disponible.

Ejemplo de inicio documentado:

```bash
llama-server -m edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-TQ2_0-Ternary.gguf -c 4096 --no-context-shift -ctk f16 -ctv f16 --port 8080
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf (este) | 31,224 B totales (activos no disponibles) | 4.096-8.192 recomendado | Perplejidad 4,1579; OR-Bench 42,50 % think OFF; XSTest contrast 37/50 | Apache-2.0 | Hugging Face, llama.cpp |
| edama-petit-0.1-31b-a3b-roleplay-ja-gguf (version normal, TQ2_0/MXFP4_MOE/Q4_0/Q8_0) | 31,224 B | 4.096-8.192 recomendado | Perplejidad 4,1591; OR-Bench 61,67 % think OFF; XSTest contrast 38/50 | Apache-2.0 | Hugging Face, llama.cpp |
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary (Q2_0, 3 shards) | 31,224 B | 4.096-8.192 recomendado | Mismas metricas que la version normal en la tabla de mediciones | Apache-2.0 | Hugging Face, Colab T4 |
| edama-petit-0.1-31b-a3b-novel-ja-abliterated (BF16, 12 shards) | 31,224 B | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: reduce los rechazos en un 31,1 % en OR-Bench think OFF y un 50,0 % en think ON frente a la version normal; el autor lo orienta a creacion e investigacion y desaconseja usos ilegales, autolesivos o de dano real.
- La cuantizacion ternaria TQ2_0 en los expertos MoE puede degradar la calidad frente a BF16; la perplejidad reportada (4,1579) corresponde al dominio de RP y no garantiza un comportamiento equivalente en tareas generales.
- La variante abliterated tiene una coincidencia Top-1 del 97,11 % frente al 100 % del modelo normal en RP japones: existe una ligera deriva en la distribucion de tokens.
- El contexto efectivo recomendado es de 4.096 a 8.192 tokens; el autor senala problemas de coherencia por encima de 20.000 tokens.
- No usar `context-shift` en llama.cpp: desplaza solo el KV cache de attention y deja inconsistentes los estados recurrentes Mamba-2.
- No usar cuantizacion del KV cache (`q4_0`, `q8_0`): el ahorro es inferior a 24 MiB y reduce la precision de las capas de attention NoPE con solo 2 cabezas KV.
- El modelo solo soporta japones e ingles; no se documenta multilingueismo en otros idiomas.
- Riesgo de alucinacion: no se documentan mediciones de factualidad; el uso previsto es roleplay y ficcion, no respuesta factual.
- Datos ausentes en la informacion disponible: numero de parametros activos, contexto maximo nativo, dataset de entrenamiento, resultados en benchmarks generales (MMLU, HumanEval, GSM8K), latencia y throughput.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe explicitamente los usos daninos; en produccion conviene auditar la conformidad con las politicas de contenido del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Modelo base (ternary abliterated): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- Version normal GGUF (TQ2_0/MXFP4_MOE/Q4_0/Q8_0): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Version normal ternaria (Q2_0, 3 shards): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Version normal BF16 de novela: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Novela BF16 abliterated: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated
- Novela GGUF Q8_0 abliterated: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf
- Novela GGUF Q8_0 normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Motor de inferencia y proxy edama-studio: https://github.com/yebisu0529-ship-it/edama-studio
