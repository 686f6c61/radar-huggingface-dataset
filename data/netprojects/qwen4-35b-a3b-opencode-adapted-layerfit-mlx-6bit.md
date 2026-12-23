# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos) con el adaptador de OpenCode de Harness Hub ya fusionado en los pesos. Lo publica NetProjects y esta pensado para ejecutarse en Apple Silicon mediante oMLX o el runner incluido. El build ocupa 48,7 GB y no necesita cargar ningun adaptador por separado.

El adaptador de OpenCode ajusta Qwen4 para funcionar como el modelo detras del agente de programacion OpenCode en todos los niveles de esfuerzo de razonamiento (low, high y xhigh). Segun Harness Hub, medido sobre el modelo sin cuantizar, reduce entre un 24 y un 34 % los tokens de salida por intento resuelto en SWE-bench Pro y entre un 30 y un 45 % en Terminal-Bench 2.1, con variaciones de precision de entre -3,0 y +2,4 puntos segun el nivel.

La receta LayerFit de NetProjects asigna mas bits a las rutas sensibles (atencion, atencion lineal, expertos compartidos y hyper-connections en 8 bits) y 6 bits a los expertos enrutados; la tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. El modelo incluye entrada de imagen, tool calling y cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion y atencion lineal, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 35.000 millones (35B) segun el nombre del modelo; recuento no verificado |
| Parametros activos | 3.000 millones (A3B) segun el nombre del modelo; recuento no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits LayerFit MLX (rutas always-on en 8 bits, expertos enrutados en 6 bits, tabla n-gram en 4 bits); existen builds de 2,5, 3, 4 y 5 bits y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx); tamano del repo 48,7 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. La model card cita explicitamente atencion, atencion lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction). Incluye entrada de imagen y tool calling.

Sobre ese base, Harness Hub entrena un adaptador LoRA para OpenCode en las 40 proyecciones de atencion. NetProjects fusiona el adaptador (revision `2061455f`) sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) mediante la formula W + (alpha/r)·B·A en float32, y despues aplica la cuantizacion LayerFit. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La receta LayerFit decide el numero de bits por capa segun la sensibilidad medida: las rutas always-on (atencion, atencion lineal, expertos compartidos, hyper-connections) permanecen en 8 bits, los expertos enrutados en 6 bits y la tabla n-gram de 12,8 GB en 4 bits con posibilidad de memory mapping. NetProjects reporta la fidelidad frente al modelo BF16 fusionado con los mismos token ids: 93,3 % de acuerdo top-1 y KL media (top-64) de 0,021 sobre 7.488 posiciones de texto y codigo, y 95,8 % de acuerdo top-1 con KL media de 0,030 sobre 451 posiciones de respuestas de chat.

## Capacidades

- Generacion de texto y codigo, con modo de razonamiento configurable en tres niveles de esfuerzo (low, high y xhigh).
- Entrada de imagen (pipeline image-text-to-text), verificada en el paquete publicado con una pregunta sobre imagen.
- Tool calling y function calling estructurado, verificado con una llamada estructurada y uso del resultado de la herramienta.
- Uso como modelo de agente de programacion bajo OpenCode, con flujos multi-paso.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion en local sobre Apple Silicon: el adaptador OpenCode esta disenado para el agente OpenCode y los niveles de esfuerzo permiten reducir tokens de salida (24-34 % menos en SWE-bench Pro segun Harness Hub) manteniendo precision, lo que abarata y acelera cada intento en un Mac con memoria unificada suficiente.
- Automatizacion de tareas de terminal: con el ajuste de OpenCode para Terminal-Bench 2.1 (30-45 % menos tokens), el modelo encaja en pipelines que ejecutan comandos y procesan su salida en varios pasos.
- Revision de codigo asistida con imagenes: al aceptar entrada de imagen, puede analizar capturas de errores, diagramas o disenos junto con el codigo del repositorio en una misma conversacion.
- Integracion en herramientas de desarrollo tipo asistente de IDE: el tool calling estructurado y la cabeza MTP permiten generar llamadas a herramientas y continuar el bucle de agente sin adaptador externo.
- Prototipado de agentes con contexto de codigo extenso: el modelo MoE con solo 3.000 millones de parametros activos reduce el coste por token frente a un modelo denso de 35B, adecuado para iterar sobre repositorios en un equipo pequeno.
- Despliegue offline en portatiles Mac: el runner `run_qwen4.py` y oMLX permiten ejecutar el modelo sin conexion (HF_HUB_OFFLINE=1), util en entornos con requisitos de confidencialidad del codigo.
- Evaluacion de cuantizacion: los datos de acuerdo top-1 y KL frente al BF16 permiten usar este build como referencia para comparar recetas de cuantizacion en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios del build cuantizado en la informacion disponible. NetProjects indica que no evaluo el build cuantizado. Los unicos datos de rendimiento son los de Harness Hub sobre el modelo sin cuantizar bajo OpenCode:

