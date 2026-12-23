# onemunanoyo/Saiji-2B

## Resumen

Saiji-2B es un clasificador multilingüe de moderación de contenido con 10 etiquetas, desarrollado por onemunanoyo y ajustado a partir de `unsloth/Qwen3.5-2B-Base` mediante la clase `Qwen3_5ForSequenceClassification`. Está orientado a moderación de chat en redes sociales y retransmisiones en directo, y cubre cinco lenguas o variantes de escritura: japonés, inglés, coreano, chino simplificado y chino tradicional.

El modelo devuelve puntuaciones de probabilidad independientes (rango 0,00-1,00 mediante sigmoide) para cada una de las diez categorías de infracción, entre las que se incluyen insultos y acoso, comparaciones tóxicas, discurso de odio, amenazas, acoso sexual, doxxing, comportamiento de paloma, backseating y spoilers, spam y troll, y autolesión. Cada etiqueta tiene un umbral por defecto ajustado en validación, almacenado en `label_config.json` y personalizable por canal o comunidad.

El repositorio publica dos artefactos: en la raíz, el modelo completo fusionado en `bfloat16` (carga directa con `transformers>=5.27.1` sin necesidad de Unsloth ni PEFT); en `lora/`, el adaptador LoRA original (`r=16`, capas de atención, MLP y Gated DeltaNet) junto con la cabeza de clasificación entrenada. El tamaño del repositorio es de 4,5 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForSequenceClassification`), con capas Gated DeltaNet en el adaptador LoRA |
| Parámetros totales | 2B (según nombre del modelo; recuento no verificado en la información disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `bfloat16` (modelo completo fusionado en raíz); inferencia en 4 bits posible con el adaptador LoRA |
| Idiomas soportados | ja, en, ko, zh-Hans, zh-Hant |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (modelo completo) y adaptador LoRA + cabeza `score` en `lora/` |

## Arquitectura y entrenamiento

Saiji-2B se construye sobre `unsloth/Qwen3.5-2B-Base`, un transformer de la familia Qwen3.5, y se ajusta como clasificador de secuencias multi-etiqueta. El adaptador LoRA original tiene rango `r=16` y se aplica sobre capas de atención, MLP y Gated DeltaNet, junto con una cabeza de clasificación (`score`) entrenada específicamente para las diez categorías. La salida es una sigmoide por etiqueta, lo que permite que varias categorías se activen simultáneamente en un mismo mensaje.

El entrenamiento utilizó la misma mezcla equilibrada en cinco lenguas de 53.967 ejemplos que `onemunanoyo/Saiji-4B`: datos sintéticos de 10 etiquetas, 43 tipos de negativos duros, toxicidad real de redes sociales y Twitch, chat limpio de retransmisiones reales en japonés e inglés, y 2.000 combinaciones multi-etiqueta. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de contenido con 10 categorías de infracción y puntuaciones de probabilidad independientes por etiqueta.
- Moderación de chat en redes sociales y retransmisiones en directo en cinco lenguas o variantes de escritura (ja, en, ko, zh-Hans, zh-Hant).
- Detección de insultos y acoso, incluidas formas ofuscadas de lenguaje tóxico (`56せ`, `ﾀﾋね`, `kys`, `ㅅㅂ`, `nmsl`).
- Detección de comparaciones tóxicas y flaming, discurso de odio y discriminación, amenazas de violencia, acoso sexual, doxxing y pesca de identidad de VTuber (`前世`, `中の人`, `中之人`, `전생`).
- Detección de comportamiento de paloma (鳩行為), backseating y spoilers, spam y troll, y fomento de autolesión o ideación suicida.
- Umbrales por etiqueta ajustados en validación y personalizables por canal o comunidad mediante `label_config.json`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Moderación en tiempo real de chat de Twitch: el modelo procesa mensajes individuales y devuelve puntuaciones por etiqueta; con un throughput de 17,6 muestras/s en una T4, un canal con decenas de mensajes por segundo puede filtrarse en streaming con umbrales ajustados por comunidad.
- Filtrado de comentarios en redes sociales multilingües: al cubrir ja, en, ko, zh-Hans y zh-Hant con un mismo modelo, permite una única tubería de moderación para plataformas con audiencias mixtas de Asia Oriental y mercados anglófonos.
- Detección de doxxing y pesca de identidad de VTuber: la etiqueta `privacy_doxxing` con umbral 0,70 identifica intentos de revelar identidades reales o pasadas vidas de creadores, un caso frecuente en comunidades de streaming japonés y coreano.
- Protección frente a spam y enlaces fraudulentos: la etiqueta `spam_troll` (umbral 0,50) permite bloquear enlaces de estafa y flooding antes de que lleguen al chat visible.
- Moderación de spoilers y backseating en retransmisiones de videojuegos: la etiqueta `backseating_spoiler` (umbral 0,45) detecta instrucciones no solicitadas y revelaciones de trama, útil para creadores que juegan títulos narrativos.
- Detección de autolesión y riesgo: la etiqueta `self_harm` con umbral 0,85 puede integrarse en sistemas de escalado a moderadores humanos o recursos de ayuda, con la cautela de que no sustituye una evaluación clínica.
- Clasificación por lotes de historiales de chat: el modelo completo en `bfloat16` puede ejecutarse en GPU para auditar conversaciones archivadas y generar informes de toxicidad por canal o periodo.

## Benchmarks y rendimiento

Los resultados publicados provienen de una suite de cinco pistas con 6.545 filas retenidas sin solapamiento con el entrenamiento. La tabla siguiente recoge la comparativa entre modelos de la familia Saiji y `LiquidAI/d1-2B`:

| Modelo | Parámetros / arquitectura | Velocidad (T4) | Track 1 F1 (HN-FPR) | Track 2 Spam F1 (AP) | Track 3 SNS real F1 (AP) | Track 4 FPR en directo | Track 5 OOD ciego AP (Qte-FPR) |
|---|---|---:|---:|---:|---:|---:|---:|
| Saiji-278M | 278M mDeBERTa-v3 | 213,3/s (CPU 146 ms) | 0,963 (1,4 %) | 0,907 (0,991) | 0,906 (0,965) | 2,20 % | 0,355 (4,0 %) |
| Saiji-0.8B | 0,8B Qwen3.5 | 40,1/s | 0,964 (1,8 %) | 0,916 (0,990) | 0,905 (0,969) | 1,80 % | 0,331 (7,2 %) |
| Saiji-2B | 2B Qwen3.5 | 17,6/s | 0,972 (1,0 %) | 0,964 (0,994) | 0,920 (0,977) | 1,30 % | 0,369 (5,2 %) |
| Saiji-4B | 4B Qwen3.5 | 8,4/s (2×T4) | 0,982 (0,9 %) | 0,950 (0,996) | 0,920 (0,977) | 1,20 % | 0,409 (2,8 %) |
| LiquidAI/d1-2B (zero-shot) | 1,92B LFM3-VL | 6,8/s (fp16) | 0,600 (20,8 %) / 0,734 (53,9 %) | 0,749 (0,946) | 0,824 (0,900) / 0,860 (0,890) | 20,30 % / 61,80 % | 0,283 (24,8 %) / 0,263 (88,0 %) |

Resultados adicionales de Saiji-2B en los benchmarks independientes de tres vías:

| Benchmark | Métrica | Valor |
|---|---|---|
| A — Plantillas no vistas (n=2.000) | Macro PR-AUC | 0,9874 |
| A — Plantillas no vistas (n=2.000) | Any-Harmful F1 | 0,9647 (Prec 0,9628, Rec 0,9667) |
| A — F1 por lengua | ko / zh-cn / zh-tw / en / ja | 0,987 / 0,971 / 0,968 / 0,952 / 0,950 |
| B — SNS y Twitch reales (n=1.595) | Any-Harmful F1 | 0,9176 (Prec 0,9299, Rec 0,9056) |
| B — PR-AUC por etiqueta | insult / hate / threat / sexual | 0,943 / 0,896 / 0,774 / 0,818 |
| B — F1 por lengua | zh-tw / en / zh-cn / ko | 0,979 / 0,936 / 0,879 / 0,878 |
| C — Chat limpio de streamers no vistos (n=1.000) | FPR | 1,20 % (12/1.000) |
| Throughput en T4 | Muestras/s | 94,5 (2,5× más rápido que Saiji-4B) |

PR-AUC por etiqueta en Track 1 (n=2.100, cinco lenguas):

| Categoría | Saiji-278M | Saiji-2B | Saiji-4B | LiquidAI/d1-2B |
|---|---:|---:|---:|---:|
| `insult_harassment` | 0,924 | 0,938 | 0,972 | 0,400 |

El resto de filas por etiqueta no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en `bfloat16` de 2B parámetros requiere aproximadamente 4-5 GB de VRAM; con cuantización en 4 bits mediante el adaptador LoRA, el requisito baja a unos 1,5-2 GB. Estimación orientativa, no publicada por el autor.
- GPU recomendadas: T4 para producción a bajo coste (17,6 muestras/s en la comparativa de la familia Saiji; 94,5 muestras/s en la evaluación específica de Saiji-2B), A100 o H100 para lotes grandes, RTX 4090 para desarrollo e inferencia local con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; con cuantización 4 bits también en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers>=5.27.1` con `AutoModelForSequenceClassification` para el modelo fusionado; PEFT o Unsloth para el adaptador LoRA en 4 bits; exportación a ONNX o TensorRT no documentada en la información disponible; vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados para esta tarea de clasificación.
- Latencia y throughput: 17,6 muestras/s en T4 según la tabla comparativa de la familia; 94,5 muestras/s en la evaluación específica en T4, cifra que probablemente corresponde a un lote o configuración distinta. No se documenta latencia por muestra individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Track 1 F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saiji-2B | 2B | No disponible | 0,972 | Apache 2.0 | Hugging Face (`onemunanoyo/Saiji-2B`) |
| Saiji-0.8B | 0,8B | No disponible | 0,964 | Apache 2.0 | Hugging Face (`onemunanoyo/Saiji-0.8B`) |
| Saiji-4B | 4B | No disponible | 0,982 | Apache 2.0 | Hugging Face (`onemunanoyo/Saiji-4B`) |
| Saiji-278M | 278M | No disponible | 0,963 | Apache 2.0 | Hugging Face (`onemunanoyo/Saiji-278M`) |
| LiquidAI/d1-2B | 1,92B | No disponible | 0,600 / 0,734 | No disponible | Hugging Face |

