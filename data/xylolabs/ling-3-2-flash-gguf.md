# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es una distribución de cuantizaciones GGUF del modelo Ling-3.2-flash, desarrollado originalmente por inclusionAI y convertido a formato llama.cpp por Xylolabs. Se trata de un modelo de generación de texto de escala muy grande, con 563.946.483.520 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de más de medio billón de parámetros. La model card upstream indica soporte para entradas de texto, imagen y vídeo dentro de una ventana de contexto de 1M de tokens.

El interés de esta publicación radica en que ofrece versiones cuantizadas listas para ejecutar en llama.cpp, con presets de hardware documentados y métricas de calidad (KL respecto al modelo sin cuantizar, pruebas de repetición y de respuestas correctas). Las cuantizaciones disponibles van desde IQ3_M (3,75 bits por peso, 264,06 GB) hasta Q8_0 (8,51 bits por peso, 599,64 GB), pasando por Q4_K_M e IQ4_XS, que son las que cuentan con mediciones completas de calidad.

La licencia declarada es MIT, lo que facilita el uso comercial, aunque conviene verificar los términos del modelo base. El repositorio ocupa 3.536,3 GB y los pesos están divididos en múltiples ficheros que deben mantenerse juntos. Es un modelo pensado para despliegues con GPU de gran memoria y expertos enrutados en RAM del sistema, no para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla la arquitectura interna; se infiere un transformer de gran escala con expertos enrutados y expertos compartidos por la descripción de la cuantización) |
| Parametros totales | 563.946.483.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según la model card upstream); los presets de hardware documentados usan 32.768 tokens |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0, además de un preset B200-RAM192 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de las referencias implícitas en la sección de cuantización, que menciona expertos enrutados (routed experts), expertos compartidos (shared experts), proyecciones de atención, tensores densos de feed-forward y un LM head. Esta terminología es coherente con una arquitectura de mezcla de expertos (MoE), aunque el número de expertos, la dimensión oculta y el número de capas no se especifican en la información proporcionada.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card upstream citada solo confirma el soporte multimodal de texto, imagen y vídeo con contexto de 1M de tokens. La conversión a GGUF se realizó con una PR de llama.cpp (#33360) aplicada al conversor, y los resultados se obtuvieron sobre la build b13072 de llama.cpp. La cuantización Q4_K_M utiliza una matriz de importancia que guía la cuantización de expertos enrutados (Q4_K y Q5_K), expertos compartidos (Q5_K), proyecciones de atención (Q6_K o Q5_0), tensores densos de feed-forward (Q4_K y Q6_K) y el LM head (Q6_K); los embeddings usan Q5_K y los controles recurrentes y de enrutamiento se mantienen en F32.

## Capacidades

- Generación de texto conversacional: la model card indica pipeline de text-generation y uso conversacional (`-cnv` en llama.cpp).
- Entrada multimodal: la model card upstream declara soporte de texto, imagen y vídeo.
- Ventana de contexto de 1M tokens según la model card upstream, aunque los presets documentados se validan a 32K.
- Capacidad de razonamiento y respuesta multi-turno por su naturaleza conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos: con una ventana declarada de 1M tokens, el modelo puede ingerir informes extensos, expedientes o libros completos y responder preguntas sobre ellos sin truncar el contexto, algo útil en análisis legal o auditoría documental.
- Análisis de vídeo e imagen combinado con texto: la entrada multimodal permite describir, resumir o extraer información de contenido audiovisual junto con instrucciones textuales, por ejemplo en moderación de contenido o catalogación de archivos multimedia.
- Asistencia conversacional de largo alcance: su naturaleza conversacional y el contexto amplio permiten mantener sesiones de atención al cliente con historial extenso, reduciendo la pérdida de información en conversaciones multi-turno.
- Investigación y experimentación con modelos de gran escala: al ofrecer cuantizaciones GGUF con métricas de KL y pruebas de repetición documentadas, sirve para estudiar el impacto de la cuantización en modelos de más de 500B parámetros en entornos de laboratorio.
- Despliegue en infraestructura con GPU de gran memoria: el preset B200-RAM192 permite ejecutar el modelo con expertos enrutados en RAM del sistema y el resto en GPU, adecuado para servicios internos que ya dispongan de B200 o H200.
- Generación de texto a gran escala en pipelines por lotes: con llama-server y las cuantizaciones Q4_K_M o IQ4_XS (con 39/40 respuestas correctas en las pruebas documentadas), puede integrarse en procesos de generación masiva donde el coste por token y la estabilidad importan.
- Evaluación comparativa de cuantizaciones: los ficheros de KL y de respuestas graduadas permiten a equipos de infraestructura elegir el compromiso entre tamaño y calidad antes de desplegar.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización (KL respecto al modelo sin cuantizar, respuestas correctas y bucles de repetición), no benchmarks estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | Bits por peso | KL WikiText-2 | KL Chat | KL held-out | KL medio | Respuestas | Repeticion |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 345,84 GB | 4,91 | 0,052324 | 0,249029 | 0,034438 | 0,11193 | 39/40 | 0 bucles a 16K/32K |
| IQ4_XS | 317,92 GB | 4,51 | 0,059013 | 0,256225 | 0,039121 | 0,11812 | 39/40 | 0 bucles a 16K/32K |
| IQ3_M | 264,06 GB | 3,75 | 0,126236 | 0,391846 | 0,074430 | 0,19750 | 38/40 | 0 bucles a 16K/32K |
| Q5_K_M | 415,23 GB | 5,89 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| Q3_K_M | 286,54 GB | 4,06 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| Q8_0 | 599,64 GB | 8,51 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

| Preset | GPU | RAM del sistema | Contexto | Tamano | Bits por peso | KL medio | Respuestas |
|---|---|---:|---:|---:|---:|---:|---:|
| B200-RAM192 | B200 | 192 GB | 32K | 344,88 GB | 4,89 | 0,13852 | 38/40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Q4_K_M ocupa 345,84 GB; IQ4_XS, 317,92 GB; IQ3_M, 264,06 GB; Q8_0, 599,64 GB. En el preset B200-RAM192, el ajuste medido es de 173,56 GB en CUDA0 (modelo 172,88 GB, KV cache 0,46 GB, cómputo 0,21 GB) con expertos enrutados en RAM del sistema (171,99 GB de RAM host).
- GPU recomendadas: B200, B300 y H200 según los presets documentados. El preset B200-RAM192 se validó en una H200 y el ajuste para B200/B300 se calculó con `llama-fit-params` sin medición real en esas GPU.
- GPU de consumo: no cabe en GPU de consumo; el modelo completo requiere cientos de GB. La opción práctica es mantener los expertos enrutados en RAM host y offload del resto a la GPU.
- Opciones de despliegue: llama.cpp build b13072 (llama-cli y llama-server), con `-ngl 99 -ot 'exps=CPU'` para offload selectivo. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Los presets se validaron a 32.768 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Ling-3.2-flash (esta ficha) | 563.946.483.520 | 1M (upstream) | MIT | GGUF, safetensors | Multimodal texto/imagen/vídeo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación facilitada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; cabe esperar los sesgos del corpus de entrenamiento del modelo base, no detallado.
- Riesgo de alucinación: no cuantificado; los benchmarks publicados miden fidelidad de cuantización, no veracidad factual.
- Limitaciones de contexto: aunque la model card upstream declara 1M tokens, los presets de hardware y las pruebas de repetición se validaron a 32K; el rendimiento a contextos muy largos no está medido.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe.
- Restricciones de licencia: la licencia declarada es MIT, pero conviene revisar LICENSE y NOTICE del repositorio y confirmar la licencia del modelo base inclusionAI/Ling-3.2-flash antes de uso comercial.
- Requisitos de almacenamiento y memoria extremos: el repositorio ocupa 3.536,3 GB y las cuantizaciones requieren cientos de GB entre VRAM y RAM host; los ficheros divididos deben descargarse y mantenerse completos (Q8_0 tiene 14 splits; B200-RAM192, 8 splits).
- Los presets para B200 y B300 no se midieron en esas GPU, solo se calculó el ajuste en una H200; el rendimiento real puede diferir.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M, Q3_K_M) degradan la calidad de forma apreciable (KL medio 0,19750 en IQ3_M frente a 0,11193 en Q4_K_M) y se recomiendan solo para entornos con memoria limitada.
- No hay información sobre tool calling, agentes ni modo thinking, por lo que no deben asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revisión upstream del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- PR de llama.cpp para la conversión: https://github.com/ggml-org/llama.cpp/pull/33360
- Build de llama.cpp b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados de benchmark (BENCHMARKS.md): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/BENCHMARKS.md
- Datos CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/accuracy-by-size.csv
- Manifiesto de ficheros: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/NOTICE
