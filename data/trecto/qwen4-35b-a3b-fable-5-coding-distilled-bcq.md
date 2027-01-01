# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ es una cuantización en formato BCQ v3.0 de un fine-tune orientado a programación de Qwen4-35B-A3B, publicada por el usuario Trecto el 16 de diciembre de 2026. El modelo base, Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, es un ajuste de Qwen4-35B-A3B con un adaptador LoRA de rango 32 y alpha 32 que el autor del pack ha fusionado sobre los pesos BF16 originales antes de cuantizar, evitando así la doble cuantización que produciría partir de los GGUF ya publicados.

El objetivo del pack es hacer caber un modelo MoE de aproximadamente 35.000 millones de parámetros (con unos 3.000 millones activos por token) en una GPU de 16 GB de VRAM, en concreto la AMD BC-250, manteniendo el contexto largo y una velocidad de decodificación alta. El formato BCQ v3.0 no es GGUF y solo se ejecuta en el runtime PreonStar (`p36`), por lo que su interés principal está en el ecosistema AMD/Vulkan de bajo presupuesto.

Incluye capacidad multimodal opcional mediante un proyector de visión cuantizado y soporta ocho idiomas declarados (inglés, chino, portugués, español, japonés, coreano, ruso y árabe). El pack ocupa 47,4 GB en el repositorio y reside en 11,81 GiB de VRAM en el cliente de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE, tag `qwen4_moe`) con cabeza MTP para decodificación especulativa |
| Parametros totales | ~35B (según la denominación del modelo); los metadatos del Hub registran 20.480.458.752 elementos de peso |
| Parametros activos | ~3B (según la denominación A3B del modelo) |
| Longitud de contexto | ~128K seguros con `Q8`/`Q4` y ~180K seguros con `Q4`/`Q4` (MTP desactivado) en una BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ v3.0: `q8r` para las 71.201 filas calientes de `lm_head`, `nf4b` para las 177.119 filas frías; tabla PLE en Q4 o Q8_0 opcional; proyector de visión `q6r` o `q8r` |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 nativo (no GGUF); safetensors por capa en `experts/`, más `trunk.safetensors`, `head.safetensors` y `mtp.safetensors` en la raíz; tabla PLE en `ple/` |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B con arquitectura de mezcla de expertos: de los aproximadamente 35.000 millones de parámetros totales, unos 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia. Sobre ese modelo se aplica un fine-tune de tipo LoRA (rango 32, alpha 32, pesos BF16) orientado a tareas de programación y agentes, del que no se documentan más detalles: no se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El pack BCQ se construye desde los pesos BF16 de Qwen/Qwen4-35B-A3B con el adaptador ya fusionado, y aplica una cuantización con cabeza agrupada en cubos (bucketed head): las filas del vocabulario con mayor masa de probabilidad se mantienen en `q8r` y el resto pasa a `nf4b`. La selección de filas calientes combina la masa evaluada sobre el fine-tune y una calibración multilingüe sobre Wikipedia en 20 idiomas. `lm_head` y `embed_tokens` son idénticos a los del modelo base. Se conserva además la cabeza MTP (multi-token prediction) del modelo base para decodificación especulativa, con un borrador de 5 tokens y margen 1,0.

## Capacidades

- Generación de texto y razonamiento conversacional en modo multi-turno.
- Generación y edición de código, con especialización por el fine-tune Fable-5 Coding.
- Razonamiento matemático, evaluado en el dominio `math` de la evaluación del autor.
- Soporte de tool calling y function calling, evaluado en el dominio `tools`.
- Comportamiento agéntico y razonamiento multi-paso, evaluado en el dominio `agentic_code`.
- Capacidad de visión entrada de imagen más texto mediante un proyector separado (`mmproj-Qwen4-35B-A3B-q6r` o `q8r`).
- Decodificación especulativa con la cabeza MTP integrada.
- Multilingüismo declarado en ocho idiomas y cobertura multilingüe heredada del modelo base.
- Sin modo thinking documentado de forma explícita en la información disponible.

