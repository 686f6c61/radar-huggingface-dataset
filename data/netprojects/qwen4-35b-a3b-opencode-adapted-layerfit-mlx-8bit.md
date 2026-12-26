# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. La publica el usuario netprojects el 23 de diciembre de 2026 y esta pensada exclusivamente para Apple Silicon, usando el runtime Qwen4 de oMLX 0.8.5. El objetivo es ofrecer una version lista para usar como motor del agente de programacion OpenCode en los tres niveles de esfuerzo de razonamiento (low, high y xhigh) sin necesidad de cargar un adaptador externo.

El modelo combina las capacidades del Qwen4-35B-A3B base (texto, imagen, tool calling y cabeza MTP) con el ajuste del adaptador OpenCode, que segun su autor reduce entre un 24 % y un 34 % los tokens de salida por intento resuelto en SWE-bench Pro y entre un 30 % y un 45 % en Terminal-Bench 2.1. Esta variante de 8 bits ocupa 62,0 GB en el repositorio y mide su fidelidad frente al modelo fusionado en BF16 con una concordancia top-1 del 93,2 % en texto y codigo y del 94,2 % en respuestas de chat.

Su relevancia radica en que permite ejecutar en Mac con memoria unificada un modelo MoE adaptado para agentes de programacion, con opciones de volcado a SSD (PLE) y offload de expertos para equipos con menos memoria. La licencia es Apache 2.0, la misma que Qwen4 y el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo Qwen4 (qwen4_moe), con atencion, atencion lineal, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 35B segun el nombre del modelo; el recuento del repositorio no esta verificado |
| Parametros activos | A3B segun el nombre del modelo (aproximadamente 3B activos); no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (LayerFit MLX), canales siempre activos y expertos enrutados a 8-bit, tabla n-gram de 23,0 GB a 8-bit mapeable en memoria |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), biblioteca mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con atencion lineal, expertos compartidos y hyper-connections, al que se le anadio una cabeza MTP (multi-token prediction) actualizada. Sobre los pesos BF16 de Qwen4 (revision `e45bb952`) se fusiono el adaptador OpenCode de Harness Hub (revision `2061455f`) mediante la operacion W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que el adaptador entrena.

Posteriormente netprojects aplico LayerFit, su receta de cuantizacion para MLX que asigna mas bits a las capas con mayor sensibilidad medida y menos a las que la toleran. En esta build todos los caminos siempre activos (atencion, atencion lineal, expertos compartidos, hyper-connections) y los expertos enrutados quedan a 8 bits, igual que la tabla n-gram de 23,0 GB, que puede mapearse en memoria. La fidelidad frente al modelo fusionado en BF16, medida con los mismos token ids, es del 93,2 % de concordancia top-1 y KL medio de 0,019 sobre 7.488 posiciones de texto y codigo, y del 94,2 % con KL medio de 0,029 sobre 451 posiciones de chat.

## Capacidades

- Generacion de texto y codigo, con adaptacion especifica al agente de programacion OpenCode.
- Razonamiento en tres niveles de esfuerzo: low, high y xhigh.
- Entrada de imagenes: el pipeline es image-text-to-text y la model card confirma que la entrada de imagen esta incluida.
- Tool calling / function calling estructurado (validado en la build con xgrammar 0.2.9).
- Uso de resultados de herramientas en flujos de varios pasos, propio de agentes de codigo.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Uso sin adaptador externo: el adaptador OpenCode va fusionado en el modelo.

## Casos de uso

- Agente de programacion en local en Mac: usar el modelo como backend de OpenCode para tareas de edicion y correccion de repositorios, aprovechando el ajuste por nivel de esfuerzo para reducir tokens de salida (24-34 % menos en SWE-bench Pro segun el autor).
- Automatizacion de tareas de terminal: con el adaptador optimizado para Terminal-Bench 2.1, el modelo puede ejecutar secuencias de comandos y razonar sobre sus resultados con menos tokens generados.
- Asistente de codigo con tool calling: integrar el modelo via oMLX para que genere llamadas estructuradas a funciones (p. ej. lectura de ficheros, ejecucion de tests) validadas con xgrammar.
- Revision de codigo con capturas o diagramas: al aceptar imagen y texto, sirve para preguntar sobre errores mostrados en capturas de pantalla o diagramas de arquitectura junto al codigo fuente.
- Entorno de desarrollo sin conexion: al ejecutarse con `HF_HUB_OFFLINE=1` y el runner incluido `run_qwen4.py`, permite trabajar en maquinas Apple Silicon sin acceso a la nube.
- Despliegue en Macs con memoria limitada: usando los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX se puede ejecutar en equipos con menos memoria unificada volcando la tabla n-gram a SSD o descargando expertos.
- Experimentacion con cuantizacion para investigadores: la disponibilidad de variantes 2.5, 3, 4, 5, 6 y 8 bits del mismo modelo permite estudiar el compromiso entre tamano y fidelidad.

