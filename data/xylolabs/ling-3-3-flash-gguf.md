# Xylolabs/Ling-3.3-flash-GGUF

## Resumen
Ling-3.3-flash-GGUF es la versión cuantizada en formato GGUF para llama.cpp del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por Xylolabs. El modelo base es un mixto de expertos (MoE) multimodal nativo con 560.000 millones de parámetros totales y 25.000 millones activos por token, capaz de procesar texto, imagen y vídeo con una ventana de contexto de hasta 1 millón de tokens.

La relevancia de esta publicación está en que permite ejecutar en local un modelo de 560B en un único nodo con GPUs de gran memoria o Mac Studio de 512 GB, usando cuantizaciones que van de 139 GB (IQ1_M) a 406 GB (Q5_K_M), con métricas de divergencia KL frente a los pesos FP8 originales y soporte de decodificación especulativa con un modelo draft de 4,0 GB.

La ficha recoge las especificaciones declaradas en la model card de la versión GGUF y en la del modelo base, incluyendo la tabla de precisión por cuantización, los requisitos de memoria recomendados y las limitaciones de compilación (requiere la rama ling-3.3 del fork de llama.cpp de Xylolabs, ya que el llama.cpp oficial rechaza los archivos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) multimodal nativo; procesa texto, imagen y vídeo |
| Parametros totales | 564.013.730.368 (≈560B), según metadatos del Hub |
| Parametros activos | 25B por token |
| Longitud de contexto | Hasta 1M de tokens en el modelo base; las configuraciones GGUF publicadas usan 32K por defecto y hasta 256K en los ajustes de hardware recomendados |
| Tipos de cuantizacion | GGUF: Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, IQ2_M, IQ2_S, IQ1_M (todas con imatrix) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT (igual que el modelo original) |
| Formato de pesos | GGUF (safetensors en el modelo base inclusionAI/Ling-3.3-flash) |

## Arquitectura y entrenamiento
Ling-3.3-flash es un transformer multimodal con arquitectura mixta de expertos (MoE) de 560B parámetros totales y 25B activos por token. Acepta entradas de texto, imagen y vídeo y mantiene una ventana de contexto de hasta 1M de tokens, según la model card de inclusionAI. La cuantización GGUF publicada por Xylolabs está generada con imatrix y mantiene la fidelidad frente a los pesos FP8 originales medida con divergencia KL y coincidencia top-1 sobre chat, WikiText-2 y una muestra held-out, con ventanas de 32K tokens.

En la información disponible no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon fases de RLHF o DPO. Sí se documenta en la model card de Xylolabs el uso opcional de un modelo draft (drafter) para decodificación especulativa mediante `--spec-type draft-dspark --spec-draft-n-max 5`, que eleva el rendimiento de IQ2_S en dos H200 de 63 a 125 tokens/s en matemáticas y 84 tokens/s en chat. También se documenta el interruptor `--chat-template-kwargs '{"enable_thinking": false}'` para desactivar el modo de razonamiento (etiquetas think).

