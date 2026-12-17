# tdw419/geos-reasoner-v0

## Resumen

geos-reasoner-v0 es un ajuste fino (LoRA fusionado en el export) de Qwen/Qwen2.5-1.5B-Instruct desarrollado por el usuario tdw419. El modelo actúa como juez de razonamiento espacial para el compositor "Geometry OS": recibe un escenario renderizado que describe una de cinco leyes espaciales (contención, disjunción, fijado, nivel de detalle/zoom y banda de capacidad) y emite un veredicto estricto True/False sobre si la operación propuesta es legal, escribiendo antes líneas CHECK por sub-test.

Su relevancia radica en el diseño de seguridad del sistema: el modelo es explícitamente advisory y su veredicto se compara contra un oráculo lógico determinista que posee la verdad de referencia, nunca la sustituye. El entrenamiento se realizó con 30.000 filas sintéticas generadas por ese oráculo, con un bloqueo de integridad científica que elimina frases literales del conjunto de evaluación.

Con 1.5B parámetros y una ventana de contexto heredada de Qwen2.5, el modelo está pensado para despliegue ligero (incluye un GGUF q8_0 en el repositorio) y para tareas de verificación booleana en pipelines de composición espacial, no para generación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.5B (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | q8_0 GGUF incluido en el repositorio; soporte de cuantizaciones estándar de llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros, y se ajusta mediante LoRA que se fusiona en el export final. El entrenamiento utiliza 30.000 filas sintéticas durante 2 épocas, generadas íntegramente por un oráculo espacial determinista: cada estado se muestrea de nuevo y las etiquetas de verdad de referencia provienen del solver lógico del oráculo, nunca de un LLM.

El autor aplica un "bloqueo de integridad científica": las filas de entrenamiento usan 5 aperturas parafraseadas distintas por ley y vocabulario de cuerpo diferenciado, con cero coincidencias literales con las frases del conjunto de evaluación (verificado por censo automatizado: 0 coincidencias en 30.000 filas). El modelo cubre cinco leyes espaciales: containment, disjointness, pinning, lod_zoom y capability_band. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Verificación booleana estricta (True/False) de legalidad de operaciones espaciales sobre paneles y rectángulos.
- Generación de líneas CHECK por sub-test con marcado OK o FAIL antes del veredicto final.
- Razonamiento sobre cinco leyes espaciales: contención tras traslación, disjunción tras redimensionado, consistencia de movimiento con estado de bloqueo, legibilidad/interactividad según magnificación de cámara y límites de banda de memoria en escrituras por rango de bytes.
- Formato conversacional con plantilla ChatML (etiquetas im_start/im_end).
- Generalización a superficies de fraseo no vistas (segundo split post-hoc con registro narrativo distinto).
- Salida exclusivamente booleana; no produce valores numéricos.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Validación de operaciones de layout en un compositor gráfico: el modelo recibe el escenario con rectángulos y la acción propuesta (por ejemplo, un translate) y devuelve si respeta la ley de contención, integrándose como filtro previo en el pipeline de composición.
- Control de redimensionado seguro: comprueba que un resize mantiene el panel dentro del lienzo y separado de su par (disjointness), útil para evitar solapamientos en interfaces de edición colaborativa.
- Gestión de estados de bloqueo: verifica que una petición de movimiento es coherente con el estado de lock del panel y el espacio de trabajo (pinning) antes de aplicarla.
- Ajuste de nivel de detalle por zoom: determina si un panel es legible o interactivo a una magnificación de cámara dada (lod_zoom), para decidir cuándo simplificar o deshabilitar interacción.
- Protección de rangos de memoria: comprueba que una escritura por rango de bytes permanece dentro de la banda de memoria asignada al panel (capability_band), como salvaguarda en sistemas con recursos acotados.
- Auditoría y evaluación de sistemas de razonamiento espacial: al ser advisory y compararse contra un oráculo determinista, sirve como componente de verificación en experimentos sobre fiabilidad de jueces LLM en dominios geométricos.
- Despliegue en entornos con recursos limitados: gracias al GGUF q8_0 y a sus 1.5B parámetros, puede servirse con llama.cpp u Ollama en hardware modesto para tareas de verificación booleana de baja latencia.

## Benchmarks y rendimiento

Protocolo STRICT: cualquier respuesta no parseable puntúa como incorrecta.

| Split | n | Resultado |
|---|---|---|
| Evaluación congelada pre-hoc (`spatial_grammar_shift_pairs`, 100 pares / 200 lados) | 200 | 117/200 = 58.5 (protocolo de veredicto directo) |
| Split post-hoc con familia de fraseo no vista (100 pares / 200 lados, superficie narrativa en segunda persona escrita tras congelar los datos; estados muestreados de nuevo por el oráculo) | 200 | 112/200 = 56.0 (mismo protocolo) |

El autor indica que el 92.5% histórico se midió con el protocolo completo de juez con líneas CHECK (formato largo y luego veredicto) tras el router en producción, y que no es directamente comparable con las cifras anteriores, que usan el protocolo de veredicto directo ("Answer with ONLY True or False"). También declara que los ciclos de entrenamiento anteriores (c13-c15), puntuados entre 71 y 81, se retiraron por contaminación con el fraseo literal de la evaluación (anchor contamination).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.5B parámetros en bfloat16 el peso ronda los 3 GB, y la cuantización q8_0 incluida reduce el requisito por debajo de 2 GB (estimación basada en el tamaño del modelo, no en datos publicados).
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en bfloat16 y con menos en q8_0.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay cifras oficiales publicadas.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp y Ollama mediante el GGUF q8_0 incluido; los tags incluyen text-generation-inference y endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. Como referencia estructural, el propio modelo base Qwen2.5-1.5B-Instruct comparte arquitectura, tamaño y licencia Apache 2.0, pero es un modelo de propósito general sin el ajuste específico para verificación de leyes espaciales.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| geos-reasoner-v0 | 1.5B | No disponible | Juez booleano de leyes espaciales (advisory) | Apache 2.0 |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | Instrucciones generales | Apache 2.0 |
| Alternativas específicas de razonamiento geométrico | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Capacidad de 1.5B: escenas con múltiples mosaicos y restricciones interactuantes pueden exceder el alcance operativo del modelo; el autor remite al desglose por ley para ver dónde falla.
- Los veredictos son únicamente advisory: los sistemas downstream deben verificarlos contra el oráculo determinista antes de actuar.
- Formato de salida restringido a veredicto booleano; no genera valores numéricos.
- Rendimiento moderado en el protocolo de veredicto directo (56-58.5 sobre 200), lo que limita su uso como juez autónomo.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en el sentido de respuestas no parseables, que el protocolo STRICT penaliza como incorrectas.
- El historial de entrenamiento incluye ciclos retirados por contaminación con el fraseo de evaluación; las cifras publicadas corresponden únicamente al modelo entrenado bajo el bloqueo de integridad.
- Licencia Apache 2.0 con atribución al modelo base; sin restricciones comerciales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tdw419/geos-reasoner-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
