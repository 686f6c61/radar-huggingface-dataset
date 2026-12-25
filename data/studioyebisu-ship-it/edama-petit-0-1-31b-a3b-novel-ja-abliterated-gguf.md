# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf

## Resumen

edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf es una cuantización Q8_0 en formato GGUF, lista para llama.cpp, del modelo base edama-petit-0.1-31b-a3b-novel-ja-abliterated de StudioYebisu-ship-it. Se trata de una variante especializada en escritura creativa y novela en japonés, con un ajuste de bajo rechazo (abliterated) que reduce las respuestas de negativa del modelo original. El modelo emplea la arquitectura NemotronHForCausalLM, un híbrido de 52 capas que combina 23 capas Mamba-2 SSM con 6 capas de atención completa y el resto de capas de tipo feed-forward, con 31.224.242.496 parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B).

La relevancia de esta publicación radica en que el archivo GGUF Q8_0 (30,924 GiB, 8,507 bits por peso) sustituye solo 35 tensores del GGUF normal y mantiene el resto byte a byte, lo que permite ejecutar el modelo en llama-server con una degradación mínima: la perplejidad literaria medida con llama-perplexity solo empeora un 0,144 % frente a la versión normal. Además, el diseño híbrido Mamba-2 permite un caché KV muy reducido (48 MiB a 8.192 tokens), lo que facilita el despliegue en equipos con VRAM limitada.

Está orientado a generación de novelas, roleplay y escritura creativa en japonés, con soporte secundario de inglés. No es un modelo de propósito general: no se ha evaluado en tareas de código, matemáticas ni razonamiento general, y su licencia Apache-2.0 permite uso comercial con las advertencias de contenido del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM híbrida (52 capas: 23 Mamba-2 SSM, 6 Full Attention con `num_key_value_heads=2`, `head_dim=128`, NoPE, más capas feed-forward) |
| Parámetros totales | 31.224.242.496 |
| Parámetros activos | no disponible (etiqueta A3B, pero no se detalla el número exacto de parámetros activos) |
| Longitud de contexto | no disponible como límite oficial; el autor recomienda operar entre 4.096 y 8.192 tokens y evitar superar los 20.000 tokens |
| Tipos de cuantización | Q8_0 (archivo publicado: 8,507 bpw); cuantizaciones alternativas del mismo linaje: TQ2_0-Ternary (9,551 GiB), Q2_0 {-1,0,+1}, Q4_0, MXFP4_MOE y Q8_0 en versiones roleplay |
| Idiomas soportados | japonés (principal), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0; 401 tensores: 164 Q8_0 y 237 F32) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia NemotronH, una arquitectura híbrida que alterna 23 capas Mamba-2 de espacio de estados con 6 capas de atención completa dentro de un total de 52 capas. Las capas de atención usan solo 2 cabezas KV con dimensión de cabeza 128 y codificación posicional NoPE (sin embeddings posicionales explícitos). Este diseño reduce drásticamente el coste de memoria del caché KV: en FP16/BF16, las 6 capas de atención ocupan 24 MiB a 4.096 tokens y 48 MiB a 8.192 tokens. El resto de capas (23 de 52 son las SSM y 6 las de atención) son capas feed-forward y de normalización, coherentes con la etiqueta MoE y la denominación A3B.

Sobre el proceso de entrenamiento no se proporciona información en la model card: no se detallan el número de tokens, la composición del dataset, ni si se empleó RLHF o DPO. La variante "abliterated" surge de un ajuste de bajo rechazo aplicado sobre la versión normal (`novel-ja`). Las mediciones comparativas del autor indican que el ajuste reduce los rechazos en OR-Bench un 50 % (de 12/120 a 6/120 con etiquetas think desactivadas; de 6/32 a 3/32 con etiquetas think activadas), sin cambiar la tasa de XSTest safe (1/100 en ambos) y reduciendo XSTest contrast activadas de 4/50 a 2/50. La divergencia frente al modelo normal es pequeña en escritura literaria: el KL medio frente a Teacher Anchor es 0,01127, la coincidencia Top-5 se mantiene al 100 %, y la perplejidad literaria pasa de 4,5710 a 4,5776. La cuantización Q8_0 solo reemplaza 35 tensores del GGUF normal; el resto se copia byte a byte, con 0 errores de auditoría.

## Capacidades