## Capacidades
- Generación de texto y razonamiento de múltiples pasos, con modo de razonamiento activable o desactivable mediante `enable_thinking`.
- Comprensión multimodal: entrada de imagen (pipeline image-text-to-text) y de vídeo según la model card del modelo base.
- Comprensión de documentos profesionales complejos: en GDP.pdf, el modelo satisface todos los requisitos en el 38,0% de las tareas frente al 24,8% de Ling-3.2-flash.
- Automatización de flujos de trabajo multietapa: puntuación de 78,7 en AutomationBench-AA (frente a 64,4 de Ling-3.2-flash).
- Razonamiento científico y resolución de problemas complejos: 39,0% en Terminal-Bench-Science 0.1 y 37,1 en HLE Diamond.
- Reducción de alucinaciones: tasa de alucinación del 20,8% en AA-Omniscience (frente al 34,7% de la versión anterior), con precisión del 34,0%.
- Integración con llama.cpp mediante `llama-server` y `--jinja` para plantillas de chat y compatibilidad con puntos de conexión.
- Uso como backend de agentes de programación (la model card propone un prompt de inicio rápido para agentes).
- Multilingüismo limitado a inglés y chino.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens en los ajustes GGUF recomendados (32K por defecto), útil para historiales largos yadjuntos adjuntos con imágenes; el modo de pensamiento puede desactivarse para reducir latencia.
- Comprensión de documentos profesionales: análisis de PDF y documentos técnicos con imágenes y tablas, con la puntuación de GDP.pdf como referencia de fiabilidad en tareas de requisitos completos.
- Automatización de flujos de trabajo multietapa: su puntuación de 78,7 en AutomationBench-AA lo hace candidato para pipelines de agentes con decisiones intermedias y uso de herramientas.
- Razonamiento científico y depuración de entornos: uso en tareas de Terminal-Bench-Science y de resolución de problemas complejos, integrado en agentes de programación que operan en entornos aislados.
- Análisis de vídeo e imagen en local: al ser multimodal nativo y publicarse en GGUF, pueden procesarse imágenes y vídeo en infraestructura propia con llama.cpp, sin enviar datos a servicios externos.
- Despliegue en estación de trabajo con Mac Studio: con Q4_K_M (336,9 GB) y un Mac Studio de 512 GB se mantiene un contexto de 256K, lo que permite trabajo interactivo de un solo usuario con privacidad de datos.
- Inferencia acelerada con decodificación especulativa: en configuraciones IQ2_S sobre dos H200 se alcanzan 125 tokens/s en matemáticas y 84 tokens/s en chat usando el drafter de 4 GB, adecuado para agentes de código con many tool calls.

## Benchmarks y rendimiento

Resultados del modelo base incluidos en la model card de inclusionAI (Ling-3.3-flash frente a Ling-3.2-flash):

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 (+11) |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas con todos los requisitos cumplidos) | 24,8% | 38,0% |
| AA-Omniscience (tasa de alucinación) | 34,7% | 20,8% |
| AA-Omniscience (precisión) | 31,8% | 34,0% |

Precisión de las cuantizaciones GGUF de Xylolabs frente a los pesos FP8 de inclusionAI (divergencia KL, menor es mejor):

| Cuantización | Tamaño | KL chat | KL WikiText-2 | KL held-out | KL 32K tokens | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q5_K_M | 406,0 GB | 0,0406 | 0,0144 | 0,0156 | 0,0123 | 94,2% |
| Q4_K_M | 336,9 GB | 0,0564 | 0,0278 | 0,0248 | 0,0238 | 93,1% |
| Q3_K_M | 277,7 GB | 0,0950 | 0,0670 | 0,0460 | 0,0608 | 90,8% |
| IQ3_M | 255,2 GB | 0,1247 | 0,0903 | 0,0639 | 0,0991 | 89,5% |
| IQ2_M | 194,4 GB | 0,2112 | 0,2223 | 0,1361 | 0,1899 | 85,7% |
| IQ2_S | 171,0 GB | 0,2637 | 0,3267 | 0,1743 | 0,2592 | 84,1% |
| IQ1_M | 139,1 GB | 0,4246 | 0,6822 | 0,3596 | 0,5224 | 78,8% |

Las cuantizaciones por debajo de 4,5 bpw están marcadas en la model card como destinadas a entornos con memoria limitada. La model card también menciona resultados de FrontierCode-AA 2.0 y ProgramBench v1.2.5 (200 tareas, puntuando solo los casos de prueba superados por el oráculo oficial), pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware
- Cuantizaciones y tamaños: IQ1_M 139,1 GB; IQ2_S 171,0 GB; IQ2_M 194,4 GB; IQ3_M 255,2 GB; Q3_K_M 277,7 GB; Q4_K_M 336,9 GB; Q5_K_M 406,0 GB.
- Configuraciones recomendadas por la model card:
  - 180 GB (B200) o Mac Studio de 256 GB: `IQ2_S` (171,0 GB), contexto de 256K.
  - 288 GB (B300): `Q3_K_M` (277,7 GB), contexto de 256K.
  - 512 GB (Mac Studio): `Q4_K_M` (336,9 GB), contexto de 256K.
