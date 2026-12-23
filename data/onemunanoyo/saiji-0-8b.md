# onemunanoyo/Saiji-0.8B

## Resumen

Saiji-0.8B es un clasificador multilingüe de moderación de contenido con 10 etiquetas, desarrollado por el usuario onemunanoyo y construido sobre el modelo base `unsloth/Qwen3.5-0.8B-Base` (arquitectura Qwen3.5, clase `Qwen3_5ForSequenceClassification`). Está ajustado específicamente para moderar chats de redes sociales y retransmisiones en directo en cinco lenguas y variantes de escritura: japonés, inglés, coreano, chino simplificado y chino tradicional.

El modelo no genera texto: emite diez puntuaciones de probabilidad independientes (rango 0,00-1,00 mediante sigmoide) correspondientes a categorías de infracción como insultos, comparaciones tóxicas, discurso de odio, amenazas, acoso sexual, doxxing, spam, autolesión y conductas propias de comunidades de streaming (backseating, spoilers, derailing). Cada etiqueta dispone de un umbral por defecto ajustado en validación y configurable por canal o comunidad.

Su relevancia radica en el equilibrio entre tamaño (0,8B parámetros), velocidad (138,5 muestras/segundo en una T4 según el autor) y precisión en datos reales, con una tasa de falsos positivos del 1,30 % en chat limpio de streamers no vistos. El repositorio incluye tanto el modelo completo fusionado en bfloat16 como el adaptador LoRA original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForSequenceClassification`), con capas Gated DeltaNet en el adaptador LoRA |
| Parametros totales | 0,8B (según el nombre del modelo y el modelo base; recuento no verificado en la información disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (modelo fusionado en raíz); 4 bits para el adaptador LoRA en `lora/` |
| Idiomas soportados | ja, en, ko, zh-Hans, zh-Hant |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado) y adaptador LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-0.8B-Base` y se ha ajustado como clasificador de secuencias con una cabeza de clasificación de 10 salidas y activación sigmoide para clasificación multi-etiqueta. El adaptador LoRA original tiene rango 16 y cubre capas de atención, MLP y Gated DeltaNet, además de la cabeza `score`. El repositorio raíz contiene el modelo fusionado en bfloat16, cargable con `transformers>=5.27.1` mediante `AutoModelForSequenceClassification` sin necesidad de Unsloth ni PEFT.

