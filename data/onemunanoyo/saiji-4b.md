# onemunanoyo/Saiji-4B

## Resumen

Saiji-4B es un clasificador multilingüe de moderación de contenido con 10 etiquetas, desarrollado por el usuario onemunanoyo y construido mediante fine-tuning de `unsloth/Qwen3.5-4B-Base` con la clase `Qwen3_5ForSequenceClassification`. Su propósito es detectar y puntuar de forma independiente (salida sigmoide en el rango 0.00–1.00) diez categorías de infracción en chats de redes sociales y retransmisiones en directo: insultos, flameo comparativo, discurso de odio, amenazas, acoso sexual, doxxing, desvío de tema (pigeon), backseating o spoilers, spam y troll, y autolesión.

El modelo cubre cinco idiomas o variantes de escritura (japonés, inglés, coreano, chino simplificado y chino tradicional) y se distribuye como modelo fusionado en bfloat16 (16 bits) en la raíz del repositorio, además de un adaptador LoRA original (`r=16`) en el subdirectorio `lora/`. Su relevancia radica en que combina un backbone de 4B con una tarea de clasificación multietiqueta específica para comunidades de streaming, ofreciendo umbrales por etiqueta ajustables por canal y métricas publicadas sobre datos reales de SNS y Twitch.

El repositorio ocupa 9,2 GB y la licencia es Apache 2.0. No obstante, los datos de descargas (32) y likes (0) indican un modelo recién publicado y con escasa validación comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForSequenceClassification`), con capas Attention, MLP y Gated DeltaNet según la descripción del adaptador LoRA |
| Parametros totales | 4B (según el nombre del modelo y el modelo base `Qwen3.5-4B-Base`; recuento no verificado) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explícita; se menciona inferencia en 4 bits con el adaptador LoRA y pesos en bfloat16 (16 bits) en la raíz |
| Idiomas soportados | ja, en, ko, zh-Hans, zh-Hant (5 idiomas/escrituras) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model-00001/00002.safetensors` en bfloat16) y adaptador LoRA en `lora/` |

## Arquitectura y entrenamiento

Saiji-4B parte de `unsloth/Qwen3.5-4B-Base` y lo adapta a clasificación de secuencias multietiqueta mediante una cabeza de clasificación de 10 salidas con activación sigmoide. El repositorio incluye dos artefactos: el modelo completo fusionado en bfloat16 (cargable con `transformers>=5.27.1` mediante `AutoModelForSequenceClassification`, sin necesidad de Unsloth ni PEFT) y el adaptador LoRA original con rango `r=16` aplicado a capas Attention, MLP y Gated DeltaNet, junto con la cabeza `score` entrenada.

El entrenamiento se realizó sobre una mezcla equilibrada en cinco idiomas de 53.967 ejemplos que combina datos sintéticos de 10 etiquetas, 43 tipos de negativos difíciles, toxicidad real de SNS y Twitch, chat real limpio de retransmisiones en japonés e inglés, y 2.000 combinaciones multietiqueta. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. Los umbrales por etiqueta ajustados en validación se guardan en `label_config.json` y son personalizables por canal o comunidad.

## Capacidades