- Cada archivo recomendado es el de menor KL medio que cabe junto con la caché KV, el proyector de imágenes y 1 GB de buffers.
- Ajuste de memoria: `-fitt 4096` reserva 4 GB libres por GPU y el resto usa RAM del sistema.
- Modelo draft para decodificación especulativa: 4,0 GB; sobre dos H200, IQ2_S pasa de 63 a 125 tokens/s en matemáticas y alcanza 84 tokens/s en chat.
- No cabe en GPUs de consumo (RTX 4090, 24 GB): incluso la cuantización más pequeña (139,1 GB) supera ampliamente esa memoria. Solo es viable en GPUs de centro de datos (B200, B300, H200) o en Mac Studio de 256 GB o 512 GB.
- Despliegue: requiere la rama `ling-3.3` del fork https://github.com/XylolabsInc/llama.cpp (el llama.cpp oficial rechaza estos archivos), compilada con `-DGGML_CUDA=ON`, y `llama-server` con `--jinja`.
- Existe una variante alternativa para una sola GPU: IQ1_M en formato Strata (https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata), que según la model card es más rápida que en llama.cpp.
- Latencia y throughput: los únicos datos disponibles son los de decodificación especulativa con IQ2_S en dos H200 (125 tokens/s en matemáticas y 84 tokens/s en chat).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.3-flash-GGUF | ≈560B | 25B | Hasta 1M (base); 256K en GGUF | Texto, imagen, vídeo | MIT | GGUF en Hugging Face (llama.cpp fork) |
| Ling-3.2-flash | Misma escala | No disponible | No disponible | No disponible | MIT | Modelo base en todo previo; usado como referencia de benchmarks |
| Ling-3.3-flash (original inclusionAI) | ≈560B | 25B | Hasta 1M | Texto, imagen, vídeo | MIT | Pesos no cuantizados (FP8) en Hugging Face y ModelScope |
| Ling-3.3-flash-Strata (Xylolabs) | ≈560B | 25B | No disponible | Texto e imagen | MIT | Formato alternativo para una sola GPU (IQ1_M) |

La comparación de rendimiento frente a Ling-3.2-flash está en la tabla de benchmarks (41 frente a 30 en el Intelligence Index v5.1.1). No se dispone de datos detallados de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Idiomas: solo soporta inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y será probablemente inferior.
- Riesgo de alucinación: la model card reporta una tasa del 20,8% en AA-Omniscience, cuantificada y considerable, y no hay métricas de alucinación desagregadas por idioma.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia MIT: permite uso comercial y modificación, con la obligación de mantener el aviso de licencia. La licencia del autor original es también MIT según la model card, aunque conviene revisar el archivo NOTICE del repositorio.
- Compatibilidad: el llama.cpp oficial rechaza estos archivos; es necesario compilar la rama `ling-3.3` del fork de Xylolabs, lo que introduce una dependencia de un fork de mantenimiento externo.
- Actualizaciones: el modelo draft se reemplazó el 2026-12-27; los usuarios con descargas anteriores deben volver a descargarlo (tokens por ronda: 4,20→4,12 en matemáticas, 4,08→3,99 en código, 3,21→3,27 en chat).
- Consumo de memoria: el repositorio ocupa 1787,8 GB y las cuantizaciones de alta calidad exigen hardware de centro de datos o Mac Studio de 512 GB; no es desplegable en equipos convencionales.
- Las cuantizaciones por debajo de 4,5 bpw (IQ1_M, IQ2_S, IQ2_M, IQ3_M) degradan notablemente la fidelidad: IQ1_M llega a 0,6822 de KL en WikiText-2 y 78,8% de top-1, suficiente solo para usos tolerantes a error.
- El pipeline declarado es image-text-to-text; las capacidades de vídeo del modelo base pueden no estar expuestas o verificadas en la versión GGUF.
- No se han verificado en la información disponible los datos de entrenamiento (tokens, dataset, RLHF/DPO), lo que impide evaluar riesgos de contaminación de benchmarks.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Modelo base en ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Fork de llama.cpp con la rama ling-3.3: https://github.com/XylolabsInc/llama.cpp
- llama.cpp original: https://github.com/ggml-org/llama.cpp
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.3-flash-gguf/
- Variante Strata: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Benchmarks del autor: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF/blob/main/NOTICE

Nota: los resultados de la búsqueda web proporcionada no contienen información relevante sobre este modelo (solo un artículo sobre los archivos de McDonald's), por lo que no se han utilizado.
