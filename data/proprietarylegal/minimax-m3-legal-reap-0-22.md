# ProprietaryLegal/minimax-m3-legal-reap-0.22

## Resumen

MiniMax-M3 Legal REAP 0.22 es un checkpoint derivado de MiniMax-M3, publicado por PLI Labs (el brazo de investigación abierta de Proprietary Legal Intelligence). Se trata de una poda (*prune*) sobre el modelo base que elimina el 22 % de los expertos enrutados en 57 capas dispersas y descarta por completo la torre de visión, dejando un modelo solo de texto orientado a investigación en redacción y revisión legal.

El modelo base MiniMax-M3 es un *mixture-of-experts* de unos 428 000 millones de parámetros totales y aproximadamente 23 000 millones activos. Tras la poda, el inventario del Hub arroja 335 284 628 283 parámetros. La selección de expertos a eliminar se realizó combinando pesos de router y magnitudes de activación con el método REAP (arXiv:2510.13999) sobre un conjunto de calibración privado de 975 filas en 13 grupos por longitud y tarea.

Es relevante ahora como material de estudio reproducible sobre pruning de MoE a gran escala: incluye planes de corte con hash, ficheros de procedencia y un serializador que reescribe un *shard* cada vez. No obstante, el propio autor advierte de que el checkpoint no fue reparado con entrenamiento posterior, de que las comprobaciones de KL y fidelidad en *held-out* nunca se completaron y de que no hay puntuaciones publicadas de benchmarks legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), atención dispersa, 60 capas |
| Parametros totales | 335 284 628 283 (inventario del Hub; estimación original ~330B) |
| Parametros activos | No disponible (el base declara ~23B activos antes de la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; compatible con bitsandbytes 4-bit NF4 (`load_in_4bit=True`, `bnb_4bit_quant_type="nf4"`); sin GGUF publicado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MiniMax Community License (`license: other`, `license_name: minimax-community`) |
| Formato de pesos | Safetensors (126 shards, expertos separados), BF16 |

Datos adicionales del checkpoint: fracción objetivo eliminada 0,22 en 57 capas dispersas; semilla 42; plan de corte con hash `2e71105f68e30c81073623dc613448c24e94c06356d82414b9db86a78dd020c8`; tamaño del repositorio 670,6 GB; datos indexados de tensores 670 639 198 956 bytes (unos 624,6 GiB); estado en `reap_prune_status.json`: `SERIALIZED_UNVERIFIED`.

## Arquitectura y entrenamiento

El modelo base MiniMax-M3 es un transformer MoE de 60 capas: las capas densas 0–2 permanecen intactas y las capas 3–59 conservan un experto compartido más enrutamiento sigmoide *top-four*. Cada capa dispersa del checkpoint podado mantiene entre 89 y 111 de sus 128 expertos enrutados, según `reap_adaptive_retained_experts_by_layer` en `config.json`. Se conservan la atención dispersa, las normalizaciones y los *embeddings*. Los pesos de router y el sesgo se recortaron sin renormalizarlos.

La poda sigue el método REAP: se combinan pesos de router con magnitudes de activación usando un conjunto de calibración privado de 975 filas en 13 grupos por longitud y tarea (redacción, resúmenes, revisión adversarial, abstención y transcripciones largas, con peso extra para redacción y recuentos mínimos para proteger capas con pocas observaciones). El estudio original no encontró un umbral seguro de poda y halló poca similitud entre pesos de expertos; exploró cortes en el rango 0,16–0,25. El serializador reescribió un *shard* cada vez, con un búfer de shard más un tensor en memoria.

Este checkpoint **no fue reparado con entrenamiento posterior**: la ejecución de recuperación propuesta no cabía en la memoria de entrenamiento disponible. No consta RLHF ni DPO posterior. Aunque la configuración menciona predicción multi-token (MTP), el índice no lista pesos MTP separados. La conversión base a BF16 no tiene *pin* de revisión *upstream* registrado; los hashes y recuentos están en `reap_prune_provenance.json`.

Sobre la carga: el repositorio incluye tokenizador, plantilla de chat y `modeling_minimax_m3_vl_split.py`, que depende de las clases nativas MiniMax M3 VL de Transformers (documentación de la versión 5.12.0). Un cargador debe fijar la anchura de cada capa desde `reap_adaptive_retained_experts_by_layer` antes de construir los expertos; el módulo incluido usa una anchura global de 111 salvo adaptación. `trust_remote_code=True` por sí solo no realiza ese paso y no se suministra un cargador independiente.

## Capacidades

- Generación de texto en inglés con formato conversacional (plantilla de chat incluida).
- Razonamiento sobre documentos legales largos, orientado a redacción, resúmenes, revisión adversarial y abstención según el esquema de calibración declarado.
- Capacidad de enrutamiento disperso *top-four* con experto compartido en las capas 3–59.
- Compatible con cuantización 4-bit NF4 mediante bitsandbytes, con construcción de máscaras dispersas cuando sea necesario.
- No incluye torre de visión ni proyector: sin capacidades multimodales en este checkpoint.
- No se declara soporte de *tool calling*, agentes ni razonamiento multi-paso.
- Sin capacidades conocidas de audio, *thinking mode* ni idiomas distintos del inglés.

## Casos de uso

- Investigación reproducible en poda de MoE: el checkpoint sirve para reproducir el corte mediante el plan con hash y `reap_prune_provenance.json`, comparando el comportamiento del modelo frente a MiniMax-M3 con el mismo cargador y la misma semilla.
- Estudio de degradación por poda: usar el corte 0,22 y (si se dispone) el 0,25 publicado dos días después, comparando ambos frente al base en tareas de redacción y resúmenes, con evaluación humana o con jueces externos.
- Experimentos de cuantización: cargar dos versiones (BF16 y 4-bit NF4 con bitsandbytes) y medir la pérdida de fidelidad factual en documentos largos, dado que el propio autor validó la equivalencia de reenvío solo en BF16 frente a expertos empaquetados.
- Evaluación de riesgos de abstención: el conjunto de calibración incluía grupos de abstención; el modelo puede probarse para medir su tasa de señalar evidencia ausente en transcripciones y contratos largos.
- Pruebas de infraestructura de despliegue a gran escala: sirve para validar pipelines de carga por *shards* de safetensors, gestión de memoria con expertos separados y perfilado de ancho variable por capa.
- Línea base negativa en investigación legal: como el autor no publica benchmarks legales, el checkpoint es útil para construir conjuntos de evaluación propios que testen alucinación, pérdida de hechos y errores de fuente antes de plantear cualquier uso práctico.

No está autorizado su uso en producción, asesoramiento legal ni presentaciones sin revisión, según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No legal benchmark scores are published for this checkpoint". Tampoco hay comprobaciones completadas de KL en *held-out* ni de fidelidad. La única validación declarada es que la comparación de reenvío en BF16 contra expertos empaquetados dio resultados idénticos y enrutamiento *top-k* equivalente, lo que no informa sobre precisión legal.

## Requisitos de hardware

- En BF16, los pesos ocupan 671 GB (625 GiB); el repositorio completo son 670,6 GB en 126 *shards*.
- Inferencia en BF16 requiere un nodo multi-GPU: al menos 8 GPU con 80 GB de VRAM (H100/A100) solo para pesos, más caché KV y activaciones, lo que hace insuficiente un nodo de 640 GB en BF16.
- Con cuantización 4-bit NF4 (bitsandbytes) el peso estimado baja aproximadamente a unos 170–175 GB, lo que cabe en un nodo de 4 GPU de 80 GB con margen limitado para caché KV.
- No cabe en GPUs de consumo: una RTX 4090 (24 GB) ni siquiera aproxima el espacio necesario ni en 4-bit.
- Opciones de despliegue: no hay GGUF ni soporte documentado en llama.cpp; el repositorio declara compatibilidad con `endpoints_compatible` en el Hub y se apoya en Transformers nativo (classes MiniMax M3 VL) más `trust_remote_code`. No se documenta despliegue con vLLM, TGI ni Ollama.
- Latencia y *throughput*: no disponibles. No se publican cifras de rendimiento ni tiempos de carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-M3 Legal REAP 0.22 | ~335B (inventario Hub); activos no disponibles | No disponible | MiniMax Community | Hugging Face, BF16, sin GGUF | Solo texto, sin torre de visión, sin reparación posterior |
| MiniMax-M3 (base) | ~428B, ~23B activos | No disponible | MiniMax Community | Hugging Face | Modelo de partida; incluye capacidad VL |
| MiniMax-M3 Legal REAP 0.25 | No disponible | No disponible | MiniMax Community | Hugging Face | 25 GB menor, publicado dos días después; sin comparación publicada |
| Línea base de prunes REAP en Qwen | No disponible | No disponible | No disponible | Colección de PLI Labs | Incluye una variante ejecutable con llama.cpp según el autor |

No hay resultados de benchmarks publicados que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- El fichero `reap_prune_status.json` marca el estado como `SERIALIZED_UNVERIFIED`: el serializado no está verificado.
- Fluenten las respuestas no garantiza corrección: "Fluent answers can lose facts, misstate sources or fail to flag missing evidence". Es un riesgo explícito de alucinación y de errores de fuente.
- La model card prohíbe el uso en producción, en asesoramiento legal y en presentaciones sin revisión ("Do not use this model for production, advice or unchecked filings").
- No se completaron las comprobaciones de KL en *held-out* ni de fidelidad; la ejecución de recuperación con entrenamiento posterior no cabía en memoria.
- Licencia: MiniMax Community License. Los productos y servicios comerciales requieren atribución prominente y aviso único a MiniMax; si los ingresos anuales superan 20 millones de dólares, se requiere autorización escrita previa.
- La poda no garantiza degradación acotada: el estudio original no estableció un umbral seguro y halló poca similitud entre pesos de expertos.
- Los pesos de router y sesgo se recortaron sin renormalizar, lo que puede alterar calibración de enrutamiento.
- Limitación de idioma: solo inglés.
- Carga delicada: requiere fijar la anchura por capa desde `config.json` antes de construir expertos y depender de las clases nativas de Transformers 5.12.0; no hay cargador independiente.
- La conversión base a BF16 carece de *pin* de revisión *upstream*.
- Los *shards* de safetensors son 126 y el repositorio ocupa 670,6 GB; descargar y servir requiere planificación de almacenamiento.
- El nombre del modelo (0.22) indica la fracción eliminada, no una versión ni una puntuación; el 0.25 es un corte distinto sin comparativa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.22
- Licencia: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.22/blob/main/LICENSE
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3
- Checkpoint 0.25: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.25
- Colección de prunes legales: https://huggingface.co/collections/ProprietaryLegal/legal-reap-prunes-minimax-and-qwen-6adb78fc5dfb6f3e251dccfa
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- Documentación REAP en GitHub: https://github.com/ProprietaryLegal/pli-labs/tree/main/reaps
- Artículo REAP: https://arxiv.org/abs/2510.13999
- Transformers MiniMax M3 VL: https://huggingface.co/docs/transformers/v5.12.0/en/model_doc/minimax_m3_vl
- Contacto: nick@proprietarylegal.com
