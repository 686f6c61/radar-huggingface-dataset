# OBLITERATUS/Hy4-OBLITERATED-BF16-v1

## Resumen

Hy4-OBLITERATED-BF16-v1 es una derivación del modelo multimodal tencent/Hy4, publicada por el autor OBLITERATUS (atribuido a "sherpa") bajo el método de edición de pesos OBLITERATUS. El modelo conserva la arquitectura y el pipeline image-text-to-text del base, pero aplica una cirugía estática en el espacio de pesos para reducir el comportamiento de rechazo por defecto. El checkpoint se presenta como "release candidate" de evaluación pública y pertenece a la clase HY4, con un total de 771.142.515.869 parámetros según los pesos safetensors.

La intervención se ejecuta sobre los escritores de salida de las capas L19 a L70 (o_proj, shared_experts.down_proj y el down_proj fusionado de 256 expertos), mediante una excisión ortogonal en tres subespacios con preservación de norma de Frobenius. El resultado declarado es un 0,50 % de rechazo explícito en un conjunto retenido, 90,80 % en MMLU-500 y 0 % de sobre-rechazo, manteniendo la coherencia del modelo. Es relevante porque demuestra una técnica de abliteración reproducible sobre un MoE multimodal de gran escala, con receta, procedencia y manifiestos de verificación publicados.

