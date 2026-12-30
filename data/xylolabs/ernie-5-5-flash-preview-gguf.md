# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-GGUF es la colección de cuantizaciones en formato GGUF del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por Xylolabs el 26 de noviembre de 2026. El modelo original es un transformer disperso (MoE) de aproximadamente 279.600 millones de parámetros totales según los metadatos del Hub, pensado para generación de texto y conversación en inglés y chino. La versión GGUF está preparada para ejecutarse con llama.cpp y soporta cuantizaciones desde IQ1_M (73 GB) hasta Q3_K_M (138,5 GB).

El interés de esta publicación radica en que permite ejecutar un modelo de casi 280.000 millones de parámetros en hardware de un solo nodo, algo imposible con los pesos originales. Xylolabs ha generado cinco cuantizaciones con matriz de importancia propia (imatrix de 1,10 GB) y ha publicado métricas de fidelidad frente a los pesos originales (KL sobre WikiText-2, chat y conjunto held-out), lo que facilita elegir el nivel de compresión según la memoria disponible. El repo ocupa 525,6 GB y acumula más de 58.000 descargas.

Una limitación práctica importante es que estas cuantizaciones requieren una compilación específica de llama.cpp: el pull request #31925 en el commit 7d9d5c35. Además, se han obtenido sin la cabeza de borrador DSpark, lo que implica que no se puede aprovechar la decodificación especulativa nativa del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), según la etiqueta moe del repo; detalles de capas y atención no disponibles |
| Parámetros totales | 279.591.615.959 (≈279,6 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 256K en Q3_K_M según la tabla de hardware; el ejemplo de arranque usa 32.768 tokens |
| Tipos de cuantización | IQ1_M (72,97 GB), IQ2_XXS (82,84 GB), Q2_K (108,21 GB), IQ3_XXS (127,23 GB), Q3_K_M (138,51 GB) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato nativo de llama.cpp); cada cuantización se divide en 5 partes |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (MoE) con 279.591.615.959 parámetros totales según los metadatos del Hub. La model card no detalla el número de expertos, la dimensión oculta ni el mecanismo de atención; tampoco indica el número de tokens de entrenamiento ni si se aplicaron fases de RLHF, DPO u otras. La etiqueta base_model_relation: quantized confirma que esta publicación solo convierte y comprime los pesos de baidu/ERNIE-5.5-Flash-Preview sin modificar su arquitectura.

Las cuantizaciones emplean una matriz de importancia (ERNIE-5.5-Flash-Preview.imatrix, 1,10 GB) generada específicamente para este modelo, lo que mejora la fidelidad respecto a cuantizaciones genéricas en rangos bajos. Se han omitido la cabeza de borrador DSpark y, por tanto, no está soportada la decodificación especulativa asociada al modelo original. La ejecución requiere llama.cpp compilado sobre el pull request #31925 (commit 7d9d5c35) e incluye una plantilla de chat en chat_template.jinja que debe pasarse con --jinja.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (chat_template.jinja).
- Razonamiento y respuesta en inglés y chino.
- Capacidades de agente: la model card propone ejecución con agentes de código mediante llamada a herramientas (tool calling) a través de llama-server.
- Inferencia local en llama.cpp con Context Shifting y gestión de caché KV estándar de la librería.
- Carga por partes: cada cuantización se entrega en 5 ficheros y se apunta llama.cpp al primero.
- Endpoints compatibles (etiqueta endpoints_compatible), apto para integrarse en servidores con API compatible con OpenAI.
- Sin soporte de visión, audio ni decodificación especulativa DSpark en esta versión.

## Casos de uso

