# zhiwuyazhe-fjr/dual-head-multihop-rag

## Resumen

Dual-Head Multi-Hop RAG (ModernBERT-149M) es un cross-encoder de 149,6 millones de parametros desarrollado por el usuario zhiwuyazhe-fjr, derivado del backbone Alibaba-NLP/gte-reranker-modernbert-base. Su particularidad es que no se limita a puntuar la relevancia de un pasaje: mediante dos cabezas de clasificacion predice simultaneamente la ganancia marginal de recuperar un documento adicional y la suficiencia de la evidencia acumulada, lo que permite decidir que recuperar a continuacion y cuando detener el bucle de recuperacion en pipelines de RAG multi-hop.

El modelo aborda un problema clasico de los sistemas RAG sobre preguntas que requieren encadenar varios saltos de evidencia (HotpotQA, MuSiQue, 2WikiMultihopQA): los recuperadores densos congelados y los rerankers independientes no saben cuando la evidencia ya es suficiente ni que documento falta. Con 149M de parametros, el autor reporta mejoras de hasta +20,8 puntos de F1 frente a GTE congelado, de +2,27 a +17,06 puntos porcentuales frente a reranking independiente afinado y de 9,9 a 13,4 puntos porcentuales frente a un verificador Qwen2.5-7B con selector compartido a umbrales fijos, con una latencia P50 en linea de 1,58 a 2,54 veces menor.