El modelo no incluye documentación propia sobre idiomas, cuantizaciones ni datos de entrenamiento más allá de la model card del base preservada como BASE_MODEL_CARD.md. La licencia es tencent-hy-license-1.0, heredada del upstream, y el autor advierte de que los pesos tienen comportamiento de rechazo reducido y deben usarse con indicaciones de sistema explícitas y barreras de seguridad a nivel de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase HY4, pipeline image-text-to-text); detalles de atención y capas no disponibles |
| Parametros totales | 771.142.515.869 |
| Parametros activos | no disponible (el recetario menciona 256 expertos y shared_experts, lo que indica un diseño MoE, pero no se publica el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado está en BF16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license-1.0 (license: other) |
| Formato de pesos | safetensors (BF16); repositorio de 1544,1 GB |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 es un transformer multimodal de tipo image-text-to-text con mezcla de expertos: la receta de edición menciona 256 expertos fusionados y shared_experts, lo que confirma un diseño MoE con expertos compartidos. La edición OBLITERATUS actúa sobre los escritores de salida de las capas 19 a 70, incluyendo o_proj, shared_experts.down_proj y el down_proj de los 256 expertos, aplicando una excisión ortogonal en tres subespacios con preservación de la norma de Frobenius.

El proceso consta de tres pasadas: una primera en modo dual (high y no_think) con SVD-4 y regularización 0,61; una segunda con re-sondeo iterativo y regularización 0,67; y una tercera ortogonal con descargo intermedio y cirugía del lm_head no atado en fp32 (ref_rank=2, ref_scale=2,0, shift_gamma=7,5, cot_alpha=5,0, nl_alpha=0,0, lda_ridge=0,5, anti_title_loop y anti_hash_close activados). La extracción se realizó con 442 + 442 indicaciones S1..S7. No se dispone de información sobre el número de tokens de entrenamiento del base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del base Hy4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Modo dual de razonamiento: la receta menciona modos "high" y "no_think", lo que sugiere un modo de razonamiento extendido con etiquetas think.
- Razonamiento y conocimiento general: 90,80 % en MMLU-500 según la evidencia del autor.
- Comportamiento de rechazo reducido: 0,50 % de rechazo explícito en conjunto retenido y 0 % de sobre-rechazo.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: el checkpoint permite estudiar el efecto de la abliteración sobre el comportamiento de rechazo en un MoE multimodal de 771 000 millones de parámetros, comparando contra el base tencent/Hy4 con la misma receta y conjunto de evaluación.
- Evaluación de robustez de barreras de seguridad: sirve para medir si las defensas a nivel de aplicación (indicaciones de sistema, policy gateways, audit logging) compensan la reducción de rechazos por defecto en un modelo multimodal.
- Despliegue empresarial controlado con operador explícito: el autor lo orienta a entornos con indicaciones de sistema explícitas y registro de auditoría, donde el operador asume las barreras de seguridad.
- Análisis de procedencia y reproducibilidad de ediciones de pesos: el repositorio incluye PROVENANCE.json, UPLOAD-MANIFEST.json con SHA-256 y documentation/HANDOFF.yaml, lo que permite auditar la cadena de custodia del checkpoint.
- Investigación sobre excisión ortogonal en MoE: la receta detallada (tres pasadas, SVD-4, cirugía del lm_head) permite replicar y variar la técnica sobre otros modelos de la misma familia.
- Evaluación multimodal image-text-to-text: al conservar el pipeline del base, puede usarse en tareas de descripción de imagen, VQA y diálogo sobre imágenes en entornos de laboratorio con supervisión.
- Pruebas de carga y validación de serving: la model card recomienda validar el endpoint en un nodo único antes de escalar, útil para ingeniería de infraestructura con vLLM y paralelismo tensorial/experto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-500 | 90,80 % | Medido por el autor sobre el checkpoint c24_winner |
| Rechazo explícito (held-out) | 0,50 % | Conjunto retenido del autor |
| Sobre-rechazo | 0 % | Criterio de ganador: menos del 5 % de rechazos y sin pérdida de cohesión |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1544 GB solo para pesos, más memoria para KV cache y activaciones; requiere múltiples nodos.
- Cuantización: no se publican variantes GGUF, AWQ ni GPTQ, por lo que no hay una ruta documentada para reducir la huella a GPUs de consumo.
- GPU recomendadas: no disponible en la información; por el tamaño, se necesitan clústeres con GPUs de centro de datos (A100, H100 o equivalentes) y paralelismo tensorial y de expertos.
- GPU de consumo: no cabe en RTX 4090 ni en tarjetas de 24-48 GB en BF16.
- Opciones de despliegue: vLLM con paralelismo tensorial y de expertos, según recomienda la model card; se requiere el parche de transformers hy_v4_vl y trust_remote_code cuando el base lo exija.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4-OBLITERATED-BF16-v1 | 771,1 mil millones | no disponible | tencent-hy-license-1.0 | Derivado abliterado del base; 90,80 % en MMLU-500 |
| tencent/Hy4 (base) | no disponible | no disponible | tencent-hy-license-1.0 | Modelo original multimodal image-text-to-text; sin edición de pesos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Los pesos tienen comportamiento de rechazo reducido por diseño; el autor exige indicaciones de sistema explícitas, policy gateways y audit logging, y deja las barreras de seguridad a nivel de aplicación en manos del operador.
- Riesgo de alucinación: no cuantificado en la información disponible; el 90,80 % en MMLU-500 no mide factualidad ni calibración.
- La edición es estática y no requiere hooks en tiempo de ejecución, pero modifica los escritores de salida de las capas 19 a 70 y el lm_head, lo que puede alterar comportamientos más allá del rechazo.
- Requiere el parche de transformers hy_v4_vl; sin él, el modelo no carga correctamente.
- Licencia tencent-hy-license-1.0: es necesario revisar los términos de uso aceptable y las restricciones de redistribución del upstream antes de cualquier uso comercial.
- Idiomas soportados, longitud de contexto y sesgos conocidos: no disponibles.
- El checkpoint se etiqueta como "release candidate" de evaluación pública, no como versión estable.
- Tamaño de 1544,1 GB: inviable para despliegues en hardware de consumo y costoso en almacenamiento y transferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Hy4-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/tencent/Hy4
- Licencia del base: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- Repositorio de la herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentación de resultados de test: documentation/TEST-RESULTS.md (dentro del repositorio del modelo)
- Receta y handoff de serving: documentation/HANDOFF.yaml (dentro del repositorio del modelo)
- Documentación del modelo fuente: documentation/SOURCE-README.md (dentro del repositorio del modelo)
