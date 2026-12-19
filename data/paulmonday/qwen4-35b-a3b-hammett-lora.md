# paulmonday/Qwen4-35B-A3B-Hammett-LoRA

## Resumen

Qwen4-35B-A3B-Hammett-LoRA es un adaptador LoRA de estilo literario entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario paulmonday en Hugging Face bajo licencia Apache 2.0 y su propósito es generar pasajes breves de ficción (250-450 palabras) imitando la prosa del escritor estadounidense Dashiell Hammett, autor de novela negra como *El halcón maltés*.

El adaptador no está pensado para usarse de forma autónoma: el propio autor advierte de que tiene buen oído para el estilo pero mal criterio narrativo, por lo que pierde la coherencia de la trama. Se integra como paso 2 de un proceso de tres fases en el que un modelo general fuerte (Claude, GPT, Gemini, etc.) planifica el argumento antes y edita el texto después. Según las pruebas del autor, el 84 % de las palabras del texto final provienen de los borradores del adaptador.

Es relevante como ejemplo de especialización estilística mediante LoRA sobre un modelo MoE grande, y por documentar un flujo de trabajo híbrido (modelo fuerte + adaptador especializado) con instrucciones concretas de despliegue en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre modelo base MoE Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base (adaptador LoRA: rango 32; `in_proj_qkv` almacenado como rango 96) |
| Parametros activos | 3B (A3B) en el modelo base |
| Longitud de contexto | 8192 tokens en la configuración de referencia (`--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible (el autor indica que las versiones cuantizadas no se han probado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repositorio de 2,3 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura MoE con expertos compartidos y una tabla de n-gramas (engram) de aproximadamente 41 GB que, en la configuración recomendada, se mantiene en RAM convencional mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`. El LoRA cubre también los expertos compartidos y la capa de salida, lo que obliga a usar las banderas `--enable-moe-shared-loras` y `--enable-lora-embedding-modules` en vLLM. El campo `in_proj_qkv` aparece con rango 96 porque almacena tres adaptadores de rango 32 combinados, tal como exige vLLM.

El entrenamiento empleó 1.279 pasajes extraídos de 3 novelas y 28 relatos de Dashiell Hammett procedentes de Standard Ebooks (*Red Harvest*, *The Dain Curse*, *The Maltese Falcon* y relatos como *Arson Plus*, *The Big Knock-Over* o *$106,000 Blood Money*). Un LLM generó un brief estructurado para cada pasaje y el adaptador aprendió a escribir el pasaje a partir del brief; se reservaron 40 pasajes para validación. Hiperparámetros: LoRA de rango 32, una época, tasa de aprendizaje 1,9e-4, tamaño de lote 16, entrenado en la plataforma Tinker. No se probó la integración con PEFT/transformers, SGLang, llama.cpp ni la fusión del adaptador en el modelo base.

## Capacidades

- Generación de texto creativo en inglés con estilo de prosa negra de Dashiell Hammett (frases cortas, primera persona, diálogo seco).
- Generación de pasajes de 250 a 450 palabras a partir de un brief estructurado de cinco etiquetas (`Setting`, `Characters`, `Narration`, `Context`, `Events`).
- Transferencia de estilo literario sobre contenido nuevo definido por el brief.
- Funciona con decodificación a temperatura 0,7 y con las etiquetas think desactivadas en el prompt de entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de ficción negra por capítulos: el adaptador redacta escenas individuales a partir de briefs detallados elaborados por un LLM fuerte, manteniendo un estilo coherente a lo largo de una novela o relato largo.
- Escritura asistida con flujo editorial en tres fases: el pipeline `pipeline.py` automatiza planificación (paso 1), borrador (paso 2, este adaptador) y refinado (paso 3), de modo que un equipo editorial puede revisar los archivos intermedios entre fases.
- Prototipado de estilo para guiones o audiolibros: permite obtener rápidamente borradores con voz narrativa homogénea antes de una reescritura profesional.
- Generación de diálogos y descripciones de época (San Francisco de los años 20, agencias de detectives): útil para ambientación en videojuegos narrativos o proyectos transmedia.
- Investigación sobre transferencia de estilo con LoRA: el repositorio documenta dataset, hiperparámetros y métrica de solapamiento de palabras (84 % de palabras compartidas en tramos de cuatro), lo que facilita reproducir el experimento.
- Evaluación de pipelines híbridos modelo fuerte + adaptador especializado: sirve como caso de estudio de cómo delegar la coherencia estructural al modelo general y el registro estilístico al adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo del autor es que el 84 % de las palabras del texto final de sus historias de prueba proceden de los borradores del adaptador, medido como tramos compartidos de cuatro palabras.

## Requisitos de hardware

- VRAM estimada en la configuración de referencia: aproximadamente 87 GB en una GPU de 96 GB (RTX PRO 6000), con la tabla de n-gramas del modelo base (unos 41 GB) en RAM convencional.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la única probada por el autor; por tamaño encajarían también A100/H100 de 80 GB solo si se reduce el uso de memoria, algo no verificado.
- No cabe en GPU de consumo (RTX 4090 de 24 GB u otras) según los datos disponibles; las versiones cuantizadas no se han probado.
- Despliegue: vLLM nightly (`0.36.0rc1.dev304+g11fe12931`) con transformers 5.27.1; vLLM 0.35.0 no soporta el modelo base. Se requieren `--trust-remote-code`, `--enable-lora`, `--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras` y `--enable-lora-embedding-modules`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Hammett-LoRA | 35B totales / 3B activos (base) + LoRA rango 32 | 8192 tokens (config. de referencia) | Apache 2.0 | Adaptador de estilo; requiere modelo base y pipeline de tres fases |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Modelo generalista; sin especialización estilística |
| Adaptadores LoRA de estilo literario en Hugging Face | Variable | Variable | Variable | No disponible una comparación concreta con datos publicados |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del adaptador frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El adaptador no debe usarse solo: pierde la coherencia de la trama y no inventa argumentos consistentes; requiere briefs detallados con cinco a siete eventos concretos.
- Solo admite el formato de brief de cinco etiquetas en el orden indicado; desviarse de él degrada la salida.
- Entrenado únicamente en inglés y sobre el corpus de Hammett; el estilo puede resultar repetitivo o demasiado marcado fuera de ese registro.
- Riesgo de alucinación narrativa: el autor documenta que el modelo pierde el control de qué sabe cada personaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y el uso de `--trust-remote-code`, que ejecuta código Python del repositorio base.
- No probado con PEFT/transformers, SGLang, llama.cpp, cuantización ni fusión en el modelo base; el despliegue en producción está limitado a la configuración vLLM documentada.
- Requiere hardware de gama alta (96 GB de VRAM en la configuración probada) y vLLM nightly, lo que añade riesgo de inestabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Hammett-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de vLLM nightly: https://wheels.vllm.ai/nightly/cu132
- Standard Ebooks (fuente del corpus): https://standardebooks.org
