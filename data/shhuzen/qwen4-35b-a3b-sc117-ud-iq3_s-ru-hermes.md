# shhuzen/Qwen4-35B-A3B-SC117-UD-IQ3_S-RU-Hermes

## Resumen
Qwen4-35B-A3B-SC117-UD-IQ3_S-RU-Hermes es una cuantizacion GGUF de tipo merge distribuida por el usuario shhuzen en Hugging Face, derivada de la cuantizacion abliterada de SC117 (Unsloth Dynamic v3.5, IQ3_S) del modelo Qwen4-35B-A3B. Sobre esa base se han fusionado dos LoRA: una correccion para ruso (Russian-Fix) y una adaptacion para agentes orientada a Hermes. El resultado es un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos, pensado para ejecutar un agente local en una GPU de 6 GB (GTX 1660 Super) con offload en streaming a CPU.

El modelo se distribuye en dos shards GGUF que ocupan aproximadamente 27,8 GB en disco, con soporte de contexto de hasta 100.000 tokens y un modo de razonamiento configurable mediante "etiquetas think" y el parametro `--reasoning-effort`. Su relevancia actual radica en que demuestra que un MoE grande puede ejecutarse de forma interactiva en hardware de consumo muy limitado gracias a la combinacion de cuantizacion dinamica IQ3_S, offload selectivo de expertos MoE a CPU y decodificacion con KV cache cuantizada.

El modelo esta orientado a cargas de trabajo de agente conversacional multilingue ruso-ingles, con tool calling y razonamiento multi-paso, y hereda la licencia Apache-2.0 de sus componentes base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 100.000 tokens (configuracion recomendada inicial de 32.768) |
| Tipos de cuantizacion | GGUF IQ3_S (Unsloth Dynamic v3.5); KV cache q8_0 |
| Idiomas soportados | Ruso y ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en 2 shards, ~27,8 GB totales) |

## Arquitectura y entrenamiento
Se trata de un modelo Mixture of Experts de la familia Qwen4, concretamente la variante 35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion subyacente es IQ3_S generada con Unsloth Dynamic v3.5, que aplica precision dinamica por capa para preservar calidad en pesos criticos. Sobre esa base abliterada se han fusionado dos adaptadores LoRA: uno para corregir el rendimiento en ruso y otro adaptado al estilo y necesidades del agente Hermes. Los LoRA originales se conservan como archivos GGUF separados para experimentacion.

El modelo incorpora un modo de razonamiento explicito (etiquetas think) controlado por parametros de esfuerzo o presupuesto de pensamiento (`--reasoning-effort` o `--thinking-budget`). No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. El modelo base ha sido sometido a un proceso de abliteracion (eliminacion de direcciones de rechazo) antes de la cuantizacion.

## Capacidades
- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable.
- Soporte de agentes para ejecucion local con Hermes y tool calling en el harness de referencia.
- Capacidad multilingue en ruso e ingles.
- Razonamiento orientado a tareas de agente (planificacion, uso de herramientas, respuestas de several turnos).
- Modelo abliterado: dispone de menos mecanismos de rechazo ante peticiones sensibles.
- Compatible con contexto muy largo (hasta 100.000 tokens) con KV cache cuantizada q8_0.

## Casos de uso
- Agente local en GPU de 6 GB: ejecutar un agente Hermes conversacional en una GTX 1660 Super con offload CPU, aprovechando la baja activacion del MoE para mantener 47,6 tok/s de generacion.
- Agentes de desarrollo multilingue ruso-ingles: integracion en pipelines de asistencia al programador que requieran alternar entre instrucciones en ruso y documentacion en ingles.
- Automatizacion de tareas de escritorio o fichero con tool calling: uso de un harness de agente que llama a comandos del sistema, manteniendo contexto largo de 32.000-100.000 tokens en un equipo de sobremesa.
- Analisis de documentos largos en ruso: procesado de informes extensos con la ventana de 100.000 tokens y el KV cache cuantizado para reducir VRAM.
- Chatbot de atencion tecnica local: conversaciones multi-turno en ruso con memoria extendida y sin dependencia de servidores externos.
- Asistente de razonamiento con presupuesto de pensamiento: tareas que requieren cadenas de razonamiento largas activando `--reasoning-effort high` o `--thinking-budget 16000`.
- Entornos sin internet o con requisitos de privacidad: despliegue local en un PC con 32 GB de RAM DDR5 y GPU de 6 GB.

