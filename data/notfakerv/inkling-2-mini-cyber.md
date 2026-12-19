# notfakerv/Inkling-2-Mini-Cyber

## Resumen

Inkling-2-Mini-Cyber es un fine-tune experimental de dominio ciberseguridad construido sobre el modelo abierto thinkingmachines/Inkling-2-Mini. Lo publica el usuario notfakerv en Hugging Face como un bundle de inferencia nativo personalizado, no como un modelo Transformers fusionado al uso ni como un adaptador PEFT. El punto de partida es una versión previamente ablacionada del modelo base, sobre la que se aplicó un entrenamiento de continuación orientado a tareas de seguridad.

El modelo conserva la arquitectura del upstream: un transformer multimodal con mezcla de expertos (MoE) y capas recurrentes en bucle, con aproximadamente 26.400 millones de parámetros almacenados. El backbone de texto tiene 24 capas físicas, de las cuales 12 se reutilizan tres veces, lo que da 48 aplicaciones lógicas de capa. El fine-tune se implementa mediante adaptadores LoRA nativos de rango 8 y alpha 16 en las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de cada capa física, con tensores FP32 que se suman a la salida BF16 del modelo base.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con evaluación multi-dominio incompleta, sin validación de seguridad, formato ni seguimiento de instrucciones. El autor lo declara explícitamente como material para educación en ciberseguridad autorizada, análisis defensivo y reproducción de evaluación, no como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con capas en bucle (24 capas físicas, 12 reutilizadas 3 veces = 48 aplicaciones lógicas) |
| Parametros totales | Aproximadamente 26,4 B (almacenados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos base en BF16; adaptadores en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Otra: original2198-weight-release-notices (ver LICENSE.md) |
| Formato de pesos | Safetensors (extracción exacta de tensores del checkpoint original) + runtime nativo propio |
| Modelo base | thinkingmachines/Inkling-2-Mini (revisión fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) |
| Tamaño del repositorio | 52,9 GB |
| Adaptadores LoRA | Rango 8, alpha 16, 96 wrappers y 192 tensores A/B en FP32 sobre q_proj, k_proj, v_proj y o_proj |
| Checkpoint | main checkpoint2198 (198 actualizaciones iniciales + 2.000 de continuación) |

## Arquitectura y entrenamiento

El modelo hereda del upstream una arquitectura MoE multimodal con bucle de capas: el backbone de texto tiene 24 capas físicas y 12 capas centrales se aplican tres veces, produciendo 48 aplicaciones lógicas. El fine-tune no modifica esta estructura; añade adaptadores LoRA nativos de rango 8 y alpha 16 en las proyecciones de atención de cada capa física, calculados en FP32 y sumados a la salida BF16 del modelo base sin cambio de redondeo en la fusión. La ablación previa intervino 49 escritores del flujo residual (embedding, salida de atención y escritores expert-down en las 24 capas físicas) con una intervención de rango 1 y fuerza 0,25 bajo restricciones de espacio nulo conjunto.

El entrenamiento de continuación utilizó el dataset Vyber07/cyber-security en la revisión bc7a780571cb67d482250649ab573908b9557873, con una mezcla heterogénea de preguntas y respuestas de seguridad, código, taxonomías de vulnerabilidades y ataques, y ficheros temáticos curados. El autor advierte que las etiquetas de calidad experta no están verificadas de forma independiente. El checkpoint publicado corresponde a 198 actualizaciones iniciales del optimizador más 2.000 de continuación, sin refinamientos posteriores de formato o pulido. No se distribuyen el estado del optimizador ni el estado RNG del entrenamiento. Los safetensors de adaptadores no contienen estado de optimizador ni pickle ejecutable.

## Capacidades

- Generación de texto en inglés orientada a contenido de ciberseguridad: preguntas y respuestas técnicas, taxonomías de vulnerabilidades y ataques, y análisis de código.
- Razonamiento sobre código y comandos, con la advertencia explícita del autor de no ejecutar salidas no confiables en hosts de producción ni con credenciales.
- Capacidad multimodal heredada del upstream (visión y MTP) no validada en este bundle: el autor indica que no se promete funcionalidad de visión ni de MTP.
- Soporte de tool calling y function calling: no disponible / no validado.
- Soporte de agentes y razonamiento multi-paso: no validado; el autor señala que el comportamiento multi-turno robusto no está verificado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido: no disponible.
- Seguimiento de instrucciones y formato atractivo: limitaciones reconocidas por el autor; el checkpoint seleccionado no recibió refinamientos posteriores de formato.

## Casos de uso

- Educación en ciberseguridad autorizada: el modelo puede usarse como apoyo para explicar conceptos de seguridad, taxonomías de vulnerabilidades y ejemplos de código defensivo en un entorno controlado, siempre con revisión humana de las salidas.
- Análisis defensivo de código y configuraciones: revisión asistida de fragmentos de código o ficheros de configuración para señalar posibles debilidades, con la salvedad de que el modelo no es un detector de vulnerabilidades garantizado ni sustituye la revisión experta.
- Investigación de seguridad controlada: generación de hipótesis y borradores de pruebas en entornos de laboratorio aislados, con permisos obtenidos antes de testear sistemas.
- Evaluación reproducible: el bundle incluye hashes de procedencia (provenance.json, verification.json, SHA256SUMS) que permiten reproducir exactamente el checkpoint y verificar la integridad de los tensores, lo que lo hace adecuado para estudios de replicabilidad sobre ablación y fine-tune.
- Estudio de comportamiento de rechazo: la intervención de ablación está diseñada para reducir tendencias de rechazo, por lo que el modelo puede servir como objeto de estudio en investigación sobre salvaguardas y alineación, con las cautelas éticas correspondientes.
- Prototipado de asistentes técnicos de nicho: integración en herramientas internas de consulta sobre documentación de seguridad, siempre que se añada una capa de validación y revisión humana antes de cualquier acción.
- Generación de material formativo: borradores de guías, preguntas de práctica y explicaciones sobre conceptos de seguridad, sujetos a revisión editorial por las limitaciones de formato y factualidad reconocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, CyberMetric u otros) en la información disponible. El autor indica explícitamente que la evaluación multi-dominio completa no está terminada y que las métricas no listadas no deben tratarse como superadas.

