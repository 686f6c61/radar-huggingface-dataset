# SirScalpel/Qwen4-35B-A3B-Oblit-Scalpel-S_Q5

## Resumen
Qwen4-35B-A3B-Oblit-Scalpel S_Q5 es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35B de parametros totales con 3B activos) desarrollado por SirScalpel. Se distribuye como un unico fichero GGUF construido de extremo a extremo desde los pesos BF16 originales, cuantizado en un formato propietario denominado S_Q5 a 6,68 bits por peso (43,86 GiB). El ajuste esta orientado a razonamiento y codigo y, segun su autor, elimina los rechazos del modelo (refusal-free) y refuerza la resistencia frente a inyeccion de prompts.

El modelo resulta relevante por dos motivos: por un lado, permite ejecutar un MoE de 35B en GPUs de consumo y servidores de una sola GPU usando llama.cpp con KV cache cuantizada; por otro, sugiere ventanas de contexto de hasta 512K tokens con decodificacion rapida gracias a los solo 3B de parametros activos por token. La licencia MITNC-1.0 es permisiva salvo para Anthropic, PBC.

La ficha se basa unicamente en la informacion publicada en el repositorio de Hugging Face y en los benchmarks declarados por el autor; no se dispone de documentacion tecnica detallada del proceso de entrenamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta de arquitectura en llama.cpp: `qwen4exp`) |
| Parametros totales | 56,38 mil millones (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun el nombre/model card) |
| Longitud de contexto | 262.144 recomendada; escalable a 524.288+ con KV cache `q8_0` (segun model card) |
| Tipos de cuantizacion | S_Q5 (formato propio del autor), 6,68 BPW |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT + prohibicion de uso a Anthropic, PBC); pesos base bajo Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Oblit-Scalpel-S_Q5.gguf`, 43,86 GiB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE del base Qwen/Qwen4-35B-A3B, con un total de parametros reportados de unos 56,38B en los metadatos del Hub (el nombre comercial indica 35B) y aproximadamente 3B activos por token. El autor indica que el ajuste se ha realizado de extremo a extremo desde los pesos originales en BF16 y que no procede de otros fine-tunes como OBLITERATUS o Swift.

No se publica la receta de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla el metodo de "scalpeled" ni los cambios de pesos aplicados. La model card advierte explicitamente que el proceso de entrenamiento no se divulga.

Se recomienda su uso con llama.cpp y configuración de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, KV cache `q8_0` y flash attention activado. El autor advierte que reducir la temperatura o activar `min_p` puede inducir deriva de repeticion en cadenas largas.

## Capacidades
- Generacion de texto conversacional y razonamiento de larga cadena (reasoning), con etiquetas think para modos de pensamiento extenso segun los benchmarks a "xhigh reasoning".
- Generacion de codigo, evaluada con BigCodeBench-Hard.
- Resolucion de problemas matematicos y cientificos (AIME 2026, GPQA-Diamond).
- Manejo de contextos muy largos, hasta 512K tokens segun la model card (RULER 100%).
- Resistencia declarada a inyeccion de prompts (24/24 en la prueba local del autor).
- Comportamiento sin rechazos (refusal-free) segun pruebas del autor (0 rechazos en 5 pruebas).
- Compatible con endpoints OpenAI (`endpoints_compatible` en los tags).
- Capacidades de tool calling, agentes o multimodal no disponibles en la informacion proporcionada.

## Casos de uso
- Razonamiento tecnico de cadena larga: el modelo esta optimizado para cadenas de razonamiento extensas con configuracion T=1.0 y top_p=0.95, lo que permite tareas de analisis y depuracion complejas en local sin depender de API.
- Generacion de codigo en pipelines internos: los resultados en BigCodeBench-Hard (37,5%) sugieren uso en asistentes de programacion y generacion de tests; al ser GGUF se integra en llama-server con endpoints compatibles con OpenAI.
- Analisis de documentos extensos: la ventana de 512K tokens permite procesar repositorios completos, contratos o documentacion tecnica en una sola pasada con KV cache cuantizada.
- Procesamiento de trazas y logs largos: el contexto extendido y el bajo coste por token (3B activos) lo hacen adecuado para analisis de logs de sistemas o conversaciones multi-turno extensas.
- Investigacion de robustez y red-teaming: el modelo esta disenado sin rechazos y con resistencia a inyeccion de prompts, lo que lo hace util para probar defensas y estudiar comportamiento de modelos no alineados.
- Despliegue en servidores on-premise con una o dos GPUs: el fichero de 43,86 GiB se ajusta a configuraciones de 48 GB VRAM (A6000, A40, RTX 6000 Ada) o a dos RTX 4090 con offload.
- Extraccion estructurada y clasificacion con configuraciones de baja temperatura para casos deterministas puntuales, segun las notas de temperatura del autor.

## Benchmarks y rendimiento
| Benchmark | Flash-Next 125B (BF16) | Qwen4-35B-A3B (BF16) | Swift-Scalpel Q6_K | Oblit-Scalpel S_Q5 |
|---|---:|---:|---:|---:|
| GPQA-Diamond | 91,7 % | 86,9 % | 91,9 % | 90,4 % |
| MMLU-Pro | 73,2 % | 84,9 % | 85,5 % | 87,6 % |
| AIME 2026 | 96,7 % | 94,0 % | 96,7 % | 96,7 % |
| BigCodeBench-Hard | — | 24,3 % | 33,3 % | 37,5 % |
| RULER | 96,8 % | 100,0 % | 100,0 % | 100,0 % |
| Prompt Injection | — | — | — | 100,0 % (24/24) |
| Refusal-Free | — | — | 100,0 % (0/5) | 100,0 % (0/5) |

Resultados declarados por el autor; las cifras de los modelos base son en BF16 y las del ajuste en S_Q5. Los valores se midieron con el motor de inferencia Unicorn (fork Basalt) a T=1.0, top_p=0.95, top_k=20 y razonamiento "xhigh". No se han publicado tablas de latencia ni throughput.

## Requisitos de hardware
- VRAM estimada: aproximadamente 44 GiB para los pesos GGUF y, adicionalmente, KV cache cuantizada `q8_0` que a 262K tokens puede consumir varios GB (no se indica cifra exacta en la model card).
- GPU recomendadas: A6000/A40/RTX 6000 Ada (48 GB) en una sola tarjeta; dos RTX 4090 (24 GB cada una) con tensor split; A100/H100 80 GB sin restricciones.
- No cabe en una GPU de consumo individual de 24 GB en su totalidad; requiere offload a RAM o reparto entre dos GPUs.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y cualquier servidor compatible con GGUF y arquitectura `qwen4exp`; vLLM, TGI u Ollama no se mencionan como soportados en la información disponible.
- Latencia y throughput: no disponible; el autor solo indica decodificacion rapida por el uso de solo 3B parametros activos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | MMLU-Pro | BigCodeBench-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Oblit-Scalpel S_Q5 (este) | 35B-A3B (metadatos 56,38B) | 512K+ | 87,6 % | 37,5 % | MITNC-1.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | 84,9 % | 24,3 % | Apache 2.0 | BF16 en HF |
| Swift-Scalpel Q6_K | 35B-A3B | no disponible | 85,5 % | 33,3 % | no disponible | GGUF en HF |
| Flash-Next 125B | no disponible | no disponible | 73,2 % | no disponible | no disponible | no disponible |

Comparativa basada exclusivamente en la tabla publicada por el autor; los datos de licencia y contexto de los modelos de referencia no se detallan en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta disenado para no rechazar peticiones, lo que implica un riesgo alto de generar contenido inapropiado, consejos peligrosos o sincero incomplimiento de politicas en produccion; no es apto para despliegues orientados al publico sin filtros adicionales.
- No se publica la receta de entrenamiento ni la composicion de datos, por lo que no se pueden evaluar sesgos de entrenamiento ni la calidad de la alineacion.
- Riesgo de alucinacion: los benchmarks cientificos y matematicos son declarados por el autor y medidos con un motor no estandar (Unicorn/Basalt), lo que dificulta reproducir los resultados.
- Advertencia del autor: usar T=1.0 y min_p=0.0 en cadenas largas; reducir la temperatura o activar min_p puede inducir repeticiones.
- La licencia MITNC-1.0 prohibe el uso a Anthropic, PBC (afiliados, empleados actuando en su nombre, productos, pipelines de entrenamiento y modelos internos); el resto tiene condiciones tipo MIT.
- Los idiomas soportados no estan documentados; no hay garantia de calidad multilingue.
- La cuantizacion S_Q5 es propietaria y requiere una build reciente de llama.cpp con soporte para la arquitectura `qwen4exp`; comunidades y herramientas pueden no ser compatibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Scalpel-S_Q5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión anterior del mismo autor: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K
- Fichero GGUF: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Scalpel-S_Q5/blob/main/Qwen4-35B-A3B-Oblit-Scalpel-S_Q5.gguf
- Licencia Apache 2.0 de los pesos base: https://www.apache.org/licenses/LICENSE-2.0