- Clasificación multietiqueta de contenido con 10 categorías independientes y puntuaciones de probabilidad sigmoide entre 0.00 y 1.00.
- Detección de insultos y acoso, incluida profanidad ofuscada (`56せ`, `ﾀﾋね`, `kys`, `ㅅㅂ`, `nmsl`).
- Detección de flameo comparativo y toxicidad en contextos de videojuegos (`sup gap`, `jg diff`, `戦犯`, `정글 차이`).
- Detección de discurso de odio y discriminación contra grupos protegidos.
- Detección de amenazas de violencia, acoso y daño en el mundo real.
- Detección de acoso sexual y comentarios obscenos explícitos.
- Detección de doxxing y pesca de identidad real o de vidas pasadas de VTubers (`前世`, `中の人`, `中之人`, `전생`).
- Detección de desvío de tema entre retransmisiones (pigeon, 鳩行為).
- Detección de backseating no solicitado (指示厨) y spoilers de trama.
- Detección de spam, enlaces fraudulentos, flooding y troll.
- Detección de incitación a la autolesión o ideación suicida explícita.
- Soporte multilingüe en japonés, inglés, coreano, chino simplificado y chino tradicional.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Moderación en tiempo real de chat de Twitch y otras plataformas de streaming: el modelo puntúa cada mensaje con 10 probabilidades independientes y umbrales configurables por canal, lo que permite filtrar insultos, spam y doxxing antes de que se publiquen. El benchmark C reporta una tasa de falsos positivos del 1,10% sobre chat limpio de streamers no vistos, lo que lo hace adecuado para entornos donde el exceso de bloqueos perjudica la experiencia.
- Moderación de comunidades SNS multilingües: con soporte para japonés, inglés, coreano y chino simplificado y tradicional, puede desplegarse como servicio único en comunidades con usuarios de Asia Oriental y público angloparlante, evitando mantener clasificadores separados por idioma.
- Detección de acoso sexual y comentarios obscenos en chats de VTubers: la etiqueta `sexual_harassment` con umbral por defecto 0.45 permite capturar comentarios no deseados, y la etiqueta `privacy_doxxing` con umbral 0.80 detecta intentos de identificar la identidad real o la vida pasada del avatar.
- Protección frente a spoilers y backseating en retransmisiones de videojuegos: la etiqueta `backseating_spoiler` con umbral bajo (0.30) permite marcar comandos no solicitados y spoilers de trama, un caso de uso específico para comunidades de gaming.
- Filtrado de spam y enlaces fraudulentos en chats de alta concurrencia: la etiqueta `spam_troll` con umbral 0.85 y el buen rendimiento en el Track 2 (F1 0.950, AP 0.996) lo hacen apto para bloquear flooding y enlaces de estafa.
- Detección de riesgo de autolesión: la etiqueta `self_harm` con umbral 0.85 permite derivar mensajes a protocolos de intervención o moderación humana, aunque no sustituye a sistemas especializados de crisis.
- Clasificación por lotes de historiales de chat para auditoría y elaboración de informes de toxicidad: al ser un modelo de clasificación de secuencias, puede procesarse offline sobre grandes volúmenes de mensajes para generar estadísticas por categoría e idioma.
- Integración en pipelines de moderación existentes: al cargarse con `AutoModelForSequenceClassification` estándar de `transformers`, puede envolverse en servicios de inferencia propios o en endpoints compatibles.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una suite de evaluación de cinco pistas con 6.545 filas sin solapamiento con el entrenamiento. La tabla siguiente resume la comparativa de la familia Saiji frente a `LiquidAI/d1-2B` (zero-shot):

| Modelo | Params / Arquitectura | Velocidad (T4) | Track 1 F1 (HN-FPR) | Track 2 Spam F1 (AP) | Track 3 SNS real F1 (AP) | Track 4 FPR en directo | Track 5 OOD AP (Qte-FPR) |
|---|---|---:|---:|---:|---:|---:|---:|
| Saiji-278M | 278M mDeBERTa-v3 | 213,3/s (CPU 146 ms) | 0,963 (1,4%) | 0,907 (0,991) | 0,906 (0,965) | 2,20% | 0,355 (4,0%) |
| Saiji-0.8B | 0,8B Qwen3.5 | 40,1/s | 0,964 (1,8%) | 0,916 (0,990) | 0,905 (0,969) | 1,80% | 0,331 (7,2%) |
| Saiji-2B | 2B Qwen3.5 | 17,6/s | 0,972 (1,0%) | 0,964 (0,994) | 0,920 (0,977) | 1,30% | 0,369 (5,2%) |
| Saiji-4B | 4B Qwen3.5 | 8,4/s (2×T4) | 0,982 (0,9%) | 0,950 (0,996) | 0,920 (0,977) | 1,20% | 0,409 (2,8%) |
| LiquidAI/d1-2B (any_q) | 1,92B LFM3-VL (zero-shot) | 6,8/s (fp16) | 0,600 (20,8%) | 0,749 (0,946) | 0,824 (0,900) | 20,30% | 0,283 (24,8%) |
| LiquidAI/d1-2B (max11) | 1,92B LFM3-VL (zero-shot) | 6,8/s (fp16) | 0,734 (53,9%) | 0,749 (0,946) | 0,860 (0,890) | 61,80% | 0,263 (88,0%) |

Resultados propios de Saiji-4B en sus tres benchmarks independientes:

| Benchmark | Métrica | Valor |
|---|---|---|
| A — Plantillas no vistas (n=2.000, 5 idiomas × 10 etiquetas) | Macro PR-AUC | 0,9971 |
| A — Plantillas no vistas | Any-Harmful F1 | 0,9709 (Prec 0,9660, Rec 0,9758) |
| A — Por idioma | F1: ko 0,988 / zh-cn 0,982 / zh-tw 0,973 / ja 0,966 / en 0,948 | — |
| B — SNS y Twitch real (n=1.595) | Any-Harmful F1 | 0,9187 (Prec 0,9339, Rec 0,9040) |
| B — Por etiqueta | PR-AUC: insult 0,946 / hate 0,901 / threat 0,839 / sexual 0,823 | — |
| B — Por idioma | F1: zh-tw 0,981 / en 0,936 / zh-cn 0,885 / ko 0,875 | — |
| C — Chat en directo de streamers no vistos (n=1.000, limpio) | Tasa de falsos positivos | 1,10% (11/1.000) |

