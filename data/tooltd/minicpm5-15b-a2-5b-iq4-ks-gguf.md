# tooltd/MiniCPM5-15B-A2.5B-IQ4-KS-GGUF

## Resumen
MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB, con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token. La ficha que nos ocupa, sin embargo, no es el modelo original sino una cuantización GGUF del mismo: `tooltd/MiniCPM5-15B-A2.5B-IQ4-KS-GGUF`, publicada por el usuario tooltd el 8 de diciembre de 2026 bajo licencia Apache 2.0. Esta cuantización emplea el tipo `IQ4_KS` generado con `ik_llama.cpp` y una importance matrix, y está diseñada específicamente para inferencia en CPU sin GPU.

El interés de esta ficha radica en que documenta con un nivel de detalle poco habitual las métricas reales de rendimiento en CPU: throughput de prefill y generación, escalado con hilos, perplejidad y consumo de memoria, medidos sobre un Intel Core i7-11700B (Tiger Lake, 8C/16T) con 30 GB de DDR4. El archivo pesa 8,19 GB y ocupa 4,35 bits por peso, lo que permite ejecutar un MoE de 15B parámetros en hardware de consumo sin acelerador gráfico.

La relevancia práctica es doble: por un lado, demuestra que un modelo de 15B con 2,5B activos puede correr a ~22 tok/s de generación en CPU; por otro, advierte de que el tipo `IQ4_KS` es exclusivo de `ik_llama.cpp` y no carga en `llama.cpp` mainline, lo que condiciona por completo el stack de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), `general.architecture = minicpm5_moe` |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B (A2.5B) |
| Longitud de contexto | 524.288 tokens de entrenamiento (`n_ctx_train`); verificado en uso hasta 31.835 tokens |
| Tipos de cuantizacion | IQ4_KS (publicada); el autor menciona una variante IQ4_KS + Q8_0 en tensores sensibles no publicada |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8,19 GB en disco, 4,35 bits/peso) |

Desglose de tensores del archivo publicado:

| Tipo | Tensores | Tamano | Proporcion |
|---|---:|---:|---:|
| IQ4_KS | 222 | 7,74 GB | 94,5% |
| Q6_K (`output.weight`) | 1 | 219 MB | 2,7% |
| Q5_K (`attn_output`) | 28 | 162 MB | 2,0% |
| Q8_0 (`attn_k` / `attn_v`) | 56 | 30 MB | 0,4% |
| F32 (normas, sesgos) | 111 | 36 MB | 0,4% |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura MoE identificada en los metadatos GGUF como `minicpm5_moe`. Cada token activa aproximadamente 2,5B de los 15B parámetros totales, lo que explica el perfil de rendimiento observado: el prefill escala casi linealmente con el número de hilos porque implica una multiplicación matricial grande sobre los 15B parámetros, mientras que la generación satura pronto al estar limitada por ancho de banda de memoria, ya que solo se leen los 2,5B parámetros activos por token. El modelo soporta una ventana de contexto de entrenamiento de 524.288 tokens según los metadatos (`n_ctx_train = 524288`), aunque en la práctica la cuantización se ha validado hasta ~32K tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta cuantización no los detalla y no se ha proporcionado la del modelo base. La innovación técnica destacable de esta ficha no está en el modelo sino en el proceso de cuantización: el autor documenta que `ik_llama.cpp` no puede leer una importance matrix en formato GGUF (mainline almacena tensores `<tensor>.in_sum2` + `<tensor>.counts`), por lo que convierte la imatrix a un flujo little-endian crudo (`int32 n_entries` seguido de nombre, `ncall`, `nval` y `float32[nval]`) aplicando `value[i] = in_sum2[i] / counts[j]` con `ncall = 0` para evitar una doble división. El resultado son 332 entradas. La cuantización se realizó en 8,6 minutos con 14 hilos.

## Capacidades
- Generación de texto conversacional en inglés y chino, con pipeline `text-generation` y tag `conversational`.
- Razonamiento y respuesta sobre documentos largos: se verificó que un prompt de 31.835 tokens no se truncó (`truncated=false`, `n_past=31930`) y que el modelo respondió correctamente sobre contenido al inicio del documento.
- Ejecución en CPU sin GPU: los kernels IQK de `ik_llama.cpp` con AVX-512 VNNI aceleran sustancialmente el prompt processing frente a `llama.cpp` mainline.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere integración con servidores tipo `llama-server`.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Chat interactivo en CPU sin GPU: con contexto de 8K, el modelo tarda 62 s en un prefill completo y genera a ~22,4 tok/s, un ritmo viable para conversación multi-turno en un equipo de sobremesa con AVX-512 VNNI.
- Lectura y resumen de documentos largos en modo batch: la ventana verificada de ~32K tokens permite ingerir informes extensos; a 31.835 tokens el prefill tarda 672 s y la generación baja a 10,4 tok/s, aceptable para procesos offline.
- Procesamiento por lotes nocturno: al no requerir GPU, se puede encolar la generación de resúmenes, clasificaciones o extracciones sobre corpus en inglés o chino en un servidor sin acelerador.
- Despliegue en entornos con restricciones de hardware: estaciones de trabajo o servidores de gama media con 16 GB de RAM o más (el pico de RSS a 32K es de ~10,0 GB) pueden servir el modelo mediante `llama-server`.
- Prototipado y evaluación de modelos MoE: útil para investigadores que quieran medir el comportamiento de un MoE de 15B/2,5B activos antes de invertir en infraestructura GPU.
- Aplicaciones de privacidad estricta: al ejecutarse localmente y en CPU, los datos no salen del equipo, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Rendimiento medido en CPU (Intel Core i7-11700B, 8C/16T, 30 GB DDR4, `-t 8`, `-np 1`, sin offload GPU, caché KV en F16):

