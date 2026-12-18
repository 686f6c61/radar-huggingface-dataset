# SajayR/gnani-evon-v3.3-30B-A3B-3bit-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF de 3 bits del modelo `gnani/gnani-evon-v3.3-30B-A3B`, un modelo de lenguaje de arquitectura híbrida MoE y Mamba orientado a texto y con soporte para inglés y diez idiomas índicos. El trabajo lo firma el usuario SajayR sobre el modelo base publicado por gnani, y su aportación principal es resolver un cuello de botella de cuantización: las dimensiones internas del modelo (2688, 1856 y 3712) no son múltiplos de 256, lo que obliga a `llama-quantize` a caer a cuantizaciones de 4 bits y deja el tamaño mínimo stock en torno a 16,88 GiB.

Mediante un padding exacto del flujo residual hasta 2816 con reescalado RMSNorm (`alpha = sqrt(2816/2688)`), el autor consigue cuantizaciones reales de 3 bits (`IQ3_XS` e `IQ3_XXS`) que pesan 14,24 GiB y 13,19 GiB respectivamente, caben en GPUs de 16 GB y cargan en `llama.cpp` estándar sin parches ni runtime bifurcado. El modelo base tiene 36.461.894.592 parámetros totales según los metadatos del Hub, y esta variante se distribuye bajo licencia Apache-2.0 con los ficheros de licencia originales de NVIDIA incluidos.