El entrenamiento se realizó sobre una mezcla equilibrada de 53.967 ejemplos en cinco lenguas, idéntica a la empleada en `onemunanoyo/Saiji-4B`: datos sintéticos de 10 etiquetas, 43 tipos de negativos difíciles, toxicidad real de redes sociales y Twitch, chat real limpio de retransmisiones en japonés e inglés, y 2.000 combinaciones multi-etiqueta. No se detalla en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de contenido con 10 categorías de infracción y puntuaciones de probabilidad independientes por etiqueta.
- Moderación de chats de redes sociales y retransmisiones en directo en japonés, inglés, coreano, chino simplificado y chino tradicional.
- Detección de ofuscaciones y variantes léxicas de insultos y lenguaje tóxico (por ejemplo, `56せ`, `ﾀﾋね`, `kys`, `ㅅㅂ`, `nmsl`).
- Detección de conductas específicas de comunidades de streaming: backseating (indicaciones no solicitadas), spoilers, derailing (鳩行為) y comparaciones tóxicas entre jugadores.
- Detección de doxxing y de intentos de revelar la identidad pasada de VTubers (términos como `前世`, `中の人`, `中之人`, `전생`).
- Umbrales por etiqueta ajustados en validación y almacenados en `label_config.json`, personalizables por canal o comunidad.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Moderación en tiempo real de chat de Twitch o YouTube: el modelo procesa cada mensaje y devuelve diez probabilidades; con los umbrales configurados se aplican acciones automáticas (ocultar, avisar o expulsar) con una tasa de falsos positivos del 1,30 % en chat limpio de streamers no vistos.
- Filtrado previo en plataformas de redes sociales: integrado como paso de clasificación antes de la revisión humana, reduce la cola de moderación al filtrar insultos, amenazas y spam con F1 de 0,9085 en datos reales de SNS y Twitch.
- Protección de VTubers frente a doxxing: la etiqueta `privacy_doxxing` detecta intentos de pesca de identidad pasada en los cuatro idiomas asiáticos, con umbral ajustable a 0,20 por defecto.
- Moderación de comunidades de videojuegos: las etiquetas `comparison_flame` y `backseating_spoiler` permiten filtrar comentarios tóxicos entre jugadores y órdenes no solicitadas durante partidas retransmitidas.
- Detección de spam y enlaces fraudulentos: la etiqueta `spam_troll` (umbral 0,35) permite bloquear enlaces de estafa e inundaciones de mensajes en canales con alto volumen.
- Clasificación por lotes para auditoría de contenido: el modelo puede procesar grandes volúmenes de mensajes históricos en una T4 a 138,5 muestras/segundo para generar informes de toxicidad por canal o periodo.
- Detección de riesgo de autolesión: la etiqueta `self_harm` (umbral 0,30) permite derivar mensajes a protocolos de intervención en comunidades de apoyo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| A: plantillas no vistas (n=2.000, 5 idiomas x 10 etiquetas) | Macro PR-AUC | 0,9813 |
| A: plantillas no vistas | Any-Harmful F1 | 0,9453 (Prec 0,9401, Rec 0,9505) |
| A: F1 por idioma | ko / zh-cn / ja / en / zh-tw | 0,985 / 0,950 / 0,937 / 0,932 / 0,922 |
| B: SNS y Twitch reales (n=1.595) | Any-Harmful F1 | 0,9085 (Prec 0,9227, Rec 0,8947) |
| B: PR-AUC por etiqueta | insult / hate / threat / sexual | 0,939 / 0,884 / 0,755 / 0,790 |
| B: F1 por idioma | zh-tw / en / zh-cn / ko | 0,960 / 0,939 / 0,867 / 0,864 |
| C: chat limpio de streamers no vistos (n=1.000) | Tasa de falsos positivos | 1,30 % (13/1.000) |
| Rendimiento en T4 | Throughput | 138,5 muestras/segundo |

Comparativa de la familia Saiji en la suite de 5 pistas (6.545 filas retenidas):