| Test | tok/s |
|---|---:|
| pp512 | 282,8 ± 1,1 |
| pp2048 | 224,8 ± 4,8 |
| pp4096 | 186,9 ± 1,5 |
| tg32 (generación) | 22,5 ± 0,01 |

Escalado del prefill con la longitud de contexto:

| Contexto (tokens) | pp tok/s | Tiempo de prefill | Generación tok/s |
|---:|---:|---:|---:|
| 512 | 284 | 1,8 s | 22,5 |
| 4.096 | 189 | 22 s | — |
| 8.192 | 132 | 62 s | — |
| 11.264 | 112 | 101 s | — |
| 16.384 | 86 | 191 s | — |
| 25.000 | 59 | 425 s | 11,5 |
| 31.835 | 48 | 672 s | 10,4 |

Escalado con hilos:

| `-t` | pp512 | pp4096 | tg64 |
|---:|---:|---:|---:|
| 5 | 206,9 | 137,5 | 21,62 |
| 6 | 233,0 | 155,7 | 22,24 |
| 7 | 258,0 | 172,1 | 22,50 |
| 8 | 282,8 | 186,9 | 22,57 |

Perplejidad en `wikitext-2-raw` (test split, `-c 2048`, 20 chunks, menor es mejor):

| Cuantización | PPL |
|---|---:|
| IQ4_KS (este archivo) | 8,7743 ± 0,164 |
| IQ4_KS + Q8_0 en tensores sensibles | 8,4482 ± 0,156 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM: no aplica, el modelo está pensado para CPU. El pico de RSS a 32K de contexto es de ~10,0 GB (7,7 GB de modelo + 896 MiB de caché KV + 0,26 GB de buffer de cómputo).
- RAM: se recomienda un mínimo de 12-16 GB para contexto de 8K y al menos 16 GB para aprovechar 32K.
- GPU: no necesaria. No se documenta offload parcial; el autor ejecutó todo en CPU.
- CPU recomendada: con soporte AVX-512 VNNI y VBMI (el autor usó Tiger Lake). El banner de compilación debe mostrar `AVX512 = 1 | AVX512_VBMI = 1 | AVX512_VNNI = 1 | AVX512_BF16 = 0`; se verificaron 26.073 instrucciones `vpdpbusd` con `objdump`.
- Despliegue: exclusivamente `ik_llama.cpp` (fork de ikawrakow). No carga en `llama.cpp` mainline, por lo que tampoco es compatible con Ollama ni con vLLM en su configuración estándar. Se usa `llama-server` o `llama-cli` del fork.
- Throughput: ~22,5 tok/s de generación y 282,8 tok/s de prefill a 512 tokens en el hardware de referencia; el prefill cae a 48 tok/s a 31.835 tokens.
- Ajuste de hilos: usar `-t 8`; el prefill escala casi linealmente (cada hilo añade ~25 tok/s, ~99% de eficiencia de 5 a 8) pero la generación satura pronto por estar limitada por ancho de banda.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Notas |
|---|---|---:|---:|---|---|---|
| MiniCPM5-15B-A2.5B IQ4_KS (esta ficha) | 15B | 2,5B | 524.288 (entrenamiento) | IQ4_KS, 8,19 GB | Apache 2.0 | Solo `ik_llama.cpp`, optimizado para CPU AVX-512 |
| MiniCPM5-15B-A2.5B GGUF (bartowski) | 15B | 2,5B | 524.288 (entrenamiento) | BF16 + cuantizaciones mainline | Apache 2.0 | Compatible con `llama.cpp` mainline; el BF16 pesa 30,0 GB |
| MiniCPM5-15B-A2.5B (openbmb, original) | 15B | 2,5B | 524.288 (entrenamiento) | safetensors (BF16) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias
- Incompatibilidad de formato: `IQ4_KS` es un tipo exclusivo de `ik_llama.cpp`; el archivo no carga en `llama.cpp` mainline, Ollama ni otras herramientas que dependan de los tipos GGUF estándar.
- Idiomas limitados: solo inglés y chino según los metadatos; el autor probó un prompt en vietnamita, pero no se documenta calidad en otros idiomas.
- Prefill lento en contextos largos: a 32K tokens el prefill tarda más de 11 minutos; el propio autor recomienda 8K como punto óptimo para chat interactivo y reservar 32K para lectura offline.
- Pérdida de calidad por cuantización: la PPL de IQ4_KS es 8,7743 frente a 8,4482 de la variante con tensores sensibles en Q8_0 (3,7% mejor), que no se publicó por ser un 12% más lenta en generación.
- Dependencia de hardware: el rendimiento documentado depende de AVX-512 VNNI y VBMI; en CPUs sin estas extensiones el throughput será sustancialmente menor y no se han publicado mediciones.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización de un modelo base sin model card detallada, no se dispone de evaluación de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `openbmb/MiniCPM5-15B-A2.5B` antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de calidad.

## Enlaces
- Repositorio Hugging Face de esta cuantización: https://huggingface.co/tooltd/MiniCPM5-15B-A2.5B-IQ4-KS-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Cuantizaciones mainline de referencia: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Fork `ik_llama.cpp`: https://github.com/ikawrakow/ik_llama.cpp
