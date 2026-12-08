# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba, preparada por Xylolabs especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo conserva la arquitectura transformer decoder-only del original, con 7.615.616.512 parametros, y sustituye parte de los pesos en bf16 por formatos de coma flotante en bloque (block floating point) bfloat4_b y bfloat8_b, que son los formatos nativos que las NPUs Tensix procesan en sus unidades de matriz.

La relevancia de esta ficha radica en que no se trata de una cuantizacion generica para GPU, sino de un artefacto de despliegue para hardware alternativo: los pesos estan empaquetados en el layout de tiles que espera tt-metal/ttnn, e incluyen scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`). Esto permite ejecutar un modelo de 7B en una NPU Tensix con un coste de memoria significativamente menor que la version en bf16, manteniendo una divergencia controlada respecto al modelo original medida en KL.

El repositorio contiene dos variantes de cuantizacion en carpetas separadas: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b) con 6,262 GB empaquetados y una KL media de 0,0470 frente a BF16, y BFP8 (atencion y MLP en bfloat8_b) con 9,114 GB y KL de 0,00158. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para esta cuantizacion) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en bloque, resto en bf16 |
| Idiomas soportados | en (declarado en la model card); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados por carpetas (`bfp4/`, `bfp8/`), con `quant4.json` e indice de safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion por grupos de consultas (GQA) y RoPE, afinado por instrucciones por el equipo Qwen. Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento en formatos block floating point: en la variante BFP4, las capas MLP usan bfloat4_b mientras que la atencion se mantiene en bfloat8_b y el resto de tensores en bf16; en BFP8, tanto atencion como MLP usan bfloat8_b. No se ha reentrenado ni aplicado RLHF adicional en esta version: es una conversion de pesos.

La innovacion tecnica esta en el empaquetado para Tensix: los pesos se reordenan en tiles compatibles con ttnn y se validan con `verify_grid.py`, que comprueba la ida y vuelta entre el tensor empaquetado y el original. La model card reporta la divergencia respecto a BF16 mediante KL media sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), lo que da una medida objetiva de la perdida de calidad por la cuantizacion.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del afinado de Qwen2.5-7B-Instruct.
- Razonamiento de varios pasos y matematicas basicas a intermedias, segun las capacidades del modelo base.
- Generacion de codigo y explicacion de codigo, con soporte para lenguajes habituales.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system, user y assistant.
- Capacidades multilingues del modelo base (aunque la model card solo declara ingles para esta version).
- Ejecucion sobre NPU Tenstorrent Tensix mediante ttnn/tt-metal y compilacion con tt-forge (`torch.compile(..., backend="tt")`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo thinking para esta cuantizacion.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar la variante BFP4 para servir un modelo de 7B en una NPU Tensix con 6,262 GB de pesos empaquetados, reduciendo la presion de memoria frente a bf16 y aprovechando las unidades de matriz del acelerador.
- Prototipado de pipelines de inferencia en tt-metal: el repositorio incluye scripts de empaquetado y verificacion que permiten validar la conversion de pesos antes de integrarlos en un servicio, lo que facilita el desarrollo de kernels y grafos en ttnn.
- Evaluacion comparativa de cuantizaciones: al disponer de BFP4 y BFP8 en el mismo repo con metricas KL, se puede medir el compromiso entre tamano y fidelidad y elegir la variante adecuada para un caso concreto.
- Asistente conversacional autoalojado en ingles: con la plantilla de chat y el modelo afinado por instrucciones, se puede montar un chatbot interno sobre una NPU Tensix sin depender de GPUs.
- Generacion y revision de codigo en entornos con hardware no NVIDIA: el modelo base tiene capacidad de codigo suficiente para tareas de autocompletado y explicacion, y esta version permite ejecutarlo en infraestructura Tenstorrent.
- Investigacion en cuantizacion de bajo bit: la variante BFP4 con KL de 0,0470 sirve como referencia para estudiar el impacto de bfloat4_b en capas MLP frente a bfloat8_b en atencion.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,262 | 9,114 |
| KL media a BF16 | 0,0470 | 0,00158 |
| Posiciones evaluadas | 16.104 (WikiText-2 test + Wikipedia coreano) | 16.104 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; la unica metrica reportada es la divergencia KL frente a BF16.

## Requisitos de hardware

- VRAM/DRAM: la variante BFP4 ocupa 6,262 GB empaquetados y la BFP8 9,114 GB; el repo completo pesa 28,3 GB, por lo que conviene descargar solo la carpeta necesaria con `--include "bfp4/*"`.
- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal v0.81.1 y `--use_hf_rope` para tt-transformers.
- Tambien puede cargarse en GPU/CPU con transformers en bf16 (`dtype="bfloat16"`, `device_map="auto"`), aunque en ese caso no se aprovecha el formato block floating point.
- No se documentan requisitos de GPU concretas (A100, H100, RTX 4090) ni si cabe en GPU de consumo; el foco del artefacto es la NPU Tensix.
- Despliegue: ttnn/tt-metal, tt-forge (`pip install pjrt-plugin-tt==1.4.0`, `tt-forge-install`) y transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 (este) | 7,6B | no disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face, 190 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 (segun modelo base) | bf16 safetensors | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix (BFP8, mismo autor) | 7,6B | no disponible | BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar rendimiento con alternativas; la comparacion se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470 frente a BF16), superior a la de BFP8 (0,00158); puede degradar tareas sensibles a precision como matematicas o codigo.
- La model card declara solo ingles como idioma, aunque el modelo base es multilingue; el soporte real de otros idiomas en esta cuantizacion no esta verificado.
- Riesgo de alucinacion inherente al modelo base, no corregido por la cuantizacion.
- No se documentan sesgos especificos en la informacion disponible.
- Dependencia fuerte del ecosistema Tenstorrent (tt-metal v0.81.1, tt-forge, pjrt-plugin-tt); fuera de esa pila el artefacto pierde su ventaja principal.
- La longitud de contexto no se confirma para esta version; no asumir los 32.768 tokens del base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y las notas del archivo NOTICE.
- El repositorio se reorganizo el 2026-11-27 (BFP4 y BFP8 unificados), lo que puede romper rutas de descarga antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia citado en tags: arXiv:2407.10671
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
