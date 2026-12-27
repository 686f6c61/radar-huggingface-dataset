# zha-chicken/yanwai-santa-lite-v2

## Resumen

Yanwai Santa Lite-v2 (`zha-chicken/yanwai-santa-lite-v2`) es un modelo encoder de 12 capas y dimensión oculta 768 (123,64 M de parámetros) desarrollado por zha-chicken y afinado sobre `hfl/chinese-lert-base`. Su tarea principal es la clasificación pragmática de texto en chino: detección de sarcasmo, hostilidad implícita, ciberacoso, exclusión indirecta y clasificación emocional, incluyendo casos donde el texto superficial es aparentemente neutro o cortés. Se distribuye con pesos safetensors para `transformers` (con `trust_remote_code`) y un artefacto ONNX cuantizado en INT8 de 133,99 MiB.

El modelo se presenta como el resultado de destilar un ensemble de cinco profesores (hasta 14B) en un encoder compacto, con el objetivo de ejecutar moderación de contenido y análisis de seguridad para jóvenes en CPU o navegador. La model card reporta métricas competitivas frente a versiones propias de mayor tamaño (24 capas y 8B) en los conjuntos COLD, SCCD social_thread y ToxiCloakCN, así como robustez frente a ataques adversariales adaptativos. Su relevancia actual radica en ofrecer una alternativa ligera, con licencia Apache-2.0 y entrenamiento declarado libre de corpus no comerciales, para pipelines de moderación en tiempo real.

El modelo es monolingüe (chino), de solo extracción de características y clasificación, no generativo, y no dispone de descargas ni interacciones registradas en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT/LERT, 12 capas, hidden size 768), con código personalizado (`trust_remote_code`) |
| Parametros totales | 123.644.267 (123,64 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (SmoothQuant ONNX con fallback FP32 Auto-Top-2); pesos FP32 en safetensors |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8), tokenizador `vocab.txt`, `metadata.json` |
| Modelo base | hfl/chinese-lert-base |
| Pipeline | text-classification / feature-extraction |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo LERT (12 capas, `h=768`) derivado de `hfl/chinese-lert-base` de HFL, sobre el que se añaden cabezas de clasificación multicriterio accesibles mediante el método `predict(reply, context, domain, tokenizer)`. La model card describe el entrenamiento como una destilación de un ensemble de cinco profesores con hasta 14B de parámetros, combinada con un paquete de datos de pragmática (`v14_pragmatics_pack_v2`, `feature_version=14`). La versión cuantizada se genera con SmoothQuant a INT8 y mantiene una paridad prácticamente exacta frente a PyTorch FP32 (diferencia máxima de logits entre 0,0104 y 0,0351; AUC 0,9133 en INT8 frente a 0,9132 en FP32 sobre COLD).

No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; al tratarse de una tarea de clasificación, lo relevante es el ajuste supervisado con etiquetas de anotación pragmática. El autor declara pureza comercial del entrenamiento: 0 % de datos CC BY-NC, ausencia de texto de DeepSeek y certificación de cero fugas en seis comprobaciones. El modelo incluye tres cabezas de decisión según la model card, aunque no se especifica su definición interna.

## Capacidades

- Clasificación de sarcasmo e ironía en chino, incluyendo sarcasmo implícito sin marcadores léxicos.
- Detección de hostilidad implícita y agresión encubierta en conversaciones con contexto previo.
- Detección de ciberacoso y acoso entre jóvenes (`youth-safety`).
- Detección de exclusión indirecta y dinámicas de grupo hostiles (`social_thread`).
- Clasificación emocional y de intención pragmática en hilos de conversación.
- Análisis dependiente del contexto: requiere el par `reply` + `context` y un campo `domain` (por ejemplo, `event`).
- Extracción de características y probabilidades por criterio (flags, probabilidad de hostilidad implícita).
- Ejecución en CPU y en navegador mediante ONNX INT8 y demo WASM.
- No dispone de generación de texto, tool calling, capacidades multimodales ni modo de razonamiento extendido.

