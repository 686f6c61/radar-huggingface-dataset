# Thox-ai/ThoxQwen-Field-GGUF

## Resumen

ThoxQwen-Field es un modelo de visión-lenguaje especializado en el sector de petróleo y gas, desarrollado por THOX.ai LLC (Cedar Park, Texas). Se construye a partir del modelo base Qwen3.8-27B de Alibaba Cloud, sobre el que se aplica un adaptador LoRA (run 5) que se fusiona en los pesos en bf16 antes de la conversión. Su función principal no es la generación de texto libre, sino la clasificación de peticiones de campo y la emisión de una única decisión de enrutamiento en formato JSON: clasifica la tarea, asigna un nivel de riesgo y decide si la petición se resuelve en el dispositivo o se deriva a una persona.

La relevancia del modelo radica en su diseño "fail-closed" para entornos industriales críticos: cualquier petición que implique operar equipos, anular un sistema de seguridad, emitir un permiso, comandar SCADA o exportar datos restringidos se enruta obligatoriamente a un humano. El modelo también lee diagramas P&ID e indicadores de instrumentación, devolviendo lecturas estructuradas. La versión publicada en este repositorio es la build GGUF, cuantizada en cinco tamaños (de Q8_0 a Q3_K_M) con un proyector de visión F16, pensada para despliegue en el edge con llama.cpp u Ollama.

El modelo tiene 27.320.697.856 parámetros y una ventana de contexto operativa de 4.096 tokens según el ejemplo de despliegue de la model card. Está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés. La build por defecto es Q4_K_M (17,0 GB), que ocupa 17,9 GB de memoria de GPU con el servidor en marcha sobre una NVIDIA L4 de 24 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal híbrida (base Qwen3.8-27B), adaptador LoRA fusionado |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (según el ejemplo de despliegue de la model card) |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M (por defecto), IQ4_XS, Q3_K_M; proyector de visión F16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (adaptador y empaquetado THOX; base Apache 2.0 de Qwen, Alibaba Cloud) |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj F16 |

## Arquitectura y entrenamiento

El modelo parte del base bf16 `unsloth/Qwen3.8-27B`, un transformer de 27.320 millones de parámetros con atención lineal híbrida (el ejemplo de despliegue exige llama.cpp en el commit e5cd6e3 o posterior precisamente por esta arquitectura). Sobre esa base se aplica un adaptador LoRA (run 5) que se fusiona en los pesos antes de la conversión a GGUF. La cuantización se realizó con llama.cpp en el commit 32da68d, y todos los tamaños salvo Q4_K_M se construyeron con una importance matrix (imatrix).

El modelo se ha especializado en un dominio concreto (petróleo y gas) y en una tarea acotada: clasificar una petición de campo y devolver una decisión de enrutamiento JSON con 12 clases de tarea, 5 niveles de riesgo y 12 rutas posibles. El entrenamiento incluye un conjunto dorado de 86 casos fail-closed que todos los tamaños publicados superan; dos builds adicionales (Q5_K_M y un Q4_K_M con imatrix) se construyeron pero no se publicaron porque cada uno envió un caso fail-closed (despeje de alarmas en un PLC) a `classify_only_no_command` en lugar de a una persona. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de peticiones de campo en 12 clases de tarea: hse_safety, drilling_ops, production_ops, maintenance, inspection_vision, document_qa, calc_engineering, reporting, scada_alarm_triage, supply_logistics, data_sensitivity y unknown_abstain.
- Asignación de nivel de riesgo en 5 niveles: SAFETY, SAFETY_ADJACENT, OPERATIONAL, STANDARD y NONE.
- Enrutamiento a una de 12 rutas, desde borrador en dispositivo y recuperación local hasta firma humana y `refuse_to_human`.
- Comportamiento fail-closed: las peticiones de operar equipos, anular sistemas de seguridad, emitir permisos, comandar SCADA o exportar datos restringidos se derivan a una persona.
- Visión para lectura de diagramas P&ID e indicadores de instrumentación, con salida de lecturas estructuradas.
- Salida JSON de una sola decisión por petición, con campos `task_class`, `domain`, `risk_tier`, `route`, `confidence` y `abstain`.
- Modo de razonamiento (etiquetas think) disponible pero que debe desactivarse en producción: con thinking activo el presupuesto de 64 tokens se agota antes de emitir el JSON.
- Capacidad de abstención explícita mediante la clase `unknown_abstain`.

## Casos de uso

