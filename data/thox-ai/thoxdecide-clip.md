# Thox-ai/ThoxDecide-Clip

## Resumen

ThoxDecide-Clip es un modelo multimodal de tipo image-text-to-text publicado por Thox-ai, construido como un ajuste LoRA de rango 32 sobre LiquidAI/d1-3B (a su vez un post-entrenamiento de LFM2.5-VL-3B de Liquid AI). Empaqueta en un único juego de pesos una doble función: conversación ordinaria y toma de decisiones tipificada sobre un estado de entrada en texto o JSON, devolviendo probabilidades por opción junto con confianza y entropía.

El objetivo del proyecto es ejecutar el modelo de forma residente en el dispositivo ThoxClip, con un presupuesto de memoria de trabajo de 6 GB, detrás del contrato congelado `POST /v1/thoxmind` (spec v1.1). En las rutas de decisión el modelo no genera tokens: resuelve preguntas con nombre y tipo (sí/no, elección entre opciones nombradas o puntuación) en una sola pasada de forward, y las respuestas de baja confianza se escalan al Mesh en lugar de arriesgar una suposición.

El repositorio se distribuye en tres ficheros GGUF (codificación de decisión en Q8_0, codificación de chat en Q4_K_M y proyector visual BF16) y se declara explícitamente como línea base documentada no promovida, con resultados de evaluación publicados que incluyen los criterios no superados. El modelo base es de Liquid AI y los pesos han sido entrenados por THOX sobre datos propios de decisión, enrutamiento y chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de LiquidAI/d1-3B (base: LFM2.5-VL-3B), con torre visual congelada; el model card no detalla la arquitectura interna |
| Parametros totales | 2.697.198.592 según metadatos del Hub; la tabla del model card indica 3,12B |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 4096 tokens en la configuración de residencia medida |
| Tipos de cuantizacion | Q8_0 (decisión), Q4_K_M (chat), BF16 (proyector visual) |
| Idiomas soportados | en |
| Licencia | lfm-open-license-1.0 (campo license: other con license_name lfm-open-license-1.0) |
| Formato de pesos | GGUF |

Ficheros publicados en el repositorio:

| Fichero | Rol | Tamano |
|---|---|---|
| `ThoxDecide-3B-Q8_0.gguf` | Codificación de decisión (d1-stamped, sirve `/v1/systemone`) | 2.874.780.640 bytes (2,87 GB) |
| `ThoxDecide-3B-Chat-Q4_K_M.gguf` | Codificación de chat (mismos pesos, sin stamp, cuantización de empaquetado de THOX) | 1.674.454.432 bytes (1,67 GB) |
| `mmproj-ThoxDecide-3B-BF16.gguf` | Proyector visual (torre base congelada) para estados de imagen | 855.762.944 bytes (0,86 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de rango 32 con forma de parámetros completa (`d1-3b-lora-r32-v3`, Attempt 3) sobre LiquidAI/d1-3B, fusionado a bf16. THOX entrenó los pesos sobre datos propios de decisión, enrutamiento y chat, generó las conversiones a GGUF y midió la evaluación a través de la superficie de producto. THOX no entrenó el modelo base: LiquidAI/d1-3B es un post-entrenamiento de Liquid AI a partir de LFM2.5-VL-3B, y las cifras de capacidades del fabricante corresponden a Liquid AI, no a THOX. La torre visual permanece congelada y se distribuye como proyector aparte (mmproj BF16).

La innovación técnica principal no reside en la arquitectura, sino en el modo de salida: en las rutas de decisión el modelo responde preguntas tipificadas sobre un estado textual o JSON (sí/no mediante `noul`, elección `choice` entre opciones nombradas o valoración `score`) devolviendo una probabilidad por opción más confianza y entropía, con cero tokens generados. La misma codificación Q8_0 atiende el chat ordinario en configuración alterna: existe una variante Q4_K_M del chat obtenida con `llama-quantize --allow-requantize` desde la codificación Chat-Q8_0 de Attempt 3, sin reentrenar ni alterar pesos más allá de la cuantización. Una característica medida de esta familia de modelos en llama.cpp (commit `785322d`) es una asignación anónima de runtime fija de aproximadamente 1,28 GB por instancia, invariante al tamaño de contexto, número de slots y ajustes de batch.

## Capacidades

- Toma de decisiones tipificada sin generación de tokens: preguntas de sí/no (`noul`), selección entre opciones nombradas (`choice`) y valoración (`score`), con probabilidades por opción.
- Salida de confianza y entropía por decisión, utilizable para gobernar automatización y políticas de escalado.
- Escalado automático: las respuestas de baja confianza se derivan al Mesh en lugar de responder con una conjetura.
- Chat conversacional ordinario con los mismos pesos, en codificación Q4_K_M bajo demanda.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), mediante el proyector visual BF16 sobre estados de imagen.
- Integración con el contrato `POST /v1/thoxmind` (spec v1.1) y con la ruta `/v1/systemone` para la codificación de decisión.
- Soporte de estados de entrada en texto o JSON.
- Sin indicios de soporte de tool calling, agentes multi-paso, thinking mode ni audio en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en el dispositivo: el modelo exige un endpoint de decisión que devuelva una opción nombrada con confianza y entropía; adecuado para decidir el siguiente componente del flujo sin consumir presupuesto de generación, gracias a los cero tokens de salida en rutas de decisión.
- Automatización con umbral de confianza: la combinación de probabilidad, confianza y entropía permite fijar cortes de aceptación y derivar el resto al Mesh, algo útil en flujos donde una decisión errónea tiene coste alto.
- Clasificación sobre estados JSON: preguntas tipificadas de sí/no y de elección sobre registros estructurados, con una sola pasada de forward y salida determinista por opción.
- Atención conversacional en el mismo dispositivo: la codificación de chat Q4_K_M atiende conversaciones ordinarias con contexto de 4096 tokens, evitando mantener dos modelos distintos cargados permanentemente.
- Validación de estado con imagen: estados que incluyen una imagen se procesan mediante el proyector visual BF16 adjunto a la instancia de decisión, lo que permite decisiones sobre capturas, formularios o documentos escaneados.
- Asistente residente con presupuesto de 6 GB: la instancia de decisión en Q8_0 con proyector mide 3.722,3 MB RSS y deja 2.421,7 MB de margen dentro del presupuesto de 6.144 MB de ThoxClip, con el chat cargado bajo demanda (2.877,9 MB RSS).
- Baseline de evaluación para modelos de decisión: el propio card publica métricas por criterio pre-registrado, lo que permite reutilizarlo como referencia controlada en comparaciones de enrutamiento.

