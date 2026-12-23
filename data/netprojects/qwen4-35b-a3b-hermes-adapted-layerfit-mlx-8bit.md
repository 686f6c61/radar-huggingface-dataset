# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit es una cuantizacion en 8 bits, en formato MLX y optimizada para Apple Silicon, del modelo Qwen4-35B-A3B con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y su proposito es ofrecer, sin necesidad de cargar un adaptador aparte, una version lista para ejecutar el agente Hermes (Nous Research) en Macs con chip de Apple, con pesos de 62,0 GB.

El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos por token (segun el nombre del modelo; el recuento de parametros de la ficha de Hugging Face no esta verificado). Incluye entrada de texto e imagen, tool calling y cabeza MTP. La receta LayerFit de NetProjects mantiene en 8 bits las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) y los expertos enrutados, mientras que la tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria.

Su relevancia practica esta en la fidelidad declarada frente al BF16 fusionado: 92,8% de coincidencia top-1 en texto y codigo (7.488 posiciones) y 93,3% en respuestas de chat (451 posiciones), con KL media (top-64) de 0,019 y 0,038 respectivamente. El autor indica que el paquete pasa generacion de texto, pregunta sobre imagen, tool call estructurado y uso del resultado de la herramienta, pero no ha publicado benchmarks propios del build cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion lineal, expertos compartidos y hyper-connections; incluye cabeza MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento de parametros de la ficha sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (LayerFit: rutas siempre activas y expertos enrutados a 8 bits; tabla n-gram de 12,8 GB a 4 bits, mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx), 62,0 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de Qwen4 con 35B de parametros totales y 3B activos, que combina atencion estandar con atencion lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction). Sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) se fusiono el adaptador de Harness Hub `harness-hub/Qwen4-35B-A3B-hermes-adapted` (revision `0f0d0679`) mediante W + (alpha/r)·B·A en float32 en las 40 proyecciones de atencion que entrena. El adaptador ajusta el modelo para funcionar como cerebro del Hermes Agent en los niveles de esfuerzo de razonamiento `low`, `high` y `xhigh`.

La cuantizacion LayerFit asigna mas bits a las zonas medidas como sensibles y menos a las que no lo son. En este build las rutas siempre activas y los expertos enrutados quedan en 8 bits; la tabla n-gram de 12,8 GB se reduce a 4 bits y admite mapeo en memoria. Segun Harness Hub, medido sobre el modelo sin cuantizar con Hermes, el adaptador reduce entre un 24% y un 29% los tokens de salida por intento resuelto en SWE-bench Pro con una exactitud a menos de 3 puntos del base (+2,6 / +2,6 / −0,7 en low / high / xhigh), y entre un 12% y un 38% en Terminal-Bench 2.1 con cambios de exactitud de −1,0 / −5,0 / −1,5 puntos. Son cifras del autor del adaptador; NetProjects no ha evaluado el build cuantizado.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen (pipeline image-text-to-text): preguntas y razonamiento sobre imagenes.
- Tool calling y function calling estructurado; el paquete ha pasado una llamada estructurada y el uso del resultado de la herramienta.
- Uso como agente en bucle multi-paso, con el adaptador Hermes y los niveles de esfuerzo `low`, `high` y `xhigh`.
- Razonamiento y codigo (SWE-bench Pro y Terminal-Bench 2.1 son los entornos de referencia del adaptador).
- Cabeza MTP incluida en los pesos, util para decodificacion especulativa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion en local sobre Apple Silicon: el modelo puede ejecutar el bucle de Hermes Agent (lectura de ficheros, edicion, ejecucion de comandos) con tool calling y niveles de esfuerzo configurables, sin salir de la maquina.
- Automatizacion de tareas de terminal: con el ajuste de Terminal-Bench 2.1, es adecuado para agentes que resuelven tareas de shell multi-paso con menos tokens de salida por intento resuelto.
- Asistente con imagen integrada: al aceptar entrada de imagen se puede usar para describir capturas, extraer datos de pantallazos o responder preguntas sobre diagramas dentro de un flujo conversacional.
- Servidor local con oMLX 0.8.5: se sirve mediante oMLX o el runner offline `run_qwen4.py`, util para prototipos y demos en Mac.
- Despliegue en Macs pequenos: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar partes a SSD para equipos con menos memoria unificada.
- Evaluacion de cuantizacion: el build sirve para comparar fidelidad y coste frente a las variantes 2.5, 3, 4, 5 y 6 bits del mismo modelo publicadas por NetProjects.
- Integracion con llama.cpp en entornos no Apple: existe un build GGUF del mismo modelo con adaptador Hermes, aunque este repositorio concreto es MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este build cuantizado. Los unicos datos numericos son de fidelidad frente al BF16 fusionado y las cifras del adaptador reportadas por Harness Hub sobre el modelo sin cuantizar.