| Benchmark | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro | Tokens de salida por intento resuelto | -24 a -34 % | -24 a -34 % | -24 a -34 % |
| SWE-bench Pro | Cambio de precision (puntos) | -2,6 | -2,6 | +1,3 |
| Terminal-Bench 2.1 | Tokens de salida por intento resuelto | -30 a -45 % | -30 a -45 % | -30 a -45 % |
| Terminal-Bench 2.1 | Cambio de precision (puntos) | -3,0 | -1,4 | +2,4 |

Fidelidad del build 6-bit frente al BF16 fusionado (mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 93,3 % | 0,021 |
| Respuestas de chat (12 prompts) | 451 | 95,8 % | 0,030 |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon; requiere el runtime de Qwen4 de oMLX 0.8.5 (instalacion Homebrew) o el runner offline `run_qwen4.py`.
- Memoria: el repo pesa 48,7 GB, por lo que la inferencia completa exige un Mac con memoria unificada por encima de esa cifra; no se dispone de estimacion de VRAM para GPU discretas.
- Macs mas pequenos: la model card indica que los ajustes de oMLX `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` funcionan con este build para descargar parte del modelo a SSD.
- La tabla n-gram de 12,8 GB en 4 bits admite memory mapping, lo que reduce la presion de memoria residente.
- Opciones de despliegue: oMLX, runner offline incluido; para llama.cpp existe el build GGUF de la misma familia. No hay soporte MLX en vLLM ni TGI.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit) | 35B totales / 3B activos (segun nombre) | no disponible | MLX 6 bits, Apple Silicon | Apache 2.0 | Adaptador OpenCode fusionado; 48,7 GB |
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit (NetProjects) | 35B / 3B | no disponible | MLX 4 bits | Apache 2.0 | Mismo adaptador, menos bits y menor huella de memoria |
| Qwen4-35B-A3B-opencode-adapted-GGUF (NetProjects) | 35B / 3B | no disponible | GGUF (llama.cpp) | Apache 2.0 | Mismo adaptador, multiplataforma con llama.cpp |
| Qwen4-35B-A3B (Qwen) | 35B / 3B | no disponible | BF16 | Apache 2.0 | Modelo base sin adaptador OpenCode |
| Qwen4-35B-A3B-hermes-adapted / pi-adapted (NetProjects) | 35B / 3B | no disponible | MLX 4 bits | Apache 2.0 | Mismo base con otros adaptadores de agente |

No se dispone de datos de rendimiento comparativo entre estos builds en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks del build cuantizado; las cifras de SWE-bench Pro y Terminal-Bench 2.1 son de Harness Hub sobre el modelo sin cuantizar y las de fidelidad son internas de NetProjects.
- La cuantizacion a 6 bits introduce deriva frente al BF16: 93,3 % de acuerdo top-1 en texto y codigo y 95,8 % en chat, con KL media no nula; en tareas de agente de muchos pasos el error puede acumularse.
- El adaptador esta especializado en OpenCode; su uso como modelo generalista no esta evaluado en la informacion disponible.
- Requiere Apple Silicon y el runtime de Qwen4 de oMLX 0.8.5; no es portable a GPU NVIDIA/AMD en formato MLX.
- El repo pesa 48,7 GB, lo que limita su ejecucion a Macs con memoria unificada amplia o a configuraciones con offload a SSD.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0, la misma que Qwen4 y el adaptador; NetProjects no esta afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode.
- El recuento de parametros del nombre no ha sido verificado; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 6-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build Hermes adapted: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build pi adapted: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
