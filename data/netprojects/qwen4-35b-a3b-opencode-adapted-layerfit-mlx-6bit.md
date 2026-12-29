# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit es una build cuantizada en 6 bits del modelo Qwen4-35B-A3B de la familia Qwen, con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 23 de diciembre de 2026 con el objetivo de ejecutar el agente de codificacion OpenCode sobre Apple Silicon mediante MLX, sin necesidad de cargar un adaptador separado.

El modelo mantiene las capacidades del Qwen4 original (entrada de texto e imagen, tool calling y cabeza MTP) y aplica la receta de cuantizacion propia de NetProjects, LayerFit, que asigna mas bits a las rutas mas sensibles (atencion, atencion lineal, expertos compartidos y hyper-connections a 8 bits) y menos a los expertos enrutados (6 bits). El repositorio ocupa 48,7 GB y la tabla n-gram de 17,9 GB es mapeable en memoria.

Es relevante porque ofrece una alternativa lista para produccion local en Macs para tareas de ingenieria de software asistida, con una fidelidad medida frente al modelo BF16 fusionado del 93,3 % de acuerdo top-1 en texto y codigo y del 95,8 % en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (qwen4_moe) con atencion lineal y hyper-connections |
| Parametros totales | 35B (segun el nombre del modelo); recuento sin verificar por el autor |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits LayerFit (rutas siempre activas a 8 bits, expertos enrutados a 6 bits, tabla n-gram a 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B de la familia Qwen, una arquitectura Mixture of Experts con atencion lineal, expertos compartidos y hyper-connections. La build de NetProjects parte de los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) y fusiona el adaptador OpenCode de Harness Hub (revision `2061455f`) mediante la formula W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena el adaptador.

La cuantizacion emplea LayerFit, la receta de MLX de NetProjects: las rutas siempre activas se mantienen en 8 bits y los expertos enrutados en 6 bits, con una tabla n-gram de 17,9 GB tambien en 6 bits que puede mapearse en memoria. Frente al modelo BF16 fusionado, la build mide un 93,3 % de acuerdo top-1 en 7.488 posiciones de texto y codigo (KL media top-64 de 0,021) y un 95,8 % en 451 posiciones de respuestas de chat (KL media de 0,030).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y codigo en el marco del agente OpenCode.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurados; el paquete del autor pasa una llamada a herramienta estructurada y el uso del resultado.
- Razonamiento en varios niveles de esfuerzo (`low`, `high`, `xhigh`) heredados del adaptador OpenCode.
- Cabeza MTP incluida.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistencia de codificacion local en Mac: el modelo se integra como backend de OpenCode y ejecuta tareas de edicion de codigo en el propio equipo, con los tres niveles de esfuerzo de razonamiento ajustables.
- Reduccion de coste de tokens en pipelines de agentes: el adaptador OpenCode reporta entre un 24 y un 34 % menos de tokens de salida por intento resuelto en SWE-bench Pro, lo que abarata tareas repetitivas de correccion de bugs.
- Tareas de terminal automatizadas: en Terminal-Bench 2.1 se reporta una reduccion de entre 45 y 30 % de tokens con variaciones de precision de -3,0 / -1,4 / +2,4 puntos segun el nivel de esfuerzo, util para flujos de operaciones sobre shell.
- Analisis de capturas de pantalla o diagramas para documentacion tecnica: la entrada de imagen permite pasar imagenes junto a la peticion de texto.
- Despliegue offline en Apple Silicon: al no requerir adaptador externo y usar MLX con offload de expertos y de PLE en SSD, sirve para entornos sin conectividad en equipos de 64 a 128 GB de RAM unificada.
- Experimentacion en investigacion de cuantizacion: la receta LayerFit y las metricas de fidelidad publicadas permiten comparar el efecto de cuantizar por capas en un MoE de 35B.

## Benchmarks y rendimiento

Los datos de benchmark proporcionados corresponden al modelo no cuantizado con el adaptador OpenCode bajo el arnés OpenCode; el autor indica que no ha medido el rendimiento de la build cuantizada.

| Test | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro | Tokens de salida por intento resuelto | -24 a -34 % | -24 a -34 % | -24 a -34 % |
| SWE-bench Pro | Cambio de precision (puntos) | -2,6 | -2,6 | +1,3 |
| Terminal-Bench 2.1 | Tokens de salida por intento resuelto | -30 a -45 % | -30 a -45 % | -30 a -45 % |
| Terminal-Bench 2.1 | Cambio de precision (puntos) | -3,0 | -1,4 | +2,4 |

Ademas, la fidelidad de la cuantizacion frente al BF16 fusionado es: 93,3 % de acuerdo top-1 y KL media de 0,021 en texto y codigo; 95,8 % de acuerdo top-1 y KL media de 0,030 en chat.

## Requisitos de hardware

- Tamanos de pesos: 48,7 GB (repo completo con tabla n-gram de 17,9 GB mapeable en memoria).
- Requiere Apple Silicon con suficiente RAM unificada; no se especifica la configuracion minima en la documentacion disponible.
- Opciones de offload: el runtime oMLX ofrece `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para Macs de menor memoria.
- Despliegue: oMLX 0.8.5 (instalacion Homebrew `jundot/omlx/omlx`) o el runner incluido `run_qwen4.py`.
- Dependencias de ejecucion: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.
- Plataformas: solo Apple Silicon (MLX); para otros entornos el autor publica una build GGUF compatible con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit | 35B totales, 3B activos | 6 bits LayerFit | MLX, safetensors | Apache 2.0 | Esta build |
| Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales, 3B activos | GGUF, multiples niveles | GGUF | Apache 2.0 | Publica |
| Qwen4-35B-A3B-LayerFit-MLX-6bit | 35B totales, 3B activos | 6 bits LayerFit | MLX, safetensors | Apache 2.0 | Publica (sin adaptador OpenCode) |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | BF16 | safetensors | Apache 2.0 | Base oficial |

Las builds con adaptadores pi y Hermes de Harness Hub tambien estan publicadas en la misma cuenta de NetProjects, con cuantizaciones de 4 bits para MLX y variantes GGUF.

## Limitaciones y advertencias

- No hay resultados de benchmark de la build cuantizada; las cifras publicadas provienen del modelo sin cuantizar con el adaptador OpenCode.
- El recuento de parametros de 35B/3B proviene del nombre del modelo y no esta verificado por la plataforma.
- La compatibilidad se limita a Apple Silicon con el runtime oMLX y las versiones exactas de dependencias indicadas.
- La arquitectura MoE con offload en SSD implica que los Macs de menor RAM tendran penalizacion de latencia considerable.
- El adaptador esta ajustado a los niveles de esfuerzo de OpenCode; otros usos pueden obtener precision distinta a la reportada.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial; no hay restricciones adicionales documentadas. NetProjects declara no estar afiliada a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode. LayerFit es marca registrada de NetProjects.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto OpenCode: https://opencode.ai
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Build MLX 6 bits sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Builds MLX 2.5, 3, 4, 5 y 8 bits: https://huggingface.co/netprojects (misma cuenta)
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Web de NetProjects: https://netprojects.com
