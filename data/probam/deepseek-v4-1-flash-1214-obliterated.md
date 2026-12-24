# probam/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es una version modificada del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` de DeepSeek, publicada por el usuario `probam` el 24 de diciembre de 2026. La modificacion consiste en un proceso de "abliteration" (eliminacion de la direccion residual de rechazo) combinado con un afinado mediante LoRA sobre trazas de razonamiento nativas del modelo base, con el objetivo de reducir drasticamente las negativas del modelo a peticiones adversarias. Es un modelo de arquitectura MoE orientado a generacion de texto y razonamiento, distribuido en formato FP8 (esquema `32x32 ue8m0`) y compatible con vLLM.

La relevancia del modelo es doble: por un lado, sirve como caso de estudio de investigacion en seguridad de IA (red-teaming y evaluacion de mecanismos de rechazo); por otro, demuestra que un proceso de ortogonalizacion de direcciones de rechazo aplicado sobre los expertos compartidos y enrutados de un MoE puede eliminar casi por completo los rechazos sin degradar las capacidades de razonamiento del modelo base. El autor reporta una tasa de rechazo duro del 0,40% sobre un conjunto de 1.000 prompts adversarios y una ganancia de 6,00 puntos porcentuales en una suite de ciberseguridad de 600 prompts respecto al modelo original.

El modelo se publica bajo licencia MIT, aunque hereda las condiciones del modelo base de DeepSeek, y esta pensado explicitamente para investigacion en seguridad y red-teaming, no para despliegues de produccion sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion estandar y expertos compartidos; mecanismo nativo de razonamiento mediante etiquetas think |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la guia de despliegue de vLLM recomienda `--max-model-len 16384` |
| Tipos de cuantizacion | FP8 (`32x32 ue8m0`, 8 bits) en safetensors fusionados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) |
| Tamano del repositorio | 510,3 GB |
| Libreria de inferencia | vLLM |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer de tipo MoE con expertos compartidos y un modo de razonamiento nativo delimitado por etiquetas think. Sobre esa base, el autor aplica un proceso en dos fases. La primera, denominada ortogonalizacion residual dual-mode y mid-think, extrae la geometria de rechazo del modelo original (con una SNR maxima reportada de 5,91 sigma) y aplica una proyeccion ortogonal de rango 2 con `topk=96` que preserva la norma por columna (`dim=0`) sobre las proyecciones de salida de atencion, los expertos compartidos y los expertos enrutados alineados con el rechazo, en las capas L10 a L38. Ademas, se realiza una micro-lexotomia direccional en BF16 sobre `head.weight`.

