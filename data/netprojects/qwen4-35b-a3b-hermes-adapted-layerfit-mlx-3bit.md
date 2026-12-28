# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit

## Resumen

netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen4-35B-A3B con el adaptador Hermes de Harness Hub ya fusionado en los pesos base. Lo publica NetProjects el 22 de diciembre de 2026 y esta pensado para ejecutarse en Apple Silicon mediante el runtime de Qwen4 incluido en oMLX 0.8.5. El problema que resuelve es doble: por un lado, adaptar el modelo al agente Hermes (Nous Research) en todos sus niveles de esfuerzo de razonamiento; por otro, reducir el peso a 30,9 GB sin perder demasiada fidelidad respecto al modelo BF16 fusionado.

La cuantizacion emplea LayerFit, una receta propietaria de NetProjects que asigna bits de forma no uniforme segun la sensibilidad medida por capa: los expertos enrutados se cuantizan a 3 bits, la atencion y la atencion lineal entre 4 y 8 bits, los expertos compartidos y las hiperconexiones a 8 bits, y la tabla n-gram de 12,8 GB a 4 bits con posibilidad de mapeo en memoria. El paquete no requiere cargar un adaptador aparte y conserva texto, entrada de imagen, tool calling y la cabeza MTP.

Su relevancia ahora radica en que permite ejecutar localmente un modelo MoE de la familia Qwen4 en Macs con memoria unificada, manteniendo una concordancia top-1 del 85,2 % en texto y codigo y del 88,7 % en respuestas de chat frente al BF16 fusionado, muy por encima de una cuantizacion uniforme de 3 bits del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer con atencion lineal y cabeza MTP (segun model card) |
| Parametros totales | 35B (indicado en el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (indicado en el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 3 bits (expertos enrutados 3 bits, atencion/atencion lineal 4-8 bits, expertos compartidos e hiperconexiones 8 bits, tabla n-gram 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con atencion y atencion lineal, hiperconexiones y una cabeza MTP (multi-token prediction). Los pesos de este build derivan de harness-hub/Qwen4-35B-A3B-hermes-adapted (revision 0f0d0679), que a su vez parte de Qwen/Qwen4-35B-A3B (revision e45bb952, con los pesos MTP actualizados). El adaptador Hermes entrena las 40 proyecciones de atencion y se fusiona en BF16 como W + (alpha/r)·B·A en float32.

La cuantizacion LayerFit reemplaza una uniformidad de 3 bits por una asignacion por capa basada en sensibilidad medida. La tabla n-gram de 12,8 GB se mantiene a 4 bits y puede mapearse en memoria para reducir la huella en RAM. La model card documenta experimentos de fidelidad frente al BF16 fusionado con los mismos token ids, mostrando ventajas claras sobre una cuantizacion uniforme de 3 bits del mismo tamano. No se detallan en la informacion disponible los datos de entrenamiento originales de Qwen4 ni si hubo RLHF o DPO en el base.

## Capacidades

- Generacion de texto y codigo.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling, validado en el paquete con una llamada estructurada y uso del resultado.
- Integracion con el agente Hermes de Nous Research en los niveles de esfuerzo de razonamiento low, high y xhigh.
- Cabeza MTP incluida para decodificacion predictiva de tokens.
- Razonamiento multi-paso orientado a tareas de ingenieria de software y terminal (segun datos de Harness Hub).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de ingenieria de software local: ejecutar el agente Hermes en un Mac con Apple Silicon para resolver issues sobre un repositorio, aprovechando la reduccion del 24-29 % de tokens de salida por intento resuelto reportada en SWE-bench Pro.
- Automatizacion de terminal: usar el modelo con tool calling para ejecutar comandos y encadenar acciones en sesiones de Terminal-Bench equivalentes, con un ahorro reportado del 12-38 % de tokens de salida.
- Asistente multimodal en escritorio: procesar capturas de pantalla o diagramas junto a preguntas de texto gracias al soporte image-text-to-text del pipeline declarado.
- Copiloto de codigo offline en MacBook: servir el modelo con oMLX y conectar un cliente de chat o IDE sin salida a internet, usando las opciones qwen4_ple_ssd_offload y moe_expert_offload_enabled para equipos con menos memoria.
- Evaluacion rapida de adaptadores Hermes: comparar el comportamiento con esfuerzo low, high y xhigh en un mismo entorno local sin depender de GPU dedicada.
- Prototipado de agentes con herramientas: validar llamadas a funciones estructuradas con xgrammar antes de portar el flujo a produccion en otra infraestructura.
- Servidor domestico bajo demanda: usar el runner offline run_qwen4.py para pruebas reproducibles en CI local de Mac.

## Benchmarks y rendimiento

Datos reportados por Harness Hub sobre el modelo sin cuantizar bajo Hermes (la model card aclara que NetProjects no ha medido el build cuantizado):

| Benchmark | Esfuerzo | Cambio de exactitud | Reduccion de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | +2,6 puntos | 24-29 % |
| SWE-bench Pro | high | +2,6 puntos | 24-29 % |
| SWE-bench Pro | xhigh | -0,7 puntos | 24-29 % |
| Terminal-Bench 2.1 | low | -1,0 puntos | 12-38 % |
| Terminal-Bench 2.1 | high | -5,0 puntos | 12-38 % |
| Terminal-Bench 2.1 | xhigh | -1,5 puntos | 12-38 % |

Fidelidad frente al modelo Hermes BF16 fusionado (mismos token ids):

| Conjunto | Posiciones | LayerFit top-1 | LayerFit KL medio | 3 bits uniforme top-1 | 3 bits uniforme KL |
|---|---|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 85,2 % | 0,107 | 60,2 % | 0,866 |
| Respuestas de chat (12 prompts) | 451 | 88,7 % | 0,168 | 73,4 % | 0,685 |

## Requisitos de hardware

- Almacenamiento: 30,9 GB de pesos en disco (tamano del repo reportado).
- Memoria unificada: dimensionada para Apple Silicon; no se publica un minimo de RAM en la model card. Las opciones qwen4_ple_ssd_offload y moe_expert_offload_enabled estan pensadas para Macs mas pequenas.
- GPU: exclusivamente Apple Silicon; no hay variante CUDA en este repo.
- Despliegue: runtime de Qwen4 incluido en la instalacion de Homebrew de oMLX 0.8.5, o el runner offline run_qwen4.py incluido con dependencias transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- Alternativas en otros formatos: build GGUF publicada en el mismo perfil para llama.cpp (con archivo de imagen), y variantes MLX de 2.5, 4, 5, 6 y 8 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este build | 35B / 3B activos (sin verificar) | LayerFit 3 bits | no disponible | Apache 2.0 | MLX safetensors |
| NetProjects Qwen4-35B-A3B-LayerFit-MLX-3bit (sin Hermes) | 35B / 3B activos | LayerFit 3 bits | no disponible | Apache 2.0 | MLX safetensors |
| NetProjects Hermes adaptado LayerFit MLX 2.5bit | 35B / 3B activos | LayerFit 2,5 bits | no disponible | Apache 2.0 | MLX safetensors |
| NetProjects Hermes adaptado LayerFit MLX 4bit | 35B / 3B activos | LayerFit 4 bits | no disponible | Apache 2.0 | MLX safetensors |
| NetProjects Hermes adaptado GGUF | 35B / 3B activos | GGUF | no disponible | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Solo Apple Silicon: depende del runtime Qwen4 en oMLX 0.8.5; no hay ruta CUDA, vLLM ni TGI en este repositorio.
- La cuantizacion de 3 bits degrada la fidelidad respecto al BF16 (85,2 % top-1 en texto y codigo; 88,7 % en chat); conviene medir tareas criticas.
- Los benchmarks reportados son del modelo sin cuantizar bajo Hermes; la model card no ha medido el build cuantizado.
- La reduccion de tokens de salida se reporta como rango (24-29 % y 12-38 %) sin desglose por nivel de esfuerzo en los datos disponibles.
- Riesgo de alucionacion: no se documenta en la model card; como cualquier modelo generativo local puede producir contenido incorrecto, especialmente en tool calling.
- Idiomas soportados y sesgos conocidos no documentados en la informacion disponible.
- Licencia Apache 2.0 (compatible con uso comercial) heredada de Qwen4 y del adaptador; NetProjects no esta afiliado a Alibaba, Qwen, Harness Hub ni Nous Research.
- LayerFit es marca registrada de NetProjects; la receta de sensibilidad por capa no se detalla completamente en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Modelo base fusionado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4 35B A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variante sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Variantes Hermes MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Sitio del editor: https://netprojects.com