## Benchmarks y rendimiento

Datos publicados por Harness Hub para el modelo sin cuantizar bajo OpenCode (no medidos en esta build cuantizada):

| Benchmark | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro | Tokens de salida por intento resuelto | -24 % a -34 % | -24 % a -34 % | -24 % a -34 % |
| SWE-bench Pro | Cambio de precision (puntos) | -2,6 | -2,6 | +1,3 |
| Terminal-Bench 2.1 | Tokens de salida por intento resuelto | -30 % a -45 % | -30 % a -45 % | -30 % a -45 % |
| Terminal-Bench 2.1 | Cambio de precision (puntos) | -3,0 | -1,4 | +2,4 |

Fidelidad de esta build de 8 bits frente al modelo fusionado en BF16:

| Test set | Posiciones | Concordancia top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 93,2 % | 0,019 |
| Respuestas de chat (12 prompts) | 451 | 94,2 % | 0,029 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon; requiere el runtime Qwen4 de oMLX 0.8.5 instalado via Homebrew.
- Memoria: el repositorio pesa 62,1 GB (62,0 GB de pesos), por lo que hace falta un Mac con memoria unificada igual o superior a esa cifra para cargar todo el modelo; la tabla n-gram de 23,0 GB puede mapearse en memoria.
- Macs con menos memoria: los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten volcar la tabla PLE a SSD y descargar expertos.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta build, que depende de MLX y Apple Silicon.
- Opciones de despliegue: oMLX 0.8.5 o el runner offline incluido `run_qwen4.py`, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`. Para llama.cpp existe una build GGUF separada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (OpenCode adapted, LayerFit MLX 8-bit) | 35B (A3B) | No disponible | MLX, 8-bit, 62,0 GB | Apache 2.0 | Adaptador OpenCode fusionado, solo Apple Silicon |
| Qwen4-35B-A3B (base) | 35B (A3B) | No disponible | BF16 | Apache 2.0 | Sin adaptador OpenCode; referencia del modelo |
| Qwen4-35B-A3B-opencode-adapted (Harness Hub) | 35B (A3B) | No disponible | BF16 o adaptador separado | Apache 2.0 | Modelo antes de cuantizar; los benchmarks publicados se midieron sobre el |
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | 35B (A3B) | No disponible | MLX, 4-bit | Apache 2.0 | Misma familia, menos bits y menor tamano |
| Qwen4-35B-A3B-opencode-adapted-GGUF | 35B (A3B) | No disponible | GGUF para llama.cpp | Apache 2.0 | Alternativa para entornos no MLX |

## Limitaciones y advertencias

- Sesgos: no disponibles.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el modelo es de tipo MoE con cuantizacion de 8 bits, con una concordancia top-1 del 93,2-94,2 % frente al BF16, lo que implica cierta deriva en la prediccion de tokens.
- Limitaciones de idioma: no se han indicado los idiomas soportados.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Plataforma: solo Apple Silicon con oMLX 0.8.5; no es ejecutable en GPU NVIDIA ni con vLLM o llama.cpp (para ello existe la build GGUF).
- Rendimiento: los datos de SWE-bench Pro y Terminal-Bench 2.1 son del modelo sin cuantizar y no han sido verificados en esta build; el autor advierte de una perdida de precision de hasta 3 puntos en algunos niveles de esfuerzo.
- Licencia: Apache 2.0, compatible con uso comercial; el modelo es una cuantizacion no oficial y no esta afiliado a Alibaba, al equipo Qwen, a Harness Hub ni al proyecto OpenCode.
- Recuento de parametros no verificado: el tamano de 35B/A3B procede del nombre; no se ha inferido VRAM a partir de el, sino del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- LayerFit (repositorio): https://github.com/internet-projects/layerfit
- Sitio de NetProjects: https://netprojects.com
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variante 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Variante 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
- Variante 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Variante 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