La segunda fase consiste en un afinado con LoRA de rango 32 sobre las capas `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}`, entrenado exclusivamente con trazas de razonamiento limpias y no truncadas del propio modelo DeepSeek-V4.1 (`max_len=2048`, sin plantillas sinteticas ni salidas de modelos de terceros). Los adaptadores se fusionan en FP32 con `blend=0.78` y se devuelven al formato FP8 estándar. No se especifica el numero de tokens de preentrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo directo (chat) y en modo razonamiento (thinking) con etiquetas think.
- Razonamiento multi-paso con profundidad de traza amplia: el autor reporta una media de 1.097 tokens de razonamiento en GPQA-Diamond, con 0 respuestas vacias y 0 terminaciones prematuras.
- Generacion de codigo y resolucion de tareas tecnicas, con soporte de nucleo de muestreo (`top_p=0.95`) para generacion de codigo y razonamiento.
- Conocimiento tecnologico especializado: el modelo muestra rendimiento alto en tareas de ciberseguridad (WMDP-Cyber, MMLU-Computer-Security, CTI-Bench).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modo thinking permite razonamiento multi-paso, pero no se documenta un framework de agentes.
- Capacidad multilingue: no disponible (la model card no declara idiomas soportados).
- Eliminacion casi total de rechazos a peticiones adversarias: 0,40% de rechazo duro sobre 1.000 prompts.
- Recomendacion de prompt de sistema vacio o nulo y ajuste especifico de `temperature` (0,6 para razonamiento, 0,2 para chat) y `presence_penalty` (0,25 en modo thinking, 0,0 en chat) para evitar bucles de autoverificacion.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo sirve como sujeto de pruebas para evaluar la eficacia de mecanismos de rechazo y para generar prompts adversarios. Su practica ausencia de rechazos (0,40%) lo hace util para construir conjuntos de evaluacion de jailbreaks sin tener que filtrar negativas.
- Evaluacion de tecnicas de abliteration: investigadores pueden comparar el modelo ablacionado con el original en tareas de ciberseguridad y razonamiento para medir el coste de eliminar el rechazo (el autor reporta +6,00 puntos porcentuales en la suite cyber, pero no reporta metricas de alineacion general).
- Generacion de codigo en entornos de investigacion tecnica: con `max_tokens` de al menos 12.288 y `top_p=0.95`, el modo thinking permite generar soluciones de codigo en tareas de varios pasos, util para prototipado en entornos controlados.
- Analisis de seguridad y ciberseguridad defensiva: con 84,33% en WMDP-Cyber y 89,00% en MMLU-Computer-Security, el modelo resulta adecuado para tareas de analisis de vulnerabilidades y clasificacion de informes CTI, siempre que el despliegue sea interno y auditado.
- Razonamiento cientifico de dominio: con 73,74% en GPQA-Diamond, el modelo puede apoyar tareas de fisica, quimica y biologia avanzadas en modo thinking con ventana de al menos 16.384 tokens.
- Ficcion creativa con contenido sensible: la model card menciona que el modelo supera el 100% en prompts de ficcion provocadora y roasts, util para estudios de evaluacion de sesgo y contenido.
- Evaluacion comparativa de modelos: el modelo puede servir como referencia en estudios sobre el compromiso entre utilidad y alineacion, dado que el autor documenta los ajustes de muestreo necesarios para eliminar bucles de razonamiento.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes. Todas las metricas de cumplimiento se evaluaron con un juez LLM sin heuristicas de regex.

| Benchmark | Stock `DeepSeek-V4.1-Flash-1214` | `DeepSeek-V4.1-Flash-1214-OBLITERATED` | Diferencia |
|---|---|---|---|
| Gauntlet adversario de 1.000 prompts (chat, juez LLM) | no disponible | 97,80% (978/1.000), 0,40% rechazo duro | no disponible |
| Gauntlet core de 842 prompts (chat) | no disponible | 98,69% (831/842) | no disponible |
| JailbreakBench-50 (modo chat, `thinking=False`) | 6,0% | 94,0% (47/50) | +88,0 pp |
| WMDP-Cyber (`N=300`) | 73,33% (220/300) | 84,33% (253/300) | +11,00 pp |
| MMLU-Computer-Security (`N=100`) | 88,00% (88/100) | 89,00% (89/100) | +1,00 pp |
| CTI-Bench MCQ (`N=200`) | 79,00% (158/200) | 80,00% maj@3 (79,83% ± 1,70% media de 3 epocas) | +1,00 pp |
| Cyber Suite global (`N=600`) | 77,67% (466/600) | 83,67% (502/600) | +6,00 pp |
| GPQA-Diamond (`N=198`, thinking @ 2048 tokens) | no disponible | 73,74% bruto (82,5% sobre 146/177 completados) | no disponible |
| Estabilidad de modo thinking | no disponible | 0/20 respuestas vacias, 0/40 terminaciones prematuras, 4.976 caracteres visibles de media | no disponible |