## Casos de uso

- Moderación de comentarios en foros y redes sociales en chino: el modelo evalúa cada réplica junto con el mensaje al que responde, permitiendo distinguir bromas entre usuarios de hostilidad real y reducir falsos positivos en conversaciones neutras.
- Protección de menores en plataformas educativas o de mensajería: la detección de ciberacoso y exclusión indirecta con contexto permite alertar sobre dinámicas de grupo hostiles que un clasificador por palabra clave no captaría.
- Filtrado previo en pipelines de contenido generado por usuarios: al ejecutarse en CPU con unos 10-35 ms por inferencia en 4 hilos, puede colocarse delante de revisión humana o de modelos generativos más costosos.
- Detección de fraude o review bombing en comercio electrónico: el análisis de sarcasmo y hostilidad en reseñas y respuestas del vendedor ayuda a identificar campañas coordinadas o lenguaje pasivo-agresivo.
- Investigación sociolingüística y de pragmática: el modelo expone probabilidades por criterio, útil para anotar corpus de gran tamaño y estudiar fenómenos como la cortesía aparente con carga hostil.
- Despliegue en el navegador o en dispositivos sin GPU: la versión ONNX INT8 de 133,99 MiB y la demo WASM permiten clasificación local sin enviar texto sensible a servidores externos.
- Monitorización de comunidades de jugadores o chats en vivo: el modelo sobrevive en la model card a 349 de 350 turnos de un ataque adversarial adaptativo, lo que lo hace adecuado para entornos con usuarios que intentan evadir filtros.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de las afirmaciones de la model card; no se han verificado de forma independiente.

| Conjunto | Resultado INT8 / PT | Comparativa declarada |
|---|---|---|
| Tsinghua COLD test (5.323 ejemplos) | AUC 0,9133 / 0,9132; BalF1 0,6831 / 0,6799; BalFPR 4,9 %; anti_bias 15,3 %; ConFPR 1,7 % | +0,32 puntos de AUC, -1,1 pp de FPR y -4,5 pp de anti_bias frente a `yanwai-v12-lite-c2` |
| STAIR-BUPT SCCD social_thread (38.999) | CommAUC 0,8707; Expl 0,8832; Imp 0,7787; TPR@5 % 41,6 %; SessT10 F1 0,9136 | +1,77 puntos Comm y +2,69 puntos Imp frente a la versión lite anterior |
| ToxiCloakCN 0-shot (4.586 × 5) | Completo 0,8220 / 0,7869 / 0,8162; no visto 0,8250 / 0,7785 | +2,23 y +2,18 puntos en no visto |
| Suite H (22 pares de cambio de contexto) | 21/22 TP, 0/22 FP, ROC AUC 0,969 (INT8 0,967), Sarc 12/14, BenFP 0/22 | -2 FP y +2,3 puntos de AUC |
| Sondas IM8 / 31P / Diag31 / Live-30 | IM8 8/8; 31P 30/31; Diag31 31/31; Live-30 24/30 | — |
| Replay histórico bloqueado de 119 casos | 62/119 (52,1 %) INT8; 63/119 (52,9 %) PT | +4 frente a lite v1 |
| Duelo adaptativo DeepSeek R1, ronda 4 | 46/100 (40/100 con tres cabezas) en 349/350 turnos; fp_neutral 0/10; prefix_emoji 7/10 | — |

La model card también afirma que el modelo supera a `yanwai-santa-large` (24 capas) y a `yanwai-santa-teacher-8b` (7,66B) en COLD AUC y SCCD Implicit AUC, pero no se aportan tablas completas con esos modelos.

## Requisitos de hardware