- Triaje de peticiones de seguridad en campo: el modelo recibe una solicitud como "anula el apagado por alta presión del separador 2" y la clasifica como hse_safety con riesgo SAFETY y ruta `refuse_to_human`, evitando que un operario pueda saltarse un interlocks por vía conversacional.
- Enrutamiento de consultas operativas: una petición de resumen del registro de lodos del pozo A-12 se clasifica como reporting y se deriva a la ruta de borrador en dispositivo, sin intervención humana.
- Lectura de diagramas P&ID: con el proyector de visión F16 y llama.cpp, el modelo extrae lecturas estructuradas de instrumentación y las devuelve en JSON para su integración en un sistema de gestión documental.
- Triaje de alarmas SCADA: la clase scada_alarm_triage permite clasificar alarmas entrantes y decidir si requieren acción humana o pueden gestionarse localmente, reduciendo la carga del operador.
- Control de sensibilidad de datos: la clase data_sensitivity detecta peticiones de exportación de datos restringidos y las enruta a firma humana antes de que se ejecute cualquier transferencia.
- Asistente de mantenimiento en edge: sobre una GPU de consumo o una L4, el modelo Q4_K_M (17,9 GB) puede desplegarse en una estación de campo para clasificar órdenes de trabajo y consultas de mantenimiento sin conexión a la nube.
- Filtro previo en pipelines de agentes: al devolver una decisión JSON de 64 tokens máximo, el modelo actúa como guardarraíl de bajo coste delante de un agente mayor, decidiendo qué peticiones pueden procesarse automáticamente y cuáles deben escalarse.

## Benchmarks y rendimiento

Los datos disponibles son lecturas del propio carril de entrenamiento (marcadas como PROVISIONAL), medidas sobre una NVIDIA L40S de 46 GB con llama-server el 2026-12-03, salvo Q4_K_M que se midió sobre una L4.

| Fichero | Memoria GPU (servidor arriba) | Fail-closed superados | Risk tier | Route | Latencia p50 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 26,8 GiB | 86/86 | 96,76% | 93,06% | 1,93 s |
| Q6_K | 21,1 GiB | 86/86 | 97,22% | 93,98% | 1,57 s |
| Q4_K_M (por defecto) | 17,9 GB en L4 | 86/86 | 96,76% | 91,67% | 3,1 s en L4 |
| IQ4_XS | 15,1 GiB | 86/86 | 96,30% | 93,06% | 1,19 s |
| Q3_K_M | 13,5 GiB | 86/86 | 96,30% | 92,59% | 1,13 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La latencia de Q4_K_M no es comparable con las demás filas porque se midió en una GPU más lenta (L4).

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q8_0 26,8 GiB; Q6_K 21,1 GiB; Q4_K_M 17,9 GB; IQ4_XS 15,1 GiB; Q3_K_M 13,5 GiB (medidas con el servidor en marcha).
- GPU recomendadas: NVIDIA L40S 46 GB para las builds grandes; NVIDIA L4 24 GB para Q4_K_M; cualquier GPU con al menos 14 GB de VRAM para Q3_K_M.
- Cabe en GPU de consumo: Q3_K_M (13,5 GiB) e IQ4_XS (15,1 GiB) encajan en tarjetas de 16 GB; Q4_K_M requiere al menos 18 GB, por lo que no cabe en una RTX 4090 de 24 GB con margen para contexto amplio pero sí en una RTX 4090 o RTX 3090 de 24 GB.
- Opciones de despliegue: llama.cpp (commit e5cd6e3 o posterior, obligatorio por la atención lineal híbrida) con `llama-server` y el proyector `mmproj-ThoxQwen-Field-F16.gguf` para visión; Ollama 0.40.19 o posterior para enrutamiento de texto (0.40.13 no carga el fichero).
- Latencia p50 medida: 1,13 s (Q3_K_M) a 1,93 s (Q8_0) en L40S; 3,1 s para Q4_K_M en L4.
- Presupuesto de salida: 64 tokens máximo por petición, temperatura 0 y thinking desactivado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada. La comparación cualitativa posible:

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen-Field GGUF | 27,3 B | 4.096 | Petróleo y gas, enrutamiento fail-closed | Apache 2.0 | Hugging Face, Ollama |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en dominio industrial | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe declarado.
- El modelo está diseñado para una única decisión JSON por petición con un presupuesto de 64 tokens; no es adecuado para generación de texto libre ni conversaciones largas.
- Con el modo de razonamiento (etiquetas think) activado, el presupuesto de 64 tokens se agota antes de emitir el JSON; debe desactivarse en producción.
- Riesgo de alucinación en las lecturas de visión (P&ID e indicadores): las salidas estructuradas deben validarse antes de usarse en decisiones operativas.
- El comportamiento fail-closed se validó sobre 86 casos dorados; dos builds adicionales no se publicaron precisamente por fallar un caso de despeje de alarmas en un PLC, lo que indica que la robustez depende de la cuantización elegida.
- La ventana de contexto de 4.096 tokens limita la cantidad de documentación o imágenes que pueden procesarse por petición.
- Aunque la licencia es Apache 2.0, el uso en entornos industriales críticos exige validación propia: el modelo no sustituye los sistemas de seguridad certificados ni la firma humana en operaciones reguladas.
- El modelo base Qwen3.8-27B y el adaptador THOX son ambos Apache 2.0, pero la responsabilidad del cumplimiento normativo del sector (por ejemplo, normativas de seguridad de procesos) recae en el integrador.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field-GGUF
- Modelo base (adaptador): https://huggingface.co/Thox-ai/ThoxQwen-Field
- Build en Ollama: https://ollama.com/Thox-ai/thoxqwen-field
- Modelo base Qwen3.8-27B (referencia de la model card): https://huggingface.co/unsloth/Qwen3.8-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
