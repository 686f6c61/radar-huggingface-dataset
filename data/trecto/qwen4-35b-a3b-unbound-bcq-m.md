# Trecto/Qwen4-35B-A3B-Unbound-BCQ-M

## Resumen
Qwen4-35B-A3B-Unbound-BCQ-M es una cuantizacion en formato BCQ-M (tier medio) del fine-tune sin censura nokeepai/Qwen4-35B-A3B-Unbound v1.3, publicado por el autor Trecto. El modelo base es una variante MoE de Qwen4-35B-A3B con aproximadamente 20,48 mil millones de parametros en los pesos almacenados y 3B de parametros activos por token, orientada a uso sin capa de seguridad adicional. La cuantizacion BCQ-M reduce el peso residente en GPU a 12,43 GiB, lo que permite ejecutarlo en hardware de consumo y, en concreto, en la GPU integrada AMD BC-250 con 16 GB de memoria unificada mediante el runtime PreonStar (p36).

El proyecto es relevante porque combina tres elementos poco habituales: un formato de pesos nativo para BC-250 (no GGUF), soporte de decodificacion especulativa con MTP y una cabeza de salida bucketed (72.700 filas calientes en q8r y 175.620 filas frias en nf4b) que reduce el coste de un vocabulario multilingue amplio. El modelo esta etiquetado como uncensored/unbound y su propia model card advierte de que sigue instrucciones daninas que el Qwen4-35B-A3B original rechaza, por lo que no debe exponerse directamente a usuarios finales sin una capa de moderacion propia.

La licencia declarada es Apache 2.0, con 287 descargas y 0 likes en el momento de la consulta, creado el 17 de diciembre de 2026 y actualizado el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atencion, GDN (gated delta network) y hyper-connection, segun la descripcion del trunk; incluye modulo MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 20.480.458.752 segun metadatos del Hub; el nombre del modelo indica 35B-A3B, sin que la model card aclare la discrepancia |
| Parametros activos | 3B (indicado en el nombre del modelo, "A3B"); no disponible el desglose exacto |
| Longitud de contexto | Contexto seguro de ~160K con SealKV K4V2, ~214K con K2V2 y ~131K con cuantizacion Q4/Q4 (MTP desactivado) en una BC-250 de 16 GB; en el ejemplo de arranque se usa `-c 65536` |
| Tipos de cuantizacion | BCQ-M nativo (no GGUF): expertos en codigos XCOAL + escalas de grupo u8 + super-escalas f16; trunk en q8r/q6r; cabeza de salida con 72.700 filas calientes q8r y 175.620 filas frias nf4b; PLE en q4 (`ple/ple_ngram.bin`) o Q8_0 (`ple/ple_ngram_q8_0.gguf`) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ-M nativo (safetensors por capa de expertos, trunk.safetensors, head.safetensors, mtp.safetensors) mas PLE en `.bin` o `.gguf`; requiere el runtime PreonStar (`p36`). Opcionalmente vision en safetensors q6r/q8r |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de nokeepai/Qwen4-35B-A3B-Unbound v1.3, a su vez un fine-tune sin censura del Qwen4-35B-A3B original. La model card describe una arquitectura MoE con expertos enrutados por capa (`experts/experts_00..39.safetensors`), un trunk que agrupa atencion, GDN (gated delta network), hyper-connection y router, una cabeza `lm_head` bucketed y un modulo MTP heredado sin cambios de la actualizacion MTP de Qwen del 7 de diciembre de 2026 (los 31 tensores MTP son identicos byte a byte). No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card de esta cuantizacion.

La innovacion principal reside en el formato BCQ-M y en el runtime PreonStar: los pesos se almacenan en un esquema de cuantizacion propio con codigos XCOAL para expertos, escalas por grupo en u8 y super-escalas f16, junto con una tabla PLE mapeada en host (20,27 GiB en la variante Q8_0). La cabeza de salida usa un diseno bucketed con 72.700 filas calientes elegidas con 99,5 % de la masa de eval6 y 99,5 % de la masa de una Wikipedia en 20 idiomas (seleccion hecha sobre Qwen4 base), mientras las 175.620 filas frias se cuantizan en nf4b con un error de fila fria de 0,094. La decodificacion especulativa se activa con `--mtp-draft 5 --mtp-margin 1.0`, pasando de aproximadamente 100 t/s a aproximadamente 140 t/s en una BC-250.