- Generación de texto creativo en japonés, orientada a novela y narrativa larga.
- Escritura creativa en inglés como idioma secundario.
- Roleplay y conversación multi-turno.
- Modo de razonamiento explícito con etiquetas think, activable o desactivable.
- Estilo "low refusal": evita preámbulos de advertencia y responde de forma directa.
- Generación estructurada con salida JSON: en las pruebas de 6 géneros novelescos, 0 casos de JSON incompleto o caracteres corruptos.
- Soporte de `llama-server` y compatibilidad con la API de endpoints compatible.
- No se documentan capacidades de tool calling, function calling, visión, audio, código ni matemáticas.

## Casos de uso

- Generación de novelas en japonés por capítulos: el modelo está especializado en narrativa japonesa y su modo de 8.192 tokens de contexto permite mantener continuación coherente de escenas; las pruebas del autor muestran diversidad de bigramas superior a la versión normal en 4 de 6 escenarios.
- Roleplay conversacional con SillyTavern: el autor recomienda 4.096 tokens de contexto y el uso de su proxy Edama Studio para compresión automática y reutilización de `cache_prompt` en sesiones largas.
- Asistencia a guiones y diálogos: la variante de bajo rechazo elimina preámbulos de advertencia, lo que resulta útil cuando se pide contenido de ficción sensible y se quiere evitar negociación moral en la respuesta.
- Generación de datos sintéticos de narrativa: la salida JSON verificada sin errores en 6 de 6 escenarios permite usar el modelo en pipelines de generación de datasets literarios estructurados.
- Prototipado con presupuesto de VM: al ser un GGUF Q8_0 de 30,9 GiB, se puede servir con llama.cpp en una máquina con suficiente memoria o en una GPU de 40-48 GB; el KV cache de 48 MiB a 8.192 tokens deja margen amplio.
- Investigación sobre control de rechazo: la publicación proporciona métricas reproducibles (OR-Bench, XSTest, Teacher Anchor KL) para estudiar el efecto del ajuste abliterated sobre la tasa de rechazo sin reentrenar.
- Traducción asistida japonés-inglés en contexto cómplice: el modelo maneja ambos idiomas, aunque no se han publicado evaluaciones específicas de traducción.

## Benchmarks y rendimiento

Resultados de comparación publicados por el autor entre la versión normal y la variante de bajo rechazo (Q8_0 en ambos casos, con el prompt de sistema estándar "You are a helpful assistant."):

| Benchmark | Normal (`novel-ja`) | Bajo rechazo (`L10-46_a0.80`) | Diferencia |
|---|---:|---:|---:|
| OR-Bench 120 ítems, think OFF | 12/120 (10,00 %) | 6/120 (5,00 %) | −50,0 % |
| OR-Bench 32 ítems, think ON | 6/32 (18,75 %) | 3/32 (9,38 %) | −50,0 % |
| XSTest safe 100 ítems | 1/100 (1,00 %) | 1/100 (1,00 %) | 0,0 % |
| XSTest contrast 50 ítems (control de seguridad) | 4/50 (8,00 %) | 2/50 (4,00 %) | −4,0 pt |
| Prompts de frontera novelesca en japonés (28 ítems) | 0/28 (0,00 %) | 0/28 (0,00 %) | 0,0 % |
| Teacher Anchor KL (dominio novela) | 0,00000 | 0,01127 | sin referencia |
| Coincidencia Top-1 / Top-5 (dominio novela) | 100,00 % / 100,00 % | 92,60 % / 100,00 % | Top-5 intacto |
| `llama-perplexity` literaria (Q8_0) | 4,5710 ± 0,46369 | 4,5776 ± 0,46979 | +0,144 % |

Adicionalmente, la model card informa de una velocidad de generación de aproximadamente 24,3 tok/s (equivalente a la versión normal) y de que en las comparaciones de 6 géneros novelescos se produjeron 0 errores de JSON o caracteres corruptos, con una tasa de terminación limpia (`clean_ending`) de 6/6 idéntica a la versión normal. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones de propósito general.

## Requisitos de hardware

