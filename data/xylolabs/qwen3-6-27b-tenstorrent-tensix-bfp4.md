# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo denso Qwen3.6-27B de Qwen Team, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal, ttnn y tt-forge. El modelo base resuelve tareas de generacion de texto, razonamiento y codigo, y esta empaquetado con formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b, propios del hardware Tensix, en lugar de las cuantizaciones habituales de GPU.

Los pesos se distribuyen en dos carpetas: `bfp4/`, con atencion, DeltaNet y MLP en bfloat4_b y el resto en bf16, con 18,788 GB empaquetados y una divergencia media KL de 0,03097 frente a BF16; y `bfp8/`, con los mismos modulos en bfloat8_b, 30,963 GB y una KL de 0,00081. El modelo completo en BF16 ocupa 53,79 GB. La validacion de KL se realizo sobre 16.240 posiciones de texto en ingles y coreano, con un limite de 1,5 veces la KL de la referencia Q4_K_M.

La relevancia de esta ficha esta en que demuestra un flujo de cuantizacion especifico para NPU: no se apoya en GPTQ o AWQ al uso, sino en un pipeline propio de empaquetado BFP (repositorio `tensix-bfp-gptq`) que respeta el formato de tiles del hardware Tensix. La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion y capas DeltaNet (hibrido, segun nomenclatura de la model card); cuantizacion BFP para Tensix |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), BF16; referencia Q4_K_M para comparacion |
| Idiomas soportados | no disponible (la validacion KL usa ingles y coreano, pero no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con ficheros `quant4.json` y `model.safetensors.index.json` para el empaquetado Tensix |
| Tamano del repo | 104,3 GB |
| Tamano empaquetado bfp4 | 18,788 GB |
| Tamano empaquetado bfp8 | 30,963 GB |
| Tamano BF16 | 53,79 GB |
| Divergencia KL media bfp4 | 0,03097 |
| Divergencia KL media bfp8 | 0,00081 |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27,78 mil millones de parametros, presentado por Qwen Team en abril de 2026 como un modelo orientado a codificacion de nivel flagship dentro del rango 27B. La model card del autor de la cuantizacion menciona modulos de atencion, DeltaNet y MLP como las partes cuantizadas, lo que sugiere una arquitectura hibrida que combina atencion clasica con capas DeltaNet (un tipo de capa de estado recurrente lineal). No se detalla en la informacion proporcionada el numero de capas, la dimension oculta ni la composicion exacta del dataset de entrenamiento del modelo base.

El trabajo de Xylolabs no reentrena el modelo: aplica un pipeline de cuantizacion post-entrenamiento a formato block floating point, que es el formato nativo de los tensores en los NPU Tensix. Cada matriz se empaqueta con `pack_tensix.py` y se verifica con `verify_grid.py`, y los metadatos de formato por capa se guardan en `quant4.json`. La validacion se hace por round-trip a traves de ttnn: se convierte el tensor a `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, se devuelve a torch y se comprueba igualdad exacta con el tensor original en float. La calidad se mide con divergencia KL sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.6-27B.
- Generacion de codigo, dado el enfoque declarado del modelo base en codificacion de nivel flagship.
- Procesamiento image-text-to-text segun el pipeline declarado en el repo (aunque la model card no detalla el componente de vision).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) a traves de tt-metal v0.81.1 y el demo `qwen38_27b_qb2`.
- Inferencia estandar en transformers con `AutoModelForCausalLM` en bfloat16 (ruta de compatibilidad, no acelerada por Tensix).
- Soporte de tool calling, agentes y modo thinking: no confirmado en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal del repo es ejecutar Qwen3.6-27B sobre NPU Wormhole o Blackhole usando el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py`, lo que permite servir el modelo sin GPUs NVIDIA.
- Servicio de generacion de texto en produccion con presupuesto de memoria ajustado: la variante `bfp4/` ocupa 18,788 GB empaquetados, menos que la referencia Q4_K_M de llama.cpp (16,811 GB) en el mismo orden de magnitud, y con una KL de 0,03097, lo que la hace viable en nodos con DRAM limitada.
- Escenarios donde se prioriza fidelidad al BF16: la variante `bfp8/` tiene una KL de 0,00081, dos ordenes de magnitud menor que bfp4, adecuada para tareas de codigo o matematicas donde los errores de cuantizacion se acumulan.
- Evaluacion de calidad de cuantizacion: el repo incluye scripts de verificacion (`verify_grid.py`, round-trip con `--device`) que permiten a un equipo de infraestructura auditar la fidelidad numerica antes de desplegar.
- Integracion en pipelines de transformers para pruebas: aunque la ruta Tensix requiere ttnn, los pesos se pueden cargar con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16")` para validar comportamiento en CPU/GPU antes de empaquetar.
- Investigacion en formatos BFP: el par bfp4/bfp8 con KL medida sobre el mismo conjunto de validacion sirve como referencia para estudiar el impacto de la precision de bloque en modelos de 27B.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se aportan metricas de fidelidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 18,788 | 0,03097 |
| bfp8 | 30,963 | 0,00081 |
| BF16 (base) | 53,79 | 0 |
| Q4_K_M (llama.cpp) | 16,811 | 0,02582 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat, con un limite de 1,5 veces la KL de Q4_K_M. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM o DRAM estimada: bfp4 requiere unos 18,8 GB empaquetados; bfp8, unos 31 GB; BF16, unos 53,8 GB. A esto hay que sumar memoria para el KV cache, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU: no es el objetivo del repo. La ruta transformers con `dtype="bfloat16"` puede ejecutarse en GPU con al menos 54 GB de VRAM (A100 80 GB, H100 80 GB); en consumer GPU no cabe en BF16 sin cuantizacion adicional.
- NPU: Tenstorrent Wormhole y Blackhole, con tt-metal v0.81.1 compilado segun el README de `qwen38_27b_qb2`.
- Consumer GPU: no cabe en BF16 en tarjetas de 24 GB; la variante bfp4/bfp8 esta pensada para Tensix, no para CUDA.
- Opciones de despliegue: tt-metal + ttnn + tt-forge para Tensix; transformers para la ruta de compatibilidad; llama.cpp solo como referencia de cuantizacion Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Tenstorrent-Tensix (este) | 27,78 B | no disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face, Xylolabs |
| Qwen/Qwen3.6-27B (base) | 27,78 B | no disponible | BF16 | Apache 2.0 | Hugging Face, Qwen |
| Q4_K_M de llama.cpp (referencia) | 27,78 B | no disponible | Q4_K_M | Apache 2.0 | llama.cpp |

La comparativa con otros modelos de 27B (por ejemplo, Gemma o Llama de tamano equivalente) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento de tareas que permitan una comparacion justa.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,03097 frente a BF16, superior a la de Q4_K_M (0,02582); puede degradar tareas sensibles a la precision numerica como codigo o matematicas.
- Los formatos bfp4_b y bfloat8_b son especificos del hardware Tensix; no son portables a GPU sin conversion previa.
- La ruta de ejecucion en transformers con `dtype="bfloat16"` no aprovecha la aceleracion Tensix y requiere ~54 GB de memoria.
- La model card no declara lista oficial de idiomas; la validacion KL solo cubre ingles y coreano.
- No se publican benchmarks de tareas, por lo que no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval o GSM8K para esta cuantizacion.
- El modelo base puede alucinar y arrastrar sesgos de su dataset de entrenamiento; la cuantizacion no corrige estos problemas.
- El repo ocupa 104,3 GB porque incluye ambas variantes y los pesos originales; conviene descargar solo la carpeta necesaria con `--include`.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero `NOTICE` con los cambios realizados por Xylolabs.
- El modelo se creo en noviembre de 2026 y se actualizo en diciembre de 2026; el ecosistema tt-metal puede requerir versiones concretas (v0.81.1) y romper compatibilidad con actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/LICENSE