Es relevante ahora porque propone sustituir el coste de un LLM verificador de 7B por un encoder de 149M con dos logits, una arquitectura viable para entornos de produccion con presupuesto de latencia y GPU limitado. El repositorio publica cinco checkpoints con umbrales calibrados y codigo de reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT como cross-encoder con dos cabezas de clasificacion (dual-head) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_length=1024` en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; el repo ocupa 3,0 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Alibaba-NLP/gte-reranker-modernbert-base |
| Tarea (pipeline) | text-ranking / text-classification |
| Pooling | mean |
| Salida | 2 logits: `[marginal_gain_logit, sufficiency_logit]` (aplicar `torch.sigmoid`); el checkpoint `ft_indep_s42` emite 1 logit de relevancia |
| Datasets de entrenamiento | hotpotqa/hotpot_qa, dgslibisey/MuSiQue, xanhho/2WikiMultihopQA |
| Descargas / likes | 165 / 1 |

## Arquitectura y entrenamiento

El modelo parte del backbone ModernBERT de 149M parametros en su variante reranker (`gte-reranker-modernbert-base`) y anade dos cabezas sobre el pooling tipo `mean`. La primera cabeza estima la ganancia marginal de anadir un candidato al contexto ya recuperado; la segunda estima si la evidencia acumulada es suficiente para responder. A partir de estas dos salidas el autor define variantes de seleccion y de parada (`cond_dual_s42`, `cond_dual_errpref_s42`, `cond_dual_errpref_perm_s42`, `cond_dual_perm_s42` y `ft_indep_s42`), con umbrales bloqueados calibrados en desarrollo: `suff_stop` en torno a 0,15-0,65 segun checkpoint y puerta de conflicto (`JC`) con pares tipo `(0,10, 0,80)`.

El entrenamiento se ejecuto en una unica corrida `exp-v3` con semilla 42 y exportacion de cinco checkpoints: 2.630 pasos de actualizacion y 21.040 ejemplos. El pipeline descrito en la model card consta de tres etapas: empaquetado de candidatos con proteccion de candidatos, el encoder dual-head de 149M compartido como selector y verificador, y parada con puerta de conflicto mas recuperacion opcional por BM25. Los datos provienen de HotpotQA, MuSiQue (las particiones con respuesta coinciden con `dgslibisey/MuSiQue`; los 250 items sin respuesta requieren la release oficial MuSiQue-Full) y 2WikiMultihopQA, este ultimo con papel de evaluacion fuera de distribucion. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion.

## Capacidades

- Reranking de pasajes en modo cross-encoder para consultas multi-hop en ingles.
- Seleccion adaptativa de que documento recuperar en el siguiente paso, mediante el logit de ganancia marginal.
- Parada adaptativa del bucle de recuperacion, mediante el logit de suficiencia y umbrales calibrados (`suff_stop`) o puerta de conflicto (`JC`).
- Deteccion de evidencia suficiente para cadenas de hasta cuatro saltos, con tasas de recuperacion completa (FCR) reportadas del 65,5% al 68,5% con JC.
- Abstencion ante preguntas sin respuesta: 70,3% de rechazo en `MuSiQue-Unans` con `cond_dual_errpref_s42` y `suff_stop`.
- Limpieza gruesa de candidatos (`ft_indep_s42`) con un solo logit, que reduce las llamadas a candidatos en MuSiQue un 38,7% (de 74,7 a 45,8) con +0,10 pp de F1 en semilla 42.
- Integracion con `transformers` y soporte declarado de `text-embeddings-inference` (`endpoints_compatible`).
- No dispone de tool calling, generacion de texto, vision ni audio: es un modelo de clasificacion/ranking, no generativo.

## Casos de uso

- Pipeline RAG sobre HotpotQA o 2WikiMultihopQA: el modelo actua como selector y verificador en cada iteracion, puntuando candidatos por ganancia marginal y decidiendo si continuar la recuperacion; con 149M parametros sustituye a un LLM verificador de 7B con latencia P50 de 348 ms frente a 701 ms en MuSiQue.
- Control de bucle en agentes de busqueda documental: la cabeza de suficiencia con umbral `suff_stop` (0,65 en el checkpoint raiz) permite cerrar la recuperacion cuando la evidencia acumulada basta, evitando iteraciones innecesarias y ahorrando hasta 1.981 tokens de entrada por consulta en MuSiQue segun la model card.
- Pre-filtrado de candidatos en sistemas de recuperacion de dos etapas: el checkpoint `ft_indep_s42`, con un unico logit de relevancia, recorta un 38,7% de las llamadas a candidatos en MuSiQue con una perdida de F1 de 0,10 pp, util como etapa barata previa al reranker dual-head.
- Atencion al cliente con base de conocimiento multihop: cuando la respuesta exige combinar dos o tres documentos, la combinacion de ganancia marginal y suficiencia evita respuestas parciales; el trade-off documentado es menor rechazo de preguntas sin respuesta (68,0% frente al 96,0% de Qwen2.5-7B self-check).
- Despliegue en GPU de consumo o CPU: al tratarse de un encoder ModernBERT de 149M con secuencias de 1024 tokens, puede servirse en una sola GPU consumer (por ejemplo RTX 4090) o incluso en CPU para cargas por lotes, sin depender de un LLM de 7B en la ruta critica.
- Evaluacion comparativa de recuperadores: el repositorio incluye codigo de reproduccion y resumenes JSON saneados de `exp-v3` con metricas F1, EM, FCR, ECE y latencia P50, util como banco de pruebas para comparar recuperadores densos congelados frente a rerankers afinados.
- Investigacion sobre calibracion y parada adaptativa: los checkpoints publicados con distintos umbrales bloqueados permiten estudiar el compromiso entre tasa de acierto en cuatro saltos, ECE y abstencion, con tasas de error de rango en cuatro saltos de 2,4% a 3,6% en `cond_dual_errpref_perm_s42`.

## Benchmarks y rendimiento

Datos publicados en la model card (corrida `exp-v3`, salvo indicacion; las metricas de la fila de variantes son medias de 3 semillas cuando se indica):

| Modelo / baseline | Parametros | HP F1 (3s, n=500) | MQ F1 (3s, n=500) | 2W-C F1 (3s, n=500) | Llama-3.1-8B HP EM (s42, n=500) | P50 en linea MQ (s42, n=100) |
|---|---:|---:|---:|---:|---:|---:|
| `frozen_gte` (zero-shot, k=2, 1 eval) | 149M | 0,8430 | 0,5825 | 0,7277 | no disponible | no disponible |
| `ft_indep` (afinado, k=2) | 149M | 0,8990 | 0,6690 | 0,7254 | 57,2% | 164 ms |
| `Qwen2.5-7B Self-Check` (tau=0,50, s42 n=150) | ~7,61B | 0,7713 | 0,6577 | no disponible | no disponible | 701 ms |
| `cond_dual + Conflict Gate` (propio) | 149M | 0,9205 | 0,7667 | 0,9355 | 61,4% | 348 ms |
| `cond_dual_errpref_perm` (`suff_stop`) (propio) | 149M | 0,9330 | 0,7671 | 0,8727 | 62,4% | no disponible |
| `cond_dual_errpref_perm + Conflict Gate` (propio) | 149M | 0,9365 | 0,7735 | 0,9134 | no disponible | no disponible |

Notas de la model card sobre el alcance de las cifras:

- `Qwen2.5-7B Self-Check` (tau=0,50) y el `cond_dual suff_stop` de 149M (tau=0,65) comparten el mismo selector `cond_dual_s42` basado en ganancia y difieren en la verificacion de parada; en subconjuntos de 150 items con semilla 42, el modelo de 149M alcanza 0,9047 / 0,7568 / 0,9003 en HotpotQA / MuSiQue / 2Wiki frente a 0,7713 / 0,6577 / 0,7663, con ahorros de 968 / 1.981 / 1.618 tokens de entrada extra por consulta y latencia P50 en linea de 277 ms frente a 701 ms en MuSiQue.
- Referencia: Llama-3.1-8B sobre evidencia oro de HotpotQA obtiene 62,6% EM.
- Compromiso declarado: en `MuSiQue-Unans` (n=100), el verificador de 7B logra mayor rechazo (96,0% frente a 68,0%).
- Las metricas destacadas de cada variante corresponden a medias de 3 semillas, mientras que los umbrales son los calibrados en desarrollo con semilla 42; por ejemplo, `cond_dual_s42` con JC en 2Wiki-Confirm logra 0,9292 F1 / 60,7% FCR en cuatro saltos frente a la media de 0,9355 / 66,0%.

Mejoras agregadas reportadas por el autor: hasta +20,8 puntos de F1 por divergencia de calibracion (Para-F1) frente a GTE congelado (condicion `cond_dual` con puerta de conflicto en 2Wiki-Confirm), de +2,27 a 17,06 pp frente a reranking independiente afinado (`suff_stop`, hasta +21,00 pp con puerta de conflicto) y de 9,9 a 13,4 pp frente a Qwen2.5-7B con prompt a umbrales fijos, con aceleracion de 1,58 a 2,54 veces en latencia P50 en linea.

## Requisitos de hardware

- VRAM estimada: con pesos safetensors en precisión nativa de 149,6M parametros, el modelo ocupa alrededor de 0,6 GB en float32 y unos 0,3 GB en float16; a eso se suma la memoria de activaciones, que depende del lote y de los 1024 tokens de longitud maxima. El repositorio completo ocupa 3,0 GB porque incluye cinco checkpoints, no por el tamano de un unico checkpoint.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en lote pequeno; encajan A100, H100, L40S, A10G, T4, RTX 4090, RTX 3090 y similares.
- GPU de consumo: si, cabe sin problemas en RTX 4090, RTX 3090, RTX 4070 y tarjetas de gama media; incluso en iGPU o CPU con llama.cpp u ONNX para cargas por lotes no interactivas, siempre que se tolere mayor latencia.
- Opciones de despliegue: `transformers` (quickstart oficial con `subfolder` para elegir checkpoint), `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el Hub), y despliegue tipo servidor compatible con endpoints del Hub (`endpoints_compatible`). No se documenta soporte nativo de vLLM, TGI ni Ollama en la informacion disponible; al ser un modelo no generativo de clasificacion, la ruta recomendada es `transformers` o TEI.
- Latencia y throughput: la model card reporta latencias P50 en linea de 164 ms (`ft_indep`), 277 ms (`cond_dual suff_stop`), 348 ms (`cond_dual + Conflict Gate`) y 701 ms (`Qwen2.5-7B Self-Check`) en MuSiQue con n=100 y semilla 42. No se publican cifras de throughput (tokens por segundo o peticiones por segundo) en la informacion disponible.
- Requisito de secuencia: las entradas deben caber en 1024 tokens; para contextos mas largos de evidencia concatenada hay que truncar o particionar.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Metricas clave | Licencia | Estado |
|---|---:|---|---:|---|---|---|
| `dual-head-multihop-rag` (este) | 149M | Cross-encoder ModernBERT dual-head (selector + verificador) | 1024 tokens | HP F1 0,9365; MQ F1 0,7735; 2W-C F1 0,9355 (3 semillas) | Apache-2.0 | Publico en el Hub (165 descargas, 1 like) |
| `Alibaba-NLP/gte-reranker-modernbert-base` (base) | 149M | Cross-encoder ModernBERT de relevancia | no especificado en la informacion disponible | En configuracion congelada k=2: HP F1 0,8430; MQ F1 0,5825; 2W-C F1 0,7277 | no disponible en la informacion suministrada | Modelo base reconocido |
| `ft_indep` (variante del mismo repo) | 149M | Reranker independiente de un solo logit | 1024 tokens | HP F1 0,8990; MQ F1 0,6690; 2W-C F1 0,7254 | Apache-2.0 | Incluido en `variants/` |
| `Qwen2.5-7B Self-Check` | ~7,61B | LLM generativo como verificador promptado | no disponible | HP F1 0,7713; MQ F1 0,6577; P50 701 ms en MuSiQue | no aplica como licencia del repo; licencia propia de Qwen2.5 | Baseline generativo |