## Benchmarks y rendimiento

Según el model card, el modelo supera al base sin entrenar en el conjunto retenido (0,797 frente a 0,695) y aprueba los criterios de `choice`, `score-within-one`, `tokens-generated`, `escalation` y `chat`. No supera los criterios de `noul`, `score-exact`, calibración, `entropy-gap`, `smallest-sufficient` ni `golden-battery`. No se publican desgloses numéricos por benchmark en la información disponible.

| Criterio | Resultado declarado |
|---|---|
| Conjunto retenido (global) | 0,797 (base sin entrenar: 0,695) |
| choice | Superado |
| score-within-one | Superado |
| tokens-generated | Superado |
| escalation | Superado |
| chat | Superado |
| noul | No superado |
| score-exact | No superado |
| calibración | No superado |
| entropy-gap | No superado |
| smallest-sufficient | No superado |
| golden-battery | No superado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Footprint residente medido (llama.cpp `llama-server`, host x86_64 CPU, RSS en meseta): decisión Q8_0 con contexto 4096 y mmproj adjunto, 3.722,3 MB; chat Q4_K_M con contexto 4096, 2.877,9 MB.
- Configuración conjunta rechazada: decisión y chat co-residentes suman 6.600,2 MB, por encima del presupuesto de 6.144 MB de ThoxClip. El margen de la configuración residente recomendada es de 2.421,7 MB.
- Cada instancia añade una asignación anónima de runtime de aproximadamente 1,28 GB sobre las páginas de pesos tocadas, invariante al tamaño de contexto, número de slots y batch.
- No se especifican GPU recomendadas ni si el modelo cabe en GPU de consumo; las mediciones publicadas son sobre CPU x86_64.
- Opciones de despliegue documentadas: llama.cpp (`llama-server`, commit `785322d`), con dos instancias gestionadas por intercambio bajo demanda. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-Clip | 2.697.198.592 en metadatos; 3,12B según el card | 4096 | 0,797 en el conjunto retenido propio frente a 0,695 del base | lfm-open-license-1.0 | GGUF público en Hugging Face (369 descargas, 0 likes al consultar) |
| LiquidAI/d1-3B | no disponible | no disponible | 0,695 en el conjunto retenido propio (dato del card de ThoxDecide-Clip) | lfm-open-license-1.0 | Modelo base referenciado en LiquidAI |
| LFM2.5-VL-3B | familia de 3B según nomenclatura | no disponible | no disponible | no disponible | Modelo precursor del base según el card |

No hay más comparativas fiables en la información disponible.

## Limitaciones y advertencias

- Estado declarado: línea base documentada no promovida; el card llama la atención sobre el hecho de que los términos de uso, la licencia y los resultados de evaluación siguen aplicando aunque el repositorio sea público.
- El modelo no supera seis de los criterios pre-registrados (`noul`, `score-exact`, calibración, `entropy-gap`, `smallest-sufficient`, `golden-battery`), lo que limita su uso como clasificador exacto o como fuente de confianza calibrada.
- Sesgos conocidos: no disponible en la documentación.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no se publican evaluaciones específicas; el diseño mitiga el riesgo en rutas de decisión mediante salida probabilística y escalado, pero el chat no tiene garantías documentadas.
- Restricción de licencia: el uso comercial está sujeto a los términos de la LFM Open License 1.0, enlazada en el modelo base; no es una licencia permisiva tipo Apache 2.0.
- Memoria: la asignación fija de runtime de aproximadamente 1,28 GB por instancia hace que el tamaño de los ficheros GGUF no represente el consumo real.
- Medidores sobre CPU x86_64; no hay datos de comportamiento en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Clip
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