## Casos de uso

- Asistente de código en local sobre GPU de gama baja: con 11,81 GiB residentes cabe en una BC-250 de 16 GB y permite autocompletado y generación de funciones en un equipo de escritorio sin GPU dedicada de gama alta.
- Integración en pipelines de CI/CD para revisión automática de parches: el soporte de tool calling y la ventana de 128K permiten pasar el diff completo junto con el contexto de los ficheros modificados y obtener sugerencias de corrección.
- Agentes de programación multi-paso: el dominio `agentic_code` del eval6 (KL 0,0345 y 93,59 % de top-1 frente al profesor BF16) indica que el modelo mantiene el comportamiento agéntico tras la cuantización, apto para bucles de edición de código con herramientas.
- Atención al cliente y asistentes conversacionales multilingües: los ocho idiomas soportados y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso en español, portugués, inglés, chino, japonés, coreano, ruso y árabe.
- Análisis de capturas de pantalla y diagramas: con el proyector de visión `q6r` (338 MiB) se pueden pasar imágenes junto a texto, útil para explicar errores de interfaz o transcribir diagramas de arquitectura.
- Servidor de inferencia de bajo consumo con decodificación especulativa: los 158,9-159,2 tokens por segundo con MTP activado en una BC-250 permiten servir varios usuarios concurrentes para tareas de generación de código con presupuesto de hardware reducido.
- Procesamiento de documentación técnica larga: con 180K de contexto seguro en modo `Q4`/`Q4` y MTP desactivado, cabe documentación extensa para preguntas y respuestas sobre manuales o especificaciones.

## Benchmarks y rendimiento

Evaluación eval6 del pack frente al profesor BF16 fusionado, con evaluador en Torch (`bcq_eval6.py`, sin cuantización de KV en tiempo de ejecución) y top-4096:

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,373 | 0,0200 | 97,22 % | 99,98 % |
| agentic_code | 10.013 | 2,221 | 2,236 | 0,0345 | 93,59 % | 99,76 % |
| math | 14.916 | 1,699 | 1,708 | 0,0442 | 95,66 % | 99,89 % |
| chat | 17.080 | 2,848 | 2,873 | 0,0631 | 91,00 % | 99,80 % |
| Todos los tokens de asistente | 47.398 | 2,112 | 2,127 | 0,0462 | 93,72 % | 99,84 % |

Comparación de la cuantización con otros packs BCQ de la misma receta:

| Pack | KL (todos los tokens de asistente) | Top-1 |
|---|---:|---:|
| Fable-5 Coding BCQ | 0,0462 | 93,72 % |
| Swift-Qwen4-35B-A3B-BCQ (misma receta, profesor propio) | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, profesor propio) | 0,0671 | 92,79 % |

Comprobación adicional con GPTQ: 0,1062 de KLD y 88,8 % de top-1, frente a 0,1525 y 87,6 % del pack base.

Rendimiento en AMD BC-250 (`p36-bench`, contexto de 2K, 128 tokens, compilación de PreonStar main de 2026-12-14, tres repeticiones intercaladas, con tabla PLE Q8_0):

