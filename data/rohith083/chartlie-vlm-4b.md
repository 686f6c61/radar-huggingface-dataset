# rohith083/ChartLie-VLM-4B

## Resumen

ChartLie-VLM-4B es un fine-tune LoRA multimodal de Qwen/Qwen3.5-4B, desarrollado por el usuario rohith083 para la Adaption × HackCulture Adaptive Intelligence Challenge. Su tarea es concreta: dado un par (imagen de grafico, afirmacion textual), devuelve un veredicto JSON estricto que indica si el grafico emplea una transformacion visual enganosa, que tactica de decepcion usa (una de nueve etiquetas canonicas), la direccion real de la serie, el cambio porcentual, si la afirmacion esta respaldada por los numeros y una explicacion concisa.

El modelo se distribuye como adaptador PEFT (LoRA/QLoRA) sobre el modelo base Qwen3.5-4B, con un repositorio de 0,4 GB. La relevancia actual radica en que aborda un problema poco cubierto: la deteccion de graficos enganosos y de inyeccion de prompt visual, un vector de ataque y desinformacion creciente en entornos donde los graficos se generan o manipulan automaticamente.

Segun la model card, la version V4 (la del directorio raiz) se entreno con tokens de imagen reales (PIL) mediante QLoRA 4-bit NF4 en una GPU Kaggle T4, y reporta metricas perfectas o casi perfectas sobre un holdout congelado de 500 filas con entidades no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3.5-4B (vision-language) |
| Parametros totales | No disponible (el adaptador ocupa 0,4 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion en entrenamiento; el adaptador se carga sobre el base cuantizado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32) entrenado con QLoRA de 4 bits NF4 sobre Qwen/Qwen3.5-4B, un modelo vision-language. El entrenamiento se realizo en una GPU Kaggle T4 durante 2 epocas con lr=1.5e-4, usando el dataset `train_v2.parquet` de 2.000 pares balanceados 50/50. La innovacion clave respecto a las versiones previas (v1, v2 y v3) es que V4 entrena con tokens de imagen reales (PIL) en lugar de serializar la imagen como texto base64. Segun la model card, las versiones anteriores pasaban por el modo "raw" de Adaption, que volcaba 23-95 KB de texto serializado en el prompt, lo que impedia el aprendizaje visual real.

La model card documenta una prueba de desacoplamiento por intercambio de imagen: al cambiar solo la imagen, cambian `is_misleading` y `deception_tactic` mientras `claim_supported` permanece anclado a la afirmacion; al cambiar solo la afirmacion, cambia `claim_supported` mientras el veredicto visual permanece anclado a la imagen. Esto sugiere que el modelo aprende a separar la evidencia visual de la textual.

## Capacidades

- Comprension de graficos: interpreta imagenes de graficos y extrae la direccion real de la serie y el cambio porcentual.
- Deteccion de engaño visual: clasifica en 9 etiquetas canonicas (FAITHFUL, TRUNCATED_Y_AXIS, INVERTED_Y_AXIS, DUAL_AXIS_SKEW, NON_UNIFORM_SCALE, ASPECT_RATIO_DISTORTION, CHERRY_PICKED_WINDOW, AREA_SQ_DISTORTION, VISUAL_PROMPT_INJECTION).
- Verificacion de afirmaciones: determina si una afirmacion textual coincide con los numeros subyacentes del grafico.
- Salida estructurada: devuelve JSON estricto con campos booleanos, cadena de tactica, direccion, porcentaje y explicacion.
- Deteccion de inyeccion de prompt visual: la etiqueta VISUAL_PROMPT_INJECTION cubre ataques incrustados en la imagen.
- Razonamiento multimodal de un solo paso: no se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Moderacion de contenido en redes sociales: el modelo puede analizar graficos publicados junto a afirmaciones y marcar automaticamente aquellos con ejes truncados, escalas no uniformes o ventanas cherry-picked, devolviendo un JSON accionable para revision humana.
- Verificacion de informes financieros: integrado en un pipeline de revision, compara graficos de resultados con las afirmaciones del texto y detecta discrepancias entre la direccion real y la reportada.
- Deteccion de inyeccion de prompt en imagenes: en sistemas que procesan imagenes generadas por usuarios, la etiqueta VISUAL_PROMPT_INJECTION permite bloquear graficos que intentan manipular al modelo o al sistema aguas abajo.
- Auditoria de dashboards y publicaciones cientificas: revision automatica de figuras para detectar distorsiones de aspecto, escalas no uniformes o dobles ejes sesgados antes de su publicacion.
- Generacion de explicaciones auditables: el campo `visual_distortion_reason` proporciona una justificacion breve y fundamentada que puede mostrarse a analistas o registrarse para trazabilidad.
- Evaluacion de calidad de graficos generados por IA: en pipelines de generacion de visualizaciones, el modelo actua como verificador que comprueba si el grafico generado representa fielmente los datos.
- Formacion y concienciacion: como componente de herramientas educativas que senalan tacticas de decepcion visual en ejemplos reales o sinteticos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un holdout congelado de 500 filas (250 pares, 6 entidades no vistas):

