# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit

## Resumen

`netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit` es una cuantizacion en 3 bits mediante la receta LayerFit de NetProjects sobre el modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) con el adaptador Hermes de Harness Hub ya fusionado en los pesos. El resultado es un unico paquete de 30,9 GB en formato MLX, pensado para ejecutarse en Apple Silicon con el runtime de Qwen4 de oMLX 0.8.5, sin necesidad de cargar un adaptador por separado.

El adaptador Hermes entrena al modelo para funcionar como cerebro del agente Hermes Agent de Nous Research en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Segun los datos de Harness Hub, reduce entre un 24 % y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro con una precision dentro de 3 puntos del modelo base, y entre un 12 % y un 38 % en Terminal-Bench 2.1. NetProjects no ha replicado esos benchmarks sobre la version cuantizada.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano con vision, tool calling y cabeza MTP en equipos Mac, a costa de una perdida medible de fidelidad respecto al BF16 fusionado: un 85,2 % de acuerdo top-1 en texto y codigo y un 88,7 % en respuestas de chat, frente al 60,2 % y 73,4 % de una cuantizacion uniforme de 3 bits del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de Qwen4 (attention + linear attention + shared experts + hyper-connections), con cabeza MTP |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits en expertos enrutados; 8 bits en rutas siempre activas (attention, linear attention, shared experts, hyper-connections); tabla n-gram de 12,8 GB en 4 bits con memory-mapping |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 30,9 GB) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen4-35B-A3B-hermes-adapted (revision 0f0d0679) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (revision `e45bb952`), un MoE con expertos enrutados y rutas siempre activas que incluyen atencion estandar, atencion lineal, expertos compartidos y hyper-connections. Sobre los pesos BF16 se fusiono el adaptador Hermes de Harness Hub mediante la formula W + (alpha/r)·B·A en float32 en las 40 proyecciones de atencion que entrena el adaptador. Posteriormente, NetProjects aplico su receta LayerFit: asignar mas bits a las capas cuya sensibilidad medida lo justifica y menos a las que no. En concreto, las rutas siempre activas quedan en 8 bits y los expertos enrutados en 3 bits; la tabla n-gram de 12,8 GB se guarda en 4 bits y puede mapearse en memoria.

El adaptador Hermes se entreno para el Hermes Agent de Nous Research en tres niveles de esfuerzo de razonamiento. Harness Hub reporta, medidos sobre el modelo sin cuantizar, reducciones de tokens de salida del 24-29 % en SWE-bench Pro con cambios de precision de +2,6 / +2,6 / −0,7 puntos en `low` / `high` / `xhigh`, y del 12-38 % en Terminal-Bench 2.1 con cambios de −1,0 / −5,0 / −1,5 puntos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) gracias al adaptador Hermes.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling, con soporte verificado de llamadas estructuradas y uso del resultado de la herramienta.
- Uso como agente multi-paso, orientado explicitamente al Hermes Agent de Nous Research.
- Cabeza MTP (multi-token prediction) incluida en los pesos, util para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (etiquetas think) segun el modelo base Qwen4; no se detalla en la model card.

## Casos de uso

- Agente de programacion en local sobre Mac: el modelo puede resolver tareas de edicion de codigo y ejecucion de comandos en Terminal-Bench y SWE-bench Pro con menos tokens de salida que el base, lo que reduce coste y latencia en bucles agente largos.
- Asistente de terminal integrado en flujos de desarrollo: con tool calling y vision, puede inspeccionar capturas de pantalla de errores y ejecutar comandos de shell en un mismo bucle.
- Automatizacion de tareas de oficina con imagenes: al aceptar entrada image-text-to-text, sirve para extraer datos de capturas, diagramas o documentos escaneados y devolver JSON estructurado.
- Desarrollo asistido en portatiles Apple Silicon: el paquete MLX de 30,9 GB cabe en Macs con 64 GB o mas de memoria unificada, con opciones de offload a SSD (`qwen4_ple_ssd_offload`) y de expertos (`moe_expert_offload_enabled`) para equipos mas pequenos.
- Evaluacion de agentes en entornos aislados: al no requerir adaptador separado y ejecutarse offline con `HF_HUB_OFFLINE=1`, es adecuado para pruebas reproducibles de agentes en maquinas sin conexion.
- Prototipado de asistentes con razonamiento configurable: permite elegir entre `low`, `high` y `xhigh` segun el presupuesto de latencia, algo util en atencion al cliente o generacion de informes donde el coste por token importa.

## Benchmarks y rendimiento

Datos de fidelidad del cuantizado respecto al BF16 fusionado, medidos por NetProjects con los mismos token ids:

| Conjunto de prueba | Posiciones | LayerFit top-1 | LayerFit KL media | 3-bit uniforme top-1 | 3-bit uniforme KL |
|---|---|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 85,2 % | 0,107 | 60,2 % | 0,866 |
| Respuestas de chat (12 prompts) | 451 | 88,7 % | 0,168 | 73,4 % | 0,685 |

Datos del adaptador Hermes medidos por Harness Hub sobre el modelo sin cuantizar:

| Benchmark | Cambio de precision (low / high / xhigh) | Reduccion de tokens de salida |
|---|---|---|
| SWE-bench Pro | +2,6 / +2,6 / −0,7 puntos | 24-29 % |
| Terminal-Bench 2.1 | −1,0 / −5,0 / −1,5 puntos | 12-38 % |

No se han publicado resultados de benchmarks del build cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 30,9 GB de pesos, mas overhead del runtime MLX; en la practica se recomienda un Mac con 64 GB de memoria unificada o mas.
- GPU recomendadas: Apple Silicon (M-series). No esta pensado para GPU NVIDIA; para ese caso existe el build GGUF del mismo autor.
- Cabe en consumer GPU: no en el sentido habitual (no es un formato para CUDA); en Apple Silicon, si en configuraciones de 64 GB o superiores, y con offload a SSD y de expertos en Macs mas pequenas.
- Opciones de despliegue: oMLX 0.8.5 (instalacion via Homebrew, runtime de Qwen4), runner offline incluido `run_qwen4.py`, y el build GGUF para llama.cpp.
- Dependencias del runner: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit | 35B totales / 3B activos | No disponible | 3-bit LayerFit MLX | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | No disponible | 4-bit LayerFit MLX | Apache 2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos | No disponible | GGUF (nivel no especificado) | Apache 2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit | 35B totales / 3B activos | No disponible | 3-bit LayerFit MLX sin adaptador Hermes | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre el build de 3 bits y el de 4 bits en la informacion proporcionada.

## Limitaciones y advertencias

- El cuantizado a 3 bits introduce una perdida medible de fidelidad: 85,2 % de acuerdo top-1 en texto y codigo y 88,7 % en chat frente al BF16 fusionado; el KL medio de 0,107 y 0,168 indica deriva en la distribucion de probabilidad.
- Los benchmarks de Hermes (SWE-bench Pro, Terminal-Bench 2.1) fueron medidos por Harness Hub sobre el modelo sin cuantizar; NetProjects no los ha replicado sobre este build.
- El modelo esta restringido al entorno Apple Silicon con runtime oMLX 0.8.5 y versiones concretas de dependencias; no es portable a CUDA sin usar el build GGUF.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia publica de uso en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados, riesgo de alucinacion ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Nous Research.
- "LayerFit" es una marca registrada de NetProjects; el uso del nombre en derivados puede estar restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 3-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build Hermes adapted LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build Hermes adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Sitio de NetProjects: https://netprojects.com
