# RedHatAI/GLM-5.4-DFlash2

## Resumen

GLM-5.4-DFlash2 es un modelo borrador (draft model) para decodificación especulativa del modelo objetivo zai-org/GLM-5.4, publicado por RedHatAI (Red Hat AI). Su función no es generar respuestas finales, sino proponer secuencias de tokens que el modelo objetivo verifica en bloque, acelerando la inferencia sin cambiar la distribución de salida. Fue entrenado con la librería Speculators del proyecto vLLM.

El checkpoint ocupa 3,8 GB y contiene 1.921.442.432 parámetros en pesos safetensors, un tamaño coherente con un modelo auxiliar diseñado para ejecutarse junto al objetivo en la misma infraestructura. Su relevancia inmediata es práctica: en las evaluaciones del autor, con 7 tokens especulativos y verificación en bloque, la longitud de aceptación agrupada es de 4,853 tokens por borrador, lo que se traduce en aceleración significativa en tareas de razonamiento, código y matemáticas.

Es un artefacto especializado para despliegues con vLLM, no un modelo de propósito general: requiere GLM-5.4 como modelo objetivo y configuración de speculate decoding en el servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft) para decodificación especulativa sobre GLM-5.4; arquitectura interna no disponible |
| Parámetros totales | 1.921.442.432 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el contexto lo determina el modelo objetivo GLM-5.4) |
| Tipos de cuantización | No disponible en el checkpoint; el servidor de evaluación usa target MXFP8 y KV cache NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors con custom_code |

## Arquitectura y entrenamiento

DFlash2 es un modelo borrador que se emplea en decodificación especulativa: genera hasta 7 tokens candidatos por paso, muestreados de forma probabilística entre sus 16 candidatos principales a la temperatura de la petición, y los pasa con sus probabilidades al verificador del modelo objetivo. La verificación se realiza en bloque, siguiendo el método de Sun et al. (2024), con backend de atención FLASH_ATTN. El training se llevó a cabo con la librería Speculators del proyecto vLLM, según indica la model card.

No se han publicado detalles sobre la arquitectura interna del borrador (capas, atención, tamaño de embeddings), la composición del dataset de entrenamiento, el número de tokens vistos ni si se usaron técnicas como RLHF o DPO. La información disponible se limita al procedimiento de evaluación y a los resultados de aceptación.

## Capacidades

- Decodificación especulativa para GLM-5.4: propone hasta 7 tokens por borrador con verificación en bloque.
- Muestreo probabilístico de borradores: muestrea entre los 16 candidatos principales a la temperatura de la petición y transmite las probabilidades al verificador.
- Aceleración de tareas de razonamiento matemático, generación de código, RAG, multilingüe y escritura, con tasas de aceptación medidas en cada caso.
- Integración con vLLM mediante custom_code y configuración de speculative decoding.
- No es un modelo de chat ni de propósito general: no genera respuestas finales por sí mismo.

## Casos de uso

- **Aceleración de inferencia en producción con GLM-5.4**: desplegar el modelo objetivo con `method: dflash` y `num_speculative_tokens: 7` en vLLM para reducir la latencia por token generado. La longitud de aceptación agrupada de 4,853 tokens por borrador indica un factor de aceleración sustancial frente a decodificación autoregresiva pura.
- **Razonamiento matemático en lote**: en GSM8K la aceptación alcanza 6,407 y en MATH-500 5,736, por lo que resulta adecuado para pipelines de resolución de problemas matemáticos con generaciones de 1.024 a 2.048 tokens.
- **Generación de código asistida**: HumanEval (6,054) y SPEED-Bench coding (5,522) muestran alta aceptación en código, útil para autocompletado y agentes de programación con GLM-5.4 como base.
- **Agentes de software (SWE-bench Pro)**: la aceptación desciende a 3,679 en tareas largas y complejas, pero sigue siendo positiva; sirve para reducir latencia en agentes multi-paso que editan repositorios.
- **Sistemas RAG**: SPEED-Bench RAG arroja 4,854 con entradas de hasta 2.048 tokens de salida, adecuado para generación aumentada con recuperación donde se prioriza el tiempo de respuesta.
- **Servicios multilingües y de escritura**: SPEED-Bench multilingual (4,997) y writing (3,461) permiten acelerar asistentes de redacción y atención al cliente con el modelo objetivo, siempre que se verifiquen los tokens generados.
- **Evaluación y benchmarking de vLLM**: el checkpoint permite reproducir los ajustes de Speculators y medir aceptación con `vllm-bench` en distintos dominios antes de adoptar el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (no es un modelo generativo final). La model card publica métricas de aceptación de la decodificación especulativa: longitud de aceptación (1 + tokens aceptados / borradores, incluyendo el token bonus) y tasa de aceptación en las posiciones 1 a 7.

