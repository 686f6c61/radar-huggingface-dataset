# Xylolabs/Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Sico-GUI-0.8B desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original es un agente de interfaz grafica (GUI agent) disenado especificamente para Android: observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Se trata de un fine-tune de Qwen3.5-0.8B sometido a siete rondas de co-evolucion datos-modelo, una metodologia cerrada en la que las interacciones del modelo generan nuevos datos de entrenamiento que a su vez refinan la siguiente iteracion.

Esta publicacion concreta, a cargo de Xylolabs, aplica tecnicas de cuantizacion Full-Hessian Block-OBS combinadas con GPTQ intra-bloque para producir pesos GGUF en ocho niveles de compresion (desde Q2_K hasta Q8_0), ademas de un proyector multimodal en BF16 (`mmproj-BF16.gguf`). El resultado permite ejecutar un agente GUI multimodal de 0.8B parametros en hardware de consumo, con tamanos de archivo que van de 0.34 GB a 0.81 GB, manteniendo una fidelidad medible frente a la referencia BF16 en GPU completa.

La relevancia de esta ficha radica en que combina dos tendencias actuales: los agentes GUI multimodales de bajo coste y la cuantizacion de alta calidad con metricas de divergencia KL verificables. El modelo hereda la licencia MIT del original, lo que facilita su adopcion en entornos de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto) |
| Parametros totales | 752.393.024 (0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas mmproj en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Modelo base | microsoft/Sico-GUI-0.8B (fine-tune de Qwen/Qwen3.5-0.8B) |
| Desarrollador | Microsoft Sico (original); Xylolabs (cuantizacion) |
| Fecha de publicacion | 4 de diciembre de 2026 (original); 5 de diciembre de 2026 (GGUF) |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque de tool-call con accion JSON etiquetada en XML |
| Tamano del repo | 4.5 GB |

## Arquitectura y entrenamiento

El modelo original es un transformer decoder-only multimodal que procesa imagenes (capturas de pantalla) y texto para generar acciones estructuradas. Se construye sobre Qwen3.5-0.8B y anade un proyector visual que en esta publicacion GGUF se distribuye como `mmproj-BF16.gguf`. La salida sigue un formato estricto: primero un bloque de razonamiento y resumen de paso, despues un unico bloque de tool-call con una accion JSON envuelta en etiquetas XML. Esta estructura facilita el parseo deterministico en pipelines de agentes.

El entrenamiento se realizo entre septiembre y noviembre de 2026 usando 8 GPU NVIDIA H20 durante 1.5 dias en total, distribuidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas potente explora el entorno, genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, y de ahi se derivan tareas de correccion y cobertura que alimentan la siguiente iteracion. La cuantizacion de Xylolabs emplea Full-Hessian Block-OBS con GPTQ intra-bloque, una tecnica que aproxima la Hessiana completa por bloques para minimizar la perdida de fidelidad, y reporta metricas de divergencia KL frente a la referencia BF16 en GPU completa con un control de auto-KL de 0.000000.

## Capacidades

- Generacion de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos para mantener coherencia en tareas largas.
- Comprension de imagenes: interpreta capturas de pantalla para localizar elementos de interfaz.
- Tool calling nativo mediante bloques JSON etiquetados en XML, disenados para parseo deterministico.
- Operacion como agente autonomo end-to-end con contexto de 262.144 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito previo a la accion (bloque de reasoning y resumen de paso).
- Ejecucion en hardware de consumo gracias a las cuantizaciones GGUF de bajo tamano.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede actuar como usuario sintetico que navega por la app, ejecuta flujos y verifica estados, reduciendo el esfuerzo de escribir scripts de UI manuales. Su contexto de 262.144 tokens permite mantener el historial completo de una sesion de prueba larga.
- Asistentes de accesibilidad: un agente que observa la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a taps y escritura concretos.
- RPA movil de bajo coste: empresas que necesitan automatizar tareas repetitivas en telefonos (rellenar formularios, consultar estados, extraer datos) pueden desplegar el modelo cuantizado en Q4_K_M (0.51 GB) en dispositivos modestos.
- Investigacion en agentes GUI: el modelo sirve como baseline reproducible y ligero para experimentar con tecnicas de planificacion, memoria y correccion de errores en entornos AndroidWorld.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente pueden alimentar pipelines de entrenamiento de modelos mayores, siguiendo la filosofia de co-evolucion del proyecto Sico.
- Despliegue en edge computing: con cuantizaciones IQ4_XS (0.46 GB) o Q2_K (0.34 GB) cabe en dispositivos con poca memoria, permitiendo inferencia local sin depender de la nube.
- Prototipado rapido de flujos de onboarding: equipos de producto pueden simular recorridos de usuario en la app para detectar fricciones antes de lanzar.

## Benchmarks y rendimiento

La model card de Xylolabs reporta metricas de fidelidad de cuantizacion frente a la referencia BF16 en GPU completa (control de auto-KL 0.000000). No se han publicado resultados de benchmarks de tarea (AndroidWorld u otros) en la informacion disponible para esta version GGUF; la model card del original menciona evaluacion en AndroidWorld con 116 tareas, pero los valores numericos no se incluyen en el extracto proporcionado.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0.34 GB | 0.536734 | 64.08% | 0.706117 | 0.575063 | 63.85% | 4/7 |
| IQ3_M | 0.42 GB | 0.135497 | 79.42% | 0.163428 | 0.148101 | 80.64% | 5/7 |
| IQ4_XS | 0.46 GB | 0.068383 | 86.08% | 0.082904 | 0.083923 | 85.23% | 5/7 |
| IQ4_NL | 0.50 GB | 0.046938 | 88.28% | 0.056565 | 0.051812 | 87.55% | 5/7 |
| Q4_K_M | 0.51 GB | 0.043878 | 88.33% | 0.053341 | 0.047594 | 87.90% | 6/7 |
| Q5_K_M | 0.61 GB | 0.011791 | 93.52% | 0.014697 | 0.013062 | 93.79% | 5/7 |
| Q6_K | 0.66 GB | 0.005004 | 95.48% | 0.005927 | 0.005884 | 95.80% | 6/7 |
| Q8_0 | 0.81 GB | 0.002164 | 97.23% | 0.002476 | 0.002741 | 96.92% | 6/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0.5 GB y 1.5 GB segun cuantizacion, mas el proyector multimodal BF16 y el contexto. Con contexto de 262.144 tokens, la cache KV puede dominar el consumo y requerir varios GB adicionales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para las cuantizaciones Q4 y superiores. Para contexto largo completo se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente en todas las GPU con al menos 4-6 GB de VRAM para cuantizaciones bajas y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime que soporte GGUF con proyector multimodal (`mmproj-BF16.gguf`). La model card indica cargar con un runtime que soporte microsoft/Sico-GUI-0.8B. Para vLLM o TGI seria necesario usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B (este) | 0.8B | 262.144 | Agente GUI Android multimodal | MIT | GGUF y safetensors |
| Sico-GUI-2B | 2B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face |

La comparativa con modelos de otros desarrolladores (por ejemplo, agentes GUI de la familia Qwen o CogAgent) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado exclusivamente para GUI de Android; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en la identificacion de elementos de interfaz: una captura ambigua o un cambio de layout puede provocar taps erroneos.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue en las instrucciones del usuario.
- La cuantizacion Q2_K muestra una degradacion notable (top-1 del 64.08% y Ans7 de 4/7); para produccion se recomienda Q4_K_M o superior.
- El contexto de 262.144 tokens, aunque amplio, implica un coste de memoria KV significativo que puede limitar el despliegue en GPUs de gama baja si se usa la ventana completa.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que conviene verificar.
- No se han publicado benchmarks de tarea (AndroidWorld) para esta version GGUF; las metricas disponibles miden fidelidad de cuantizacion, no capacidad funcional.
- El formato de salida con etiquetas XML requiere un parser robusto en produccion; cambios en el formato pueden romper el pipeline.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (entorno de evaluacion): https://github.com/google-research/android_world
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