| Decodificación | Swift BCQ | Fable-5 Coding BCQ |
|---|---:|---:|
| MTP desactivado | 101,0-101,8 t/s | 101,0-101,3 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 166,5-168,7 t/s | 158,9-159,2 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,81 GiB residentes en el formato BCQ v3.0 con la tabla PLE en formato comprimido; 20,27 GiB de mmap en host si se usa la tabla PLE Q8_0 opcional.
- GPU objetivo: AMD BC-250 con 16 GB de VRAM, vía Vulkan. No se documenta compatibilidad con GPU NVIDIA ni con ROCm.
- Caben en GPU de consumo: sí, en una BC-250 de 16 GB; no hay datos sobre otras GPU de consumo.
- Opciones de despliegue: exclusivamente PreonStar (`p36`), desde el commit `4882b3d` en adelante para la cabeza agrupada y `9c7d94e` en adelante para PLE Q8_0. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato BCQ no es GGUF.
- Contexto seguro en BC-250 de 16 GB: ~128K con `Q8`/`Q4` y ~180K con `Q4`/`Q4` y MTP desactivado.
- Latencia y throughput: 101,0-101,3 tokens por segundo con MTP desactivado y 158,9-159,2 tokens por segundo con MTP activado, medidos con contexto de 2K y 128 tokens generados.
- Proyector de visión opcional: 338 MiB en `q6r` (un 42 % menos que los 586 MiB del GGUF y aproximadamente el doble de rápido en codificación de imagen) o 444 MiB en `q8r`.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Contexto | Licencia | Runtime | KL eval6 |
|---|---|---|---|---|---|---|
| Fable-5 Coding BCQ (este pack) | BCQ v3.0 | ~35B totales, ~3B activos | ~128K-180K seguros en 16 GB | Apache 2.0 | PreonStar (`p36`) | 0,0462 |
| Swift-Qwen4-35B-A3B-BCQ | BCQ | ~35B totales, ~3B activos | no disponible | no disponible | PreonStar (`p36`) | 0,0576 |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | BCQ | ~35B totales, ~3B activos | no disponible | no disponible | PreonStar (`p36`) | 0,0671 |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF (base) | GGUF (Q8_0 a IQ2_XXS) | ~35B totales, ~3B activos | no disponible | no disponible en la información disponible | llama.cpp y derivados | no disponible |

Los tres packs BCQ comparten receta de cuantización y runtime, por lo que la comparación de KL es homogénea; el pack Fable-5 Coding obtiene el mejor valor de los tres. Frente al GGUF del que deriva, la ventaja es el tamaño residente y la velocidad en BC-250, a cambio de perder compatibilidad con el ecosistema GGUF.

## Limitaciones y advertencias

- El formato BCQ v3.0 solo funciona en PreonStar (`p36`) y requiere una compilación mínima concreta (`4882b3d` para la cabeza agrupada y `9c7d94e` para PLE Q8_0); no hay soporte en llama.cpp, vLLM, Ollama ni TGI.
- La evaluación eval6 se ejecutó en el evaluador de Torch antes de agrupar la cabeza en cubos, y no se repitió sobre el runtime `p36`; la cabeza agrupada tampoco se volvió a puntuar en eval6.
- No se ejecutó una comprobación de KL multilingüe específica sobre este pack; la cobertura multilingüe se hereda de que `lm_head` y `embed_tokens` son idénticos a los del modelo base.
- La velocidad con MTP es algo menor que en Swift BCQ (158,9-159,2 frente a 166,5-168,7 t/s) porque la cabeza borradora es la del modelo base y el cuerpo ajustado acepta sus tokens con algo menos de frecuencia.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; son inherentes a un modelo de ~35B con 3B activos y a un fine-tune de código.
- La licencia Apache 2.0 del pack no necesariamente cubre los términos del modelo base ni del fine-tune intermedio; conviene revisar la licencia de Qwen4-35B-A3B y del repositorio `banyohavlusu23` antes de uso comercial.
- El repositorio ocupa 47,4 GB y el runtime `p36` exige Vulkan; no hay datos de funcionamiento en GPU NVIDIA.
- Los archivos `ple/*` son idénticos byte a byte entre releases del mismo modelo, por lo que mezclar versiones de distintas releases puede provocar inconsistencias si no se verifica la correspondencia.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ)
- [Modelo base en Hugging Face](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Runtime PreonStar (p36)](https://github.com/Trecto34/PreonStar)
- [Swift-Qwen4-35B-A3B-BCQ](https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ)