| Benchmark | Prompts | Max tokens | Longitud de aceptación | Tasa de aceptación, posiciones 1-7 |
|---|---:|---:|---:|---|
| GSM8K | 1.319 | 1.024 | 6,407 | 0,94 0,88 0,82 0,77 0,72 0,67 0,61 |
| HumanEval | 164 | 1.024 | 6,054 | 0,92 0,85 0,78 0,71 0,65 0,60 0,55 |
| MATH-500 | 500 | 2.048 | 5,736 | 0,90 0,81 0,73 0,66 0,60 0,55 0,50 |
| SPEED-Bench coding | 61 | 2.048 | 5,522 | 0,89 0,80 0,71 0,63 0,56 0,50 0,44 |
| MBPP | 256 | 1.024 | 5,347 | 0,89 0,79 0,69 0,60 0,53 0,46 0,40 |
| SPEED-Bench low entropy (entradas de 10K tokens) | 302 | 1.536 | 5,015 | 0,86 0,74 0,63 0,54 0,47 0,41 0,36 |
| SPEED-Bench multilingual | 47 | 2.048 | 4,997 | 0,87 0,73 0,63 0,54 0,47 0,41 0,35 |
| SPEED-Bench RAG | 55 | 2.048 | 4,854 | 0,86 0,74 0,62 0,52 0,43 0,37 0,31 |
| MT-Bench | 80 | 1.024 | 3,873 | 0,79 0,60 0,46 0,35 0,28 0,22 0,17 |
| SPEED-Bench QA | 80 | 2.048 | 3,814 | 0,79 0,61 0,46 0,35 0,26 0,20 0,14 |
| AIME 2026 | 30 | 4.096 | 3,693 | 0,75 0,57 0,43 0,33 0,26 0,20 0,16 |
| SWE-bench Pro | 128 | 2.048 | 3,679 | 0,76 0,57 0,43 0,33 0,25 0,19 0,15 |
| SPEED-Bench writing | 76 | 2.048 | 3,461 | 0,75 0,55 0,39 0,29 0,21 0,15 0,11 |
| Agrupado (Pooled) | — | — | 4,853 | 0,85 0,71 0,60 0,52 0,45 0,39 0,34 |

Ajustes de evaluación: servidor vLLM (build de GLM-5.4 `611e602b`), objetivo en MXFP8 con DP4 + EP sobre 4 GPU GB300, caché KV NVFP4, prefix caching desactivado, configuración `{"method":"dflash","num_speculative_tokens":7,"attention_backend":"FLASH_ATTN","kv_cache_dtype":"auto","draft_sample_method":"probabilistic","rejection_sample_method":"block"}`, cliente `vllm-bench` con temperature 1.0, top_p 0.95 y reasoning effort `max`.

## Requisitos de hardware

- El checkpoint pesa 3,8 GB en safetensors (1.921.442.432 parámetros), por lo que la carga del borrador es ligera comparada con el modelo objetivo; no se especifica VRAM mínima adicional en la documentación.
- La evaluación de referencia se hizo sobre 4 GPU NVIDIA GB300 con el objetivo GLM-5.4 en MXFP8 y caché KV NVFP4; no se indican requisitos para configuraciones con menos GPUs.
- No hay datos sobre si cabe en GPU de consumo (RTX 4090, etc.); el cuello de botella de memoria lo marca el modelo objetivo GLM-5.4, no el borrador.
- Despliegue recomendado en vLLM con speculative decoding, usando la configuración `dflash` con `num_speculative_tokens: 7`, backend de atención FLASH_ATTN y rechazo en bloque.
- No se publican medidas directas de latencia ni throughput (tokens/s) en la información disponible; como indicador indirecto, la longitud de aceptación agrupada de 4,853 tokens por borrador frente a 1 en decodificación clásica.

## Comparativa con modelos similares

No hay datos publicados de otros modelos borrador (DFlash, EAGLE, Medusa, etc.) para GLM-5.4 en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como orientación cualitativa:

| Aspecto | GLM-5.4-DFlash2 | DFlash (versión anterior) | Otros métodos (EAGLE, Medusa) |
|---|---|---|---|
| Propósito | Borrador especulativo para GLM-5.4 | Borrador especulativo para GLM-5.4 | Borradores especulativos específicos por modelo |
| Tamaño | 1,92 mil millones de parámetros, 3,8 GB | No disponible | No disponible |
| Longitud de aceptación agrupada | 4,853 con 7 tokens especulativos | No disponible | No disponible |
| Integración | vLLM + Speculators, verificación en bloque | No disponible | Varia por framework |
| Licencia | other | No disponible | No disponible |

## Limitaciones y advertencias

- No genera respuestas finales: debe usarse siempre junto a zai-org/GLM-5.4 como modelo objetivo; sin él, el checkpoint no tiene utilidad práctica.
- La licencia es `other`; no se detallan los términos de uso comercial en la información disponible. Hay que consultar el archivo de licencia del repositorio antes de producción.
- Las métricas publicadas son de aceptación de la decodificación especulativa, no de calidad de respuesta; no se puede inferir la precisión del modelo objetivo a partir de estas cifras.
- La aceptación cae significativamente en tareas creativas o de baja entropía: writing (3,461), QA (3,814) y MT-Bench (3,873), lo que limita la aceleración en esos dominios.
- El rendimiento depende de la temperatura y del reasoning effort del cliente: los datos se obtuvieron con temperature 1.0, top_p 0.95 y effort `max`; con otras configuraciones la aceptación puede variar.
- Las evaluaciones se hicieron en una configuración muy específica (4 GB300, MXFP8, NVFP4 KV, prefix caching off); la reproducibilidad en otros entornos no está garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la ficha está recién creada (2026-12-24): no hay evidencia comunitaria de uso en producción.
- No se detallan sesgos ni riesgos de alucinación por parte del borrador, pero al ser un componente de decodificación especulativa, la responsabilidad de calidad recae en la verificación del modelo objetivo.

## Enlaces

- [Hugging Face: RedHatAI/GLM-5.4-DFlash2](https://huggingface.co/RedHatAI/GLM-5.4-DFlash2)
- [Modelo base: zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)
- [Biblioteca Speculators de vLLM](https://github.com/vllm-project/speculators)
- [Repositorio vLLM](https://github.com/vllm-project/vllm)
- [Método de verificación en bloque: Sun et al., 2024](https://arxiv.org/abs/2402.14126) (referencia citada en la model card)
