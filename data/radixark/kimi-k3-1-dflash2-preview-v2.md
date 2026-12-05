# RadixArk/Kimi-K3.1-Dflash2-Preview-v2

## Resumen

Kimi-K3.1-Dflash2-Preview-v2 es un modelo borrador (speculator) para decodificación especulativa sobre Kimi-K3.1-Pro, desarrollado por RadixArk. No es un modelo de lenguaje autónomo: se usa junto al modelo objetivo para acelerar la inferencia mediante la propuesta de bloques de tokens que el modelo objetivo verifica en un solo forward pass. El repositorio contiene únicamente los pesos del borrador en BF16 (2.756.304.640 parámetros), mientras que las embeddings, la LM head, el tokenizer y la plantilla de chat se cargan del modelo objetivo.

La arquitectura del borrador es una pila de cinco capas MLA (multi-head latent attention estilo DeepSeek) que lee los estados ocultos de seis capas del modelo objetivo, los fusiona mediante una proyección y ejecuta atención de ventana deslizante causal por bloques con una ventana de 1.024 tokens. Un cabezal corrector transformer de dos capas refina los logits del bloque token a token, de modo que el bloque se muestrea como una trayectoria y no posición a posición.

Su relevancia práctica es que permite reducir el número de pasos de verificación en despliegues de Kimi-K3.1-Pro con SGLang, con una longitud de aceptación media de hasta 6,17 tokens por paso en GSM8K con anchura de verificación 8. Requiere una build de SGLang que incluya el soporte del cabezal corrector (PR #52165, aún sin fusionar).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa: 5 capas MLA con atención de ventana deslizante causal por bloques (1.024 tokens) y cabezal corrector transformer de 2 capas |
| Parámetros totales | 2.756.304.640 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens configurados (YaRN, factor 32), alineada con el objetivo; la ventana de atención es de 1.024 tokens |
| Tipos de cuantización | Pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en un único archivo BF16 |
| Modelo base | moonshotai/Kimi-K3.1-Pro (finetune) |
| Tamaño del repositorio | 5,5 GB |
| Anchura de verificación | 8 tokens (1 actual + 7 borrador) por configuración; los mismos pesos sirven con anchura 5 |
| Capas objetivo auxiliares | [7, 23, 51, 67, 83, 91] |
| Detalles del borrador | hidden size 7168, 96 cabezas, q LoRA rank 1536, KV LoRA rank 512, QK head dim 192 (128 + 64 RoPE), V head dim 128, MLP SwiGLU 14336 |
| Cabezal corrector | transformer de 2 capas, anchura 256, 4 cabezas, atención sobre los últimos 256 tokens de contexto |
| Convoluciones de bloque | convolución aprendida sobre el bloque (kernel 2, tamaño de grupo 16) en las ramas de atención y MLP de cada capa |

## Arquitectura y entrenamiento

El modelo es un borrador para decodificación especulativa con verificación por bloques. En cada paso, el borrador propone un bloque de tokens en paralelo a partir de los estados ocultos del objetivo y el objetivo verifica el bloque completo en un único forward pass. El borrador lee los estados ocultos de seis capas del objetivo (7, 23, 51, 67, 83 y 91), los fusiona con una proyección y aplica atención de ventana deslizante causal por bloques de 1.024 tokens. Cada capa incorpora además una convolución aprendida sobre el bloque (kernel 2, grupo 16) en las ramas de atención y MLP.

El cabezal corrector es un transformer de dos capas con anchura 256 y 4 cabezas que recorre el bloque token a token: para cada posición lee el estado oculto del borrador, los tokens ya propuestos en el bloque y los últimos 256 tokens de contexto, y añade una corrección a los logits del borrador. Así, el bloque se muestrea como una trayectoria coherente en lugar de posición a posición. Las embeddings y la unembedding se cargan del modelo objetivo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa con verificación por bloques sobre Kimi-K3.1-Pro.
- Propuesta paralela de bloques de tokens a partir de los estados ocultos del objetivo.
- Muestreo de bloques como trayectoria mediante el cabezal corrector, con corrección de logits token a token.
- Funcionamiento con anchura de verificación 8 (1 token actual + 7 de borrador) y con anchura 5 (1 + 4) usando los mismos pesos.
- Soporte de atención MLA con q LoRA rank 1536 y KV LoRA rank 512.
- Integración con SGLang para servicio en producción (requiere build con el PR #52165).
- No es un modelo de lenguaje autónomo: no genera texto por sí mismo, no tiene tool calling propio ni capacidades multilingües propias; hereda el tokenizer, la LM head y la plantilla de chat del objetivo.

## Casos de uso

- Servicio de Kimi-K3.1-Pro con mayor throughput: el borrador reduce el número de pasos de verificación necesarios por petición, lo que se traduce en más tokens generados por unidad de tiempo en despliegues SGLang con TP8.
- Razonamiento matemático de cadena larga: en GSM8K con anchura 8 se alcanza una longitud de aceptación media de 6,17 tokens por paso, adecuado para cargas con respuestas de cientos de tokens (media de 334 tokens de finalización en GSM8K).
- Evaluación de modelos en benchmarks de razonamiento: útil para acelerar suites como AIME26 o GPQA Diamond, donde las finalizaciones son largas (9.264 y 6.055 tokens de media respectivamente con anchura 8).
- Despliegues con contexto largo: el borrador está configurado con 1.048.576 tokens de contexto alineados con el objetivo y ventana de atención de 1.024 tokens, lo que permite servir peticiones con contexto extenso (en las pruebas, la petición más larga usó 85.076 de 131.072 tokens).
- Ajuste de latencia en producción: la anchura de verificación puede bajarse de 8 a 5 con los mismos pesos, lo que permite equilibrar aceptación y coste de verificación según la carga.
- Investigación en decodificación especulativa: la arquitectura con cabezal corrector y convoluciones de bloque sirve como referencia para estudiar el muestreo de bloques como trayectoria frente al muestreo posición a posición.
- Servicio concurrente multi-cliente: en las pruebas se ejecutaron tres suites concurrentes con 32 workers de cliente por suite y hasta 32 peticiones simultáneas a anchura 8 (64 a anchura 5), lo que demuestra su comportamiento bajo carga concurrente.

## Benchmarks y rendimiento

`acc_len` es la longitud de aceptación por petición L = C / V, donde C es el número de tokens de finalización y V el número de pasos de verificación, promediada por igual entre peticiones exitosas. AL ponderada por tokens de finalización es sum(C × L) / sum(C); AL agrupada es sum(C) / sum(V). Cada paso de verificación confirma los tokens aceptados del borrador más un token del objetivo, por lo que AL es como máximo la anchura de verificación.

Anchura de verificación 8 (1 token actual + 7 de borrador, configuración por defecto):

| Dataset | Muestras | acc_len | AL ponderada por tokens | AL agrupada |
|---|---:|---:|---:|---:|
| GSM8K | 1.319 | 6,166719 | 5,905782 | 5,800484 |
| AIME26 | 240 (30 × 8) | 3,974043 | 3,631362 | 3,583761 |
| GPQA Diamond | 197 de 198 | 4,066076 | 3,506145 | 3,463331 |

Anchura de verificación 5 (1 token actual + 4 de borrador):

| Dataset | Muestras | acc_len | AL ponderada por tokens | AL agrupada |
|---|---:|---:|---:|---:|
| GSM8K | 1.319 | 4,379339 | 4,292928 | 4,272121 |
| AIME26 | 237 de 240 (30 × 8) | 3,362288 | 3,145193 | 3,122317 |
| GPQA Diamond | 198 | 3,405185 | 3,101783 | 3,082401 |

Medido con DFlash2 real y verificación por bloques activada, `thinking_effort` max, temperature 1,0 y top_p 0,95, en dos nodos de 4× GB300 (una réplica TP8 entre ambos) con caché KV FP8 del objetivo, caché KV FP8 del borrador y atención `cutedsl_mla` del borrador. Las tres suites se ejecutaron de forma concurrente contra un único servidor, con 32 workers de cliente por suite y como máximo 32 peticiones en ejecución a anchura 8 (64 a anchura 5).

De las 3.514 peticiones (1.757 por anchura), 3.510 terminaron con token de fin de turno y ninguna necesitó reintento. La más larga usó 85.076 de los 131.072 tokens de contexto; las otras cuatro alcanzaron el límite de contexto y se excluyeron de las tablas (casi todos sus pasos aceptaron el bloque completo). Incluyéndolas, GPQA Diamond a anchura 8 lee 4,082783 / 3,888279 / 3,654828 y AIME26 a anchura 5 lee 3,380875 / 3,400423 / 3,297986 (acc_len / AL ponderada / AL agrupada). Solo se mide longitud de aceptación, no exactitud de respuesta.

## Requisitos de hardware

- El borrador no se ejecuta de forma aislada: requiere el modelo objetivo Kimi-K3.1-Pro desplegado en paralelo, por lo que los requisitos de VRAM del objetivo dominan el despliegue.
- Los pesos del borrador ocupan unos 5,5 GB en BF16 (2.756.304.640 parámetros).
- Configuración de referencia de las pruebas: dos nodos de 4× GB300 con una réplica TP8 entre ambos, caché KV FP8 del objetivo y del borrador y atención `cutedsl_mla` del borrador.
- GPUs recomendadas para el despliegue de referencia: GB300 en TP8; no se documentan configuraciones con A100, H100 ni RTX 4090.
- No hay datos publicados sobre si el borrador cabe en GPU de consumo junto al objetivo; el objetivo Kimi-K3.1-Pro no se describe en la información disponible.
- Opciones de despliegue: SGLang con soporte del cabezal corrector (PR sgl-project/sglang#52165, no fusionado); se requiere una build que incluya ese PR. No se documentan vLLM, llama.cpp ni Ollama.
- Comando de referencia: `python -m sglang.launch_server --model-path moonshotai/Kimi-K3.1-Pro --trust-remote-code --tp-size 8 --mem-fraction-static 0.85 --mamba-full-memory-ratio 1.0 --reasoning-parser kimi_k3 --tool-call-parser kimi_k3`, más los flags multi-nodo de SGLang.
- Throughput y latencia: no se publican cifras de tokens por segundo; solo longitudes de aceptación bajo carga concurrente (32 peticiones simultáneas a anchura 8, 64 a anchura 5).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| RadixArk/Kimi-K3.1-Dflash2-Preview-v2 | Borrador especulativo para Kimi-K3.1-Pro | 2.756.304.640 | 1.048.576 configurados (ventana de atención 1.024) | Apache 2.0 | Hugging Face, requiere SGLang con PR #52165 |
| moonshotai/Kimi-K3.1-Pro | Modelo objetivo de lenguaje | no disponible | no disponible | no disponible | Hugging Face |
| Otros borradores especulativos (EAGLE, Medusa, DFlash) | Borradores especulativos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros borradores especulativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: depende del modelo objetivo para embeddings, LM head, tokenizer y plantilla de chat; no puede usarse solo.
- Requiere una build de SGLang que incluya el PR #52165, aún no fusionado; sin ella el cabezal corrector no funciona.
- Los resultados de aceptación se midieron con una configuración concreta (GB300, TP8, FP8 KV, `cutedsl_mla`, temperature 1,0, top_p 0,95, `thinking_effort` max); el rendimiento puede variar con otra configuración.
- La alineación de contexto a 1M tokens no garantiza la calidad de aceptación del borrador en todo ese rango; la ventana de atención real es de 1.024 tokens.
- Solo se mide longitud de aceptación, no exactitud de las respuestas; el borrador no mejora la calidad del objetivo.
- Cuatro peticiones de las 3.514 alcanzaron el límite de contexto y quedaron fuera de las tablas principales.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas propias, ya que el modelo no genera texto de forma autónoma.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo Kimi-K3.1-Pro tiene su propia licencia, que debe verificarse por separado.
- No se dispone de información sobre el dataset de entrenamiento del borrador ni sobre posibles sesgos heredados del objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RadixArk/Kimi-K3.1-Dflash2-Preview-v2
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- PR de SGLang con soporte del cabezal corrector: https://github.com/sgl-project/sglang/pull/52165
- Dataset AIME 2026 usado en la evaluación: https://huggingface.co/datasets/MathArena/aime_2026
