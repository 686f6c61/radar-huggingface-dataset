# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit es una cuantizacion de 5 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba, con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y esta pensado para ejecutarse en Apple Silicon a traves de MLX y del runtime oMLX. El objetivo es ofrecer el modelo ajustado para actuar como backend del agente Hermes en todos sus niveles de esfuerzo de razonamiento (low, high y xhigh) sin necesidad de cargar un adaptador separado.

El modelo original es un MoE (Mixture of Experts) de 35B parametros totales y 3B activos, segun la nomenclatura del identificador, con soporte de entrada de texto e imagen, tool calling y una cabeza MTP (Multi-Token Prediction). La cuantizacion LayerFit aplica un esquema de precision mixta: las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, los expertos enrutados en 5 bits y una tabla n-gram de 12,8 GB en 4 bits con posibilidad de mapeo en memoria.

La relevancia de esta ficha radica en que permite ejecutar en Mac un modelo de 35B con capacidades de agente, vision y tool calling, con una fidelidad medida del 92,1% de acuerdo top-1 frente a los pesos BF16 fusionados. El repositorio ocupa 41,9 GB y la licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal y cabeza MTP |
| Parametros totales | 35B (segun nomenclatura del identificador) |
| Parametros activos | 3B (segun nomenclatura del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit LayerFit (rutas activas 8-bit, expertos enrutados 5-bit, tabla n-gram 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 41,9 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de arquitectura MoE con atencion lineal y expertos compartidos, al que se le ha fusionado el adaptador Hermes de Harness Hub. El adaptador se entreno para optimizar el modelo como backend del Hermes Agent en tres niveles de esfuerzo de razonamiento (low, high, xhigh), buscando reducir la verbosidad sin degradar la precision. La fusion se realizo como W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena el adaptador, partiendo de los pesos BF16 de Qwen4 (revision e45bb952) y el adaptador en la revision 0f0d0679.

La cuantizacion LayerFit es una receta propietaria de NetProjects que asigna mas bits a las capas de mayor sensibilidad medida y menos a las de menor impacto. Las rutas siempre activas permanecen en 8 bits, los expertos enrutados en 5 bits y la tabla n-gram de 12,8 GB en 4 bits. Esta ultima puede mapearse en memoria, lo que reduce la presion de RAM en Macs con menos memoria unificada. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen (pipeline image-text-to-text), con capacidad de responder preguntas sobre imagenes.
- Tool calling y function calling estructurado, con soporte de xgrammar para generar llamadas a herramientas en formato valido.
- Uso de resultados de herramientas en el mismo turno, verificado por el autor con una llamada estructurada y su resultado.
- Razonamiento en multiples niveles de esfuerzo (low, high, xhigh) gracias al adaptador Hermes.
- Cabeza MTP (Multi-Token Prediction) incluida en los pesos.
- Soporte de agentes y razonamiento multi-paso orientado al Hermes Agent.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de automatizacion en Mac local: el modelo puede ejecutar el Hermes Agent con tool calling y usar resultados de herramientas, lo que permite tareas de edicion de ficheros, consultas a shell y llamadas a APIs sin depender de la nube, aprovechando la cuantizacion de 41,9 GB para caber en Macs con memoria unificada alta.
- Asistente de codigo con vision: al aceptar imagenes y texto, puede analizar capturas de pantalla de errores, diagramas de arquitectura o documentacion escaneada y proponer parches, integrándose en flujos de revision de codigo.
- Atencion al cliente con contexto conversacional: la arquitectura MoE de 3B activos reduce el coste por token en inferencia local, lo que permite servir conversaciones multi-turno en un equipo Apple Silicon sin GPU dedicada.
- Procesamiento de documentos con imagenes: extraccion de datos de facturas, formularios o recibos combinando entrada visual y generacion de texto estructurado con tool calling para volcar los campos a JSON.
- Evaluacion de agentes en investigacion: el modelo con el adaptador Hermes permite reproducir experimentos de eficiencia de tokens (reduccion de 24-29% en SWE-bench Pro y 12-38% en Terminal-Bench 2.1 segun Harness Hub) en hardware de sobremesa, facilitando iteracion rapida.
- Despliegue de un asistente de desarrollo en un portatil con Apple Silicon: con las opciones qwen4_ple_ssd_offload y moe_expert_offload_enabled de oMLX, el modelo puede ejecutarse en Macs con menos memoria descargando partes a SSD, adecuado para pruebas de integracion de agentes en local.
- Prototipado de pipelines de vision-lenguaje: la entrada de imagen y el soporte de xgrammar permiten generar respuestas estructuradas directamente desde imagenes, util en tareas de etiquetado o clasificacion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la informacion disponible. El autor si publica metricas de fidelidad frente al modelo BF16 fusionado y datos del adaptador Hermes medidos sobre el modelo sin cuantizar:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 texto y codigo (24 ventanas, 7.488 posiciones) | 92,1% |
| KL media top-64 texto y codigo | 0,027 |
| Acuerdo top-1 respuestas de chat (12 prompts, 451 posiciones) | 92,7% |
| KL media top-64 respuestas de chat | 0,053 |
| SWE-bench Pro: reduccion de tokens de salida | 24-29% |
| SWE-bench Pro: variacion de precision (low/high/xhigh) | +2,6 / +2,6 / -0,7 puntos |
| Terminal-Bench 2.1: reduccion de tokens de salida | 12-38% |
| Terminal-Bench 2.1: variacion de precision (low/high/xhigh) | -1,0 / -5,0 / -1,5 puntos |

Estos datos del adaptador son mediciones de Harness Hub sobre el modelo sin cuantizar, no del build MLX 5-bit.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 41,9 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas el overhead del runtime. La tabla n-gram de 12,8 GB puede mapearse en memoria, lo que reduce el pico de RAM si se usa esa opcion.
- GPU recomendadas: Apple Silicon exclusivamente, ya que el formato MLX solo funciona en Macs con chip M1/M2/M3/M4. Se necesita un Mac con 64 GB de memoria unificada o superior para cargar el modelo completo sin offload.
- Cabe en consumer GPU: no en GPUs de NVIDIA o AMD, porque MLX no las soporta. En Apple Silicon, los Mac Studio y MacBook Pro con 64 GB o mas son los ideales.
- Opciones de despliegue: oMLX 0.8.5 (instalacion via Homebrew) y el runner offline run_qwen4.py incluido en el repositorio. Para Macs mas pequenos, oMLX ofrece las opciones qwen4_ple_ssd_offload y moe_expert_offload_enabled para descargar partes a SSD.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2, instalables con uv pip.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit | 35B totales / 3B activos | no disponible | 5-bit LayerFit MLX | Apache 2.0 | MLX safetensors | Hugging Face (68 descargas) |
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | no disponible | 4-bit LayerFit MLX | Apache 2.0 | MLX safetensors | Hugging Face, mismo autor |
| Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos | no disponible | GGUF (cuantizacion no especificada) | Apache 2.0 | GGUF | Hugging Face, para llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | safetensors | Hugging Face |

La principal diferencia entre el build de 5 bits y el de 4 bits es el tamano y la fidelidad; el de 5 bits ocupa 41,9 GB y alcanza un 92,1% de acuerdo top-1, mientras que el de 4 bits no detalla sus metricas en la informacion disponible. El build GGUF esta orientado a llama.cpp y no a MLX, por lo que no se ejecuta en Apple Silicon mediante oMLX.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: el acuerdo top-1 es del 92,1% en texto y codigo y del 92,7% en chat, con KL media de 0,027 y 0,053 respectivamente, lo que implica que en aproximadamente un 8% de las posiciones el token predicho difiere del modelo BF16.
- Las metricas del adaptador Hermes (reduccion de tokens, precision en SWE-bench Pro y Terminal-Bench 2.1) se midieron sobre el modelo sin cuantizar; el autor no ha validado el build cuantizado en esos benchmarks.
- El adaptador reduce la precision en Terminal-Bench 2.1 en high esfuerzo (-5,0 puntos), por lo que en tareas de terminal conviene valorar el nivel de esfuerzo.
- La cuantizacion de 5 bits ejecuta ciertas rutas en 8 bits y otras en 5 bits, lo que puede generar comportamientos no deterministas o degradaciones sutiles no capturadas por las metricas de acuerdo top-1.
- El formato MLX es exclusivo de Apple Silicon: no se puede cargar en GPUs NVIDIA, AMD ni en servidores x86 sin MLX.
- El requisito de memoria (41,9 GB de pesos) limita el despliegue a Macs con 64 GB o mas; en configuraciones inferiores hay que recurrir a offload a SSD, lo que degrada la latencia.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni longitud de contexto, por lo que no se puede garantizar el comportamiento multilingue.
- El modelo no guarda filiacion con Alibaba, el equipo Qwen, Harness Hub ni Nous Research, segun el propio autor.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este build cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Modelo base en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Qwen4 LayerFit MLX 5-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build OpenCode 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build OpenCode GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build pi 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build pi GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Sitio del autor: https://netprojects.com
