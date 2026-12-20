# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un Mixture-of-Experts (MoE) de 30.000 millones de parametros totales con 3.000 millones activos por token. El modelo original lo desarrolla NVIDIA Labs y esta disenado especificamente para tareas de programacion agentica: entornos de ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. La version cuantizada la publica Xylolabs, que aplica una cuantizacion de 6 bits con `group_size=64` sobre la revision `69f8b672dd15` del modelo base.

La relevancia de esta ficha concreta es doble. Por un lado, el modelo base representa un caso de estudio de entrenamiento post-entrenamiento con RL en cascada y destilacion on-policy multidominio (MOPD) sobre casi un millon de entornos y tareas. Por otro, la cuantizacion MLX-6bit esta pensada para ejecutar el modelo en hardware Apple Silicon, donde la cuantizacion de 4 bits compromete mas la fidelidad: segun los datos del autor, la variante de 6 bits obtiene un KL medio de 0,0227 y un 93,45 % de coincidencia top-1 frente a la referencia BF16 en PyTorch, frente a 0,0802 y 87,60 % de la variante de 4 bits.

La licencia es OpenMDW 1.1, una licencia abierta de pesos de modelo, y el repositorio ocupa 26,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tag `nemotron_h`), transformer con capas MoE |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, `group_size=64` (existe tambien variante de 4 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 30B parametros totales con 3B activos, etiquetado como `nemotron_h`, lo que indica una variante de la familia Nemotron con capas de mezcla de expertos. Se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo checkpoint base que Nemotron-Cascade 2, lo que lo situa en la tercera iteracion de la linea Cascade.

El entrenamiento destaca por dos tecnicas: Cascade RL y destilacion on-policy multidominio (MOPD). El autor declara haber escalado masivamente los entornos y datos de programacion agentica, construyendo cerca de 1 millon de entornos y tareas repartidos entre ingenieria de software (SWE), uso de terminal, programacion front-end, ciberseguridad y creacion 3D. No se detallan en la informacion disponible el numero de tokens de preentrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO adicional fuera del pipeline de Cascade RL.

La cuantizacion de Xylolabs se evalua contra la referencia BF16 en PyTorch sobre particiones Wiki, Chat y Held-out, y se compara con ocho builds MLX de la comunidad (resultados en BENCHMARKS.md y accuracy-by-size.csv del repositorio).

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Programacion agentica: resolucion de issues y tareas de ingenieria de software (SWE Verified, SWE Multilingual, SWE Pro V1/V2).
- Uso de terminal y ejecucion de comandos en entornos controlados.
- Programacion front-end y creacion 3D, segun los dominios declarados en el entrenamiento.
- Ciberseguridad, como dominio incluido en el entrenamiento agentico.
- Razonamiento de tipo GPQA-Diamond, incluido en la comparativa oficial del modelo base.
- Razonamiento multi-paso orientado a agentes, por el diseno de entornos y tareas del post-entrenamiento.
- Capacidades multilingues: no disponibles como dato explicito, aunque existe un benchmark SWE Multilingual en la comparativa oficial.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo esta entrenado sobre entornos SWE y obtiene 75,7 en SWE Verified y 73,1 en SWE Multilingual, por lo que es adecuado para pipelines que reciben un issue, navegan el repositorio y proponen un parche verificable con tests.
- Agentes de terminal: el entrenamiento incluye uso de terminal, de modo que puede integrarse en flujos donde el agente ejecuta comandos, interpreta la salida y corrige errores en bucle.
- Asistencia de desarrollo front-end: la inclusion de programacion front-end en el dataset de entrenamiento lo hace util para generar y modificar componentes de interfaz a partir de descripciones y capturas.
- Tareas de ciberseguridad asistida: el dominio de ciberseguridad del entrenamiento permite usarlo en analisis de vulnerabilidades y generacion de pruebas de seguridad en entornos aislados.
- Creacion 3D asistida por codigo: el dominio de creacion 3D del entrenamiento lo habilita para generar scripts de modelado procedural o escenas descritas en texto.
- Despliegue local en Mac con Apple Silicon: al estar en formato MLX con cuantizacion de 6 bits y 26,2 GB de pesos, permite ejecutar un MoE de 30B en equipos Apple con memoria unificada suficiente, sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16, lo que lo convierte en una referencia util para validar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

Resultados del modelo base publicados por NVIDIA en la model card (guion = no disponible u omitido en el informe oficial):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |

Metricas de la cuantizacion MLX frente a la referencia BF16 en PyTorch (datos del autor de la cuantizacion):

| Repo | Tamano (GB) | KL medio | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MLX-4bit | 17,76 | 0,0802 | 87,60 % | 6/7 |
| MLX-6bit (este repo) | 26,22 | 0,0227 | 93,45 % | 7/7 |

No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 26,2 GB en safetensors MLX 6 bits. La VRAM o memoria unificada necesaria para inferencia es algo superior al tamano de pesos por el overhead de KV cache y buffers; no se publica una cifra exacta.
- Entorno objetivo: Apple Silicon con MLX (`mlx-lm`). No hay soporte declarado para CUDA en este repositorio concreto.
- Cabe en equipos consumer Apple con memoria unificada de 32 GB o superior; para contexto largo se recomienda 48 GB o mas. No se dispone de datos verificados de latencia ni throughput.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado en la model card). Para otros runtimes (vLLM, llama.cpp, Ollama, TGI) habria que usar el modelo base en BF16 o una cuantizacion GGUF distinta; no disponible en este repositorio.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables al formato MLX; para esas GPUs se debe recurrir al modelo base NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | SWE Verified | SWE Pro V1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Cascade-3-30B-A3B (este, MLX 6bit) | 30B | 3B | no disponible | 75,7 | 59,4 | OpenMDW 1.1 | Hugging Face, formato MLX |
| Qwen3.6 35B-A3B | 35B | 3B | no disponible | 73,4 | 49,5 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | 76,0 | 51,2 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B | 5B | no disponible | 79,2 | no disponible | no disponible | no disponible |
| Qwen3.8 27B | 27B | denso | no disponible | no disponible | 61,7 | no disponible | no disponible |

Cascade-3 destaca en SWE Multilingual (73,1, solo por detras de Inkling2 Mini) y en SWE Pro V1 (59,4, por delante de Qwen3.6, Muse Glimmer y por detras de Qwen3.8 27B). En SWE Verified queda por detras de Inkling2 Mini y Muse Glimmer, y por delante de Qwen3.6.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; los 30B/3B provienen del nombre del modelo y no deben usarse para inferir VRAM de forma automatica.
- La cuantizacion de 6 bits introduce una degradacion medible: KL medio de 0,0227 y 93,45 % de coincidencia top-1 frente a BF16, lo que implica que aproximadamente un 6,5 % de las predicciones top-1 difieren de la referencia.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente portable a CUDA sin reconvertir pesos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto; cualquier uso en produccion multilingue o con contexto largo requiere validacion propia.
- Riesgo de alucinacion en generacion de codigo y comandos de terminal: el modelo esta orientado a agentes que ejecutan acciones, por lo que debe desplegarse con sandboxing y verificacion de salidas.
- La licencia OpenMDW 1.1 es una licencia abierta de pesos, pero conviene revisar sus terminos completos antes de uso comercial, ya que el campo `license` aparece como `other`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo en diciembre de 2026; es una cuantizacion reciente sin validacion comunitaria extensa.
- El modelo requiere `custom_code` para cargarse, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision base referenciada: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Blog de NVIDIA Research sobre Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Checkpoint base de post-entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
