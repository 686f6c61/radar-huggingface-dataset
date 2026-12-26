# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción Hy-MT3-30B-A3B, desarrollado originalmente por Tencent y redistribuido por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 30.064.725.888 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B del identificador.

El modelo está especializado en traducción automática multilingüe y cubre más de 90 idiomas, con especial énfasis en lenguas asiáticas (chino, japonés, coreano, tailandés, vietnamita, hindi, etc.) y europeas. Su relevancia actual radica en que ofrece una alternativa de traducción de alta calidad ejecutable localmente mediante llama.cpp, con cuantizaciones que van desde Q2_K (12,10 GB) hasta Q8_0 (29,50 GB), lo que permite desplegarlo en hardware de consumo con las variantes más comprimidas.

La ficha se centra en la distribución cuantizada de Xylolabs, que incluye un archivo imatrix (240,99 MB) para mejorar la precisión de las cuantizaciones y publica métricas de degradación (KL divergence y chrF++) por cada nivel de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) |
| Parámetros totales | 30.064.725.888 |
| Parámetros activos | ~3B (según nomenclatura A3B; no se detalla en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Más de 90 (zh, en, es, fr, de, it, pt, ja, ko, ar, hi, ru, vi, th, tr, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy-MT3-30B-A3B, una arquitectura MoE con 30.064.725.888 parámetros totales y aproximadamente 3.000 millones activos por token. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La versión de Xylolabs es una cuantización GGUF optimizada para llama.cpp, con un archivo imatrix (240,99 MB) que actúa como sidecar para mejorar la fidelidad de las cuantizaciones de baja precisión. El repositorio incluye métricas de degradación por cuantización (WikiText-2 KL, Chat KL, Held-out KL y chrF++), lo que permite evaluar el compromiso entre tamaño y precisión. Se recomienda llama.cpp en la revisión `5a09582d80600fb5b0a8966e870061bddc8a3732` o superior, y el token EOS de fin de turno es 120025.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, con especial cobertura de lenguas asiáticas y europeas.
- Generación de texto conversacional (el tag `conversational` está presente en los metadatos).
- Soporte de plantilla Jinja (`--jinja`) para chat y formato de conversación.
- Compatible con endpoints (tag `endpoints_compatible`).
- Ejecución en CUDA, Metal y CPU mediante llama.cpp.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede invocarse desde llama-completion con `--temp 0` para obtener traducciones deterministas de ficheros Markdown o cadenas de recursos, integrándose en scripts de build para generar versiones localizadas.
- Atención al cliente multilingüe en local: con la cuantización Q4_K_M (18,98 GB) puede desplegarse en un servidor con GPU de 24 GB y gestionar traducciones en tiempo real de conversaciones en más de 90 idiomas sin depender de APIs externas.
- Localización de contenido para mercados asiáticos: su cobertura de idiomas como tailandés, vietnamita, hindi, urdu, birmano o jemer lo hace adecuado para traducir catálogos de producto y textos de marketing a lenguas con menos recursos.
- Traducción de subtítulos y transcripciones: el modo conversacional y la plantilla Jinja permiten procesar segmentos de texto en lote con llama-server, manteniendo coherencia entre turnos.
- Procesamiento de datos multilingües para entrenamiento: puede usarse para normalizar o traducir datasets de investigación a un idioma común antes de entrenar otros modelos.
- Despliegue en entornos sin conexión: al ejecutarse con llama.cpp en CPU o Metal, es viable en estaciones de trabajo sin GPU dedicada usando cuantizaciones Q2_K (12,10 GB) o Q3_K_M (15,33 GB), útil en entornos sanitarios, militares o industriales con requisitos de soberanía de datos.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y chrF++ por cuantización, lo que permite a investigadores seleccionar el nivel de compresión adecuado para su presupuesto de hardware.

## Benchmarks y rendimiento

La model card publica métricas de degradación por cuantización (KL divergence y chrF++):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,50 GB | 0,042717 | 0,030018 | 0,066924 | 43,83 |
| Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| Q4_K_M | 18,98 GB | 0,064053 | 0,044697 | 0,105201 | 43,81 |
| Q4_K_S | 17,25 GB | 0,074510 | 0,045868 | 0,111486 | 43,77 |
| IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, etc.) en la información disponible. Las métricas chrF++ se mantienen estables (43,3-44,0) hasta Q3_K_M, con caída apreciable en Q2_K (43,33), mientras que la KL divergence crece notablemente por debajo de Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,10 GB (Q2_K) y 29,50 GB (Q8_0) solo para pesos; hay que añadir el overhead de contexto KV y buffers de llama.cpp.
- GPU recomendadas: A100 40/80 GB, H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M, Q4_K_S e IQ4_XS; RTX 3090 (24 GB) para las mismas cuantizaciones.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) caben Q3_K_M e IQ4_XS con contexto reducido; en GPUs de 12 GB solo Q2_K.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), con soporte CUDA, Metal y CPU; el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-GGUF (Xylolabs) | 30B totales / ~3B activos (MoE) | No disponible | Traducción multilingüe (90+ idiomas) | Apache 2.0 | GGUF en HF |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / ~3B activos (MoE) | No disponible | Traducción multilingüe | Apache 2.0 | Pesos originales en HF |
| Otros modelos de traducción GGUF | No disponible | No disponible | Traducción | Variable | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de traducción multilingüe, es probable que herede sesgos de los corpus de entrenamiento del modelo base.
- Riesgo de alucinación: no cuantificado; en tareas de traducción el riesgo se manifiesta como omisiones, adiciones o traducciones inventadas, especialmente en cuantizaciones bajas (Q2_K muestra KL de 0,30 en WikiText-2).
- Limitaciones de contexto: la longitud de contexto no está documentada; el ejemplo de la model card usa `-c 8192`, pero no confirma el máximo soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `LICENSE.txt` del repositorio por posibles atribuciones adicionales.
- Caveats para producción: la cuantización Q2_K degrada notablemente la fidelidad (KL 0,30); para producción se recomienda Q4_K_M o superior. El token EOS es 120025 y requiere llama.cpp en la revisión indicada o superior. El repositorio ocupa 157,4 GB en total por incluir todas las cuantizaciones, pero solo es necesario descargar el fichero elegido.
- El modelo está diseñado para traducción; su uso como modelo conversacional general no está validado en la información disponible.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
