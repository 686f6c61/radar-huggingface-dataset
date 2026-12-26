# Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-6bit es una cuantizacion en 6 bits (formato MLX) del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs. El modelo original es un transformer causal denso de unos 29,6B de parametros con un codificador de percepcion dedicado (ViT-G/14 de ~1,8B), orientado a flujos agenticos y programacion, con enfasis en despliegue local eficiente. Esta variante concreta convierte los pesos a MLX de 6 bits con group size 64 y escalas BF16, manteniendo los 809 tensores del codificador visual, adaptador y proyeccion en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 30.000 millones de parametros con capacidad de entender imagen y video en Apple Silicon con memoria unificada, sin depender de GPUs de centro de datos. Segun la propia model card, con 36 GB o mas de memoria unificada es posible la inferencia, y el checkpoint ocupa 26,478 GB en disco (26,5 GB en el repositorio). La cuantizacion a 6 bits se situa como el punto de equilibrio de la familia MLX de Xylolabs: una divergencia KL media de 0,004168 frente a BF16 y un 97,79 % de acuerdo top-1, muy por encima de las variantes de 4 y 3 bits.

El modelo soporta contexto de 1M+ tokens, entrada de texto, imagen y video, y salida exclusivamente de texto. Esta bajo licencia Apache-2.0, lo que facilita su uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 6 bits MLX, group size 64, escalas BF16; codificador visual, adaptador y proyeccion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

Datos arquitectonicos adicionales del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuertas (gated attention), 32 cabezas de consulta y 2 de clave-valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0. El modelo de lenguaje es un transformer causal denso de 29,6B de parametros (incluyendo el codificador) con un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 y una capa global, lo que reduce el coste de atencion en secuencias muy largas manteniendo el acceso a informacion global cada cuatro capas. El codificador de percepcion es un ViT-G/14 de ~1,8B de parametros, 50 capas, anchura 1536 y patch de 14, que produce hasta 4.096 tokens visuales por imagen. La codificacion posicional RoPE (theta 500.000) solo se aplica en las capas locales.

El entrenamiento combina datos multimodales de fuentes publicas y de terceros, con entrenamiento extendido en contexto para soportar 1M+ tokens. La compania destaca mejoras en razonamiento y uso de herramientas con trazas de razonamiento mas cortas y secuencias de llamadas a herramienta mas concisas, asi como una destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia en hardware de consumo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento multi-paso y trazas de pensamiento mas concisas que en la version 1.0.
- Programacion y tareas de codigo complejas, con enfasis en flujos agenticos.
- Comprension multimodal nativa de imagen y video como entrada, con salida de texto.
- Soporte de contexto muy largo (1M+ tokens) gracias al entrenamiento extendido en contexto y al patron de atencion local/global.
- Uso de herramientas y agentes: la model card menciona secuencias de llamadas a herramienta mas concisas, aunque no detalla el protocolo de function calling.
- Despliegue local eficiente: pensado para Apple Silicon mediante MLX y para hardware de consumo con decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de programacion locales: con 1M+ tokens de contexto y trazas de razonamiento reducidas, el modelo puede mantener el estado de un repositorio completo y ejecutar ciclos de edicion y verificacion en un Mac con 36 GB o mas de memoria unificada.
- Analisis de documentacion tecnica con imagenes: el codificador ViT-G/14 permite leer diagramas de arquitectura, capturas de pantalla de errores o esquemas de red junto con el texto asociado, hasta 4.096 tokens visuales por imagen.
- Revision de video para QA tecnico: al aceptar video como entrada, resulta adecuado para extraer pasos de procedimientos grabados o detectar anomalias en grabaciones de operaciones.
- Asistente de desarrollo integrado en el IDE: la cuantizacion de 6 bits mantiene un 97,79 % de acuerdo top-1 con BF16, suficiente para autocompletado y generacion de codigo sin servidor remoto.
- Prototipado de agentes multi-herramienta en estaciones de trabajo: la combinacion de contexto largo y tool calling permite orquestar busquedas, ejecucion de comandos y consultas a APIs en una sola sesion local.
- Procesamiento de informes con tablas y graficos: puede extraer datos de figuras y tablas escaneadas y redactar resumenes estructurados sin enviar informacion sensible a la nube.
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: al existir variantes de 3, 4, 6 y 8 bits con metricas KL publicadas, sirve para estudiar el compromiso entre memoria y fidelidad en modelos multimodales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado (chunks de 512 tokens; el 8 bits evaluado en FP16 para igualar sus escalas FP16). No se publican resultados de benchmarks de tareas como MMLU o HumanEval.

| Build | Pesos (GB) | KL media | Top-1 medio | Check de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11 % | 7/7 | por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13 % | 7/7 | |
| Xylolabs MLX 6-bit (este repo) | 26,478 | 0,004168 | 97,79 % | 7/7 | |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26 % | 7/7 | |

## Requisitos de hardware

- Memoria unificada recomendada: Apple Silicon con 36 GB o mas, segun la model card.
- Tamano de pesos de este checkpoint: 26,478 GB; el repositorio ocupa 26,5 GB.
- No se dispone de estimaciones de VRAM para GPUs NVIDIA o AMD en esta variante MLX.
- GPU recomendadas: no disponibles; el formato MLX esta orientado a Apple Silicon (chips de la serie M).
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` mediante `python -m mlx_vlm.generate`; existe ademas una guia en el Model Zoo de Xylolabs y el repositorio Neywa-Labs/mlx-vlm.
- Latencia y throughput: no disponibles. La model card menciona decodificacion especulativa y destilacion con conciencia de cuantizacion, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad / notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-6bit (este) | ~29,6B | 1M+ | MLX safetensors 6 bits | Apache-2.0 | KL 0,004168; top-1 97,79 % frente a BF16 |
| Xylolabs Muse-Glimmer-1.5-30B MLX-4bit | ~29,6B | 1M+ | MLX safetensors 4 bits | Apache-2.0 | 19,514 GB; KL 0,036091; top-1 93,13 % |
| Xylolabs Muse-Glimmer-1.5-30B MLX-8bit | ~29,6B | 1M+ | MLX safetensors 8 bits | Apache-2.0 | 33,441 GB; KL 0,001223; top-1 98,26 % |
| Muse-Glimmer-1.5-30B BF16 (base) | ~29,6B | 1M+ | safetensors BF16 | Apache-2.0 | Referencia de precision completa |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables de otros autores |

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una divergencia KL media de 0,004168 y reduce el acuerdo top-1 al 97,79 % respecto a BF16; para tareas sensibles a la precision exacta conviene valorar la variante de 8 bits.
- El formato MLX esta pensado para Apple Silicon; no es directamente ejecutable con vLLM, TGI ni llama.cpp, lo que limita su despliegue en infraestructura NVIDIA.
- No se detallan los idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas), por lo que las afirmaciones sobre mejora agentica provienen de la model card sin cifras verificables.
- El modelo puede alucinar contenido en tareas de generacion libre y en interpretacion de imagenes o video; no se indica ninguna mitigacion especifica.
- El aviso de la model card indica que, hasta que el soporte nativo de Muse Glimmer 1.5 llegue a los motores habituales, hay que seguir una guia de inicio temporal, lo que implica dependencia de implementaciones no estandarizadas.
- Aunque la licencia es Apache-2.0, el repositorio incluye un archivo USAGE_POLICY.md que conviene revisar antes de un despliegue comercial.
- Los derechos de los checkpoints cuantizados y sus cards se atribuyen a Jiyong Youn (hletrd) y Xylolabs Inc., 2026, ademas de la licencia upstream de Meta.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Segundo paper referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