## Capacidades
- Generacion de texto multilingue en al menos ocho idiomas (en, zh, pt, es, ja, ko, ru, ar).
- Razonamiento, matematicas y generacion de codigo: la evaluacion eval6 incluye los dominios math y agentic_code con KL bajos frente al profesor BF16.
- Uso de herramientas y function calling: dominio tools evaluado con KL 0,0159 y top-1 97,49 %.
- Capacidades agenticas y razonamiento multi-paso: el dominio agentic_code (10.013 tokens) obtiene KL 0,0347 y top-1 94,00 %.
- Vision opcional: la model card incluye conector `mmproj` en q6r (338 MiB) o q8r (444 MiB) utilizable con builds de PreonStar con soporte de vision BCQ o con mmproj GGUF.
- Modo sin censura: el modelo acepta instrucciones daninas que el Qwen4 original rechaza, sin capa de seguridad anadida.
- Decodificacion especulativa via MTP integrada en el runtime.
- Etiquetas think: no se mencionan de forma explicita en la informacion disponible.

## Casos de uso
- Automatizacion de agentes de codigo en local: el dominio agentic_code del teacher se conserva con KL 0,0347 y top-1 94,00 %, y el modelo cabe en 12,43 GiB, por lo que puede ejecutarse en una estacion de trabajo con BC-250 o en una GPU de consumo de 16 GB o mas.
- Asistente de desarrollo con function calling: el dominio tools tiene top-1 97,49 % frente al profesor BF16, lo que permite integrar el modelo en pipelines de invocacion de herramientas y CI/CD sin depender de APIs externas.
- Razonamiento matematico asistido: el dominio math mejora ligeramente sobre el profesor BF16 (PPL 1,792 frente a 1,803) con KL 0,0394, adecuado para validacion simbolica y ejercicios de alta precision.
- Investigacion sobre seguridad y alineamiento: al tratarse de un fine-tune sin censura, es util para estudiar comportamiento de modelos sin capas de seguridad, siempre en entornos aislados.
- Chat multilingue en produccion interna: soporte de en, zh, pt, es, ja, ko, ru y ar con contexto seguro de hasta 131K a 214K tokens, apto para atencion al cliente automatizada con historial largo.
- Analisis de imagenes y documentos: la vision opcional q6r (338 MiB) permite procesar imagenes con codificacion aproximadamente 2x mas rapida que el mmproj GGUF de 586 MiB, util para extraccion de informacion de capturas o documentos.
- Experimentacion en hardware AMD BC-250: caso de uso original del formato BCQ-M, con 99 a 141 t/s de generacion y 12,43 GiB residentes, permitido para pruebas de inferencia en GPU integrada con 16 GB.

## Benchmarks y rendimiento

Evaluacion eval6 con el evaluador Torch `bcq_eval6.py`, sin cuantizacion KV en runtime, frente al profesor BF16 de Unbound v1.3 (top-4096):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Referencia de control: GPTQ da KLD 0,1167 y 89,3 % top-1. La evaluacion eval6 sobre el runtime `p36` no se ha medido en esta build (en el modelo base dio 0,0539 frente a 0,0531 en Torch).

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `b329f43`, PLE Q8_0, 17 de diciembre de 2026, dos repeticiones):

| Modo de decodificacion | Velocidad |
|---|---:|
| MTP desactivado | 99,2 a 100,4 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9 a 141,2 t/s |

