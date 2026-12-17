# Trecto/Qwen4-35B-A3B-Unbound-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo Qwen4-35B-A3B-Unbound de nokeep, un fine-tune sin censura del Qwen4-35B-A3B original. El modelo base es una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica su denominación. La cuantización BCQ está diseñada específicamente para la GPU AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), un formato propietario que no es compatible con GGUF ni con runtimes estándar.

El paquete ocupa 46,6 GB en el repositorio, con pesos residentes en GPU de 11,80 GiB (expertos enrutados a 2,670 bpw, trunk a 7,05 bpw y cabeza bucketed de 308,6 MiB), una tabla PLE n-gram de 10,13 GiB en host-mmap y una cabeza MTP opcional de 259,7 MiB para decodificación especulativa. El modelo soporta ocho idiomas (inglés, chino, portugués, español, japonés, coreano, ruso y árabe) y se distribuye bajo licencia Apache 2.0, aunque con las condiciones de atribución de nokeep.

Su relevancia radica en que demuestra que un modelo MoE de 35B puede ejecutarse en hardware de consumo con memoria unificada limitada mediante cuantización extrema por capas y decodificación especulativa, manteniendo una fidelidad alta respecto al maestro BF16 (KL de 0,0513 y 93,87 % de top-1 en tokens de asistente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4, con 40 capas y 256 expertos enrutados |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); denominación comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (según denominación A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible (la model card menciona pruebas a 2K de contexto, pero no especifica el máximo) |
| Tipos de cuantizacion | BCQ v3.0: expertos enrutados 2,670 bpw, trunk 7,05 bpw, cabeza bucketed (58.969 filas q8r, 189.351 filas nf4b), tabla PLE q4 (opcional q8_0), MTP head cuantizada |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 (con términos de atribución de nokeep) |
| Formato de pesos | BCQ v3.0 (no GGUF); safetensors por capa (`experts_00..39.safetensors`) + `bcq.json` |
| Tamano del repo | 46,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Unbound es un fine-tune sin censura de Qwen4-35B-A3B realizado por nokeep. La arquitectura es un transformer MoE con 40 capas y 256 expertos enrutados, con proyecciones de atención q/k/v/o, proyecciones de entrada/salida GatedDeltaNet y un experto compartido. Según el diff de tensores respecto al Qwen4-35B-A3B original, Unbound modificó los 256 expertos enrutados (diferencias relativas máximas de 0,7 % en gate_up y 3,8 % en down), las proyecciones de atención y GatedDeltaNet (≤ 3,9 %), el `lm_head` (22,5 %, correspondiente a la corrección multilingüe de nokeep) y la cabeza MTP (hasta 34 %). Los `embed_tokens`, routers y tablas PLE n-gram permanecen idénticos.

La cuantización BCQ se generó con la misma receta que Trecto/Qwen4-35B-A3B-BCQ v3.0, pero regenerando todas las calibraciones y referencias de maestro a partir de los pesos BF16 de Unbound. El proceso incluye cuantización de expertos a 2,670 bpw, trunk a 7,05 bpw y una cabeza bucketed que mantiene 58.969 filas calientes en q8r (21.446 filas con el 99,5 % de la masa de eval6 más 37.523 filas para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas) y 189.351 filas frías en nf4b. La decodificación especulativa se apoya en una cabeza MTP (Multi-Token Prediction) cuantizada de 259,7 MiB, reentrenada por Unbound junto con el cuerpo del modelo.

## Capacidades

- Generación de texto en ocho idiomas (inglés, chino, portugués, español, japonés, coreano, ruso y árabe).
- Razonamiento y matemáticas: la model card reporta evaluación en dominio `math` con PPL de 1,808 en BCQ frente a 1,804 en BF16.
- Generación de código y tareas agénticas: dominio `agentic_code` evaluado con PPL de 2,367 en BCQ frente a 2,375 en BF16.
- Tool calling y function calling: dominio `tools` evaluado con PPL de 1,438 en BCQ frente a 1,425 en BF16, con top-1 de 97,44 % y top-5 de 99,98 %.
- Conversación multi-turno: dominio `chat` evaluado con PPL de 3,179 en BCQ frente a 3,165 en BF16.
- Decodificación especulativa mediante cabeza MTP opcional, con ganancia de velocidad de aproximadamente 1,5x (96,5-96,8 t/s sin MTP frente a 146,5-148,4 t/s con MTP en BC-250).
- Modo sin censura: el modelo sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.
- Capacidades multilingües con corrección específica en `lm_head` (22,5 % de diferencia respecto al base).

## Casos de uso

- Inferencia local en GPU AMD BC-250: el formato BCQ está diseñado específicamente para esta GPU con 15,34 GiB de memoria unificada, permitiendo ejecutar un MoE de 35B con pesos residentes de 11,80 GiB y tabla PLE en host-mmap de 10,13 GiB. Es el caso de uso principal y único soportado oficialmente.
- Evaluación de cuantización extrema en MoE: investigadores pueden usar este paquete para estudiar el impacto de cuantizar expertos a 2,670 bpw y la cabeza a q8r/nf4b, con métricas de KL y top-1 frente al maestro BF16 publicadas por dominio.
- Experimentación con decodificación especulativa: la cabeza MTP cuantizada permite medir el equilibrio entre velocidad (146,5-148,4 t/s con MTP) y fidelidad en un entorno de memoria limitada.
- Desarrollo de pipelines de tool calling en entornos aislados: el dominio `tools` mantiene un top-1 de 97,44 % y top-5 de 99,98 %, adecuado para prototipos de agentes que no requieran exposición a usuarios finales.
- Investigación sobre modelos sin censura: el modelo base Unbound elimina las capas de rechazo del Qwen4-35B-A3B, útil para estudiar comportamientos en dominios restringidos siempre que se añada moderación propia.
- Benchmarking de runtimes alternativos: al no ser GGUF, este paquete sirve para validar el runtime PreonStar (p36) y comparar su rendimiento frente a otras rutas de despliegue en hardware AMD.
- Pruebas de multilingüismo en entornos con recursos limitados: el modelo cubre ocho idiomas y la cabeza bucketed preserva el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas, aunque con pérdidas mayores en chino y coreano.

## Benchmarks y rendimiento

Calidad (eval6, tokens de turno de asistente, maestro BF16 de Unbound, top-4096):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,425 | 1,438 | 0,0200 | 97,44 % | 99,98 % |
| agentic_code | 10.013 | 2,375 | 2,367 | 0,0400 | 93,75 % | 99,71 % |
| math | 14.916 | 1,804 | 1,808 | 0,0470 | 95,66 % | 99,89 % |
| chat | 17.080 | 3,165 | 3,179 | 0,0714 | 91,25 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,279 | 2,285 | 0,0513 | 93,87 % | 99,84 % |

Como referencia, la misma receta sobre el Qwen4-35B-A3B base mide 0,0671 de KL y 92,79 % de top-1 frente a su propio maestro, por lo que Unbound se mantiene más cerca de su maestro que el base.

Cabeza bucketed (KL frente al mismo paquete con cabeza q8r completa, p36, Wikipedia held-out):

| pt | es | zh | ja | ru | ar | ko | all |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0019 | 0,0016 | 0,0049 | 0,0025 | 0,0023 | 0,0017 | 0,0078 | 0,0032 (top-1 98,87 %) |

Velocidad en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar 2dd0e50, 2026-12-11, 3 repeticiones intercaladas):