- Asistentes de razonamiento locales en inglés y chino: el modelo puede responder conversaciones con ventanas de hasta 64K-256K tokens en un único servidor, evitando dependencias de API externas.
- Análisis de documentos largos en chino: el soporte nativo de zh y los contextos de 64K en IQ2_XXS/Q2_K permiten resumir informes, contratos o tesis extensas.
- Copiloto de código en entornos aislados (air-gapped): llama-server expone una API compatible con OpenAI que se puede conectar a extensiones de VS Code o JetBrains.
- Agentes de múltiples pasos con tool calling: la model card incluye un flujo de arranque para agentes, útil para tareas de planificación con llamadas a herramientas.
- Traducción técnica en y zh dentro de pipelines internos: la fidelidad medida en KL (0,159 en Q3_K_M) mantiene la coherencia de salida en ambos idiomas.
- Experimentación académica con MoE grandes: la matriz de importancia y las métricas KL/top-1 publicadas permiten estudiar el impacto de la cuantización en modelos de este tamaño.
- Despliegue en servidores con 80 GB (H100) usando IQ1_M (73 GB) y contexto de 32K: opción realista para equipos con un único acelerador.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cada cuantización frente a los pesos originales (KL y top-1 en WikiText-2, conjunto de chat y held-out).

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3_K_M | 138,51 GB | 0,159302 | 88,93 % | 0,034455 | 93,82 % | 0,064832 | 91,10 % |
| IQ3_XXS | 127,23 GB | 0,225180 | 86,94 % | 0,050677 | 92,61 % | 0,101372 | 87,88 % |
| Q2_K | 108,21 GB | 0,451899 | 80,26 % | 0,099800 | 88,94 % | 0,197415 | 83,57 % |
| IQ2_XXS | 82,84 GB | 0,781156 | 72,97 % | 0,251677 | 84,04 % | 0,370447 | 78,00 % |
| IQ1_M | 72,97 GB | 1,119074 | 66,62 % | 0,404082 | 79,51 % | 0,622966 | 70,45 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada según la tabla del autor: 80 GB (H100) con IQ1_M a 32K; 96 GB (RTX PRO 6000) con IQ2_XXS a 64K; 128 GB (DGX Spark) con Q2_K a 64K; 141 GB (H200) con IQ3_XXS a 64K; 180 GB o más (B200) con Q3_K_M a 256K.
- GPU recomendadas: H100 80 GB, RTX PRO 6000 96 GB, H200 141 GB, B200 180 GB+ y DGX Spark (128 GB unificado).
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) salvo ejecución parcial en RAM o swapping extremo; incluso la cuantización más pequeña ocupa 72,97 GB.
- Opciones de despliegue: llama.cpp (requiere PR #31925, commit 7d9d5c35) mediante llama-server; también el modelo original en formato safetensors se puede servir con vLLM/TGI si la memoria lo permite, aunque esta ficha cubre la versión GGUF.
- Parámetros de arranque recomendados: --jinja con plantilla chat_template.jinja, -ngl 99, -c para fijar el contexto; cada cuantización se descarga con --include del patrón correspondiente (5 partes + chat_template.jinja).
- Latencia y throughput: no disponible en la información publicada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en esta búsqueda; se indica "no disponible". Como referencia estructural, cualquier modelo MoE en el rango de 100-300 mil millones de parámetros en GGUF (por ejemplo, versiones cuantizadas de familias tipo DeepSeek, Qwen o Mixtral de gran tamaño) requiere al menos 70 GB en IQ1/IQ2 y 128 GB en cuantizaciones más altas. Sin embargo, las cifras concretas de rendimiento y contexto de esos modelos no están en la información disponible para establecer una comparación numérica.

## Limitaciones y advertencias

- Requisito de compilación específica: necesita llama.cpp en el PR #31925 (commit 7d9d5c35); versiones estables no soportan el formato.
- Ausencia de decodificación especulativa nativa: la cabeza DSpark ha sido omitida, por lo que se pierde el acelerador previsto para el modelo original.
- Idiomas limitados a inglés y chino; cualquier prompt en castellano no está garantizado ni validado.
- Riesgo de alucinación y sesgos habitual en modelos de este tamaño; no se han publicado informes de evaluación de sesgos.
- La cuantización IQ1_M pierde notablemente fidelidad (KL 1,12 en WikiText-2, top-1 66,6 %); no recomendada para tareas de precisión, solo para el límite de 80 GB.
- Licencia Apache 2.0 con atribución a Baidu; el autor original de los pesos es baidu/ERNIE-5.5-Flash-Preview. Comprobar los términos del modelo base antes de uso comercial.
- Tamaño total del repo (525,6 GB) y cuantizaciones por partes: descargar solo el patrón deseado para no saturar disco.
- El contexto máximo (256K) solo está documentado con Q3_K_M; con cuantizaciones más pequeñas el límite práctico decrece.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ernie-5.5-flash-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte: https://github.com/ggml-org/llama.cpp/pull/31925
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
