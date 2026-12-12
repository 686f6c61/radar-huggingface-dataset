# SC117/Sage-A1.5-abliterated-MTP-FIT-GGUF

## Resumen

Sage-A1.5-abliterated-MTP-FIT-GGUF es una cuantizacion GGUF del modelo Sage-A1.5 de InternScience, publicada por el usuario SC117. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con capacidades de vision y video, orientado a tareas agenticas y de uso de herramientas, con soporte de contexto largo. La etiqueta `qwen3_5_moe` en la model card sugiere que la arquitectura subyacente deriva de la familia Qwen3.5 MoE, aunque este dato no se confirma de forma explicita en la informacion disponible.

La particularidad de esta publicacion es doble. Por un lado, es una version "abliterated", es decir, con los mecanismos de rechazo internos neutralizados, lo que la convierte en un modelo sin censura. Por otro, emplea la herramienta FIT-GGUF, una capa de planificacion determinista sobre la cuantizacion de llama.cpp que busca, para cada nivel de fidelidad, el GGUF mas pequeno que cumple un contrato de divergencia KL medido contra el BF16 del propio modelo en cinco dominios fijos.

El repositorio ofrece cinco niveles de fidelidad (tiers) mas una version BF16, con tamanos que van de 11,11 GiB en el tier MINI a 66,19 GiB en BF16. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen3_5_moe`), con soporte de vision y video (VLM) |
| Parametros totales | 446.571.248 (dato de safetensors del repo; la model card menciona "35B MoE", discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta `long-context` sin cifra) |
| Tipos de cuantizacion | GGUF en cinco tiers de fidelidad (FIT) mas BF16; con imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un "35B MoE agentic model" con capacidades multimodales (vision y video) y decodificacion especulativa mediante MTP (multi-token prediction). La etiqueta `qwen3_5_moe` apunta a una arquitectura de mezcla de expertos heredada de Qwen3.5. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion no esta en el modelo en si, sino en el proceso de cuantizacion. FIT-GGUF planifica a nivel de tensor y verifica que cada tier cumple un umbral de KL maximo respecto al BF16 del modelo, medido en cinco dominios fijos. Los tiers se presentan como "gate-verified", es decir, cada archivo publicado ha sido re-medido sobre sus propios bytes. Ademas, la variante "abliterated" implica una modificacion de los pesos para eliminar el comportamiento de rechazo, sin que se detalle el metodo exacto empleado.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de vision e imagenes (etiqueta `vlm`).
- Procesamiento de video, segun la model card.
- Uso de herramientas y function calling (etiquetas `tool-use` y `agentic`).
- Razonamiento multi-paso orientado a agentes.
- Contexto largo (etiqueta `long-context`, sin cifra concreta).
- Decodificacion especulativa mediante MTP (multi-token prediction).
- Comportamiento sin censura (abliterated): no aplica rechazos por contenido.

## Casos de uso

- Agentes autonomos con uso de herramientas: el modelo puede encadenar llamadas a funciones y razonamiento multi-paso, adecuado para orquestadores de tareas en produccion.
- Analisis de documentos con imagenes: al combinar vision y contexto largo, sirve para extraer informacion de PDFs escaneados o capturas en un mismo flujo.
- Procesamiento de video para resumenes: la capacidad de video permite generar descripciones o transcripciones estructuradas de clips.
- Asistentes multilingues ingles-chino: util para atencion al cliente o soporte tecnico en entornos bilingues.
- Investigacion sobre alineacion y seguridad: al ser abliterated, es una referencia para estudiar el comportamiento sin capas de rechazo en entornos controlados.
- Despliegue en hardware modesto: los tiers FIT de menor tamano (desde 11,11 GiB) permiten ejecutar un MoE multimodal en GPUs de consumo mediante llama.cpp.
- Generacion de codigo asistida: con tool calling puede integrarse en pipelines de CI/CD para tareas de refactorizacion o revision automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de fidelidad de cuantizacion (KL medido contra BF16 en cinco dominios), sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: desde ~11,11 GiB (tier MINI) hasta ~66,19 GiB (BF16), segun el tier elegido.
- GPU recomendadas: RTX 4090 (24 GB) para tiers MINI y posiblemente intermedios; A100 40/80 GB o H100 para tiers altos y BF16.
- Cabe en GPU de consumo: si, al menos los tiers inferiores en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros frontends compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sage-A1.5-abliterated-MTP-FIT-GGUF | 446,6 M (safetensors) / "35B MoE" (model card) | no disponible | Apache-2.0 | GGUF | Vision, video, abliterated |
| Sage-A1.5 (base) | no disponible | no disponible | Apache-2.0 | safetensors | Modelo original sin abliterar |
| Qwen3.5 MoE (referencia arquitectonica) | no disponible | no disponible | no disponible | no disponible | Solo inferido por la etiqueta |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La discrepancia entre los 446,6 millones de parametros del safetensors y los "35B MoE" de la model card no se resuelve en la informacion disponible; conviene verificar antes de planificar recursos.
- Al ser abliterated, el modelo no aplica rechazos y puede generar contenido danino o inapropiado; no es apto para despliegues de cara al publico sin filtros externos.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Solo soporta ingles y chino; el castellano no esta declarado.
- La licencia Apache-2.0 permite uso comercial, pero el caracter abliterated puede implicar riesgos legales o de reputacion segun el contexto.
- Los tiers FIT garantizan fidelidad respecto al BF16, no calidad absoluta del modelo.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Sage-A1.5-abliterated-MTP-FIT-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5
- Herramienta FIT-GGUF: https://github.com/Scorp1o117/FIT-GGUF
- README en chino: https://huggingface.co/SC117/Sage-A1.5-abliterated-MTP-FIT-GGUF/blob/main/README.zh-CN.md
