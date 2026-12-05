# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer denso de 7.615.616.512 parametros con una ventana de contexto extendida hasta 1 millon de tokens, disenado para tareas de generacion de texto de largo alcance. Esta version concreta aplica cuantizacion de bloque en punto flotante (block floating point, BFP) sobre las capas MLP en formato bfloat4_b, manteniendo la atencion en bfloat8_b y el resto en bf16.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de un LLM de 7B con contexto de 1M en hardware no GPU (NPUs Tensix de Tenstorrent), reduciendo el peso empaquetado a 6,262 GB frente a los 15,23 GB del modelo en BF16. El autor publica utilidades (`pack_tensix.py`, `verify_grid.py`) para empaquetar los pesos en el formato nativo de TT-Metal y verificar la integridad de la cuantizacion.

El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para inferencia en hardware Tenstorrent, no para GPU convencional, aunque los pesos se almacenan en safetensors y pueden cargarse con transformers en bf16 para validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5), pesos cuantizados para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); carpeta bfp4 y bfp8 |
| Idiomas soportados | en (segun model card; el modelo base soporta mas idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / index.json para empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del Qwen2.5-7B-Instruct-1M, un transformer denso decoder-only con atencion estandar y contexto extendido a 1M tokens mediante tecnicas de interpolacion de posiciones del modelo base. Xylolabs aplica cuantizacion de bloque en punto flotante (block floating point) con GPTQ sobre las matrices del bloque MLP en bfloat4_b, mientras que las capas de atencion se mantienen en bfloat8_b y el resto de pesos en bf16. El autor reporta la divergencia KL media frente a BF16 sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para bfp4 y 0,00154 para bfp8.

No se dispone de informacion sobre el dataset de calibracion de la cuantizacion, el numero de pasos de GPTQ ni detalles del proceso de RLHF/DPO, que corresponden al modelo base y no se documentan en esta model card. La innovacion tecnica principal es el empaquetado de pesos en el layout TILE de TT-Metal mediante `ttnn.as_tensor` con dtypes `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, junto con scripts de verificacion round-trip.

## Capacidades

- Generacion de texto en ingles (idioma declarado en la model card).
- Razonamiento y respuesta a instrucciones heredados del modelo Instruct base.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos.
- Carga y ejecucion via transformers en bf16 para validacion.
- Empaquetado y ejecucion en NPUs Tenstorrent Tensix mediante TT-Metal/TTNN.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en ingles: el contexto de 1M tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion, aprovechando la ventana extendida del modelo base.
- Despliegue en infraestructura Tenstorrent: el formato bfp4 empaquetado (6,262 GB) esta pensado para ejecutarse en NPUs Tensix, lo que permite servir inferencia en hardware no GPU con menor huella de memoria.
- Validacion de cuantizacion en pipelines de investigacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar la fidelidad de los pesos cuantizados frente a BF16 antes de desplegar.
- Prototipado de asistentes conversacionales en ingles: el modelo conserva el chat template de Qwen2.5 y puede usarse con transformers para generar respuestas multi-turno.
- Evaluacion comparativa de precision: la metrica KL reportada (0,03451 en bfp4 frente a 0,00154 en bfp8) sirve para decidir que carpeta usar segun el equilibrio precision/memoria.
- Investigacion en cuantizacion de bloque: el repositorio `tensix-bfp-gptq` y los formatos bfloat4_b/bfloat8_b son material de referencia para estudiar BFP en aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b) | 6,262 | 0,03451 |
| bfp8 (atencion y MLP bfloat8_b) | 9,114 | 0,00154 |
| BF16 (modelo base) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,03061 |

La KL se calcula sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM/DRAM estimada: 6,262 GB para bfp4 empaquetado; 9,114 GB para bfp8; 15,23 GB para BF16.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (TT-Metal, TTNN, TT-Forge).
- GPU consumer: no es el destino del modelo; la carga en transformers requiere bf16 y aproximadamente 15 GB de memoria, viable en GPUs con 16 GB o mas (RTX 4090, RTX 4080, A100, H100) solo para validacion.
- Opciones de despliegue: TT-Metal/TTNN para Tensix; transformers con `device_map="auto"` para validacion en GPU; llama.cpp no aplica a este formato (el autor compara con Q4_K_M solo como referencia de KL).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP | 7,6B | 1M | bfloat4_b / bfloat8_b | Apache 2.0 | NPU Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1M | bf16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-7B-Instruct (sin 1M) | 7,6B | 128K | bf16, GGUF, AWQ | Apache 2.0 | GPU/CPU |
| Q4_K_M de llama.cpp (referencia del autor) | 7,6B | 1M | Q4_K_M | Apache 2.0 | CPU/GPU |

La comparativa de rendimiento de tareas no esta disponible; solo se puede comparar la fidelidad de cuantizacion (KL) y el tamano empaquetado.

## Limitaciones y advertencias

- Idioma declarado: solo ingles en la model card; el modelo base soporta mas idiomas pero esta version no lo garantiza.
- La cuantizacion bfp4 introduce una divergencia KL de 0,03451 frente a BF16, superior a la de bfp8 (0,00154) y comparable a Q4_K_M (0,03061); puede degradar tareas sensibles a precision.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- El modelo esta disenado para NPUs Tensix; ejecutarlo en GPU requiere cargar en bf16 y no aprovecha el empaquetado BFP.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar los avisos del modelo base y el NOTICE del autor.
- No se dispone de informacion sobre tool calling, agentes ni modo thinking en esta version.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
