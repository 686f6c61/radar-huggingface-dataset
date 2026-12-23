# netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit

## Resumen

Qwen4-35B-A3B-pi-adapted-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de la familia Qwen, con el adaptador pi de Harness Hub ya fusionado en los pesos. El adaptador pi ajusta el modelo base para operar como motor del agente de programacion pi en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). La cuantizacion la ha realizado NetProjects con su receta LayerFit, que asigna mas bits a las rutas sensibles y menos a las menos sensibles.

El modelo es relevante porque permite ejecutar localmente en un Mac un MoE de 35B parametros totales con vision, tool calling y un cabezal MTP (multi-token prediction) sin necesidad de cargar un adaptador aparte. Los pesos ocupan 48,7 GB y el modelo conserva una alta fidelidad respecto a los pesos BF16 fusionados: 92,6 % de acuerdo top-1 en texto y codigo y 95,8 % en respuestas de chat.

La arquitectura es un transformer MoE (qwen4_moe) con atencion lineal y expertos compartidos, empaquetado como image-text-to-text. La licencia es Apache 2.0, la misma que el modelo base y el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, expertos compartidos y hyper-connections |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX (LayerFit): rutas siempre activas en 8-bit, expertos enrutados en 6-bit, tabla n-gram de 12,8 GB en 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 48,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal, expertos compartidos y hyper-connections. El adaptador pi de Harness Hub se fusiono sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con pesos MTP actualizados) mediante la formula W + (alpha/r)·B·A en float32, sobre las 40 proyecciones de atencion que entrena el adaptador.

La cuantizacion LayerFit de NetProjects mantiene las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) en 8-bit, cuantiza los expertos enrutados a 6-bit y comprime la tabla n-gram de 12,8 GB a 4-bit con posibilidad de mapeo en memoria. Segun Harness Hub, medido sobre el modelo sin cuantizar bajo pi, el adaptador mantiene la precision del modelo base dentro del ruido en cada nivel de esfuerzo, con entre un 9 y un 11 % menos de tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % menos en SWE-bench Pro, ademas de menos llamadas a herramientas por intento resuelto. NetProjects no ha evaluado estos benchmarks sobre la version cuantizada.

## Capacidades

- Generacion de texto y razonamiento en varios niveles de esfuerzo (`low`, `high`, `xhigh`).
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurado.
- Uso como motor de agente de programacion (pi) con razonamiento multi-paso.
- Cabezal MTP (multi-token prediction) incluido.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en Mac: el adaptador pi esta entrenado especificamente para operar como el modelo detras del agente pi, con menos tokens de salida y menos llamadas a herramientas por intento resuelto, lo que reduce coste y latencia en tareas de edicion de codigo.
- Revision de codigo asistida con imagenes: al soportar entrada de imagen y texto, el modelo puede analizar capturas de errores, diagramas o interfaces junto con el codigo fuente en una misma conversacion.
- Automatizacion de tareas de desarrollo en Apple Silicon: se puede servir con oMLX 0.8.5 o ejecutar con el runner offline `run_qwen4.py`, integrándolo en flujos locales sin depender de la nube.
- Uso en Macs con poca memoria: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar parte de los expertos o de la tabla de embeddings a SSD, habilitando el modelo en equipos con menos RAM que los 48,7 GB de pesos.
- Evaluacion de cuantizacion para investigacion: la ficha reporta metricas de fidelidad (acuerdo top-1 y KL media) frente a BF16, util para estudiar el impacto de recetas de cuantizacion mixta en modelos MoE.
- Despliegue de un asistente conversacional multimodal local: el pipeline image-text-to-text permite responder preguntas sobre imagenes en un entorno privado sin salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. NetProjects indica explicitamente que no ha evaluado la build cuantizada. Los unicos datos de rendimiento son de Harness Hub sobre el modelo sin cuantizar bajo pi:

| Metrica | Resultado |
|---|---|
| Precision en Terminal-Bench 2.1 (por nivel de esfuerzo) | Igual que el modelo base dentro del ruido |
| Tokens de salida en Terminal-Bench 2.1 | 9-11 % menos |
| Tokens de salida en SWE-bench Pro | 19-33 % menos |
| Llamadas a herramientas por intento resuelto | Menos que el modelo base |

Fidelidad de la cuantizacion frente a los pesos BF16 fusionados:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 92,6 % | 0,022 |
| Respuestas de chat (12 prompts) | 451 | 95,8 % | 0,035 |

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan 48,7 GB; se necesita un Mac con al menos esa memoria unificada para cargar el modelo completo.
- GPU recomendadas: Apple Silicon (M-series). No es compatible con GPU NVIDIA/AMD en este formato.
- Cabe en GPU consumer: si, en Macs con memoria unificada suficiente (por ejemplo, configuraciones de 64 GB o superiores). En Macs mas pequenas se pueden usar las opciones de offload a SSD de oMLX.
- Opciones de despliegue: oMLX 0.8.5 (instalacion via Homebrew `jundot/omlx/omlx`) o el runner offline incluido `run_qwen4.py`. Existe una build GGUF para llama.cpp en el mismo repositorio de NetProjects.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-MLX-6bit (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 6-bit, 48,7 GB |
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 4-bit, menor tamano |
| Qwen4-35B-A3B-pi-adapted-MLX-8bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 8-bit, mayor fidelidad y tamano |
| Qwen4-35B-A3B-pi-adapted-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF para llama.cpp |

No se dispone de datos de benchmarks comparativos entre estas builds en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta restringido a Apple Silicon y al runtime MLX; no se puede ejecutar en GPU NVIDIA o AMD con este formato.
- Los 48,7 GB de pesos requieren un Mac con memoria unificada alta; en equipos menores es necesario usar offload a SSD, con la penalizacion de latencia correspondiente.
- NetProjects no ha evaluado los benchmarks sobre la version cuantizada; las cifras de rendimiento del adaptador pi corresponden al modelo sin cuantizar.
- El recuento de parametros (35B totales, ~3B activos) no esta verificado y procede del nombre del modelo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto no esta afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Earendil.
- La cuantizacion introduce una perdida de fidelidad medible (92,6 % de acuerdo top-1 en texto y codigo), relevante en tareas que requieren precision exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Modelo base (adaptador pi): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build de referencia Qwen4 LayerFit MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Build MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Sitio de NetProjects: https://netprojects.com