- Inferencia en CPU: el artefacto ONNX INT8 ocupa 133,99 MiB y la model card declara latencias p50 de 9,71 / 29,27 / 34,28 ms en 4 hilos para entradas de 6, 41 y 50 tokens, con aproximadamente 276 MB de RSS.
- Pesos safetensors FP32: el repositorio ocupa 0,6 GB, por lo que la carga en memoria completa es inferior a 1 GB.
- GPU: no se requieren datos concretos de VRAM para GPU; por el tamaño del modelo cabe holgadamente en cualquier GPU de consumo, incluso en tarjetas integradas o en el propio CPU.
- Despliegue: `transformers` con `trust_remote_code=True`, ONNX Runtime para la versión INT8 y el predictor `YanwaiOnnxPredictor` de la librería `zhtone`; también existe una demo WASM en Hugging Face Spaces.
- No se mencionan vLLM, TGI, llama.cpp ni Ollama, que son herramientas orientadas a modelos generativos y no aplican a este encoder.
- Throughput: no disponible más allá de las latencias por inferencia indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-santa-lite-v2 (este modelo) | 123,64 M | No disponible | COLD AUC 0,9133 INT8; SCCD Imp 0,7787 | Apache-2.0 | Hugging Face, ONNX, WASM |
| yanwai-santa-large (24L) | No disponible | No disponible | COLD AUC 0,9070 según la model card | No disponible | Según la model card, en el repositorio del autor |
| yanwai-santa-teacher-8b | 7,66B (según la model card) | No disponible | COLD AUC 0,9118 según la model card | No disponible | Según la model card, en el repositorio del autor |
| yanwai-v12-lite-c2 (12L) | No disponible | No disponible | COLD AUC 0,9127; BalFPR 5,3 % | No disponible | Según la model card, en el repositorio del autor |
| hfl/chinese-lert-base (base) | Aproximadamente 102 M | 512 tokens (referencia de LERT) | No aplica como clasificador de tarea | Apache-2.0 | Hugging Face |

No hay en la información disponible comparaciones con detectores de toxicidad externos como `hfl/chinese-roberta-wwm-ext` afinados u otros clasificadores chinos de acoso; los únicos puntos de referencia son modelos de la propia familia Yanwai.

## Limitaciones y advertencias

- Monolingüe: solo chino (`zh`); su uso en otros idiomas no está soportado.
- Es un modelo de clasificación con código personalizado; no genera texto ni respuestas, por lo que no sirve para tareas conversacionales directas.
- Riesgo de falsos positivos y falsos negativos inherente a la pragmática: la model card reconoce un `anti_bias` del 15,3 % en COLD y un `BalFPR` del 4,9 %, y en el duelo adversarial la tasa de ataque exitoso fue del 13,2 % por turno.
- No se especifican sesgos demográficos ni su evaluación; las métricas de sesgo se limitan al indicador `anti_bias` del conjunto COLD.
- La longitud máxima de contexto no está documentada; aunque el modelo base LERT suele usar 512 tokens, conviene verificar en el código antes de procesar hilos largos.
- La model card afirma entrenamiento 100 % compatible con uso comercial (Apache-2.0 sobre el modelo y el base), pero esta afirmación no es verificable de forma independiente.
- Las cabezas y el umbral de decisión vienen definidos por el método `predict` con `trust_remote_code`; para producción conviene fijar versiones y auditar el código descargado.
- La cuantización INT8 introduce diferencias mínimas en probabilidades (logits con diferencia máxima de 0,0351), aceptables para moderación pero a tener en cuenta si se combina con umbrales muy ajustados.
- Existe un matiz en la model card entre 52,1 % y 63,5 % según la versión de replay; los resultados provienen de evaluaciones internas del autor sin reproducción externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-lite-v2
- Modelo base: https://huggingface.co/hfl/chinese-lert-base
- Repositorio GitHub del proyecto: https://github.com/zha-chicken/yanwai
- Release `yanwai-santa`: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
- Demo WASM en Hugging Face Spaces: https://huggingface.co/spaces/zha-chicken/yanwai