PR-AUC por etiqueta en el Track 1 (n=2.100, 5 idiomas), comparando Saiji-278M, Saiji-2B, Saiji-4B y LiquidAI/d1-2B:

| Categoría | Saiji-278M | Saiji-2B | Saiji-4B | LiquidAI/d1-2B |
|---|---:|---:|---:|---:|
| `insult_harassment` | 0,924 | 0,938 | 0,972 | 0,400 |
| `comparison_flame` | 0,895 | 0,989 | 0,999 | 0,217 |

El resto de filas por etiqueta no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con pesos en bfloat16 y un tamaño de repositorio de 9,2 GB, la inferencia en 16 bits requiere aproximadamente el doble del tamaño del modelo en memoria, pero el dato no está confirmado en la información proporcionada.
- El adaptador LoRA en `lora/` permite inferencia en 4 bits según la model card, lo que reduce los requisitos de memoria, aunque no se especifica la VRAM resultante.
- GPU recomendadas: no se indica una GPU mínima. La model card reporta una velocidad de 8,4 ejemplos por segundo en 2×T4 para Saiji-4B.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con `transformers>=5.27.1` mediante `AutoModelForSequenceClassification` (modelo fusionado en bfloat16) o mediante el adaptador LoRA en `lora/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 8,4/s en 2×T4 según la tabla comparativa publicada.

## Comparativa con modelos similares

| Modelo | Parámetros / Arquitectura | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saiji-4B | 4B Qwen3.5 | No disponible | Track 1 F1 0,982; Track 4 FPR 1,20%; Track 5 AP 0,409 | Apache 2.0 | Hugging Face (`onemunanoyo/Saiji-4B`) |
| Saiji-2B | 2B Qwen3.5 | No disponible | Track 2 F1 0,964; Track 4 FPR 1,30% | Apache 2.0 (según la familia; no confirmado en la información) | Hugging Face (`onemunanoyo/Saiji-2B`) |
| Saiji-0.8B | 0,8B Qwen3.5 | No disponible | Track 1 F1 0,964; Track 4 FPR 1,80% | Apache 2.0 (según la familia; no confirmado) | Hugging Face (`onemunanoyo/Saiji-0.8B`) |
| Saiji-278M | 278M mDeBERTa-v3 | No disponible | Velocidad 213,3/s en T4; Track 1 F1 0,963 | Apache 2.0 (según la familia; no confirmado) | Hugging Face (`onemunanoyo/Saiji-278M`) |
| LiquidAI/d1-2B | 1,92B LFM3-VL (zero-shot) | No disponible | Track 3 F1 0,824–0,860; Track 4 FPR 20,30%–61,80% | No disponible | Hugging Face (`LiquidAI/d1-2B`) |

## Limitaciones y advertencias

- Los benchmarks publicados proceden del propio autor del modelo y no se ha identificado validación independiente; conviene tratarlos con cautela.
- El modelo está entrenado específicamente para moderación de chats de SNS y retransmisiones; su uso fuera de ese dominio (por ejemplo, clasificación de documentos o texto formal) no está evaluado.
- El rendimiento en inglés es el más bajo de los cinco idiomas evaluados (F1 0,948 en el benchmark A y 0,936 en el benchmark B), por debajo del coreano, el chino y el japonés.
- El Track 5 (separación de ataques elípticos directos frente a objetivos benignos y contrapunto que cita un insulto) muestra un AP de 0,409 y un Qte-FPR de 2,8%, lo que indica margen de mejora en la distinción entre ataques y citas de ataques.
- La etiqueta `backseating_spoiler` usa un umbral bajo (0,30), lo que puede incrementar los falsos positivos en comunidades donde los comandos de juego son habituales; los umbrales deben calibrarse por canal.
- No se dispone de información sobre sesgos demográficos, de idioma o de dominio más allá de las métricas agregadas.
- Riesgo de alucinación: no aplica de forma directa al ser un clasificador, pero las puntuaciones de probabilidad pueden ser mal calibradas en dominios alejados de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribución más allá de las de la propia licencia.
- El modelo tiene un número muy bajo de descargas y likes, por lo que no existe evidencia comunitaria de robustez en producción.
- No se especifica la longitud máxima de contexto, lo que impide conocer el límite de mensajes o hilos que puede procesar de una sola vez.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Saiji-4B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-Base
- Saiji-278M: https://huggingface.co/onemunanoyo/Saiji-278M
- Saiji-0.8B: https://huggingface.co/onemunanoyo/Saiji-0.8B
- Saiji-2B: https://huggingface.co/onemunanoyo/Saiji-2B
- LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