La comparativa muestra que el modelo de 149M supera al reranker base congelado y al reranker independiente afinado en las tres colecciones multi-hop, y supera a Qwen2.5-7B como verificador a umbral fijo en F1 y latencia a costa de un rechazo de preguntas sin respuesta bastante menor (68,0% frente a 96,0%).

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); cualquier uso en castellano u otros idiomas no esta validado y probablemente degrada el rendimiento.
- Ventana de 1024 tokens: la evidencia concatenada debe truncarse o empaquetarse con cuidado; los scripts de empaquetado con proteccion de candidatos son parte del pipeline del autor, no de la inferencia directa.
- Menor rechazo de preguntas sin respuesta frente al verificador de 7B (68,0% frente a 96,0% en `MuSiQue-Unans`, n=100); en produccion puede hacer falta un umbral adicional o un filtro independiente.
- Las metricas destacadas son medias de 3 semillas y los umbrales son valores bloqueados de semilla 42; combinar valores de distintas filas o checkpoints invalida la comparacion, y el autor indica explicitamente que la cifra del checkpoint raiz con JC es 0,9292 F1 frente a la media de 0,9355.
- Dependencia de distribucion: 2WikiMultihopQA es evaluacion fuera de distribucion y los 250 items sin respuesta de MuSiQue requieren la release oficial MuSiQue-Full; las cifras reportadas no deben extrapolarse a dominios no vistos.
- No es un modelo generativo: no produce respuestas, no hace tool calling y no puede usarse como lector; requiere un lector aparte (por ejemplo un LLM) y un recuperador denso o BM25.
- Riesgo de calibracion por dominio: los umbrales `suff_stop` y `JC` estan calibrados en desarrollo sobre los tres conjuntos; en corpus nuevos conviene recalibrarlos, y el autor reporta diferencias de ECE y de tasa de flip entre variantes (2,4%-3,6% de error de rango en cuatro saltos, 2,83% de tasa de flip en 2Wiki-Confirm).
- Alucinacion: como clasificador no genera texto, pero una puntuacion de suficiencia falsamente alta puede truncar la recuperacion y propiciar respuestas incompletas o erroneas generadas por el lector; el uso de la puerta de conflicto reduce este riesgo a cambio de latencia.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no hay restricciones adicionales declaradas, pero el modelo hereda los terminos y las consideraciones del backbone `Alibaba-NLP/gte-reranker-modernbert-base`, cuya licencia recomienda verificar.
- Repositorio reciente (creado el 26-12-2026) y con adopcion baja (165 descargas, 1 like): no hay validacion independiente de los resultados reportados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiwuyazhe-fjr/dual-head-multihop-rag
- Codigo y reproduccion (GitHub): https://github.com/zhiwuyazhe-fjr/dual-head-multihop-rag
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset MuSiQue: https://huggingface.co/datasets/dgslibisey/MuSiQue
- Dataset 2WikiMultihopQA: https://huggingface.co/datasets/xanhho/2WikiMultihopQA
- Ejemplo de despliegue con text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference (referencia de la etiqueta `text-embeddings-inference` del modelo)
