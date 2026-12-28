# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es el conjunto de cuantizaciones en formato GGUF del modelo ornith-ai/Ornith-1.5-9B, publicadas por Xylolabs para su uso con llama.cpp. El modelo base tiene 8.953.803.264 parámetros (unos 8,95 mil millones) y está orientado a generación de texto conversacional. La model card indica que las cuantizaciones están calibradas con imatrix y cubren un rango completo de tamaños, desde IQ1_S hasta Q8_0.

La relevancia del paquete reside en que permite ejecutar el modelo en hardware de consumo con degradación de calidad cuantificada y documentada: la propia model card publica métricas de divergencia KL y precisión top-1 sobre WikiText-2 y texto de validación para cada cuantización. Las versiones Q4_K_M (5,78 GB) y Q5_K_M (6,64 GB) mantienen alrededor del 92 % y el 95 % de precisión top-1 respectivamente, mientras que Q8_0 se acerca al 98 % de precisión con 9,79 GB y cabe en una GPU de 12 GB con contexto de 32K.

El repositorio se publica bajo licencia MIT y se distribuye con etiquetas de compatibilidad con endpoints y de generación de texto. No se ha publicado información sobre arquitectura interna, idiomas o contexto máximo del modelo base en la documentación disponible, por lo que esos datos aparecen como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ornith-ai/Ornith-1.5-9B; la model card menciona plantilla de chat de Qwen3.5 en parte de las cuantizaciones) |
| Parametros totales | 8.953.803.264 (≈8,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo base; la model card indica que Q8_0 admite contexto de 32K en una GPU de 12 GB |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ2_XXS, IQ1_M, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT (el repositorio incluye LICENSE, NOTICE y UPSTREAM_QWEN_LICENSE) |
| Formato de pesos | GGUF (imatrix-calibrated) |

## Arquitectura y entrenamiento

La documentación disponible no detalla la arquitectura interna del modelo base ornith-ai/Ornith-1.5-9B. Como indicio indirecto, la model card señala que la mayoría de las cuantizaciones heredan la plantilla de chat de Qwen3.5, y que las variantes IQ1_M, Q2_K, IQ3_M e IQ4_NL llevan la plantilla del creador del modelo, que conserva el razonamiento previo en el prompt (etiquetas think). El repositorio incluye un archivo de licencia upstream de Qwen, lo que sugiere una relación con esa familia, aunque no se confirma en la información proporcionada.

Respecto al proceso de cuantización, Xylolabs emplea calibración con imatrix (importance matrix) para reducir la pérdida de calidad en cuantizaciones de baja precisión. La versión actualizada el 28 de diciembre de 2026 sustituye IQ1_M, Q2_K, IQ3_M e IQ4_NL por variantes algo más pequeñas y con menor divergencia KL (en Q2_K la media de KL bajó de 0,3076 a 0,1858). La model card recomienda usar IQ3_M en lugar de Q3_K_M e IQ4_NL en lugar de Q4_K_S, ya que son más pequeños y están más cerca del modelo original.

## Capacidades

- Generación de texto conversacional y de uso general, según la etiqueta "conversational" y el pipeline text-generation.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Ejecución mediante llama.cpp con cuantizaciones desde IQ1_S hasta Q8_0, lo que permite seleccionar el compromiso entre tamaño y calidad.
- Plantilla de chat integrada en determinadas cuantizaciones (IQ1_M, Q2_K, IQ3_M, IQ4_NL) que conserva el razonamiento previo en el prompt; el resto usa la plantilla de Qwen3.5.
- Razonamiento con etiquetas think en el prompt cuando se usa la plantilla del creador, aunque no se detalla el esquema de razonamiento del modelo.
- Enrutamiento o ejecución por agente: la model card incluye un "Quickstart with agents" con un prompt para que un agente de programación lance el modelo con llama.cpp.
- Soporte de tool calling, agentes multi-paso, visión, audio o matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en portátil o sobremesa: descargar la cuantización IQ3_M (4,41 GB) o IQ4_NL (5,42 GB) con llama-cli permitiría usar el modelo conversacional en equipos con 8-12 GB de VRAM o RAM, manteniendo entre el 85 % y el 92 % de precisión top-1 frente al BF16.
- Servicio de chat con contexto largo en GPU de consumo: la variante Q8_0 (9,79 GB) cabe en una GPU de 12 GB con contexto de 32K, adecuada para conversaciones multi-turno con historial extenso al poder procesar decenas de miles de tokens.
- Integración en pipelines de generación de texto en producción mediante endpoints: la etiqueta endpoints_compatible permite servir el modelo con una API HTTP compatible con clientes OpenAI, útil para tareas de redacción, resumen o clasificación.
- Orquestación con agentes de programación: el flujo "Quickstart with agents" permite delegar la instalación y la ejecución en llama.cpp a un agente que siga la guía de la model card.
- Aplicaciones con presupuesto de memoria muy reducido: las cuantizaciones IQ1_M (2,88 GB) e IQ2_M (3,61 GB) permiten desplegar el modelo en dispositivos edge o en máquinas con 6-8 GB de VRAM, aceptando una caída de precisión top-1 al 64-76 %.
- Evaluación comparativa de calidad de cuantizaciones: las métricas de divergencia KL y top-1 publicadas para cada nivel permiten seleccionar la cuantización óptima para un caso concreto sin necesidad de ejecutar benchmarks propios.
- Generación de texto offline en entornos sin conexión: al distribuirse como GGUF y ejecutarse con llama.cpp, el modelo puede desplegarse sin dependencias de red ni de servicios en la nube.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente al GGUF BF16 sobre WikiText-2 y texto de validación (held-out). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 2,74 GB | 1,618774 | 47,68 % | 1,907364 | 43,84 % |
| IQ2_XXS | 2,81 GB | 0,813835 | 61,18 % | 0,878383 | 61,16 % |
| IQ1_M | 2,88 GB | 0,702692 | 63,36 % | 0,741591 | 64,32 % |
| IQ2_XS | 3,29 GB | 0,482274 | 70,24 % | 0,498887 | 70,73 % |
| IQ2_S | 3,38 GB | 0,381608 | 72,86 % | 0,371429 | 74,44 % |
| IQ2_M | 3,61 GB | 0,330171 | 75,41 % | 0,331447 | 76,45 % |
| IQ3_XXS | 3,83 GB | 0,238964 | 79,28 % | 0,239151 | 79,37 % |
| Q2_K | 3,91 GB | 0,184616 | 81,71 % | 0,187003 | 81,90 % |
| IQ3_S | 4,29 GB | 0,147099 | 84,02 % | 0,140883 | 84,47 % |
| IQ3_M | 4,41 GB | 0,119687 | 85,01 % | 0,099727 | 86,05 % |
| Q3_K_M | 4,74 GB | 0,138756 | 84,95 % | 0,128388 | 85,04 % |
| IQ4_XS | 5,33 GB | 0,056063 | 91,04 % | 0,046336 | 90,92 % |
| IQ4_NL | 5,42 GB | 0,040288 | 91,61 % | 0,034939 | 92,42 % |
| Q4_K_S | 5,49 GB | 0,046676 | 91,50 % | 0,038525 | 91,46 % |
| Q4_K_M | 5,78 GB | 0,042200 | 92,09 % | 0,033990 | 92,08 % |
| Q5_K_M | 6,64 GB | 0,015203 | 95,40 % | 0,010532 | 95,75 % |
| Q6_K | 7,56 GB | 0,012215 | 96,14 % | 0,005495 | 96,75 % |
| Q8_0 | 9,79 GB | 0,005353 | 97,90 % | 0,002106 | 98,13 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para IQ2_S, 4,5 GB para IQ3_M, 5,8 GB para Q4_K_M, 6,6 GB para Q5_K_M y 9,8 GB para Q8_0, más el espacio adicional para la caché KV según el contexto.
- GPU recomendadas: la model card indica explícitamente que Q8_0 cabe en una GPU de 12 GB con contexto de 32K; no se detallan modelos concretos de GPU.
- Cabe en GPU de consumo: sí, según el tamaño de cuantización, desde tarjetas de 6-8 GB (IQ1/IQ2) hasta 12 GB (Q8_0).
- Opciones de despliegue: llama.cpp (llama-cli, con descarga directa mediante llama-cli -hf Xylolabs/Ornith-1.5-9B-GGUF:Q4_K_M), servidor de llama.cpp con endpoints compatibles, y el resto de backends que consumen GGUF. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como alternativa de referencia cabe mencionar otros modelos Qwen3.5 de tamaño similar si el modelo base estuviera basado en esa familia, pero la relación no está confirmada en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-GGUF (este) | 8,95 B | no disponible (32K en Q8_0 según la model card) | MIT | GGUF | Cuantizaciones con métricas de fidelidad publicadas |
| ornith-ai/Ornith-1.5-9B | 8,95 B | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Otros modelos Qwen3.5 de tamaño similar | no disponible | no disponible | no disponible | no disponible | Relación no confirmada |

## Limitaciones y advertencias

- La información sobre arquitectura, contexto máximo, idiomas y datos de entrenamiento del modelo base no está publicada en la documentación disponible.
- Las cuantizaciones de baja precisión (IQ1_S, IQ2_XXS, IQ1_M) presentan una caída de precisión top-1 significativa frente al BF16 (43-64 % frente a ~100 %), lo que las hace poco adecuadas para tareas que requieran fidelidad alta.
- La mayor parte de las cuantizaciones conserva la plantilla de chat de Qwen3.5, mientras que IQ1_M, Q2_K, IQ3_M e IQ4_NL usan la plantilla del creador; esta última conserva el razonamiento previo en el prompt y llena el contexto más rápido en chats largos.
- La model card recomienda explícitamente usar IQ3_M en lugar de Q3_K_M e IQ4_NL en lugar de Q4_K_S; utilice las variantes preferidas si el almacenamiento no es crítico.
- Los archivos IQ1_M, Q2_K, IQ3_M e IQ4_NL fueron reemplazados el 28 de diciembre de 2026; si se descargaron con anterioridad conviene volver a descargarlos para obtener la versión con menor divergencia KL.
- La licencia MIT del paquete de cuantizaciones se acompaña de licencias NOTICE y UPSTREAM_QWEN_LICENSE, que pueden establecer condiciones adicionales derivadas del modelo base; es necesario revisarlas antes de un uso comercial.
- No se han publicado datos sobre sesgos, alucinación, rendimiento en idiomas distintos del inglés o evaluación en tareas de razonamiento y código, por lo que no puede descartarse su existencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
