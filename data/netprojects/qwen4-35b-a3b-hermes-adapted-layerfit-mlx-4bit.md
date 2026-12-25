# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit es una build cuantizada a 4 bits del modelo MoE Qwen4-35B-A3B, con el adaptador de Hermes de Harness Hub fusionado en los pesos base, empaquetada en formato MLX para Apple Silicon. La produce NetProjects el 22 de diciembre de 2026 y no requiere cargar ningún adaptador externo: el merge se hizo en float32 mediante W + (alpha/r)·B·A sobre las 40 proyecciones de atencion que entrena el adaptador.

El adaptador original de Harness Hub ajusta Qwen4 para operar como el modelo subyacente del Hermes Agent en todos los niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`). La cuantizacion no es uniforme: usa la receta LayerFit de NetProjects, que asigna 8 bits a las rutas siempre activas (atencion, attention lineal, expertos compartidos y hyper-connections) y 4 bits a los expertos enrutados y a la tabla de n-gramas de 12.8 GB, que ademas puede mapearse en memoria.

Es relevante porque ofrece inferencia local de un modelo MoE de 35B con capacidad multimodal (texto e imagen), tool calling y cabeza MTP, en Macs de Apple Silicon, con una cercania medible al modelo BF16 fusionado: 89.8% de agreement top-1 en texto y codigo frente al 74.6% de un 4-bit uniforme del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) con atencion lineal, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 35B (nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (A3B en el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit LayerFit (rutas siempre activas en 8-bit, expertos enrutados y tabla de n-gramas en 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 35.2 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales y ~3B activos por token, con atencion lineal en determinadas capas, expertos compartidos siempre activos, hyper-connections y una cabeza MTP (multi-token prediction). Sobre esos pesos BF16 (revision `e45bb952`, con los pesos MTP actualizados) se fusiono el adaptador de Harness Hub (revision `0f0d0679`) en las 40 proyecciones de atencion que entrena.

La innovacion tecnica de esta build es LayerFit, la receta de cuantizacion MLX de NetProjects, que reparte bits segun la sensibilidad medida de cada modulo en lugar de usar un esquema uniforme. El resultado: 8 bits en atencion, attention lineal, expertos compartidos y hyper-connections; 4 bits en expertos enrutados y en la tabla de n-gramas de 12.8 GB (mapeable en memoria). Frente al 4-bit uniforme del mismo tamaño, LayerFit sube el agreement top-1 con el BF16 fusionado de 74.6% a 89.8% en texto y codigo, y reduce la KL media de 0.375 a 0.046.

No se han publicado datos sobre el dataset de entrenamiento del modelo base ni del adaptador, ni sobre procesos de RLHF o DPO, en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento, con niveles de esfuerzo `low`, `high` y `xhigh` gracias al adaptador de Hermes.
- Entrada de imagen: el pipeline es `image-text-to-text`, es decir, soporta prompts con imagenes ademas de texto.
- Tool calling / function calling estructurado (verificado por el autor con una llamada estructurada y el uso del resultado de la herramienta).
- Orientado a agentes: el adaptador esta entrenado para Hermes Agent y reduce en un 24-29% los tokens de salida por intento resuelto en SWE-bench Pro (medido por Harness Hub en el modelo sin cuantizar).
- Cabeza MTP (multi-token prediction) incluida para decodificacion especulativa.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local sobre Mac: con tool calling estructurado y el adaptador de Hermes, puede ejecutar tareas de edicion de repositorio en un flujo multi-paso sin salir de Apple Silicon, con un 24-29% menos de tokens de salida por intento resuelto en SWE-bench Pro (datos del modelo BF16).
- Automatizacion de terminal: el adaptador reduce un 12-38% los tokens de salida en Terminal-Bench 2.1, lo que abarata y acelera agentes que operan shell en local.
- Asistente multimodal de escritorio: el pipeline `image-text-to-text` permite preguntar sobre capturas de pantalla o imagenes en combinacion con texto, con los pesos ya cuantizados y sin cargar adaptadores.
- Analisis de documentos e imagenes en entornos sin conexion: HF_HUB_OFFLINE=1 y el runner `run_qwen4.py` permiten ejecutar el modelo completamente offline.
- Prototipado de agentes con tool calling en equipos de desarrollo sin GPU NVIDIA: el formato MLX corre en Apple Silicon con oMLX 0.8.5 instalado via Homebrew.
- Despliegue en Macs pequenos: con `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX, descarga en SSD los expertos y la tabla n-grama, permitiendo ejecutar un MoE de 35B en maquinas con menos memoria unificada que el tamano del repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de la build cuantizada en la informacion disponible. El autor incluye dos datos: los numeros de Harness Hub sobre el modelo sin cuantizar (menos tokens en SWE-bench Pro y Terminal-Bench 2.1) y las metricas de fidelidad de la cuantizacion frente al BF16 fusionado.