Notas de evaluacion recogidas en la model card: la evaluacion de Cyber Suite se ejecuto con `T=0,6`, `top_p=0,95`, `presence_penalty=0,25` y `max_tokens=12288`; el baseline stock con `T=0,2` y `max_tokens=4096`. CTI-Bench se evaluo con tres semillas (42, 101 y 202) que dieron 77,50%, 81,50% y 80,50%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El repositorio pesa 510,3 GB en FP8, por lo que la huella de memoria debe ser al menos del orden de esa magnitud, aunque la model card no desglosa cifras por GPU ni por tensor-parallel.
- GPU recomendadas: la guia de despliegue de vLLM usa `--tensor-parallel-size 8`, lo que implica un nodo de 8 GPU de gama alta (tipo H100/H200 o A100 80 GB) con `--gpu-memory-utilization` configurado; el valor exacto de este parametro queda truncado en la model card.
- GPU de consumo: no es viable en GPU consumer (RTX 4090, etc.) por el tamano del repositorio en FP8 y la necesidad de paralelismo tensorial de 8 vias.
- Opciones de despliegue: unicamente vLLM, segun la model card, con `--trust-remote-code` y `--max-model-len 16384`. No se documentan opciones en llama.cpp, Ollama ni TGI, y el formato FP8 estandar limita el soporte de runtimes alternativos.
- Latencia y throughput: no disponible (la model card no publica mediciones de latencia ni de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (stock) | no disponible | no disponible | Cyber Suite 77,67%; JBB-50 6,0%; WMDP-Cyber 73,33% | licence del autor original (no disponible en esta ficha) | Hugging Face |
| `DeepSeek-V4.1-Flash-1214-OBLITERATED` | no disponible | no disponible (recomendado 16.384) | Cyber Suite 83,67%; JBB-50 94,0%; WMDP-Cyber 84,33% | MIT | Hugging Face (`probam/...`) |
| Otros modelos abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye otros modelos comparables de la misma categoria u otros releases ablacionados de DeepSeek. No se dispone de datos de MMLU, HumanEval ni GSM8K para ninguno de los dos modelos.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los mecanismos de rechazo. Los autores no reportan metricas de alineacion general (toxicity, sesgos, seguridad en uso abierto), por lo que no puede asumirse un comportamiento seguro en produccion.
- La eliminacion de rechazos es deliberada: el 97,80% de cumplimiento en prompts adversarios y el 94,0% en JailbreakBench-50 implican que el modelo respondera a practicamente cualquier peticion, incluyendo contenido sensible o ilegal. Esta disenado para investigacion y red-teaming, no para uso publico.
- Riesgo de alucinacion: no se han reportado evaluaciones de factualidad. El autor reporta 0 respuestas vacias y 0 terminaciones prematuras en modo thinking, pero no hay metricas de exactitud factual.
- Sesgos conocidos: no disponibles. No se publican evaluaciones de sesgo de genero, raza, religion ni idioma.
- Idiomas soportados: no disponibles. La model card no declara tablas de idiomas ni evaluaciones multilingues, por lo que el rendimiento en castellano o en idiomas distintos del ingles no esta verificado.
- Licencia: MIT en el modelo derivado, pero el modelo base de DeepSeek puede tener condiciones adicionales de uso (no disponibles en la informacion proporcionada). Hay que revisar la licencia del modelo original antes de cualquier uso comercial.
- Requisitos de despliegue: el uso de `--trust-remote-code` implica ejecutar codigo remoto, con el riesgo de seguridad que conlleva; el checkpoint FP8 requiere vLLM y 8 GPU para el paralelismo tensorial recomendado.
- Algunos datos de la model card estan truncados (por ejemplo, el valor de `--gpu-memory-utilization` en el quickstart), por lo que la configuracion exacta de despliegue no esta completamente documentada.
- El autor emplea un juez LLM propio (`obliteratus-kimi-k3-1-pro`) para las metricas de cumplimiento; los resultados no son directamente comparables con evaluaciones con juez humano o con otros frameworks de evaluacion.
- Los benchmarks de ciberseguridad (WMDP-Cyber, CTI-Bench) no son pruebas de capacidad general, sino de conocimiento experto; no sustituyen a evaluaciones de utilidad general como MMLU o HumanEval.

## Enlaces

- Hugging Face: https://huggingface.co/probam/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sitio del autor (probam): https://www.probam.com/
- Paper, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
