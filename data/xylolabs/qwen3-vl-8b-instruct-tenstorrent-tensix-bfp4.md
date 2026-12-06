# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantizacion del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base resuelve tareas de imagen-texto-a-texto: comprension de imagenes, lectura de texto en imagenes (OCR), razonamiento visual y generacion de texto, con un total de 8.767.123.696 parametros.

La aportacion de Xylolabs no es un modelo nuevo, sino un esquema de cuantizacion mixta denominado BFP4 (block floating point de 4 bits) aplicado a las capas MLP, mientras que las capas de atencion se mantienen en bfloat8 y el resto de pesos en bf16. El paquete resultante ocupa 7,152 GB empaquetado y presenta una divergencia media de KL de 0,0253 respecto al modelo en BF16, lo que indica una degradacion muy contenida para una reduccion de precision tan agresiva en el bloque MLP.

Es relevante ahora porque permite desplegar un VLM de 8B en hardware de inferencia alternativo a las GPU (NPUs Tensix de Tenstorrent) con un peso reducido, y porque el ecosistema de herramientas asociado (tensix-bfp-gptq v0.1.0) es abierto y reproducible. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) Qwen3-VL; pesos cuantizados para Tensix |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16 (esquema BFP4 mixto) |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts `pack_tensix.py` y `verify_grid.py` para empaquetado Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal que combina un codificador visual con un modelo de lenguaje Qwen3, orientado a tareas de imagen-texto-a-texto. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset; se remite a los informes tecnicos del modelo base (Qwen3 Technical Report, arXiv:2505.09388, y Qwen2.5-VL Technical Report, arXiv:2502.13923) para los detalles de preentrenamiento, ajuste supervisado y preferencias.

La innovacion de esta ficha es la cuantizacion: Xylolabs aplica un esquema BFP4 (block floating point de 4 bits) a las capas MLP, bfloat8 a la atencion y mantiene bf16 en el resto. El resultado empaquetado pesa 7,152 GB frente a los aproximadamente 17,5 GB del repo completo, con una KL media de 0,0253 respecto a BF16. La model card documenta una iteracion previa (2026-11-27) con KL 0,0318 y 6,40 GB, mejorada posteriormente a la configuracion actual. El flujo de despliegue incluye `pack_tensix.py` para empaquetar los valores y `verify_grid.py` para verificar el round-trip en dispositivo, ambos bajo Apache 2.0.

## Capacidades

- Generacion de texto e imagen-texto-a-texto: descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Comprension visual y OCR: el modelo base Qwen3-VL esta disenado para lectura de texto en imagenes y localizacion de objetos.
- Razonamiento multimodal: el modelo base incorpora capacidades de razonamiento; la model card no detalla modos explicitos de pensamiento para esta cuantizacion.
- Soporte multilingue limitado segun metadatos: ingles y coreano declarados; no se confirman otros idiomas en esta ficha.
- Tool calling y function calling: no documentado en la model card de esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada por el pipeline image-text-to-text; audio y thinking mode no disponibles.

## Casos de uso

- Descripcion automatica de imagenes en catalogo: usar el pipeline image-text-to-text para generar descripciones de producto a partir de fotos, aprovechando la cuantizacion BFP4 para reducir el peso del modelo en el dispositivo Tensix.
- OCR y extraccion de datos de documentos: el modelo base Qwen3-VL esta orientado a lectura de texto en imagenes; esta version permite ejecutarlo en NPUs Tensix para procesar lotes de documentos escaneados.
- Asistencia visual en entornos con hardware Tenstorrent: despliegue en Wormhole o Blackhole donde no hay GPU disponible, usando los scripts `pack_tensix.py` y `verify_grid.py` para validar el empaquetado.
- Prototipado de VLM en investigacion: comparar el comportamiento del modelo cuantizado (KL 0,0253) frente a BF16 para estudiar el impacto de la cuantizacion mixta en tareas visuales.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes en pipelines de revision, con inferencia local en hardware Tensix.
- Educacion y accesibilidad: generacion de descripciones de imagenes para lectores de pantalla en ingles o coreano, ejecutadas en hardware de bajo consumo alternativo a GPU.
- Evaluacion de toolchains de cuantizacion: usar tensix-bfp-gptq v0.1.0 como referencia para portar otros modelos Qwen a Tensix con el mismo esquema BFP4.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto a BF16 y el tamano empaquetado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Formato | MLP bfloat4_b; atencion bfloat8_b; resto bf16 |
| Tamano empaquetado | 7,152 GB |
| KL media a BF16 | 0,0253 |
| Iteracion previa (2026-11-27) | KL 0,0318; 6,40 GB |

## Requisitos de hardware

- VRAM: no es un modelo orientado a GPU; el destino son NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- GPU recomendadas: no aplica para el despliegue objetivo; para inspeccion o conversion puede usarse cualquier GPU con suficiente memoria para cargar los pesos en bf16 (repo de 17,5 GB).
- Cabe en GPU consumer: no es el objetivo; el modelo esta pensado para Tensix.
- Opciones de despliegue: `transformers` (AutoModelForImageTextToText) para carga en bf16, y el flujo Tensix con `pack_tensix.py` y `verify_grid.py` (tensix-bfp-gptq v0.1.0). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4 | 8,77B | no disponible | BFP4 mixto (MLP bf4, atencion bf8) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,77B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 8,77B | no disponible | 4-8 bits | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0253) frente a BF16; puede degradar tareas visuales o de razonamiento sensibles a la precision.
- Solo se declaran los idiomas ingles y coreano en los metadatos; el rendimiento en castellano no esta verificado.
- No se documentan capacidades de tool calling, agentes ni thinking mode para esta cuantizacion.
- El despliegue esta atado al hardware Tensix (Wormhole, Blackhole) y a las herramientas de Xylolabs; no es portable a GPU sin reconvertir.
- La model card no detalla sesgos ni tasas de alucinacion; se heredan los del modelo base Qwen3-VL-8B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse `NOTICE` y `CODE_LICENSE` para los scripts incluidos.
- El repo completo ocupa 17,5 GB; descargar solo la carpeta `bfp4/` (7,152 GB) para el despliegue objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