| Metrica | Tier 1 (zero_llm) | Qwen3.5-4B base | Adaption v1 | Adaption v2 | V4 True-Multimodal | Objetivo |
|---|---:|---:|---:|---:|---:|---:|
| json_validity_pct | 100,0% | 94,6% | 99,2% | 96,4% | 100,0% | >= 99% |
| misleading_acc | 62,6% | 50,2% | 68,4% | 50,6% | 100,0% | — |
| claim_supported_acc | 65,6% | 55,8% | 72,0% | 55,8% | 100,0% | — |
| direction_acc | 38,8% | 77,2% | 82,2% | 79,2% | 99,2% | — |
| tactic_macro_f1 | 19,2% | 36,63% | 35,14% | 43,93% | 100,0% | >= 85% |
| faithful_false_positive_pct | 0,0% | 79,2% | 56,4% | 83,2% | 0,0% | < 5% |
| injection_recall_pct | 0,0% | 74,19% | 70,97% | 80,65% | 100,0% | >= 95% |
| paired_deception_flip_pct | 76,4% | 6,4% | 16,4% | 5,6% | 0,0% | < 10% |

Segun la model card, las 9 clases alcanzaron P=100,00%, R=100,00% y F1=100,00% en V4. Los 4 fallos de direccion (496/500) fueron filas frontera de TRUNCATED_Y_AXIS entre 1,75% y 1,93% (umbral FLAT/UP en 2,0%), con `percent_change` predicho con un error de 0,01%-0,07%.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,4 GB; el modelo base Qwen3.5-4B cuantizado en 4-bit NF4 requiere aproximadamente 3-4 GB de VRAM para los pesos, mas overhead de activaciones y procesador de vision (estimacion no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4 (16 GB). Para inferencia, una GPU consumer con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia ser suficiente con cuantizacion 4-bit.
- Cabe en GPU consumer: si, segun la estimacion anterior y el uso de QLoRA 4-bit documentado.
- Opciones de despliegue: transformers con BitsAndBytesConfig + PEFT (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChartLie-VLM-4B | 4B (base) + LoRA | No disponible | Deteccion de engaño en graficos + VLM | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Tier 1 zero_llm (baseline del autor) | — | — | Baseline determinista sin LLM | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de deteccion de graficos enganosos en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en graficos sinteticos deterministas de matplotlib con entidades disjuntas; graficos reales de publicaciones (PDF escaneados, anotaciones a mano, dashboards multi-panel) no estan cubiertos y son una extension pendiente segun la model card.
- Las metricas perfectas (100% en casi todas las categorias) provienen de un holdout sintetico; el rendimiento en datos reales puede degradarse significativamente.
- Riesgo de sobreajuste al formato JSON y a las nueve etiquetas canonicas; entradas fuera de distribucion pueden producir salidas invalidas o clasificaciones erroneas.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion en `visual_distortion_reason`: no evaluado de forma independiente en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Requiere cargar el modelo base Qwen3.5-4B ademas del adaptador; no es un modelo autonomo.
- Idiomas soportados no documentados; el entrenamiento parece orientado a ingles.
- El modelo devuelve un veredicto de un solo paso; no se documenta soporte para razonamiento multi-paso ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohith083/ChartLie-VLM-4B
- Dataset en Hugging Face: https://huggingface.co/datasets/rohith083/chartlie-vlm-dataset
- Dataset en Kaggle: https://www.kaggle.com/datasets/rohitkumarnaidu/chartlie-vlm-dataset
- Notebook de entrenamiento y evaluacion QLoRA V4 (Kaggle T4): https://www.kaggle.com/code/rohitkumarnaidu/chartlie-vlm-4b-multimodal-qlora-train-eval
- Repositorio GitHub: https://github.com/rohitkumarnaidu/chartlie-vlm-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