| Test set | Posiciones | LayerFit top-1 | LayerFit KL media | 4-bit uniforme top-1 | 4-bit uniforme KL |
|---|---|---|---|---|---|
| Texto y codigo (24 ventanas) | 7,488 | 89.8% | 0.046 | 74.6% | 0.375 |
| Respuestas de chat (12 prompts) | 451 | 92.0% | 0.080 | 87.8% | 0.187 |

## Requisitos de hardware

- Repo de 35.2 GB: la memoria unificada necesaria para cargar todos los pesos ronda ese tamano mas el espacio para KV cache y activaciones; no se proporciona un dato exacto de VRAM/unified memory.
- Pensado para Apple Silicon: requiere oMLX 0.8.5 (via Homebrew, `jundot/omlx/omlx`) con el runtime Qwen4, o el runner incluido `run_qwen4.py` con `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- En Macs con menos memoria unificada, el autor indica que funcionan las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX, que descargan a SSD partes del modelo (incluida la tabla n-grama de 12.8 GB, mapeable en memoria).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato es MLX y el runtime requerido es especifico de Qwen4 en oMLX. Existen builds GGUF separadas del autor para llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato / runtime | Licencia | Observaciones |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B totales, ~3B activos (sin verificar) | 4-bit LayerFit | MLX / oMLX, Apple Silicon | Apache 2.0 | Build objeto de esta ficha |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B totales, ~3B activos | 4-bit LayerFit | MLX / oMLX | Apache 2.0 | Mismos ajustes de cuantizacion, sin adaptador de Hermes |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales, ~3B activos | GGUF (nivel no especificado) | llama.cpp | Apache 2.0 | Misma fusion de Hermes, con archivo de imagen, multiplataforma |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B totales, ~3B activos | BF16 (sin cuantizar) | safetensors | Apache 2.0 | Modelo base fusionado; referencia de calidad frente a la que se mide la cuantizacion |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada mas alla de las metricas de agreement recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de la build cuantizada: las cifras de SWE-bench Pro y Terminal-Bench 2.1 provienen de Harness Hub sobre el modelo sin cuantizar.
- La cuantizacion introduce deriva: 89.8% y 92.0% de agreement top-1 con el BF16 fusionado implica que ~8-10% de posiciones difieren; la KL media es de 0.046 en texto y 0.080 en chat.
- La cabeza MTP esta incluida; si el runtime no la usa, no se aprovecha la decodificacion especulativa.
- Requiere procedimientos especificos (runtime Qwen4 de oMLX 0.8.5 o `run_qwen4.py`); no hay soporte estandar de vLLM o TGI. Para llama.cpp hay que usar la build GGUF.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificar.
- El repo ocupa 35.2 GB: en Macs con memoria unificada limitada conviene activar el offload a SSD, con la penalizacion de latencia que conlleva.
- Sesgos y riesgo de alucinacion: no se aporta informacion especifica; son riesgos generales de los modelos de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba, el equipo Qwen, Harness Hub ni Nous Research, y LayerFit es marca registrada de NetProjects.
- El recuento de parametros (35B / ~3B activos) no esta verificado por el Hub: se toma del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Modelo base cuantizado (adaptado): https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo de LayerFit: https://github.com/internet-projects/layerfit
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Build LayerFit MLX 4-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build GGUF de esta version: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Otras builds hermes-adapted: 2.5-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit), 3-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit), 5-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit), 6-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit), 8-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit)
- Builds con otros adaptadores: OpenCode (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit y https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF), pi (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit y https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF)
- Sitio de NetProjects: https://netprojects.com
