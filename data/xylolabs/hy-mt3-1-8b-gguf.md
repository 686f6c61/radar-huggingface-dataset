# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción automática Hy-MT3-1.8B desarrollado por Tencent, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. Se trata de un modelo especializado en traducción multilingüe con 1.791.080.448 parámetros (aproximadamente 1.8B) que cubre más de 100 idiomas, incluyendo pares poco habituales como jemer, birmano, tibetano, cingalés o gaélico escocés.

El modelo resuelve el problema de la traducción automática neuronal en entornos con recursos limitados: al estar cuantizado en GGUF, puede ejecutarse en hardware de consumo sin necesidad de GPUs de datacenter, manteniendo una calidad de traducción medida mediante chrF++ sobre segmentos de WMT24++. La versión Q8_0 ocupa 1.91 GB y la Q4_K_M 1.13 GB, lo que lo hace desplegable en portátiles y sistemas embebidos.

Su relevancia actual radica en la combinación de cobertura lingüística amplia (más de 100 idiomas), licencia Apache 2.0 permisiva para uso comercial y un conjunto de cuantizaciones con métricas de degradación publicadas (KL divergence contra BF16 y chrF++ por cuantización), lo que permite elegir el equilibrio entre tamaño y calidad con datos concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-1.8B); detalles internos no disponibles |
| Parámetros totales | 1.791.080.448 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (configuración recomendada en llama-server) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | más de 100 (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, entre otros; ver lista completa en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base tencent/Hy-MT3-1.8B más allá de que se trata de un transformer con 1.791.080.448 parámetros y pipeline de traducción. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de esta publicación es el proceso de cuantización: Xylolabs aplica Full-Hessian Block-OBS combinado con Intra-Block GPTQ en dos pasadas, junto con una importance matrix (`Hy-MT3-1.8B.imatrix`) para guiar la cuantización. Se publican métricas de divergencia KL contra BF16 sobre WikiText-2, chat y texto reservado, además de chrF++ sobre 200 segmentos de WMT24++ por dirección, lo que permite evaluar la degradación de cada nivel de cuantización. El token EOS es 120020 (end-of-turn) y se recomienda llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.

## Capacidades

- Traducción automática multilingüe entre más de 100 idiomas, incluyendo pares de baja资源 como jemer, birmano, tibetano, cingalés, gaélico escocés o yidis.
- Traducción bidireccional con instrucciones en lenguaje natural ("Translate the following text into Korean...").
- Generación de texto conversacional (tag `conversational` en Hugging Face).
- Soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Ejecución en CPU, CUDA y Metal mediante llama.cpp.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede integrarse en scripts que traduzcan ficheros Markdown o recursos de localización entre idiomas, usando la cuantización Q4_K_M (1.13 GB) para ejecutarse en servidores sin GPU dedicada.
- Localización de aplicaciones móviles: con Q3_K_M (0.95 GB) cabe en dispositivos de gama media o en servidores modestos, permitiendo traducir cadenas de recursos a decenas de idiomas con una sola instancia.
- Atención al cliente multilingüe: traducir mensajes entrantes de usuarios en idiomas poco cubiertos (tailandés, urdu, suajili) a un idioma pivot para su procesamiento, con contexto de 8192 tokens para conversaciones multi-turno.
- Traducción de contenido editorial y prensa: la cuantización Q8_0 (1.91 GB) ofrece la menor divergencia KL (0.001531 en WikiText-2) y chrF++ de 41.80, adecuada para textos donde la fidelidad es prioritaria.
- Subtitulado y transcripción multilingüe: integrado en herramientas de post-procesado que reciben texto ASR y lo traducen a múltiples idiomas de salida en lote.
- Investigación en traducción automática de bajos recursos: permite experimentar con pares lingüísticos poco representados (gaélico, maltés, euskera) sin infraestructura de datacenter, gracias a la licencia Apache 2.0.
- Despliegue en entornos air-gapped: al ser GGUF y ejecutarse con llama.cpp en CPU, puede operar en sistemas sin conexión ni GPUs, útil en administraciones públicas o entornos sanitarios.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (KL contra BF16 y chrF++ sobre WMT24++):

| Cuantización | Tamaño | KL WikiText-2 | KL chat | KL held-out | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1.91 GB | 0.001531 | 0.001249 | 0.001884 | 41.80 |
| Q6_K | 1.47 GB | 0.005641 | 0.004730 | 0.006545 | 41.73 |
| Q5_K_M | 1.30 GB | 0.015369 | 0.012669 | 0.021031 | 41.76 |
| Q4_K_M | 1.13 GB | 0.032111 | 0.031628 | 0.042670 | 41.58 |
| Q4_K_S | 1.08 GB | 0.037508 | 0.036105 | 0.047985 | 41.59 |
| IQ4_XS | 1.03 GB | 0.052421 | 0.045714 | 0.061127 | 41.35 |
| Q3_K_M | 0.95 GB | 0.171603 | 0.149093 | 0.250698 | 40.27 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.0-2.0 GB según cuantización (Q3_K_M 0.95 GB, Q8_0 1.91 GB), más overhead del contexto (8192 tokens) y de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para Q4_K_M o Q8_0; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sobradamente.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM; también en iGPU y CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`) con `--jinja -ngl 99 -c 8192`; compatible con Ollama y otros frontends basados en llama.cpp. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B (este) | 1.79B | 8192 | más de 100 | Apache 2.0 | GGUF |
| NLLB-200-distilled-600M | 600M | 512 | 200 | CC-BY-NC 4.0 | safetensors, GGUF |
| M2M-100 1.2B | 1.2B | 1024 | 100 | MIT | safetensors |
| Opus-MT (varios) | 70-300M | 512 | por par | CC-BY 4.0 | safetensors |

La comparativa con modelos de traducción de tamaño similar es aproximada: no se dispone de benchmarks comunes publicados en la información proporcionada. Hy-MT3-1.8B destaca por combinar licencia Apache 2.0, más de 100 idiomas y cuantizaciones GGUF con métricas de degradación publicadas, frente a NLLB-200 (licencia no comercial) y M2M-100 (contexto más corto).

## Limitaciones y advertencias

- Es un modelo especializado en traducción: no está diseñado para razonamiento general, código o matemáticas, y su uso fuera de tareas de traducción puede dar resultados pobres.
- Riesgo de alucinación y de omisión de contenido en textos largos o con jerga muy específica; se recomienda validación humana en dominios críticos (legal, médico).
- La cuantización Q3_K_M muestra una degradación notable (KL 0.171603 en WikiText-2, chrF++ 40.27); no se recomienda para producción sensible.
- El contexto de 8192 tokens limita la traducción de documentos largos en una sola pasada; requiere segmentación.
- No se documentan sesgos específicos ni evaluación de robustez por idioma; la calidad puede variar significativamente entre pares lingüísticos, especialmente en los de bajos recursos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE y la atribución correspondiente.
- Requiere llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior; versiones anteriores pueden no manejar correctamente la plantilla de chat.

## Enlaces

- [Hugging Face: Xylolabs/Hy-MT3-1.8B-GGUF](https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF)
- [Modelo base: tencent/Hy-MT3-1.8B](https://huggingface.co/tencent/Hy-MT3-1.8B)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md (comparativa completa)](https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/blob/main/BENCHMARKS.md)