| Decode | Qwen4-35B-A3B-BCQ v3.0 | Unbound BCQ |
|---|---:|---:|
| MTP off | 96,4-96,8 t/s | 96,5-96,8 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 153,3-155,3 t/s | 146,5-148,4 t/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,80 GiB de pesos residentes en GPU más 10,13 GiB de tabla PLE n-gram en host-mmap (q4) y 259,7 MiB opcionales de cabeza MTP. El total en GPU es de aproximadamente 12,1 GiB; el total con tabla PLE asciende a unos 22,2 GiB repartidos entre GPU y host.
- GPU recomendada: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), único hardware soportado oficialmente por el formato BCQ.
- No cabe en GPUs consumer convencionales (NVIDIA RTX 4090, etc.) porque el formato BCQ solo se ejecuta en PreonStar (p36) y está ligado a la arquitectura BC-250.
- Opciones de despliegue: exclusivamente PreonStar (p36), commit 4882b3d o posterior (tag bcq-v3.0). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 96,5-96,8 t/s en decodificación sin MTP y 146,5-148,4 t/s con MTP activado (contexto 2K, 128 tokens, BC-250).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-BCQ | 20,48B totales (35B-A3B nominal) | No disponible | KL 0,0513, top-1 93,87 % frente a maestro BF16; 96,5-148,4 t/s en BC-250 | Apache 2.0 | Hugging Face, solo PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ v3.0 | 35B-A3B | No disponible | KL 0,0671, top-1 92,79 % frente a su maestro; 96,4-155,3 t/s en BC-250 | Apache 2.0 | Hugging Face, solo PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B-A3B | No disponible | BF16 de referencia (PPL 2,279 en eval6) | Apache 2.0 (con atribución nokeep) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | Base sin fine-tune | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- El formato BCQ no es GGUF y solo se ejecuta en PreonStar (p36) commit 4882b3d o posterior. Binarios anteriores rechazan la cabeza bucketed al cargar.
- La cabeza bucketed pierde más calidad en chino y coreano (KL 0,0049 y 0,0078 respectivamente) que en el resto de idiomas. Un corte multilingüe del 99,9 % requeriría unas 26K filas adicionales en 8 bits (unos 26 MiB más) y reconstruir la cabeza con `gguf-tools/bcq_pack_head_bucket.py` y un `--extra-hot` mayor.
- La evaluación eval6 se realizó con el evaluador de Torch sin cuantización de KV en runtime; la ejecución en p36 no se realizó para este paquete (en los paquetes base y ThinkingCap se sitúa dentro de ±6 % de la cifra de Torch).
- La longitud máxima de contexto no está especificada en la información disponible; las pruebas de velocidad se hicieron a 2K de contexto.
- El repositorio ocupa 46,6 GB, muy por encima de los 11,80 GiB de pesos residentes en GPU, debido a los archivos safetensors por capa y artefactos auxiliares.
- Licencia Apache 2.0 con términos de atribución de nokeep aplicables a este build; el `NOTICE` de nokeep está incluido.
- El rendimiento con MTP activado es un 5 % inferior al del paquete base (146,5-148,4 t/s frente a 153,3-155,3 t/s), porque Unbound reentrenó la cabeza MTP junto con el cuerpo.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Paquete BCQ base: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- nokeep.ai: https://nokeep.ai
