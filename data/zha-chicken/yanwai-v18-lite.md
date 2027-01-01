# zha-chicken/yanwai-v18-lite

## Resumen

Yanwai v18 Lite (identificador `zha-chicken/yanwai-v18-lite`) es un modelo de clasificación de texto en chino mandarín desarrollado por el usuario zha-chicken, especializado en detección de sarcasmo, acoso en línea, hostilidad y evaluación de seguridad juvenil en conversaciones de múltiples turnos. Está construido sobre el encoder `hfl/chinese-lert-base` de 12 capas y 768 dimensiones, con 124,07 millones de parámetros totales según los metadatos del Hub.

El problema que resuelve es el análisis pragmático fino en chino: distinguir agresiones reales de citas, negaciones, referencias o ironías en contextos conversacionales, algo crítico para plataformas de mensajería, comunidades escolares y sistemas de moderación en tiempo real. El modelo se distribuye en dos formatos, `safetensors` para PyTorch y un ONNX cuantizado en INT8 de 134,79 MiB para ejecución en CPU sin PyTorch.

Su relevancia actual radica en el empaquetado para *edge AI* (con soporte WASM y un runtime ONNX en CPU con latencia de 8,07 ms en inferencia individual y 22,75 ms en ventanas de cinco turnos) y en una licencia Apache-2.0 limpia para uso comercial, respaldada por una auditoría de cero filtración de datos declarada por el autor.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (LERT-Base, 12 capas, dimensión oculta 768) |
| Parámetros totales | 124.380.839 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base LERT-Base suele ser 512 tokens, dato no confirmado en la documentación proporcionada) |
| Tipos de cuantización | FP32/BF16 en `safetensors`; ONNX SmoothQuant INT8 (opset 17) |
| Idiomas soportados | chino mandarín (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8), vocabulario `vocab.txt` de 21.150 tokens |

## Arquitectura y entrenamiento

El modelo hereda el backbone `hfl/chinese-lert-base`, un encoder de 12 capas con dimensión de 768 y 124,07 millones de parámetros. No se documenta en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; al tratarse de un clasificador, el ajuste se realizó sobre cabezas de clasificación específicas para las tareas de detección de sarcasmo, acoso, hostilidad y seguridad juvenil.

La innovación técnica destacable es el formato de entrada nativo para ventanas de conversación con hablantes etiquetados (`predict_chat_window`), que analiza turnos múltiples sin necesidad de resumir con un LLM intermedio. Se menciona también el componente `YanwaiStreamEngine v4` para procesamiento en streaming, con una paridad declarada de error `0.00e+00` y un smoke test de cinco casos superado. El autor publica certificaciones de "fail-closed zero-leakage" sobre 31.067 filas de conjuntos frontera, con 0 fugas duras y 0 clones por pinyin, aunque dicha auditoría es declarada por el propio autor y no verificada de forma independiente.

## Capacidades

- Clasificación de texto en chino orientada a pragmática: sarcasmo, hostilidad, acoso y cita de discurso ajeno.
- Detección de acoso cibernético y hostilidad directa, normalizada y negada.
- Análisis de seguridad juvenil (`YOUTH_WATCH`) y moderación de chats escolares o de campus.
- Evaluación nativa de ventanas conversacionales multiturno con hablantes etiquetados.
- Manejo de variantes ortográficas: pinyin, componenetos de caracteres y neutralización de identidades.
- Ejecución en CPU mediante ONNX Runtime con soporte de WASM para despliegue en *edge*.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni visión; es un modelo puramente de clasificación.

## Casos de uso

- Moderación de chats juveniles y comunidades escolares: procesar ventanas de varios turnos con hablantes etiquetados permite detectar acoso sostenido sin resumir la conversación con un LLM, reduciendo latencia y coste.
- Filtro en tiempo real en apps de mensajería: el ONNX INT8 en CPU (8,07 ms de mediana por inferencia) permite interceptar mensajes hostiles antes de que se muestren, incluso en dispositivos sin GPU.
- Detección de ciberacoso en entornos educativos: el rendimiento declarado de 92,5% de exactitud en `YOUTH_WATCH` con FPR del 0,6% lo hace apto para alertas automáticas con muy pocos falsos positivos.
- Moderación de comentarios en foros y plataformas de contenido: la detección de sarcasmo hostil (`WATCH_CHAT_V16` con 100% en sarcasmo sigiloso en el conjunto declarado) ayuda a capturar agresiones encubiertas que los diccionarios de palabras clave no detectan.
- Análisis de discurso de odio en redes sociales: la combinación de detección de citas de discurso ajeno y negaciones permite distinguir el reporte de una amenaza de la amenaza misma, reduciendo falsos positivos en sistemas de escalado manual.
- Auditoría posterior de conversaciones: el modelo puede ejecutarse por lotes en ONNX sobre registros históricos para clasificar riesgo sin dependencias de PyTorch ni GPU.
- Enrutamiento a revisión humana: con tasas de falsos positivos bajas en contenido neutro, puede usarse como primera etapa de un pipeline de moderación que derivar únicamente casos dudosos a revisión humana.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y la comparativa del propio autor:

| Conjunto | Métrica | Yanwai v18 Lite | Referencia interna (v17-lite, citada como mejora) |
|---|---|---|---|
| HateCheck-Mandarin (3.377, zero-train) | AUC | 0,7953 (+0,0202 vs v17-lite) | 0,7751 |
| HateCheck-Mandarin | BalAcc | 70,2% (+2,2 pp) | 68,0% |
| HateCheck-Mandarin | F1 | 70,5% | no disponible |
| HateCheck (`counter_quote_nh`) | Exactitud | 65,8% (+12,8 pp) | 53,0% |
| PCR-ToxiCN | AUC | 0,7513 (+0,0299) | 0,7214 |
| COLD-5323 | FPR anti-bias | 13,02% (-2,85 pp) | 15,87% |
| COLD-5323 | AUC | 0,9094 (im 0,8688) / BalFPR 4,14% | no disponible |
| SCCD Imp | AUC / F1 | 0,7832 / 0,9175 | no disponible |
| ToxiRewrite | PolFPR / PolRk | 0,8% / 97,0% | no disponible |
| WATCH_CHAT_V16 | Acc / F1 / AUC / FPR | 90,6% / 89,7% / 0,9870 / 0,0% (0/192) | FPR 1,2% |
| YOUTH_WATCH | Acc / F1 / AUC / FPR | 92,5% / 92,4% / 0,9755 / 0,6% | no disponible |

Las cifras proceden únicamente del autor y no se han verificado de forma independiente. No hay resultados publicados en fuentes externas.

## Requisitos de hardware

- VRAM estimada: en `safetensors` FP32, aproximadamente 0,5 GB por los 124,38 millones de parámetros; el ONNX INT8 ocupa 134,79 MiB de disco y requiere alrededor de 0,2 GB de RAM en inferencia.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente (RTX 3050, RTX 4090, A100, H100); el modelo es pequeño y no exige aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer; también en CPU sin problema.
- Opciones de despliegue: ONNX Runtime (CPU), ejecución WASM para *edge*; PyTorch vía `transformers` con `trust_remote_code=True`. vLLM, llama.cpp, Ollama y TGI no se mencionan y no son adecuados para un clasificador de este tipo.
- Latencia: declarada por el autor en CPU de cuarta generación con Medida de 8,07 ms en inferencia individual y 22,75 ms en ventana de cinco turnos de chat; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Tamaño ONNX | HateCheck AUC / BalAcc | PCR AUC / F1 | WATCH_CHAT FPR | YOUTH_WATCH Acc |
|---|---|---|---|---|---|---|
| `zha-chicken/yanwai-v18-lite` | Apache-2.0 | 134,79 MiB (SQ-I8) | 0,7953 / 70,2% | 0,7513 / 44,4% | 0,0% | 92,5% |
| `zha-chicken/yanwai-v18-edge-bge-uploop` | MIT | 16,12 MiB (QAT-I4) | 0,7027 / 64,3% | 0,7050 / 44,7% | 1,6% | 87,2% |
| `zha-chicken/yanwai-v18-edge-bge` | MIT | 16,10 MiB (QAT-I4) | 0,7095 / 65,1% | 0,7064 / 44,5% | 1,6% | 87,0% |
| `zha-chicken/yanwai-v18-watch-10m` | Apache-2.0 | 17,74 MiB (I8) | 0,7463 / 65,2% | no disponible | no disponible | no disponible |

Todos los comparables son variantes del mismo autor y familia; no se dispone de comparativas con clasificadores de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivo para chino (`zh`); no ofrece capacidades multilingües y fallará o degradará fuera de ese idioma.
- Riesgo de alucinación reducido al tratarse de un clasificador, pero sus etiquetas dependen de sesgos del conjunto de entrenamiento; el autor declara tasas de falsos positivos no nulas en contenido neutro (FPR anti-bias 13,02% en COLD-5323).
- Los datos de rendimiento y auditoría son declarados por el autor y no verificados de forma independiente; deben tratarse con cautela en producción.
- La longitud máxima de contexto no está documentada explícitamente; la ventana de turnos conversacionales puede verse limitada por el truncamiento del encoder base.
- Requiere `trust_remote_code=True` en `transformers` para cargar el modelo, lo que implica ejecutar código no auditado del autor en el entorno de inferencia.
- Aunque la licencia Apache-2.0 permite uso comercial, la certificación de "zero-leakage" de datos de entrenamiento es una afirmación del autor; en despliegues regulados convendría validar el origen de los datos.
- No está pensado para generación de texto, resumen ni diálogo; solo devuelve clasificaciones y puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v18-lite
- Repositorio GitHub y nota de versión: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v18
- Modelo base: https://huggingface.co/hfl/chinese-lert-base
- Variantes de la familia citadas en el readme:
  - https://huggingface.co/zha-chicken/yanwai-v18-edge-bge-uploop
  - https://huggingface.co/zha-chicken/yanwai-v18-edge-bge
  - https://huggingface.co/zha-chicken/yanwai-v18-watch-10m
