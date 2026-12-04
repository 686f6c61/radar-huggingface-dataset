# philbert440/Hy4-flash-W4A16-AWQ

## Resumen

Hy4-flash W4A16 AWQ es una cuantizacion de 4 bits del modelo Tencent Hy4-flash, un transformer MoE multimodal de 155.500 millones de parametros totales con aproximadamente 12.000 millones de parametros activos por token, ventana de contexto de hasta 1.048.576 tokens, torre de vision para multiples imagenes y video, y un drafter especulativo integrado denominado DFly2. La publica el usuario philbert440 como checkpoint derivado del modelo base oficial de Tencent, con el objetivo declarado de hacer viable la inferencia en cuatro Tesla V100 de 32 GB (128 GB de VRAM total), hardware sin soporte nativo para tipos de dato modernos como BF16 acelerado o FP8.

El checkpoint aplica cuantizacion asimetrica uint4 con tamano de grupo 32 en formato AWQ GEMM sobre los expertos enrutados de las capas 1 a 41, codifica las tablas Engram en E4M3 con escalas BF16 por fila, y anade un sidecar int8 opcional para el experto compartido. El resto de componentes (atencion, MLP densa, router, normas, embeddings, LM head, torre de vision y drafter DFly2) se conserva en la precision original del modelo base.

La relevancia actual del checkpoint es practica: permite ejecutar un MoE multimodal de 155.500 millones de parametros con contexto de un millon de tokens en GPUs V100 de segunda mano, algo que el modelo en BF16 no permite por memoria. El repo ocupa 168,5 GB e incluye pesos, sidecar y torre de vision. La licencia es la Tencent HY License, no estandar, por lo que el uso comercial requiere revision legal del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hy_v4_flash), con torre de vision y drafter especulativo DFly2 |
| Parametros totales | 220.251.201.958 (220,25 mil millones, segun safetensors) |
| Parametros activos | Aproximadamente 12.000 millones (dato de la model card; el modelo base se describe como 155,5B MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); configuracion recomendada de 262.144 tokens en el arranque rapido |
| Tipos de cuantizacion | W4A16 AWQ g32 (uint4 asimetrico en expertos enrutados), Engram en FP8 E4M3 con escalas BF16, sidecar int8 g32 opcional para experto compartido |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, no estandar) |
| Formato de pesos | safetensors (layout AWQ-g32 compatible con leoncca/Hy4-flash-AWQ-g32) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 155.500 millones de parametros totales y unos 12.000 millones activos, segun la model card del checkpoint. Incorpora atencion con RoPE multidimensional (3D MRoPE) para el tratamiento nativo de imagenes y video, una torre de vision que procesa hasta 8 imagenes y 1 video por prompt en la configuracion de arranque, y un drafter especulativo DFly2 integrado que permite decodificacion especulativa con hasta 5 tokens candidatos por paso. Las tablas Engram en las capas 1, 11, 21 y 31 apuntan a un mecanismo de memoria o conocimiento estructurado adicional al MoE.

El proceso de cuantizacion descrito por el autor aplica GPTQ secuencial capa por capa con busqueda de recorte basada en Hessiana diagonal sobre los pesos BF16 originales de Tencent, generando packs uint4 asimetricos con grupo 32 en layout AWQ GEMM. Las tablas Engram se codifican en E4M3 replicando el round trip FP8 exacto de Tencent. El sidecar int8 del experto compartido se ofrece como archivo separado no listado en el indice del modelo, de modo que otros cargadores lo ignoran. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia y modo de razonamiento (thinking) activado por defecto, desactivable por peticion mediante `reasoning_effort` con valores `no_think` o `none`.
- Razonamiento multi-paso con parser de razonamiento `hy_v4` integrado en el servidor de referencia.
- Tool calling y function calling nativos, con parser de herramientas `hy_v4` y eleccion automatica de herramienta.
- Vision multimodal: procesamiento de hasta 8 imagenes y 1 video por prompt en la configuracion recomendada.
- Contexto largo de hasta 1.048.576 tokens, con gestion de cache KV hibrida y cache de prefijo.
- Decodificacion especulativa mediante el drafter DFly2 integrado (hasta 5 tokens especulativos por paso).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada, sin necesidad de troceado ni recuperacion externa, lo que simplifica arquitecturas RAG en entornos con documentacion muy larga.
- Revision de video e imagenes en pipelines de inspeccion: la torre de vision permite pasar hasta 8 imagenes y 1 video por prompt, adecuado para tareas de control de calidad, moderacion de contenido visual o analisis de grabaciones de vigilancia con resumen textual.
- Agentes autonomos con herramientas: el soporte nativo de tool calling y el parser de razonamiento permiten construir agentes que encadenan llamadas a APIs, consultas a bases de datos y ejecucion de comandos, con trazas de razonamiento separadas del resultado final.
- Asistencia a desarrolladores en repositorios grandes: el contexto de 1M tokens y el modo thinking permiten tareas de refactorizacion, explicacion de codigo heredado y generacion de tests sobre un repositorio completo cargado en contexto.
- Atencion al cliente con historial largo: conversaciones multi-turno de cientos de miles de tokens con memoria de interacciones previas, util en soporte tecnico o banca donde el historial completo del cliente es relevante.
- Investigacion academica con hardware limitado: el checkpoint esta disenado para cuatro V100 de 32 GB, GPUs asequibles en entornos universitarios, lo que permite experimentar con un MoE de 155.500 millones de parametros sin acceso a H100.
- Despliegue on-premise con soberania de datos: al ejecutarse en un nodo de cuatro V100 con 128 GB de VRAM, encaja en infraestructuras privadas donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card enlaza a una pagina de benchmarks y notas en philtompkins.com/models/hy4-flash, pero no se incluyen cifras en el material proporcionado. Los datos de rendimiento disponibles son de memoria y capacidad de cache KV en la configuracion de referencia:

| Configuracion | Tokens KV disponibles |
|---|---|
| Multimodal, B=8192, contexto 262.144 | 399.247 |
| Solo texto, B=8192 | 453.532 |
| Solo texto, B=4096 | 557.237 |
| Contexto completo 1M con DFly2 | 1.113.862 |
| Contexto completo 1M sin decodificacion especulativa | 1.223.988 |

## Requisitos de hardware

- VRAM: el checkpoint esta calibrado para 4x Tesla V100 de 32 GB (128 GB totales), con uso de memoria configurado al 97 %.
- RAM de host: aproximadamente 60 GiB para las tablas Engram fijadas en memoria.
- Disco: 168,5 GB para los pesos completos, incluido el sidecar int8 y la torre de vision.
- GPU recomendadas: 4x V100 32 GB con NVLink; el autor no documenta configuraciones alternativas en la informacion disponible.
- GPU de consumo: no disponible; el checkpoint no esta pensado para GPUs consumer y el motor precompilado es especifico para SM70 (V100).
- Software: CUDA 12.8, gcc-14/g++-14, Python 3.12, uv, huggingface-hub, y una wheel precompilada de vLLM modificada (1cat_vllm 1.5.4.dev157+hy4fast15) publicada en el release hy4-fast15-20261130.
- Despliegue: servidor vLLM modificado con tensor-parallel-size 4, cache KV en fp8_ds_mla, decodificacion especulativa DFly2 y backend de cuantizacion turbomind para SM70.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash W4A16 AWQ (este) | 220,25B totales, ~12B activos | 1.048.576 | tencent-hy-license | Hugging Face, 336 descargas |
| tencent/Hy4-flash (base) | 155,5B MoE, ~12B activos | 1M | tencent-hy-license | Hugging Face, oficial |
| leoncca/Hy4-flash-AWQ-g32 | No disponible | No disponible | No disponible | Hugging Face, layout AWQ compatible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- La licencia tencent-hy-license no es estandar; es imprescindible revisar el texto completo (LICENSE) antes de cualquier uso comercial, ya que puede imponer restricciones de escala, atribucion o redistribucion.
- La cuantizacion a 4 bits en los expertos enrutados puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones comparativas en la informacion disponible.
- El checkpoint esta optimizado y probado exclusivamente para 4x V100 32 GB con un motor vLLM modificado; no hay garantia de funcionamiento en otras GPUs o con otros cargadores, aunque el layout AWQ-g32 es compatible con cargadores que lo soporten.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en contextos muy largos donde la atencion puede diluirse.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El modo thinking esta activado por defecto y consume tokens adicionales; en produccion conviene desactivarlo por peticion cuando no sea necesario para controlar coste y latencia.
- El repo incluye un sidecar int8 no listado en el indice del modelo; herramientas de verificacion o cargadores estrictos pueden ignorarlo o marcarlo como archivo inesperado.
- Dependencia de una wheel de vLLM no oficial (1cat_vllm) y de variables de entorno especificas; la reproducibilidad a largo plazo depende de que el release hy4-fast15-20261130 siga disponible.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/Hy4-flash-W4A16-AWQ
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Revision base: https://huggingface.co/tencent/Hy4-flash/tree/d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959
- Repo del motor y receta: https://github.com/philbert440/hy4-flash-v100
- Guia HY4-V100.md: https://github.com/philbert440/hy4-flash-v100/blob/hy4-fast15-20261130/HY4-V100.md
- Release con wheel SM70: https://github.com/philbert440/hy4-flash-v100/releases/tag/hy4-fast15-20261130
- Benchmarks y notas: https://philtompkins.com/models/hy4-flash
- Checkpoint AWQ de referencia de layout: https://huggingface.co/leoncca/Hy4-flash-AWQ-g32