| Metrica | Resultado |
|---|---|
| Coincidencia top-1, texto y codigo (24 ventanas, 7.488 posiciones) | 92,8% |
| KL media top-64, texto y codigo | 0,019 |
| Coincidencia top-1, respuestas de chat (12 prompts, 451 posiciones) | 93,3% |
| KL media top-64, respuestas de chat | 0,038 |
| SWE-bench Pro (adaptador, sin cuantizar): tokens de salida por intento resuelto | −24% a −29% |
| SWE-bench Pro (adaptador, sin cuantizar): exactitud vs. base | +2,6 / +2,6 / −0,7 (low / high / xhigh) |
| Terminal-Bench 2.1 (adaptador, sin cuantizar): tokens de salida | −12% a −38% |
| Terminal-Bench 2.1 (adaptador, sin cuantizar): exactitud vs. base | −1,0 / −5,0 / −1,5 (low / high / xhigh) |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 62,0 GB, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para cargar el modelo completo; con la tabla n-gram mapeada en memoria y el resto de buffers el margen es muy ajustado.
- GPU: exclusivamente Apple Silicon (formato MLX). No es ejecutable en GPU NVIDIA ni AMD con este repositorio.
- En Macs con menos memoria: usar `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX para descargar a SSD.
- Despliegue: oMLX 0.8.5 (instalacion Homebrew `jundot/omlx/omlx`) con el runtime de Qwen4, o el runner offline incluido `run_qwen4.py`, que requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Alternativas de cuantizacion: variantes LayerFit MLX de 2.5, 3, 4, 5 y 6 bits del mismo modelo para equipos con menos memoria; build GGUF para llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (Hermes adapted LayerFit MLX 8-bit) | 35B totales / 3B activos (segun nombre) | no disponible | MLX safetensors, 62,0 GB | Apache 2.0 | 8 bits, adaptador Hermes fusionado, solo Apple Silicon |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit | 35B / 3B | no disponible | MLX safetensors | Apache 2.0 | Mismo esquema de cuantizacion, sin adaptador Hermes |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | MLX safetensors | Apache 2.0 | Misma receta a 4 bits; menor huella, menor fidelidad esperada |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B / 3B | no disponible | GGUF | Apache 2.0 | Para llama.cpp, multiplataforma, con fichero de imagen |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B / 3B | no disponible | BF16 | Apache 2.0 | Modelo adaptado sin cuantizar; referencia de fidelidad |

## Limitaciones y advertencias

- Solo Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni AMD; para otros entornos hay que usar el build GGUF.
- Huella de 62,0 GB: exige Macs de gama alta (64 GB o mas de memoria unificada); en equipos menores hay que recurrir a offload a SSD o a builds de menos bits.
- El autor no ha publicado benchmarks del build cuantizado; las cifras de SWE-bench Pro y Terminal-Bench 2.1 corresponden al adaptador sobre el modelo sin cuantizar.
- La cuantizacion introduce divergencia: 92,8% y 93,3% de coincidencia top-1 frente al BF16, con KL no nula; en tareas agenticas de muchos pasos el error puede acumularse.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0, permisiva para uso comercial, con obligacion de conservar avisos y licencia; no hay afiliacion con Alibaba Group, el equipo Qwen, Harness Hub ni Nous Research.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros de la ficha no esta verificado: conviene validar el comportamiento antes de llevarlo a produccion.
- Requiere versiones fijas de dependencias (`transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`) y oMLX 0.8.5; otras versiones pueden no ser compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4 35B A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- LayerFit (receta de cuantizacion): https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Variantes Hermes LayerFit MLX: 2.5 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit), 3 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit), 4 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit), 5 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit), 6 bits (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit)
- Build GGUF Hermes: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Otros adaptadores: pi LayerFit MLX 4-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit), pi GGUF (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF), OpenCode GGUF (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF)
- NetProjects: https://netprojects.com
