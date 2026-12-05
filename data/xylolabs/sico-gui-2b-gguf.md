# Xylolabs/Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Sico-GUI-2B desarrollado por Microsoft Research dentro del proyecto Sico. Se trata de un agente GUI para Android que observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. El modelo parte de Qwen3.5-2B y se afina a lo largo de siete rondas de un proceso de co-evolucion datos-modelo, donde las trayectorias generadas por el propio agente alimentan la siguiente iteracion de entrenamiento.

La relevancia de esta publicacion, realizada por Xylolabs, radica en que ofrece pesos cuantizados con una metodologia declarada de Full-Hessian Block-OBS combinada con GPTQ intra-bloque, manteniendo una divergencia KL muy baja respecto a la referencia BF16. Con 1.881.825.088 parametros reales y un contexto declarado de 262.144 tokens, el modelo esta pensado para desplegarse en entornos con recursos limitados sin renunciar a la precision del modelo original.

El repositorio incluye el proyector multimodal (`mmproj-BF16.gguf`) necesario para el procesamiento de imagenes, lo que permite ejecutar el pipeline image-text-to-text completo en runtimes compatibles con GGUF. La licencia MIT facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 1.881.825.088 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (incluye `mmproj-BF16.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen seguido de un bloque de tool call con una accion JSON etiquetada en XML. Deriva de Qwen3.5-2B y se ha afinado durante siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora trayectorias, se actualiza el State Machine Graph (SMG) de cada aplicacion, se generan tareas de correccion y cobertura y se sintetizan datos de capacidad para la siguiente iteracion. El entrenamiento se realizo entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias en total repartidos entre las siete rondas.

La version GGUF ha sido producida por Xylolabs aplicando Full-Hessian Block-OBS junto con GPTQ intra-bloque, una combinacion orientada a preservar la fidelidad numerica respecto al checkpoint BF16. No se detalla en la informacion disponible si el afinado incluyo RLHF o DPO, ni la composicion exacta del dataset mas alla de las trayectorias sintetizadas por el propio agente y las tareas derivadas del SMG.

## Capacidades

- Razonamiento visual sobre capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generacion de acciones estructuradas de GUI: tap, type, scroll, navigate y answer.
- Emision de un bloque de razonamiento y resumen de paso antes de cada accion, util para depuracion y trazabilidad.
- Tool calling mediante un bloque JSON etiquetado en XML que sigue el esquema del harness de Microsoft Sico.
- Ejecucion de tareas multi-paso de extremo a extremo en aplicaciones Android.
- Procesamiento de contexto largo gracias a los 262.144 tokens declarados, suficiente para historiales extensos de pasos y resumenes acumulados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aceptacion en Android: el modelo puede recorrer flujos de la app emitiendo acciones estructuradas y sirve como oraculo para validar regresiones de UI en pipelines de CI, dado su soporte de tool calling y su contexto largo.
- Asistencia a usuarios con movilidad reducida: integrado en un servicio que captura la pantalla y ejecuta ordenes en lenguaje natural, el modelo traduce la intencion del usuario en una secuencia de taps y entradas de texto.
- RPA movil para back-office: tareas repetitivas como rellenar formularios, consultar estados de pedidos o navegar entre pantallas de apps internas, aprovechando la naturaleza multimodal del modelo para adaptarse a cambios de layout.
- Generacion de datos de entrenamiento para agentes GUI: al ejecutar tareas y registrar trayectorias, el modelo produce ejemplos etiquetados que alimentan procesos de co-evolucion datos-modelo similares a los del proyecto Sico.
- Monitorizacion y auditoria de flujos en apps de terceros: el modelo puede registrar resumenes de paso y decisiones, lo que facilita la revision posterior de acciones automaticas en entornos regulados.
- Despliegue en dispositivos o servidores modestos: al estar cuantizado en Q8_0 (2,01 GB), puede servirse en una unica GPU consumer para prototipos y demos de agentes Android sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion publicados por Xylolabs, medidos contra la referencia BF16 en GPU completa (control self-KL de 0,000000):

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,01 GB | 0,001676 | 97,54% | 0,002638 | 0,001901 | 97,36% | 6/7 |

Resultados del modelo base Sico-GUI-2B en AndroidWorld (116 tareas, media de tres ejecuciones):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la informacion disponible resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: en torno a 2,5-3 GB considerando pesos (2,01 GB) y overhead de contexto y proyector visual.
- VRAM para la referencia BF16: aproximadamente 4-5 GB, segun el propio modelo base de 2B.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070) para Q8_0; A100 o H100 solo necesarias para servir en BF16 a gran escala o para evaluaciones de referencia.
- Cabe en GPU consumer: si, con margen amplio en Q8_0.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM 0.24.0 con Transformers 5.12.1 es el runtime reportado para el modelo original en BF16; TGI no consta como soportado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del backend y de la longitud del historial de pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Sico-GUI-2B-GGUF (esta ficha) | ~2B | 262.144 | 41,1 | MIT | GGUF Q8_0 |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0 | MIT | safetensors |
| Sico-GUI-4B | 4B | no disponible | 54,3 | MIT | safetensors |
| Sico-GUI-9B | 9B | no disponible | 61,5 | MIT | safetensors |

La comparativa se limita a la propia familia Sico-GUI porque en la informacion disponible no constan otros agentes GUI Android con datos publicos comparables en AndroidWorld.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en GUI de Android; su uso fuera de ese dominio (escritorio, web u otras plataformas) no esta validado.
- La tasa de exito en AndroidWorld es del 41,1%, lo que implica que mas de la mitad de las tareas fallan; no es apto para automatizaciones criticas sin supervision humana.
- Riesgo de alucinacion en la interpretacion de capturas y en la generacion de acciones JSON mal formadas; conviene validar el esquema de salida antes de ejecutar.
- No se han publicado detalles sobre sesgos demograficos, linguisticos o de otro tipo; los idiomas soportados no estan documentados.
- Solo se ofrece cuantizacion Q8_0; no hay variantes Q4 o Q5 en el repositorio, lo que limita el ahorro de memoria en hardware muy restringido.
- La licencia MIT permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo en produccion.
- El contexto declarado de 262.144 tokens no ha sido validado de forma independiente en la informacion disponible; el rendimiento en contextos muy largos puede degradarse.
- Requiere un runtime que soporte el modelo base `microsoft/Sico-GUI-2B` y el proyector multimodal; no todos los backends GGUF lo soportan aun.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de evaluacion Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre evolucion agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
