# UnstableLlama/Glistening-Citrus-31B-exl3-3.00bpw

## Resumen

Glistening-Citrus-31B-exl3-3.00bpw es una cuantizacion de 3 bits por peso (3.00 bpw) del modelo Glistening-Citrus-31B de Vortex5, generada por UnstableLlama mediante la herramienta exllamav3 y el pipeline automatizado ezexl3. El modelo base pertenece a la familia gemma4 segun las etiquetas del repositorio y cuenta con 31.000 millones de parametros nominales en su version original; la cuantizacion reduce el peso en disco a 14,12 GiB frente a los 58,25 GiB del checkpoint en bf16.

El interes de esta publicacion radica en que permite ejecutar un modelo de 31B en GPUs de consumo con VRAM limitada (por ejemplo, tarjetas de 16-24 GB) manteniendo un formato optimizado para inferencia de alto rendimiento con exllamav3. El repositorio incluye graficas de divergencia KL y perplejidad frente a bits por peso, lo que facilita evaluar la perdida de calidad introducida por la cuantizacion.

Se trata de un modelo recien publicado (diciembre de 2026), con cero descargas y cero likes en el momento de redactar esta ficha, y sin model card tecnica detallada mas alla de la informacion de cuantizacion. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gemma4, segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 31.000 millones (nominales del modelo base); 7.582.281.964 parametros en los tensores del checkpoint cuantizado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3.00 bits por peso (variantes publicadas: 2.50, 3.00, 3.50, 5.00 y 6.00 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de exllamav3) |

## Arquitectura y entrenamiento

El modelo base Glistening-Citrus-31B esta etiquetado como perteneciente a la familia gemma4, lo que sugiere una arquitectura transformer decoder-only con los componentes habituales de dicha familia (atencion multi-cabeza con RoPE, normalizacion RMSNorm y capas MLP con activaciones tipo gated). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre el proceso de entrenamiento del modelo base: no hay datos publicados en la informacion disponible sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la cuantizacion EXL3, un esquema de cuantizacion de pesos desarrollado por turboderp para el motor exllamav3. EXL3 utiliza cuantizacion vectorial con codebooks entrenados por capa, lo que permite alcanzar regimenes de 2,5 a 3 bits por peso con perdida de calidad menor que la cuantizacion escalar tradicional. El repositorio incluye graficas de divergencia KL media, perplejidad y distribucion de KL por token frente a bits por peso, generadas automaticamente por ezexl3, que permiten comparar la fidelidad de cada nivel de cuantizacion respecto al modelo en bf16.

## Capacidades

- Generacion de texto autoregresiva en el formato estandar de modelos de lenguaje.
- Razonamiento y generacion de codigo: capacidades esperables de un modelo de 31B de la familia gemma4, aunque no hay evaluaciones publicadas en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en GPUs de consumo: con 14,12 GiB de pesos en disco, el modelo puede cargarse en tarjetas de 16 GB (por ejemplo, RTX 4080 o RTX 4060 Ti de 16 GB) o de 24 GB (RTX 4090) dejando margen para la cache KV, lo que permite ejecutar un modelo de 31B en hardware de escritorio.
- Servidores de bajo coste con multiples usuarios: el formato EXL3 de exllamav3 esta disenado para alto throughput, por lo que puede servir peticiones concurrentes en una unica GPU de gama profesional (A5000, L40S) con un consumo de VRAM reducido.
- Evaluacion comparativa de cuantizaciones: las graficas de KL y perplejidad incluidas permiten a investigadores decidir entre las variantes de 2,50, 3,00, 3,50, 5,00 y 6,00 bpw segun su presupuesto de VRAM y tolerancia a la perdida de calidad.
- Prototipado de aplicaciones de generacion de texto en entornos con VRAM limitada: al reducir el peso a una cuarta parte del checkpoint bf16, es viable iterar sobre prompts y pipelines sin necesidad de GPUs de datacenter.
- Fine-tuning ligero o adaptacion mediante LoRA sobre el modelo cuantizado: exllamav3 soporta carga de adaptadores sobre pesos EXL3, lo que permite ajustar el modelo a dominios concretos sin desplegar el checkpoint completo en bf16.
- Despliegue en entornos de investigacion con restricciones de memoria: para experimentos de interpretabilidad o evaluacion de sesgos donde el presupuesto de VRAM es el cuello de botella, esta variante de 3 bpw ofrece un compromiso razonable frente al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye graficas de divergencia KL y perplejidad frente a bits por peso (archivos qb_kld.png, qb_ppl.png, qb_kld_hist.png y qb_kld_hist_combined.png), pero no se proporcionan los valores numericos concretos ni evaluaciones en tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,12 GiB solo para los pesos en formato EXL3 a 3.00 bpw; hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto (no disponible) y del numero de secuencias concurrentes.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para uso individual; A5000, L40S o A100 para servicio concurrente.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con margen limitado para contexto; en tarjetas de 12 GB no cabe con comodidad.
- Opciones de despliegue: exclusivamente exllamav3 (el formato EXL3 no es compatible con llama.cpp, Ollama, vLLM ni TGI en el momento de la publicacion). El modelo requiere el motor exllamav3 de turboderp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-3.00bpw | 31B (nominales) | no disponible | EXL3 3.00 bpw (14,12 GiB) | Apache 2.0 | exllamav3 |
| Glistening-Citrus-31B (bf16) | 31B (nominales) | no disponible | bf16 (58,25 GiB) | Apache 2.0 | transformers, vLLM, etc. |
| Glistening-Citrus-31B-exl3-2.50bpw | 31B (nominales) | no disponible | EXL3 2.50 bpw (12,42 GiB) | Apache 2.0 | exllamav3 |
| Glistening-Citrus-31B-exl3-5.00bpw | 31B (nominales) | no disponible | EXL3 5.00 bpw (20,94 GiB) | Apache 2.0 | exllamav3 |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria (por ejemplo, otros modelos de 30-32B cuantizados en GGUF o AWQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3.00 bpw introduce perdida de calidad respecto al modelo en bf16; el grado exacto de degradacion no se cuantifica numericamente en la informacion disponible, solo mediante graficas.
- El formato EXL3 solo es compatible con el motor exllamav3, lo que limita las opciones de despliegue y excluye ecosistemas como llama.cpp, Ollama o vLLM.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en idiomas distintos del ingles, ya que la model card no detalla idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo base de terceros conviene verificar que el modelo base Vortex5/Glistening-Citrus-31B mantiene la misma licencia y no impone restricciones adicionales.
- El modelo tiene cero descargas y cero likes en el momento de la publicacion, por lo que no existe validacion comunitaria de su calidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar el consumo de VRAM para cache KV en produccion.
- El repositorio ocupa 50,1 GB en total (incluye todas las revisiones y graficas), aunque la revision de 3.00 bpw concreta pesa 14,12 GiB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.00bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Motor exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta ezexl3: https://github.com/UnstableLlama/ezexl3
- Variante 2.50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Variante 3.50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Variante 5.00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- Variante 6.00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
