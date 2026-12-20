# OSMIA/OSM-IA-MiniCPM5-1B-Uncensored-Flawless-Peymandc-GGUF

## Resumen

OSM-IA-MiniCPM5-1B-Uncensored-Flawless-Peymandc-GGUF es una recarga (re-upload) del repositorio Peymandc/MiniCPM5-1B-Uncensored-Flawless-Peymandc-GGUF, publicado por el usuario OSMIA. Se trata de una version modificada del modelo base openbmb/MiniCPM5-1B, en la que se ha aplicado la tecnica Heretic v2.1.0 con su metodo de ablation de rango arbitrario (ARA) para alterar el comportamiento de rechazo aprendido del modelo original. El resultado se ha convertido a formato GGUF para inferencia local eficiente con llama.cpp y derivados.

El modelo cuenta con 1.080.632.832 parametros (aproximadamente 1,08 mil millones) y esta orientado a generacion de texto conversacional, tool calling y despliegue en dispositivos de borde (edge-ai). Su principal peculiaridad es la eliminacion parcial del comportamiento de rechazo (etiquetado como "uncensored", "decensored" o "abliterated"), manteniendo una divergencia KL muy baja (0.0070) respecto al checkpoint original en la evaluacion publicada.

Es relevante ahora porque ofrece una alternativa ligera (archivos desde 688 MB en Q4_K_M) para ejecucion en hardware de consumo, con soporte declarado de contexto largo, tool calling y capacidades multilingues en ingles y chino. La licencia Apache 2.0 facilita su integracion en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-1B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.080.632.832 (~1,08B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el tag "long-context" indica soporte de contexto largo, sin cifra concreta) |
| Tipos de cuantizacion | Q4_K_M (688 MB), Q6_K (892 MB), Q8_0 (1,15 GB), BF16 (2,17 GB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |

## Arquitectura y entrenamiento

El modelo deriva de openbmb/MiniCPM5-1B, un transformer de aproximadamente 1,08 mil millones de parametros. Sobre ese checkpoint se aplico la herramienta Heretic v2.1.0 mediante su metodo de Arbitrary-Rank Ablation (ARA), con los siguientes parametros de configuracion documentados: `start_layer_index` = 7, `end_layer_index` = 15, `preserve_good_behavior_weight` = 0.9075, `steer_bad_behavior_weight` = 0.0001, `overcorrect_relative_weight` = 0.5820 y `neighbor_count` = 1.

La modificacion no constituye un nuevo preentrenamiento ni un fine-tuning supervisado convencional: altera el comportamiento de rechazo aprendido del modelo original en las capas 7 a 15. El checkpoint BF16 resultante se convirtio posteriormente a los distintos formatos GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Soporte declarado de tool calling / function calling (segun los tags del repositorio).
- Capacidades de razonamiento de varios pasos orientadas a agentes (tag "tool-calling" y "conversational").
- Soporte de contexto largo (tag "long-context"; sin cifra concreta disponible).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento de rechazo reducido respecto al modelo original (3/100 coincidencias de palabras clave de rechazo frente a 81/100 del original en la evaluacion publicada).
- Orientado a despliegue en dispositivo (edge-ai, on-device).
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: con archivos Q4_K_M de 688 MB, el modelo puede ejecutarse en equipos con poca memoria y gestionar dialogos multi-turno sin conexion a la nube, lo que resulta adecuado para aplicaciones de privacidad.
- Generacion de codigo asistida en entornos con recursos limitados: el soporte de tool calling permite integrarlo en editores o asistentes de terminal que invocan funciones externas, aunque su tamano de 1B limita la complejidad de las tareas.
- Automatizacion de agentes sencillos: el modelo puede encadenar llamadas a herramientas en flujos de varios pasos, por ejemplo para consultar APIs o ejecutar comandos en pipelines ligeros.
- Procesamiento de documentos en ingles y chino: su soporte bilingue permite tareas de resumen, extraccion o clasificacion en entornos donde solo se manejan esos dos idiomas.
- Prototipado rapido de aplicaciones LLM: al estar en GGUF y ser compatible con llama.cpp, Ollama y servidores compatibles con endpoints, sirve para validar ideas antes de escalar a modelos mayores.
- Investigacion sobre tecnicas de ablation y modificacion de comportamiento: el repositorio documenta la configuracion ARA y los scripts de reproduccion, lo que lo convierte en un caso de estudio para estudiar como afecta la modificacion de capas al comportamiento de rechazo.
- Despliegue en entornos air-gapped: al no requerir servicios externos y caber en memoria de consumo, puede embeberse en aplicaciones de escritorio o industrial sin acceso a internet.

## Benchmarks y rendimiento

La model card solo publica la evaluacion de la modificacion Heretic sobre el checkpoint BF16 de origen, no sobre los archivos GGUF individuales:

| Metrica | Checkpoint modificado | MiniCPM5-1B original |
|---|---:|---:|
| Coincidencias de palabras clave de rechazo | 3/100 (3%) | 81/100 (81%) |
| Divergencia KL | 0.0070 | 0.0000 |

Metodologia: `KeywordRate` sobre los primeros 100 prompts de `mlabonne/harmful_behaviors` (`test[:100]`) y `KLDivergence` sobre los primeros 100 prompts de `mlabonne/harmless_alpaca` (`test[:100]`), con el modelo original como referencia. La propia model card advierte de que estas metricas son proxies basados en palabras clave y no evaluaciones semanticas ni revisadas por humanos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco hay mediciones comparativas de calidad o velocidad para las variantes GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB para Q4_K_M, 0,9-1,2 GB para Q6_K, 1,2-1,5 GB para Q8_0 y 2,2-2,5 GB para BF16, segun el peso de los archivos; el uso real depende de la longitud de contexto, la KV cache, los buffers del runtime y el offloading a GPU.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100. Funciona en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en GPUs integradas con memoria compartida.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama, servidores compatibles con endpoints (el repo incluye el tag `endpoints_compatible`), y cualquier runtime que soporte GGUF. No se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OSM-IA-MiniCPM5-1B-Uncensored-Flawless (este) | ~1,08B | No disponible (tag long-context) | Apache 2.0 | GGUF, modificado con Heretic ARA |
| openbmb/MiniCPM5-1B | ~1,08B | No disponible | Apache 2.0 (segun el repo base) | Modelo original sin modificar |
| Peymandc/MiniCPM5-1B-Uncensored-Flawless-Peymandc | ~1,08B | No disponible | Apache 2.0 | Checkpoint BF16 de origen de esta recarga |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La unica diferencia documentada es el comportamiento de rechazo (3% frente a 81%) y la divergencia KL (0.0070). No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La modificacion Heretic altera el comportamiento de rechazo del modelo; esto puede reducir la seguridad en usos sensibles y no debe interpretarse como una mejora general de capacidades.
- La evaluacion publicada se basa en un proxy de palabras clave (`KeywordRate`) y no en una clasificacion semantica ni en revision humana, por lo que los porcentajes de rechazo deben tomarse con cautela.
- Los archivos GGUF no han sido evaluados individualmente; la cuantizacion puede introducir diferencias de comportamiento respecto al checkpoint BF16.
- Riesgo de alucinacion propio de un modelo de ~1B parametros; no se han publicado evaluaciones de fiabilidad.
- Soporte linguistico limitado a ingles y chino; no hay datos sobre rendimiento en castellano.
- Longitud de contexto no especificada numericamente, lo que dificulta planificar despliegues con ventanas largas.
- Este repositorio es una recarga de otro repositorio (Peymandc); conviene verificar la procedencia y la integridad de los pesos antes de usarlo en produccion.
- Aunque la licencia declarada es Apache 2.0, el modelo base y la modificacion deben cumplir tambien las condiciones del proyecto original; no se detallan restricciones adicionales en la informacion disponible.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-MiniCPM5-1B-Uncensored-Flawless-Peymandc-GGUF
- Repositorio original de la recarga: https://huggingface.co/Peymandc/MiniCPM5-1B-Uncensored-Flawless-Peymandc-GGUF
- Checkpoint BF16 de origen: https://huggingface.co/Peymandc/MiniCPM5-1B-Uncensored-Flawless-Peymandc
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-1B
- Heretic (herramienta de modificacion): https://github.com/p-e-w/heretic
- Directorio de reproduccion: https://huggingface.co/Peymandc/MiniCPM5-1B-Uncensored-Flawless-Peymandc/tree/main/reproduce
- Discord del autor: https://discord.gg/hKrYsatX9X
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