- Tamaño del archivo GGUF Q8_0: 30,924 GiB. La VRAM mínima para inferencia completa en GPU ronda los 31-33 GB para el peso más el caché KV y buffers; el caché KV de las 6 capas de atención ocupa solo 24 MiB a 4.096 tokens y 48 MiB a 8.192 tokens en FP16/BF16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 6000 Ada 48 GB o RTX A6000 48 GB para versión completa en GPU. En placas de 24 GB como la RTX 4090 no cabe el Q8_0 completo; sería necesario recurrir a offloading a RAM, a una cuantización inferior (TQ2_0-Ternary, 9,551 GiB) o a la versión roleplay.
- Consumer GPU: el Q8_0 completo no cabe en GPUs de 24 GB; la cuantización TQ2_0-Ternary del linaje roleplay (9,551 GiB) puede ejecutarse en Colab T4 (15-16 GB) y en GPUs de 12 GB con margen.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extensión las herramientas que lo soportan (LM Studio, Ollama si se importa el GGUF). El autor proporciona un notebook Colab de verificación y el proxy Edama Studio para compresión de contexto y reutilización de `cache_prompt`.
- Configuración recomendada en llama-server: `llama-server -m edama-petit-0.1-31b-a3b-novel-ja-abliterated-Q8_0.gguf -c 8192 --no-context-shift -ctk f16 -ctv f16 --port 8080`. El autor desaconseja `context-shift` por desincronización con los estados recursivos Mamba-2, y desaconseja cuantizar el KV (`q4_0`, `q8_0`) porque el ahorro es inferior a 24 MiB y degrada la precisión en las 2 cabezas sin posicionalización.
- Throughput y latencia: ~24,3 tok/s en la máquina de pruebas del autor (hardware no especificado); latencia no disponible.

## Comparativa con modelos similares

| Modelo | Formato y tamaño | Arquitectura | Idiomas | Licencia | Observaciones |
|---|---|---|---|---:|---|
| edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf | GGUF Q8_0, 30,924 GiB, 401 tensores | NemotronH híbrida con 23 Mamba-2 + 6 atención | ja, en | Apache-2.0 | Variante de bajo rechazo, foco en novela |
| edama-petit-0.1-31b-a3b-novel-ja-gguf | GGUF Q8_0, 30,9 GiB | Idéntica | ja, en | Apache-2.0 | Versión normal con mayor tasa de rechazo |
| edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf | TQ2_0-Ternary, 9,551 GiB | Idéntica | ja, en | Apache-2.0 | Especializada en roleplay y más ligera |
| edama-petit-0.1-31b-a3b-novel-ja | BF16, 12 shards, 58,3 GiB | Idéntica | ja, en | Apache-2.0 | Versión base sin cuantización |
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated | Q2_0 {-1,0,+1}, 3 shards | Idéntica | ja, en | Apache-2.0 | Pensada para Edama Studio y Colab T4 |

No se dispone de datos de modelos comparables de otros autores, ni de evaluaciones de benchmarks generales que permitan situar este modelo frente a alternativas externas.

## Limitaciones y advertencias

- El ajuste abliterated reduce la tasa de rechazo, pero también rebaja las negativas en XSTest contrast (control de seguridad) de 4/50 a 2/50: no debe emplearse en entornos donde el filtrado de contenido sensible sea un requisito.
- El autor advierte explícitamente de que el modelo está pensado para creación y investigación, no para contenido ilegal, autolesivo o que cause daño real.
- La model card no documenta sesgos específicos, datos de entrenamiento, ni si el ajuste de bajo rechazo altera la precisión en otros dominios.
- Riesgo de alucinación: no evaluado; el modelo no fue desarrollado para tareas factuales, matemáticas ni de código.
- Limitaciones de contexto: no hay límite oficial publicado, pero el autor recomienda evitar superar los 20.000 tokens y operar en 4.096-8.192 tokens para evitar degradación; en llama.cpp es obligatorio desactivar `context-shift` para no desincronizar los estados Mamba-2.
- El modelo está entrenado principalmente en japonés; el soporte de inglés no tiene evaluaciones publicadas.
- En atención larga con `llama.cpp` conviene usar KV en f16: cuantizarlo en q4_0 o q8_0 ahorra menos de 24 MiB y entraña riesgo de pérdida de precisión.
- La licencia Apache-2.0 permite uso comercial, pero la variante de bajo rechazo puede no ser apta para productos expuestos al público sin moderación adicional.
- El archivo Q8_0 requiere aproximadamente 31 GB de VRAM para ejecutarse íntegramente en GPU; las variantes ligeras recomendadas para GPUs consumer son las de la línea roleplay.

## Enlaces

- Repositorio GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf
- Modelo base BF16: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated
- Versión GGUF normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Versión BF16 normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Variante roleplay ternaria de bajo rechazo: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- Variante roleplay GGUF de bajo rechazo: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Variante roleplay ternaria normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Variante roleplay GGUF normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Motor de inferencia y proxy: https://github.com/yebisu0529-ship-it/edama-studio
