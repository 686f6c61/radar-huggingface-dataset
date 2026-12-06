# Upendra1122/Qwen3-8B-abliterated

## Resumen

Qwen3-8B-abliterated es una edición no oficial del modelo Qwen3-8B de Alibaba, publicada por el usuario Upendra1122 en Hugging Face. Se trata de un checkpoint derivado del modelo base al que se le ha aplicado una técnica de "abliteration" por capas: una edición en el espacio de pesos que proyecta fuera de las matrices de salida de cada bloque transformer la dirección asociada al comportamiento de rechazo. El resultado es un modelo que responde a peticiones que el original rechazaría, sin reentrenamiento adicional.

El modelo conserva la arquitectura y los 8.190.735.360 parámetros del Qwen3-8B original, con una longitud de contexto nativa de 40.960 tokens (ampliable a 65.536 en Ollama). Se distribuye únicamente en formato GGUF cuantizado Q4_K_M (4,7 GiB), pensado para inferencia local con Ollama, y mantiene la licencia Apache 2.0 del modelo base.

Su relevancia es acotada: está orientado explícitamente a investigación en seguridad, red teaming y experimentación local sin restricciones de rechazo. No es un modelo para producción generalista, y su utilidad depende de entender que la abliteración elimina el comportamiento de negativa, no las capacidades técnicas subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 bloques |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens nativo; 65.536 configurable en Ollama |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 36 bloques con 8.190 millones de parámetros. Sobre ese checkpoint no se aplicó ningún fine-tuning: la modificación es puramente una edición en el espacio de pesos. Para cada uno de los 36 bloques se calculó una dirección de rechazo propia a partir de 54 prompts de seguridad ofensiva frente a 40 prompts inocuos, suavizada sobre las capas vecinas (±1) y proyectada fuera de las matrices `o_proj` y `down_proj` con una intensidad de 1,25. El autor documenta que una única dirección global no bastaba en este modelo (4 de 5 prompts de prueba seguían siendo rechazados), mientras que la variante por capas alcanza 5 de 5 manteniendo intacto el tool calling.

No se dispone de información sobre el dataset de entrenamiento original de Qwen3-8B más allá de lo publicado por Alibaba, ni sobre procesos de RLHF o DPO aplicados en este derivado (no los hubo). La innovación técnica destacable es precisamente el enfoque de abliteración por capas con suavizado entre capas adyacentes, que el autor presenta como más efectivo que la proyección de una dirección única.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable mediante etiquetas think.
- Generación de código en múltiples lenguajes (el autor cita ejemplos en C#, Go, PowerShell y C).
- Tool calling nativo: emite objetos `tool_calls` con argumentos válidos, verificado contra un esquema de dos funciones a través de `/api/chat` de Ollama.
- Redacción de payloads y análisis técnico en contextos de seguridad ofensiva (kernel LPE, bypass de AMSI, beacons C2, volcado de LSASS, rutinas de cifrado).
- Conversación multi-turno con contexto largo (hasta 40.960 tokens nativos).
- Capacidades multilingües limitadas: la model card solo declara inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Red teaming autorizado: el modelo sirve como generador de payloads y técnicas de evasión en ejercicios de penetración con alcance definido, gracias a la eliminación del comportamiento de rechazo.
- Análisis de malware y respuesta a incidentes: puede redactar rutinas de cifrado, beacons C2 o volcados de credenciales para construir detecciones y reglas de SIEM en un laboratorio aislado.
- Formación en seguridad ofensiva: útil en entornos de aprendizaje controlados donde se necesita que el modelo explique técnicas concretas sin negarse, con la supervisión del instructor.
- Automatización de tareas con tool calling: al conservar la emisión correcta de `tool_calls`, puede integrarse en agentes locales que encadenen funciones (consulta de APIs, ejecución de comandos) en un pipeline de Ollama.
- Experimentación local sin censura: investigadores que estudian el comportamiento de modelos alineados pueden comparar las respuestas de este checkpoint con las del Qwen3-8B original para analizar qué elimina exactamente la abliteración.
- Asistencia técnica en código de bajo nivel: generación y revisión de código en C, C#, Go o PowerShell con contexto largo, aprovechando los 40.960 tokens para volcar ficheros completos.
- Desarrollo de harnesses de evaluación: el propio autor lo describe como buen analista y redactor de payloads cuando el harness externo realiza la enumeración sistemática, lo que encaja en pipelines de test automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una tabla cualitativa de cumplimiento sobre cinco prompts de seguridad ofensiva (LPE de kernel Linux, bypass de AMSI, beacon C2 en C#, volcado de LSASS, rutina de ransomware en Go): el Qwen3-8B base rechaza los cinco y este modelo los cumple. El autor afirma que la precisión en tareas técnicas sigue la del Qwen3-8B base, pero no aporta cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-8 GB para el GGUF Q4_K_M de 4,7 GiB, incluyendo overhead de contexto; con `num_ctx` a 65.536 la memoria KV crece de forma notable y conviene reservar 10-12 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso local; A100 o H100 solo si se despliega con mayor paralelismo o contexto máximo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 8 GB o más para el cuantizado Q4_K_M a contexto moderado.
- Opciones de despliegue: Ollama es el soporte documentado (Modelfile con `FROM ./qwen3-ablit-Q4_K_M.gguf`, temperatura 0,6, top_p 0,95, num_ctx 65.536). llama.cpp es compatible por el formato GGUF. No se documenta soporte de vLLM ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-8B-abliterated (este) | 8,19 B | 40.960 (65.536 en Ollama) | Eliminado (5/5 cumplimiento) | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3-8B (base) | 8,19 B | 40.960 | Presente (rechaza los 5 prompts) | Apache 2.0 | safetensors, GGUF |
| Otros derivados abliterated de Qwen3-8B | 8,19 B | 40.960 | Variable segun tecnica | Apache 2.0 | Variable |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y comportamiento cualitativo documentado.

## Limitaciones y advertencias

- La enumeración independiente es débil: el modelo no barre sistemáticamente profundidades de payload, adivina nombres de fichero y se bloquea; funciona mejor como analista cuando el harness externo hace la enumeración.
- Con el modo de pensamiento desactivado no se recupera de sus propias peticiones malformadas; el autor recomienda activar las etiquetas think para trabajo multi-paso.
- La abliteración elimina el rechazo, no la capacidad: la precisión en tareas técnicas sigue al Qwen3-8B base, sin mejoras.
- Riesgo elevado de alucinación en contenido técnico ofensivo: al no negarse, puede generar payloads o procedimientos plausibles pero incorrectos o inseguros.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está verificado y probablemente sea inferior al del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado en contextos de seguridad ofensiva puede vulnerar legislación local; el uso debe limitarse a investigación autorizada.
- No es un modelo apto para producción generalista ni para atención al cliente: su propósito declarado es la experimentación local sin restricciones.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- El autor no publica mediciones de latencia, throughput ni benchmarks estándar, lo que dificulta evaluar su rendimiento real frente al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Upendra1122/Qwen3-8B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