Es relevante ahora porque demuestra una técnica reproducible de padding exacto aplicable a cualquier modelo cuyas dimensiones no encajen en los bloques de cuantización de `llama.cpp`, y porque permite ejecutar un modelo de 30B con mezcla de expertos y contexto largo en hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE + Mamba (etiquetas del Hub: `moe`, `mamba`, `nemotron`) |
| Parametros totales | 36.461.894.592 (36,46B) según metadatos del Hub; el nombre del modelo indica 30B-A3B |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecución (`-c 32768`); máximo nativo no disponible |
| Tipos de cuantizacion | GGUF 3 bits: `IQ3_XS` (14,24 GiB, recomendado) e `IQ3_XXS` (13,19 GiB, más margen de contexto); imatrix incluida |
| Idiomas soportados | Inglés (en) e índicos: hindi (hi), bengalí (bn), telugu (te), tamil (ta), maratí (mr), guyaratí (gu), canarés (kn), malabar (ml), panyabí (pa) y oriya (or) |
| Licencia | Apache-2.0 (incluye `LICENSE`, `LICENSE-NVIDIA` y `NOTICE` del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina módulos de mezcla de expertos (MoE) con capas de estado espacial de tipo Mamba, según las etiquetas `moe`, `mamba` y `nemotron` del repositorio. Las dimensiones internas declaradas para el flujo residual son 2688, 1856 y 3712, anchos que no son múltiplos de 256 y que impiden a `llama.cpp` aplicar cuantizaciones de 2 y 3 bits sobre el modelo original sin degradar a Q4_0 o IQ4_NL.

La innovación técnica de esta variante no está en el entrenamiento, sino en el proceso de cuantización: se rellena (pad) el flujo residual hasta 2816 aplicando un reescalado exacto de RMSNorm con factor `alpha = sqrt(2816/2688)`, lo que permite cuantizar a 3 bits reales sin modificar el runtime. La cuantización usa una imatrix de 144 fragmentos con datos en inglés e índico (hi/ta/bn/te/mr/kn/gu más hinglish). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Soporte multilingüe para inglés y diez idiomas índicos, con imatrix calibrada específicamente en hindi, tamil, bengalí, telugu, maratí, canarés, guyaratí y hinglish.
- Ejecución con plantilla de chat Jinja (`--jinja` en el ejemplo de `llama-cli`), lo que permite usar formatos de conversación estructurados.
- Compatible con endpoints (`endpoints_compatible`), lo que facilita su despliegue tras APIs compatibles con el formato de Hugging Face.
- Capacidad de contexto largo de al menos 32.768 tokens en la configuración de ejemplo.
- No hay información sobre tool calling, function calling, razonamiento multi-paso, modo thinking, visión o audio en la documentación disponible.

## Casos de uso

- Atención al cliente multilingüe en la India: el modelo cubre inglés y diez idiomas índicos con una imatrix calibrada en esos idiomas, por lo que puede gestionar conversaciones multi-turno con usuarios que alternen entre inglés e hindi, tamil o bengalí en un mismo hilo.
- Despliegue en GPUs de consumo de 16 GB: las cuantizaciones `IQ3_XS` (14,24 GiB) e `IQ3_XXS` (13,19 GiB) caben en tarjetas como la RTX 4080 o RTX 4090 de 16/24 GB, permitiendo servir un modelo de 36B con mezcla de expertos en estaciones de trabajo locales sin clúster.
- Procesamiento de documentos largos en contexto de 32K: con la ventana de contexto del ejemplo (`-c 32768`) se pueden resumir o extraer información de contratos, informes o artículos extensos en una sola pasada.
- Integración en pipelines de `llama.cpp` existentes: al cargar sin parches en `llama.cpp` estándar, se puede sustituir directamente un modelo GGUF de 4 bits por estas variantes de 3 bits para ahorrar entre 2,6 y 3,7 GiB de VRAM sin cambiar el runtime.
- Aplicaciones de bajo presupuesto de memoria en servidores con múltiples instancias: el ahorro de tamaño frente al piso stock de Q4_0 (16,88 GiB) permite ejecutar más instancias concurrentes o dejar más memoria libre para caché KV en contextos largos.
- Prototipado e investigación sobre cuantización: el repositorio incluye la metodología y las comprobaciones de paridad en `nemotron-exact-pad`, útil para investigadores que quieran replicar el padding exacto en otros modelos con dimensiones no alineadas a 256.
- Asistentes conversacionales en idiomas índicos con requisitos de soberanía de datos: al ejecutarse localmente con licencia Apache-2.0, se puede desplegar en infraestructura propia sin enviar datos a terceros.

## Benchmarks y rendimiento

Los datos de la model card comparan las cuantizaciones frente al modelo sin pad en BF16, con KLD medida sobre `wikitext-2` y Wikipedia en hi/ta/bn/te, y velocidad de generación (`tg128`) en una H100:

| Fichero / Referencia | Tamano | PPL EN (KLD) | PPL Indic (KLD) | H100 `tg128` |
|---|---:|---:|---:|---:|
| `unpadded-BF16` (ref) | 59,17 GiB | 5,93 (0,000) | 7,61 (0,000) | 232 tok/s |
| `unpadded-Q4_0` (piso stock) | 16,88 GiB | 6,22 (0,063) | 8,25 (0,096) | 376 tok/s |
| `padded-IQ3_XS` (recomendado) | 14,24 GiB | 6,34 (0,071) | 8,39 (0,123) | 307 tok/s |
| `padded-IQ3_XXS` (más margen de contexto) | 13,19 GiB | 6,54 (0,103) | 8,75 (0,175) | 326 tok/s |

El autor indica que descartó las cuantizaciones de 2 bits (`IQ2_M`, `IQ2_S`, `IQ2_XXS`) porque la KLD en índico se dispara más de 3 veces por debajo de 3 bits y aparecen bucles de repetición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,24 GiB para `IQ3_XS` y 13,19 GiB para `IQ3_XXS` en pesos; hay que sumar la caché KV para el contexto elegido (32K en el ejemplo).
- GPU recomendadas: H100 para el rendimiento medido (307-326 tok/s en `tg128`); cualquier GPU con 16 GB o más de VRAM para inferencia local.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (por ejemplo RTX 4080, RTX 4090, RTX A4000 de 16 GB), siempre que se deje margen para la caché KV.
- Opciones de despliegue: `llama.cpp` estándar sin parches (`llama-cli -hf SajayR/gnani-evon-v3.3-30B-A3B-3bit-GGUF:IQ3_XS -ngl 99 -c 32768 --jinja`), Ollama (`ollama run hf.co/SajayR/gnani-evon-v3.3-30B-A3B-3bit-GGUF:IQ3_XS`) y cualquier runtime compatible con GGUF y endpoints de Hugging Face.
- Latencia y throughput: 307 tok/s (`IQ3_XS`) y 326 tok/s (`IQ3_XXS`) en H100 para `tg128`; el modelo sin cuantizar rinde 232 tok/s en la misma prueba. No hay datos de latencia en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gnani-evon-v3.3-30B-A3B` unpadded Q4_0 | 36,46B (metadatos) | No disponible | EN 0,063 / Indic 0,096 | Apache-2.0 | GGUF stock, 16,88 GiB |
| `gnani-evon-v3.3-30B-A3B` padded IQ3_XS (este) | 36,46B (metadatos) | 32.768 en ejemplo | EN 0,071 / Indic 0,123 | Apache-2.0 | GGUF, 14,24 GiB |
| `gnani-evon-v3.3-30B-A3B` padded IQ3_XXS (este) | 36,46B (metadatos) | 32.768 en ejemplo | EN 0,103 / Indic 0,175 | Apache-2.0 | GGUF, 13,19 GiB |
| `gnani-evon-v3.3-30B-A3B` unpadded BF16 | 36,46B (metadatos) | No disponible | Referencia (0,000) | Apache-2.0 | BF16, 59,17 GiB |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño, misma tarea o misma familia MoE/Mamba) en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de 3 bits introducen degradación medible: la KLD en índico sube de 0,096 (Q4_0) a 0,123 (`IQ3_XS`) y 0,175 (`IQ3_XXS`), y la perplejidad en índico pasa de 8,25 a 8,39 y 8,75 respectivamente.
- El padding del flujo residual modifica la arquitectura interna (2688 a 2816 con reescalado RMSNorm); aunque el autor reporta comprobaciones de paridad, conviene validar la salida en tareas sensibles antes de sustituir el modelo sin pad en producción.
- Las cuantizaciones de 2 bits no son viables según el autor: la KLD en índico se dispara más de 3 veces y aparecen bucles de repetición, por lo que no se recomienda bajar de 3 bits.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación, comportamiento fuera de los idiomas listados ni sobre tool calling o agentes.
- Aunque la licencia es Apache-2.0, se incluyen `LICENSE-NVIDIA` y `NOTICE` del modelo base, por lo que conviene revisar los términos de NVIDIA antes de un uso comercial.
- El contexto máximo nativo no está documentado; el ejemplo usa 32.768 tokens, pero no se confirma si es el límite del modelo o solo de la ejecución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SajayR/gnani-evon-v3.3-30B-A3B-3bit-GGUF
- Modelo base: https://huggingface.co/gnani/gnani-evon-v3.3-30B-A3B
- Metodología y comprobaciones de paridad: https://github.com/SajayR/nemotron-exact-pad
