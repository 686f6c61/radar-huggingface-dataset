# Xylolabs/phi-4-GGUF

## Resumen

phi-4-GGUF de Xylolabs es una conversión a formato GGUF y cuantización del modelo base microsoft/phi-4, un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) desarrollado originalmente por Microsoft. Xylolabs se encarga únicamente de la conversión y cuantización de los pesos, no del entrenamiento del modelo original.

El propósito de esta publicación es facilitar la ejecución local de phi-4 en hardware de consumo mediante llama.cpp, con ficheros cuantizados en distintos niveles (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) que reducen el peso desde el BF16 original hasta aproximadamente 8-10,5 GB, manteniendo una alta fidelidad respecto a la referencia BF16 según las métricas de divergencia KL y acuerdo top-1 publicadas por el autor.

Es relevante porque permite desplegar un modelo de razonamiento y generación de texto de gama media-alta en GPUs de 16 GB o en Apple Silicon, con soporte para contexto de hasta 16K tokens en la cuantización Q5_K_M y licencia MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4) |
| Parametros totales | 14.659.507.200 (aproximadamente 14,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 16K tokens en Q5_K_M según el autor; el modelo base phi-4 soporta contextos mayores (no especificado en la información disponible) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat (formato GGUF) |
| Idiomas soportados | Inglés (en) y coreano (ko) según metadatos de la model card |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Esta publicación no incluye información sobre el entrenamiento del modelo: Xylolabs solo ha convertido los pesos de microsoft/phi-4 a GGUF y los ha cuantizado. El modelo base phi-4 es un transformer denso de aproximadamente 14,7 mil millones de parámetros; los detalles sobre arquitectura interna, número de tokens de entrenamiento, composición del dataset y técnicas de alineación (RLHF/DPO) no están disponibles en la información proporcionada y deben consultarse en la model card de microsoft/phi-4.

La innovación técnica de esta publicación concreta reside en el proceso de cuantización: el autor proporciona un fichero imatrix (`phi-4.imatrix`, 10,70 MB) y publica métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out), lo que permite evaluar el compromiso entre tamaño y precisión de cada cuantización. Se recomienda usar llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con la flag `--jinja` para el chat template.

## Capacidades

- Generación de texto conversacional en inglés y coreano (idiomas declarados en los metadatos).
- Razonamiento y resolución de problemas de texto, heredados del modelo base phi-4.
- Generación de código y matemáticas (capacidades del modelo base phi-4; no se detallan métricas en esta publicación).
- Ejecución local con llama.cpp en CUDA, Metal o CPU.
- Compatibilidad con `llama-cli` y `llama-server`, incluyendo endpoints compatibles según los tags del repositorio.
- Soporte de chat template mediante `--jinja`.
- No se menciona soporte de visión, audio, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local: desplegar `llama-server` con `phi-4-Q5_K_M.gguf` para ofrecer un chatbot en inglés o coreano con contexto de hasta 16K tokens, sin depender de APIs externas.
- Generación de texto en estación de trabajo con GPU de 16 GB: usar Q4_K_M (9,059 GB) o IQ4_XS (8,253 GB) para liberar VRAM y mantener capacidad de contexto amplia en tareas de redacción y resumen.
- Procesamiento por lotes en CPU: emplear IQ4_XS-imat (8,187 GB) con llama.cpp en CPU para tareas de clasificación, extracción o resumen donde la latencia no sea crítica.
- Prototipado de aplicaciones de IA en Apple Silicon: ejecutar Q5_K_M en Macs con memoria unificada de 16 GB o más mediante Metal, aprovechando el soporte nativo de llama.cpp.
- Evaluación comparativa de cuantizaciones: usar las métricas KL y top-1 publicadas para seleccionar el nivel de cuantización adecuado según el presupuesto de memoria y la tolerancia a pérdida de precisión.
- Integración en pipelines de generación de código o documentación técnica en inglés, aprovechando las capacidades del modelo base phi-4 y la licencia MIT para uso comercial.
- Investigación sobre cuantización: analizar el impacto de imatrix y de distintos esquemas (K-quants frente a I-quants) en la fidelidad del modelo respecto a BF16.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de las cuantizaciones frente a la referencia BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q5_K_M | 10,500 GB | 0,005030 | 96,270% | 0,003265 | 97,118% |
| Xylolabs Q4_K_M | 9,059 GB | 0,015454 | 94,230% | 0,010314 | 95,324% |
| Xylolabs IQ4_XS | 8,253 GB | 0,017707 | 93,613% | 0,012055 | 94,549% |
| Xylolabs IQ4_XS-imat | 8,187 GB | 0,017889 | 93,598% | 0,012414 | 94,471% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden la fidelidad de la cuantización respecto a BF16, no el rendimiento del modelo en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,2 GB para IQ4_XS-imat, 8,3 GB para IQ4_XS, 9,1 GB para Q4_K_M y 10,5 GB para Q5_K_M, más overhead de contexto KV.
- GPU recomendadas: el autor indica que cabe en GPUs de 16 GB o más y en Apple Silicon Macs con hasta 16K de contexto usando Q5_K_M (10,5 GB). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o superiores (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) y en Macs con memoria unificada de 16 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en CUDA, Metal o CPU, con el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/phi-4-GGUF | 14,7B (denso) | Hasta 16K en Q5_K_M | MIT | GGUF | Cuantizaciones Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat |
| microsoft/phi-4 | 14,7B (denso) | No disponible en esta ficha | MIT | Safetensors (BF16) | Modelo base original |
| Otras cuantizaciones GGUF de phi-4 | 14,7B (denso) | Depende del fichero | MIT (heredada) | GGUF | El autor referencia "rivals" en BENCHMARKS.md; no se detallan en la información disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros desarrolladores (por ejemplo, otros modelos de tamaño similar); se indica como no disponible.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión respecto a BF16: incluso en Q5_K_M el acuerdo top-1 es del 96,270% en WikiText-2, y desciende al 93,598% en IQ4_XS-imat.
- Los idiomas declarados son únicamente inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- No se han publicado benchmarks de tareas en esta publicación; el rendimiento en razonamiento, código o matemáticas debe verificarse contra la model card de microsoft/phi-4.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta publicación.
- La licencia MIT permite uso comercial, pero se recomienda revisar también las condiciones de la licencia del modelo base microsoft/phi-4.
- Requiere una versión concreta de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) y la flag `--jinja` para el chat template; versiones antiguas pueden no funcionar correctamente.
- El repositorio ocupa 36,0 GB, por lo que la descarga completa de todos los ficheros puede ser costosa en almacenamiento y ancho de banda.
- No se documenta soporte de tool calling, agentes, visión ni modo thinking en esta publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix BFP GPTQ (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio): https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/BENCHMARKS.md