## Benchmarks y rendimiento
| Conjunto | Resultado |
|---|---|
| dev20 (held-out) | 17/18 superados |
| owner50 (tareas reales) | 43/50 |
| Generacion | 47,6 tok/s |
| Prefill | ~714 tok/s |

Los datos anteriores estan medidos por el autor con el harness Hermes sobre GTX 1660 Super 6 GB + Ryzen 5 7500F + 32 GB DDR5 y una build personalizada de CUDA (RustingStrata 1.9.4). No son benchmarks sinteticos publicados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM: la cuantizacion completa no cabe en 6 GB; requiere offload selectivo de expertos MoE a CPU (`--n-cpu-moe 39`) y KV cache q8_0. El autor documenta ejecucion funcional en 6 GB con la configuracion indicada.
- GPU recomendadas: la documentacion solo valida GTX 1660 Super 6 GB; no se reportan pruebas en A100, H100 ni RTX 4090.
- RAM del sistema: 32 GB DDR5 reportados en el entorno de prueba.
- Despliegue: llama.cpp / llama-server (recomendado), LM Studio y Ollama via Modelfile. Compatible con descarga directa desde HF usando `-hf` y deteccion automatica de los dos shards.
- Contexto: la configuracion recomendada inicial es `-c 32768`; el autor reporta hasta 100.000 tokens en su entorno.
- Rendimiento observado: 47,6 tok/s de generacion y ~714 tok/s de prefill en el equipo descrito.
- Flags clave: `-ngl 99 --n-cpu-moe 39 -c 32768 -ctk q8_0 -ctv q8_0 --flash-attn --reasoning-effort high --jinja`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-UD-IQ3_S-RU-Hermes | 35B MoE (3B activos) | hasta 100.000 | dev20 17/18; owner50 43/50 (medidos por autor) | Apache-2.0 | GGUF split en HF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE (3B activos) | no disponible | no disponible | Apache-2.0 (heredada) | GGUF en HF |
| Qwen4-35B-A3B (original, no abliterado) | 35B MoE (3B activos) | no disponible | no disponible | no disponible | no disponible |

Nota: los LoRA fusionados (Russian-Fix y Hermes-adapted xhigh preview) son las piezas que diferencian este merge de la base SC117; no se dispone de datos comparativos cuantitativos entre ambos.

## Limitaciones y advertencias
- Es un modelo abliterado: se han eliminado mecanismos de rechazo, por lo que puede generar contenido sensible sin las salvaguardas del modelo original. No recomendado para productos expuestos a usuarios finales sin un filtro adicional.
- Alucinacion: como todo modelo de lenguaje, puede inventar informacion; el autor no reporta tasas de alucinacion medida mas alla de sus conjuntos propios.
- Cobertura de idiomas limitada a ruso e ingles; el rendimiento en castellano no esta validado.
- La cuantizacion IQ3_S introduce perdida de calidad frente a pesos completos; no se han publicado evaluaciones comparativas de la degradacion.
- Los benchmarks publicados son mediciones del autor en su entorno (dev20, owner50) y no sustituyen a evaluaciones estandarizadas.
- Requiere 32 GB de RAM para el offload descrito; en maquinas con menos RAM el comportamiento no esta documentado.
- La licencia Apache-2.0 se hereda de la base y los LoRA; no consta una nota adicional del autor sobre restricciones especificas.
- El repositorio declara `inference: false`, por lo que el uso esta orientado a llama.cpp y no a transformers estandar.
- Cuidado al desplegar: la etiqueta "6gb-vram" del autor implica offload CPU, no ejecucion integra en GPU.

## Enlaces
- Hugging Face: https://huggingface.co/shhuzen/Qwen4-35B-A3B-SC117-UD-IQ3_S-RU-Hermes
- Modelo base (cuantizacion abliterada): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA Russian-Fix: https://huggingface.co/atrezonator/Qwen4-35B-A3B-Russian-Fix-LoRA
- LoRA Hermes-adapted xhigh preview: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Guia de configuracion local: https://github.com/shhuzen/qwen4-35b-local-agent