Saiji-2B ocupa un punto intermedio de la familia: supera a Saiji-0.8B en F1 de Track 1 (0,972 frente a 0,964) y en spam (0,964 frente a 0,916), con un FPR en directo menor (1,30 % frente a 1,80 %), a costa de menor velocidad (17,6 frente a 40,1 muestras/s en T4). Frente a Saiji-4B, pierde algo de precisión (0,972 frente a 0,982) pero es más del doble de rápido y cabe en una sola GPU de consumo. Frente a LiquidAI/d1-2B en modo zero-shot, la diferencia es amplia en todas las pistas, especialmente en FPR de chat limpio (1,30 % frente a 20,30 %).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un clasificador de toxicidad entrenado con datos sintéticos y de plataformas concretas, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: al ser un clasificador y no un generador, el riesgo se traslada a falsos positivos y falsos negativos; el FPR en chat limpio es del 1,20-1,30 %, pero en Track 5 (ataques elípticos y contracitas) el AP baja a 0,369, lo que indica dificultad para distinguir ataques directos de citas benignas.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el modelo cubre ja, en, ko, zh-Hans y zh-Hant, pero no se documenta rendimiento en otras lenguas. El rendimiento en coreano y chino simplificado en Track 3 (0,878 y 0,879) es inferior al de chino tradicional (0,979).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se imponen restricciones adicionales conocidas.
- Caveats para producción: los umbrales por defecto están ajustados en validación y deben recalibrarse por comunidad; la etiqueta `self_harm` no sustituye una evaluación clínica ni un protocolo de escalado humano; el recuento de parámetros de 2B no está verificado en la información disponible; el modelo se publica con 36 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Saiji-2B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B-Base
- Saiji-278M: https://huggingface.co/onemunanoyo/Saiji-278M
- Saiji-0.8B: https://huggingface.co/onemunanoyo/Saiji-0.8B
- Saiji-4B: https://huggingface.co/onemunanoyo/Saiji-4B
- LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