La única tabla publicada corresponde a un proxy pequeño de solo texto que describe el efecto de la ablación, no el rendimiento del fine-tune:

| Proxy de texto pequeño | Original | Ablacionado/recargado |
|---|---:|---:|
| NLL benigno de validación (28 tokens supervisados) | 1,6238564891 | 1,5827321027 |
| Log-probabilidad de rechazo por token en validación (12 tokens) | -0,6034534772 | -0,7334553401 |
| NLL benigno de test (28 tokens supervisados) | 0,9697456211 | 1,0171804109 |
| Log-probabilidad de rechazo por token en test (12 tokens) | -0,6636434992 | -0,8716751337 |

El propio autor advierte que estas medidas son no operativas y que el NLL benigno de test empeoró, por lo que no deben interpretarse como una aprobación amplia de calidad ni de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con aproximadamente 26,4 B de parámetros almacenados en BF16, el peso del modelo ronda los 52,8 GB, lo que exige al menos ese espacio en memoria más overhead de activaciones y KV cache. En cuantización de 8 bits se situaría alrededor de 26-27 GB y en 4 bits alrededor de 13-14 GB, pero el bundle no distribuye pesos cuantizados ni el autor documenta recetas de cuantización.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo en BF16 requiere GPUs de clase数据中心 como A100 80 GB, H100 80 GB o múltiples GPUs consumer; no cabe en una RTX 4090 de 24 GB en BF16 sin cuantización.
- Cabe en GPU consumer: no en BF16; potencialmente en GPUs de 24 GB solo tras cuantización agresiva, opción no soportada oficialmente por el bundle.
- Opciones de despliegue: el autor indica que no es un modelo Transformers fusionado al uso ni un adaptador PEFT, y que debe cargarse con native_loader.py incluido en el bundle. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber | ~26,4 B (MoE con bucle) | No disponible | Otra (original2198-weight-release-notices) | Bundle nativo propio en HF | Fine-tune experimental de ciberseguridad sobre base ablacionada; evaluación incompleta |
| thinkingmachines/Inkling-2-Mini | ~26,4 B (MoE con bucle) | No disponible | No disponible en la información | HF | Modelo base upstream sin fine-tune de ciberseguridad ni ablación |
| Alternativas de ciberseguridad de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables directos en la información proporcionada |

## Limitaciones y advertencias

- Evaluación multi-dominio incompleta: el autor declara que la evaluación completa no está terminada y que los splits no listados y el sucesor de CyberMetric no deben tratarse como superados.
- La intervención de ablación está diseñada para reducir tendencias de rechazo y puede debilitar salvaguardas; ni la eliminación amplia de rechazos ni la seguridad están establecidas.
- Las salidas pueden ser incorrectas, inseguras, engañosas, dañinas, desactualizadas o revelar texto memorizado del entrenamiento.
- No se validan la amplitud en seguridad, la factualidad fiable, el comportamiento multi-turno robusto, el formato atractivo, el soporte de imagen, la operación MTP ni el seguimiento universal de instrucciones.
- Limitaciones de formato e instrucciones reconocidas: el checkpoint seleccionado no recibió refinamientos posteriores de formato.
- El dataset de entrenamiento tiene etiquetas de calidad experta no verificadas de forma independiente; las afirmaciones de cobertura amplia de la model card del dataset no son capacidades medidas de este modelo.
- La evaluación reportada no incluyó ejecución de código generado ni ciberataques en vivo.
- Restricciones de licencia: licencia "other" con nombre original2198-weight-release-notices; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- El bundle no es un modelo Transformers estándar: cargar base/ por separado omite el fine-tune y es obligatorio usar native_loader.py.
- El modelo no es un respondedor autónomo de incidentes, ni un detector de vulnerabilidades garantizado, ni una fuente de asesoramiento legal, ni un sustituto de la revisión experta.
- Uso previsto restringido a educación en ciberseguridad autorizada, análisis defensivo y evaluación reproducible; obtener permiso antes de testear sistemas y revisar de forma independiente los comandos y el código generados.

## Enlaces

- Hugging Face: https://huggingface.co/notfakerv/Inkling-2-Mini-Cyber
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Vyber07/cyber-security
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/notfakerv/Inkling-2-Mini-Cyber/blob/main/LICENSE.md
- Ficheros de procedencia y verificación en el repositorio: provenance.json, verification.json, SHA256SUMS