Las cifras de BCQ-S v3.0 (146,5 a 148,4 t/s con MTP) provienen de una build anterior de PreonStar (`2dd0e50`) y no son directamente comparables. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM residente: 12,43 GiB en GPU para BCQ-M; el PLE Q8_0 anade 20,27 GiB de mapeo en host (mmap), y el PLE Q4 se usa por defecto.
- GPU objetivo original: AMD BC-250 con 16 GB de memoria unificada, sobre la que se miden las velocidades indicadas (99 a 141 t/s).
- GPU recomendadas por capacidad: cualquier GPU con 12,5 GiB o mas de VRAM disponible, como RTX 4090, RTX 3090, A100, H100, o GPUs con 16 GB como RTX 4070 Ti Super, mediante el runtime PreonStar con Vulkan.
- Consumer GPU: si cabe en GPUs de 16 GB de memoria unificada o dedicada; para el PLE Q8_0 hay que contar ademas con 20,27 GiB de RAM de host accesible por mmap.
- Opciones de despliegue: unicamente PreonStar (`p36-server`) con backend Vulkan; el formato BCQ-M no es GGUF y no funciona en llama.cpp, Ollama, vLLM ni TGI, segun la model card.
- Build minima de PreonStar: commit `4882b3d` o posterior para la cabeza bucketed y `9c7d94e` o posterior para el PLE Q8_0.
- Contexto configurado en el ejemplo de arranque: `-c 65536`.
- Latencia y throughput: throughput de 99,2 a 100,4 t/s con MTP off y 139,9 a 141,2 t/s con MTP on a 2K de contexto; la latencia por token no se ha publicado de forma explicita mas alla de la inversa del throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-BCQ-M (este) | 20,48 B en pesos (nombre 35B-A3B) | Hasta ~214K con K2V2; 65K en ejemplo | KL global 0,0419 y top-1 94,41 % frente a BF16; 99 a 141 t/s en BC-250 | Apache 2.0 | Hugging Face, requiere PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ-M | No disponible | No disponible | Mismo esquema de cabeza bucketed; sin metricas detalladas en esta informacion | Apache 2.0 (segun repo relacionado, no confirmado en la informacion) | Hugging Face |
| Trecto BCQ-S v3.0 (misma familia) | No disponible | No disponible | KL global 0,0513; top-1 no disponible; 146,5 a 148,4 t/s con MTP en build antigua `2dd0e50` | No disponible | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 (modelo base) | Igual que este (profesor BF16) | No disponible | PPL BF16 de referencia (2,278 global en eval6) | No disponible en esta informacion | Hugging Face |
| GPTQ de referencia citado | No disponible | No disponible | KLD 0,1167 y 89,3 % top-1 | No disponible | No disponible |

La comparativa con modelos de书房 otro autor en la misma categoria (por ejemplo, Mistral, Llama o DeepSeek MoE de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de seguridad: el modelo es uncensored/unbound; sigue instrucciones daninas que el Qwen4 original rechaza. La propia model card recomienda no exponerlo directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad factual ni de alucinacion; la evaluacion disponible se limita a divergencia KL y precisión top-k frente al profesor BF16.
- Cabeza multilingue: la model card indica que la comprobacion multilingue de la cabeza de salida no se ejecuto en esta build, aunque el diseno town usa filas calientes elegidas sobre Qwen4 base.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero la model card indica que se aplican los terminos de atribucion del NOTICE de nokeep (incluido en el repo); conviene revisar el NOTICE antes de uso comercial.
- Compatibilidad de runtime: el formato BCQ-M no es GGUF y solo funciona en PreonStar con Vulkan; no es desplegable en llama.cpp, Ollama, vLLM ni TGI.
- Discrepancia de parametros: el nombre del modelo indica 35B-A3B, mientras los metadatos del Hub informan de 20.480.458.752 parametros en pesos; no hay explicacion en la model card.
- Requisito de memoria de host: la variante Q8_0 del PLE necesita 20,27 GiB adicionales de RAM de host accesible por mmap.
- Version de runtime: se requieren commits concretos de PreonStar (`4882b3d` y `9c7d94e` o posteriores); builds antiguas producen resultados no comparables.
- Contexto seguro: los valores de 131K a 214K son especificos de una BC-250 con 16 GB y cuantizacion KV concreta (SealKV K4V2, K2V2 o Q4/Q4); en otros entornos no se han publicado mediciones.
- No se ha medido eval6 sobre el runtime `p36` en esta build, por lo que las metricas de calidad proceden de Torch sin cuantizacion KV.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio del runtime PreonStar: https://github.com/Trecto34/PreonStar
- Modelo relacionado (cabeza bucketed compartida): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Sitio del autor del fine-tune: https://nokeep.ai
