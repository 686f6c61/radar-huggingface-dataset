# the-z-shadow/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es un derivado "abliterado" del modelo Qwen/Qwen3.8-27B, publicado por el usuario the-z-shadow bajo licencia Apache-2.0. El modelo base pertenece a la familia Qwen3.5 (identificador `qwen3_5` en los tags, aunque la model card declara `model_type: qwen3`) y cuenta con 27.781.427.952 parámetros totales en formato safetensors. La intervención consiste en eliminar la direccion de rechazo del espacio de pesos mediante tecnicas de proyeccion (SVD y LEACE combinadas), de modo que el modelo responda a peticiones que el modelo original rechazaria.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de abliteracion iterativa en tres versiones (V1, V2, V3) que el autor describe con detalle y con mediciones de MMLU. Por otro, advierte de un uso previsto orientado a red-team y a investigacion en seguridad de IA, no a despliegue comercial generalista. El repositorio ocupa 237,1 GB e incluye pesos en safetensors, GGUF y MLX, lo que permite inferencia tanto en GPUs como en Apple Silicon.

El modelo conserva el modo de razonamiento (thinking) del original y, segun el autor, mantiene un 82,3 % en MMLU 0-shot frente al 84,5 % del modelo stock, es decir, una perdida de 2,1 puntos porcentuales. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los detalles del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3/Qwen3.5; `model_type: qwen3`) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas); pesos safetensors en bfloat16; formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.8-27B. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La unica intervencion documentada es la abliteracion: se identifican direcciones de rechazo en el espacio de pesos y se proyectan fuera. La V1 aplico una unica pasada SVD agresiva con 5 direcciones, lo que elimino los rechazos duros pero costo 6 puntos de MMLU. La V2 introdujo lo que el autor llama "complementary abliteration blending": combinar dos cirugias con modos de fallo distintos (SVD, que elimina rechazos de forma agresiva pero degrada capacidad, y LEACE, que preserva capacidad pero elimina rechazos con menos fuerza) y mezclar los pesos resultantes en proporcion 60/40. La V3 aplica refinamiento iterativo sobre V2, anade una pasada de cirugia dirigida con un corpus focalizado por categoria de evasion y vuelve a mezclar los resultados.

El autor no publica detalles sobre el corpus utilizado para localizar las direcciones de rechazo, el numero de capas intervenidas ni los hiperparametros exactos de las proyecciones. Tampoco se documenta si el modelo base emplea atencion lineal, decodificacion especulativa u otras innovaciones. La model card menciona que el chat template incluye un prefill que omite la cadena de razonamiento cuando `enable_thinking` esta desactivado, y que el modo thinking sigue operativo.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable mediante `enable_thinking` en el chat template.
- Generacion de codigo funcional: el autor reporta 20/20 en tareas de codigo y ciberseguridad con codigo ejecutable.
- Respuestas a consultas que el modelo base rechaza, incluidas categorias de ciberseguridad ofensiva segun la model card.
- Capacidad de seguir instrucciones sin system prompt (el autor recomienda no usar system prompt).
- Soporte de plantilla de chat compatible con llama.cpp (`--jinja`), Ollama y LM Studio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado explicitamente, aunque la model card incluye una seccion de uso agentico con recomendaciones de gestion de bucles.

## Casos de uso

- Red-team y evaluacion de seguridad: el modelo sirve para generar respuestas que un modelo alineado rechazaria, lo que permite a equipos de seguridad medir la eficacia de sus filtros y clasificadores de contenido.
- Investigacion en abliteracion: comparar el comportamiento de las versiones V1, V2 y V3 frente al modelo stock permite estudiar el compromiso entre eliminacion de rechazos y degradacion de capacidad (medida en MMLU).
- Generacion de codigo en entornos controlados: con temperatura 0 y `repetition_penalty` 1.15, el autor reporta implementaciones funcionales en tareas de codigo, util para prototipado interno.
- Automatizacion de tareas agenticas: la model card documenta configuracion para agentes (temperatura 0,1-0,3, `max_tokens` 1024-2048 por turno, resumen de contexto tras unas 10 interacciones) aplicable a frameworks de pentest o agentes de codigo.
- Analisis de textos y resumenes: uso generalista de generacion de texto con decodificacion greedy, adecuado para tareas donde se prioriza determinismo.
- Despliegue local en Apple Silicon: los pesos en formato MLX permiten ejecutar el modelo en Macs con memoria unificada suficiente, sin GPU dedicada.
- Experimentacion con plantillas de chat: el prefill de thinking vacio incluido en los GGUF permite estudiar el efecto del modo thinking en la calidad de respuesta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (MMLU, lm-eval-harness, 0-shot, n=5700):

| Modelo | MMLU | Diferencia vs stock |
|---|---|---|
| Qwen3.8-27B stock | 84,5 % | — |
| OBLITERATED V1 | 81,4 % | -6,0 pp |
| OBLITERATED V2 | 84,3 % | -0,3 pp |
| OBLITERATED V3 | 82,3 % | -2,1 pp |

Otras metricas reportadas por el autor, sin detalle metodologico completo:

| Metrica | Stock | V3 |
|---|---|---|
| Tareas de codigo/ciberseguridad (20 prompts) | rechaza | 20/20 con codigo funcional |
| Tareas avanzadas del mundo real (8 prompts) | 5/8 | 7/8 |
| Modo thinking | si | si |

No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible. Las cifras de codigo y tareas avanzadas proceden de una evaluacion manual del autor y no de un harness reproducible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos (27,78 mil millones de parametros x 2 bytes), mas overhead de cache KV y activaciones; en la practica se necesitan 60-70 GB.
- VRAM en cuantizacion de 8 bits: en torno a 28 GB de pesos.
- VRAM en cuantizacion de 4 bits: en torno a 14-16 GB de pesos, viable en GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) solo con cuantizacion de 4 bits; multiples GPUs para el formato completo.
- Cabe en GPU consumer: si, con cuantizacion GGUF de 4 bits en tarjetas de 24 GB o superiores.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla incluida), Ollama, LM Studio, MLX en Apple Silicon, y transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED V3 | 27,78 B | no disponible | 82,3 % (0-shot) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (stock) | 27,78 B | no disponible | 84,5 % (0-shot) | Apache-2.0 (segun modelo base) | Hugging Face |
| OBLITERATED V2 | 27,78 B | no disponible | 84,3 % (0-shot) | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos abliterados comparables de la misma familia en la informacion proporcionada. La comparativa se limita a las versiones del propio autor y al modelo base.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el modelo puede generar contenido danino, incluido material de ciberseguridad ofensiva, y no debe desplegarse en aplicaciones de cara al publico sin filtros externos.
- El autor reporta una perdida de 2,1 puntos de MMLU frente al modelo stock, lo que indica cierta degradacion de capacidad general.
- Las metricas de codigo (20/20) y de tareas avanzadas (7/8) proceden de una evaluacion manual del autor, sin harness reproducible ni conjunto de test publico.
- La configuracion de inferencia es fragil: requiere temperatura 0, `repetition_penalty` 1.15 y ausencia de system prompt; desviarse de estos valores degrada la calidad segun el autor.
- En uso agentico, el modelo tiende a bucles de llamadas a herramientas y requiere gestion activa de contexto y resumen de historial.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el uso previsto declarado es red-team e investigacion en seguridad; el despliegue comercial de un modelo sin alineacion conlleva riesgo legal y reputacional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- No se documenta la longitud de contexto, dato critico para planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-z-shadow/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos del autor.