| Modelo | Parametros / Arquitectura | Velocidad (T4) | Pista 1 F1 (HN-FPR) | Pista 2 Spam F1 (AP) | Pista 3 SNS real F1 (AP) | Pista 4 FPR en directo | Pista 5 OOD AP (Qte-FPR) |
|---|---|---:|---:|---:|---:|---:|---:|
| Saiji-278M | 278M mDeBERTa-v3 | 213,3/s | 0,963 (1,4 %) | 0,907 (0,991) | 0,906 (0,965) | 2,20 % | 0,355 (4,0 %) |
| Saiji-0.8B | 0,8B Qwen3.5 | 40,1/s | 0,964 (1,8 %) | 0,916 (0,990) | 0,905 (0,969) | 1,80 % | 0,331 (7,2 %) |
| Saiji-2B | 2B Qwen3.5 | 17,6/s | 0,972 (1,0 %) | 0,964 (0,994) | 0,920 (0,977) | 1,30 % | 0,369 (5,2 %) |
| Saiji-4B | 4B Qwen3.5 | 8,4/s (2xT4) | 0,982 (0,9 %) | 0,950 (0,996) | 0,920 (0,977) | 1,20 % | 0,409 (2,8 %) |
| LiquidAI/d1-2B (zero-shot) | 1,92B LFM3-VL | 6,8/s (fp16) | 0,600-0,734 (20,8-53,9 %) | 0,749 (0,946) | 0,824-0,860 (0,890-0,900) | 20,30-61,80 % | 0,263-0,283 (24,8-88,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en bfloat16 para el modelo fusionado de 0,8B; el adaptador LoRA en 4 bits reduce el consumo por debajo de 1 GB (estimación basada en el tamaño del repositorio de 1,8 GB, no verificada con mediciones propias).
- GPU recomendadas: T4 (138,5 muestras/segundo según el autor), cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090), A100 y H100 para despliegues de alto volumen.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM en bfloat16 o 2 GB en cuantización de 4 bits.
- Opciones de despliegue: `transformers>=5.27.1` con `AutoModelForSequenceClassification` para el modelo fusionado; PEFT y Unsloth para el adaptador LoRA; el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo de clasificación de secuencias su despliegue típico es mediante `transformers` o servidores de inferencia estándar.
- Latencia y throughput: 138,5 muestras/segundo en T4 (modelo fusionado); 40,1 muestras/segundo en la comparativa de la familia Saiji en T4 (la diferencia entre ambas cifras no se explica en la información disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Enfoque | Rendimiento clave |
|---|---|---|---|---|---|---|
| Saiji-0.8B | 0,8B | Qwen3.5 | No disponible | Apache 2.0 | Clasificador de moderación 10 etiquetas, 5 idiomas | F1 0,964 en pista 1; FPR 1,80 % en directo |
| Saiji-278M | 278M | mDeBERTa-v3 | No disponible | Apache 2.0 | Mismo esquema de 10 etiquetas | F1 0,963; FPR 2,20 %; 213,3 muestras/s |
| Saiji-2B | 2B | Qwen3.5 | No disponible | Apache 2.0 | Mismo esquema de 10 etiquetas | F1 0,972; FPR 1,30 %; 17,6 muestras/s |
| LiquidAI/d1-2B | 1,92B | LFM3-VL | No disponible | No disponible en la información | Clasificación zero-shot genérica | F1 0,600-0,734; FPR 20,30-61,80 % |

Saiji-0.8B ocupa un punto intermedio en la familia Saiji: es más preciso que Saiji-278M en datos reales y en la pista de spam, pero más lento (40,1 frente a 213,3 muestras/s en T4). Frente a LiquidAI/d1-2B en modo zero-shot, la diferencia es sustancial en todas las métricas, con especial ventaja en la tasa de falsos positivos en chat limpio (1,80 % frente a 20,30-61,80 %).

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en clasificación de contenido; no genera texto ni responde preguntas.
- Los umbrales por defecto están ajustados para el dominio de streaming y redes sociales; en otros dominios pueden requerir recalibración.
- La cobertura lingüística se limita a japonés, inglés, coreano y chino (simplificado y tradicional); no hay soporte declarado para español ni otras lenguas.
- En la pista 5 (pruebas de confusión OOD con ataques elípticos y contra-discurso), el rendimiento es bajo (AP 0,331, Qte-FPR 7,2 %), lo que indica dificultad para distinguir insultos elípticos de citas benignas o contra-discurso.
- El rendimiento en la etiqueta `threat_violence` es el más débil de las cuatro evaluadas en datos reales (PR-AUC 0,755), por lo que conviene combinarla con revisión humana.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que no se detallan en la información disponible.
- El recuento de parámetros no está verificado y el tamaño de 0,8B procede del nombre del modelo y del modelo base.
- Riesgo de falsos negativos en lenguajes ofuscados o variantes dialectales no representadas en el conjunto de entrenamiento.
- El modelo no ha sido evaluado en dominios distintos de SNS y streaming (por ejemplo, foros técnicos, correo o documentación), por lo que su generalización fuera de ese ámbito es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Saiji-0.8B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B-Base
- Saiji-278M: https://huggingface.co/onemunanoyo/Saiji-278M
- Saiji-2B: https://huggingface.co/onemunanoyo/Saiji-2B
- Saiji-4B: https://huggingface.co/onemunanoyo/Saiji-4B
- LiquidAI/d1-2B (referencia comparativa): https://huggingface.co/LiquidAI/d1-2B
