# omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-36GB-MLX es una cuantizacion en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, publicado por el usuario omko-ai. La build esta optimizada para ejecutarse en Macs con Apple silicon y 36 GB o mas de memoria unificada mediante el runtime oMLX, e incluye entrada de texto e imagen, ventana de contexto de 32.768 tokens y decodificacion especulativa con MTP (multi-token prediction) activada automaticamente.

Su relevancia radica en hacer viable un MoE de 35B en hardware de consumo Apple de gama media-alta: el repo ocupa 30,9 GB en disco, con 22,6 GB de pesos residentes en memoria y 8,3 GB leidos desde el SSD mediante la tecnica de offload N-gram de oMLX. El autor reporta un KLD medio de 0,080 respecto al modelo original y un 91,9 % de coincidencia en el token top, cifras mejores que las de otras builds publicas de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), tag qwen4_moe, con MTP para drafting especulativo |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3-bit (MLX, receta Omko Fit v1) |
| Idiomas soportados | no disponible |
| Licencia | OOML (licencia propia del autor; el modelo base usa licencia "other") |
| Formato de pesos | MLX safetensors |
| Tamano en disco | 30,9 GB |
| Memoria residente | 22,6 GB en RAM + 8,3 GB desde SSD (con SSD N-gram Offload) |
| Modalidades de entrada | Texto e imagen |
| Runtime | oMLX 0.8.5 o superior, macOS 15 o superior |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Esta build no reentrena el modelo: aplica una cuantizacion de 3 bits en MLX con la receta Omko Fit v1, orientada a minimizar la divergencia respecto al checkpoint original. Se desconoce la composicion del dataset de entrenamiento del modelo base, el numero de tokens utilizados y si hubo fases de RLHF o DPO, ya que esa informacion no aparece en la model card proporcionada.

La innovacion tecnica de esta build es la combinacion de tres elementos: cuantizacion 3-bit de baja perdida (KLD medio 0,080), offload N-gram a SSD para mantener residentes solo 22,6 GB de los 30,9 GB totales, y decodificacion especulativa MTP que se activa sin configuracion manual. El autor compara su build con cuatro alternativas publicas (tc3oliver, mlx-community oQ3e-mtp, Chungulus MXFP4 y mlx-community 4bit), obteniendo el mejor KLD de la tabla a igualdad de tamano aproximado.

## Capacidades

- Generacion de texto conversacional con ventana de contexto de 32.768 tokens.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la model card).
- Comprension de imagenes: entrada text+image con pipeline image-text-to-text; la API acepta contenido `image_url`.
- Decodificacion especulativa MTP activada automaticamente para acelerar la generacion.
- Servidor con API compatible con OpenAI en `http://localhost:8000/v1`.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Soporte de tool calling y agentes: no disponible (no se menciona en la model card).

## Casos de uso

- Asistentes locales en Mac: el modelo se ejecuta integramente en un Mac con 36 GB o mas de memoria unificada, sin depender de la nube, adecuado para desarrolladores que necesitan privacidad de datos y respuestas conversacionales de calidad.
- Analisis de imagenes en escritorio: la entrada text+image permite describir capturas, diagramas o documentos escaneados desde una aplicacion local conectada al endpoint OpenAI-compatible de oMLX.
- Prototipado de agentes y aplicaciones LLM: el servidor compatible con OpenAI permite apuntar frameworks existentes (clientes OpenAI, LangChain, etc.) al modelo local sin cambios de codigo.
- Generacion de codigo asistida en el editor: con 3B parametros activos por token, el modelo mantiene latencias bajas (~89 tok/s en M5 Pro de 48 GB) suficientes para autocompletado y chat en IDE.
- Procesamiento de documentos con contexto medio (hasta 32K tokens): resumenes, extraccion de informacion y preguntas sobre contratos o informes que quepan en la ventana de contexto.
- Evaluacion de cuantizaciones: el repo incluye metricas KLD y coincidencia de token top frente a otras builds, util para investigadores que comparan tecnicas de cuantizacion en MLX.
- Despliegue en equipo de desarrollo con hardware Apple: al usar offload a SSD, permite servir el modelo en Macs de 36 GB que de otro modo no podrian cargar los 30,9 GB completos en RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de fidelidad de la cuantizacion respecto al modelo original:

| Build | Tamano (GB) | KLD medio | Mismo token top |
|---|---|---|---|
| tc3oliver oQ4h-hc8-ple2-mtp | 30,06 | 0,100 | 91,3 % |
| Omko MLX 36GB (esta build) | 30,86 | 0,080 | 91,9 % |
| mlx-community oQ3e-mtp | 30,86 | 0,181 | 87,8 % |
| Chungulus MXFP4 | 32,12 | 0,352 | 81,3 % |
| mlx-community 4bit | 32,15 | 0,294 | 83,3 % |

Rendimiento medido en un Mac mini con Apple M5 Pro (48 GB) en oMLX: 89 tokens/s con esta build, frente a 95,1 tokens/s de mlx-community oQ3e-mtp. En la tabla de builds por memoria del propio autor, la build de 36 GB alcanza 89 tok/s, la de 24 GB (solo texto) 75 tok/s y la de 48 GB 84 tok/s.

## Requisitos de hardware

- Memoria: Mac con Apple silicon y 36 GB o mas de memoria unificada. Con SSD N-gram Offload activado, oMLX mantiene unos 23 GB en memoria (22,6 GB de pesos) y lee 8,3 GB desde el SSD.
- GPU: exclusivamente Apple silicon (M-series). No es ejecutable en GPU NVIDIA ni AMD con este formato; requiere el runtime MLX/oMLX.
- Cabe en Macs de consumo: si, en equipos con 36 GB o mas (Mac mini M5 Pro, MacBook Pro M-series con 36 GB+). Existen builds hermanas para 24 GB (solo texto) y 48 GB.
- Despliegue: oMLX 0.8.5 o superior (app de macOS o `omlx-cli serve`), con API compatible con OpenAI en el puerto 8000. Requiere activar Trust Remote Code (el tokenizer es codigo Python) y SSD N-gram Offload.
- Latencia y throughput: 89 tokens/s en Mac mini con M5 Pro (48 GB); 75 tokens/s en la build de 24 GB y 84 tokens/s en la de 48 GB, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio (vs. original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX 36GB (esta build) | 35B MoE (3B activos) | 32.768 | 0,080 | OOML | Hugging Face |
| mlx-community oQ3e-mtp | 35B MoE (3B activos) | no disponible | 0,181 | no disponible | Hugging Face |
| tc3oliver oQ4h-hc8-ple2-mtp | 35B MoE (3B activos) | no disponible | 0,100 | no disponible | Hugging Face |
| Chungulus MXFP4 | 35B MoE (3B activos) | no disponible | 0,352 | no disponible | Hugging Face |
| mlx-community 4bit | 35B MoE (3B activos) | no disponible | 0,294 | no disponible | Hugging Face |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B para MLX, por lo que la comparacion relevante es la fidelidad de cuantizacion (KLD) y el tamano en disco. La build de Omko obtiene el KLD mas bajo (0,080) con 30,86 GB, empatada en tamano con mlx-community oQ3e-mtp pero con menos de la mitad de divergencia. No se dispone de datos para comparar con modelos de otras familias o con el checkpoint original sin cuantizar.

## Limitaciones y advertencias

- La licencia OOML es una licencia propia del autor de la cuantizacion; el modelo base usa licencia "other". Es necesario revisar ambos terminos antes de un uso comercial.
- La cuantizacion a 3 bits introduce divergencia respecto al modelo original (KLD medio 0,080, 91,9 % de coincidencia en el token top); no es equivalente al checkpoint completo.
- El offload a SSD implica que parte de los pesos se leen de disco en cada generacion, lo que puede afectar la latencia en SSD lentos y aumentar el desgaste del almacenamiento.
- Requiere activar Trust Remote Code porque el tokenizer es codigo Python, lo que supone ejecutar codigo del repositorio.
- Solo funciona en Apple silicon con macOS 15+ y oMLX; no hay soporte para CUDA, ROCm ni otros runtimes.
- La model card no documenta idiomas soportados, sesgos conocidos, tasas de alucinacion ni soporte de tool calling; estos aspectos deben evaluarse empiricamente antes de llevar el modelo a produccion.
- El contexto maximo documentado es de 32.768 tokens; no se indica si el modelo base soporta ventanas mayores que esta build no aproveche.
- El modelo base es Qwen4-35B-A3B, cuyas limitaciones concretas (sesgos, alucinacion, idiomas) no se detallan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermana de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build hermana de 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Runtime oMLX (GitHub): https://github.com/jundot/omlx
- Descarga oMLX 0.8.5 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos26-27.dmg
- Descarga oMLX 0.8.5 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos15-sequoia.dmg
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
