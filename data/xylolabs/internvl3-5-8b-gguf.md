# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es la colección de cuantizaciones GGUF de Xylolabs del modelo base OpenGVLab/InternVL3_5-8B, un modelo multimodal de visión y lenguaje de 8.190.735.360 parámetros (unos 8,19B) publicado por el grupo OpenGVLab. El pipeline declarado es image-text-to-text: el modelo acepta imágenes junto con texto y genera texto, lo que cubre tareas de descripción de imágenes, lectura de documentos, preguntas sobre capturas, etc.

La relevancia de este repositorio radica en que traduce el modelo original a cuantizaciones GGUF calibradas con imatrix, ejecutables en llama.cpp, desde IQ1_S (2,12 GB) hasta Q8_0 (8,71 GB). Esto permite desplegar un VLM de 8B en hardware modesto: la card indica que Q8_0 cabe en una GPU de 16 GB con contexto de 32K, y las variantes Q4_K_M (5,03 GB) o IQ3_M (3,90 GB) entran en tarjetas consumer de 8-12 GB.

El repositorio incluye además sidecars mmproj para la torre visual (BF16 y Q8_0), un imatrix de 10,70 MB y métricas detalladas de divergencia KL y acuerdo top-1 frente a la referencia BF16. La licencia es Apache 2.0 y el repositorio acumula 22.377 descargas desde su creación el 3 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base InternVL3.5-8B; se distribuye como GGUF para llama.cpp con sidecar de visión mmproj) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K indicado en la card como referencia de memoria (Q8_0 en 16 GB con 32K de contexto); no se detalla el máximo nativo |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; sidecars mmproj en BF16 y Q8_0; imatrix |

## Arquitectura y entrenamiento

La card de Xylolabs no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: se limita a identificar el origen (OpenGVLab/InternVL3_5-8B, commit `9bb6a56a`) y a documentar el proceso de cuantización. El modelo se distribuye como GGUF para llama.cpp con un sidecar mmproj que contiene la torre visual, y los cuantizados están calibrados con imatrix (fichero `InternVL3.5-8B-imat.imatrix`, 10,70 MB). No hay datos disponibles sobre composición del dataset, número de tokens de entrenamiento ni sobre uso de RLHF o DPO.

La innovación técnica documentada es la calibración imatrix y la comparación cuantitativa de cada variante. La card reporta divergencia KL media y acuerdo top-1 contra la referencia BF16 en WikiText-2 y en prosa held-out; por ejemplo, Q4_K_M obtiene KL de 0,025523 y 93,05% top-1 en WikiText-2, mientras que IQ3_M (3,90 GB) logra KL de 0,098597 y 86,36% top-1, mejor y más compacto que Q3_K_M (4,12 GB, KL 0,200476, 84,36%). La card recomienda explícitamente IQ3_M sobre Q3_K_M. No se describe decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Generación de texto conversacional; el tag `conversational` figura en los metadatos.
- Ejecución en llama.cpp mediante `llama-mtmd-cli`, con sidecars mmproj separados para el codificador visual.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, razonamiento multi-paso o modo de pensamiento: no disponible; la info no lo confirma.
- Capacidades de audio o vídeo: no disponible.
- Cuantización multinivel: permite escalar la fidelidad frente a requisitos de memoria, desde IQ1_S hasta Q8_0.

## Casos de uso

- Análisis de documentos escaneados en local: sustituir el modelo base por Q4_K_M o IQ3_M en llama.cpp permite extraer texto y responder preguntas sobre facturas o formularios sin depender de API externa, gracias a la torre visual mmproj que acompaña al GGUF.
- Clasificación y descripción de imágenes en lotes de bajo coste: las variantes IQ3_M (3,90 GB) o Q3_K_M (4,12 GB) caben en GPU consumer de 8 GB y permiten desplegar un VLM 8B en producción a bajo coste.
- Asistencia de accesibilidad: generar descripciones en lenguaje natural de capturas y fotografías en un portátil con GPU integrada usando cuantizaciones Q4_K_S (4,80 GB) o IQ4_XS (4,56 GB).
- Integración en pipelines de agentes y CI: mediante `llama-mtmd-cli` y el endpoint compatible, se puede lanzar el modelo desde scripts de verificación visual de capturas de pantalla o comparación de renders.
- Prototipado de asistentes con contexto largo: con Q8_0 (8,71 GB) y 32K de contexto en 16 GB de VRAM, es viable mantener conversaciones multi-turno con varias imágenes en el contexto en una única GPU.
- Despliegue en entornos aislados o air-gapped: el formato GGUF y la licencia Apache 2.0 permiten operar sin conexión y redistribuir el modelo en productos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible. La card sí publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2 y prosa held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,71 GB | 0,001405 | 98,25% | 0,001959 | 97,78% |
| Q6_K | 6,73 GB | 0,012655 | 96,29% | 0,012007 | 95,84% |
| Q5_K_M | 5,85 GB | 0,024618 | 95,12% | 0,011489 | 95,29% |
| Q4_K_M | 5,03 GB | 0,025523 | 93,05% | 0,036708 | 92,02% |
| Q4_K_S | 4,80 GB | 0,034110 | 92,38% | 0,038937 | 91,56% |
| IQ4_NL | 4,79 GB | 0,103151 | 89,94% | 0,095611 | 89,33% |
| IQ4_XS | 4,56 GB | 0,104689 | 90,29% | 0,061315 | 90,55% |
| Q3_K_M | 4,12 GB | 0,200476 | 84,36% | 0,247526 | 82,95% |
| IQ3_M | 3,90 GB | 0,098597 | 86,36% | 0,141560 | 83,52% |
| IQ3_S | 3,79 GB | 0,176411 | 84,31% | 0,306299 | 80,72% |
| IQ3_XXS | 3,37 GB | 0,212728 | 81,36% | 0,356768 | 77,55% |
| Q2_K | 3,28 GB | 0,351296 | 76,18% | 0,551576 | 72,87% |
| IQ2_M | 3,05 GB | 0,445596 | 73,96% | 0,466245 | 72,31% |
| IQ2_S | 2,86 GB | 0,498866 | 71,93% | 0,565075 | 68,93% |
| IQ2_XS | 2,70 GB | 0,887631 | 66,05% | 0,807264 | 64,31% |
| IQ2_XXS | 2,49 GB | 1,391491 | 59,63% | 1,244840 | 55,50% |
| IQ1_M | 2,26 GB | 1,939662 | 48,98% | 1,867265 | 46,22% |
| IQ1_S | 2,12 GB | 2,747040 | 39,53% | 2,599883 | 35,78% |

## Requisitos de hardware

- VRAM estimada de inferencia: según la tabla de tamaños, de ~2,12 GB (IQ1_S) a ~8,71 GB (Q8_0) solo para los pesos de texto; hay que sumar el sidecar mmproj (0,365 GB en Q8_0 o 0,679 GB en BF16) y la caché KV según el contexto.
- La card indica que Q8_0 cabe en una GPU de 16 GB con contexto de 32K.
- GPU recomendadas: no se listan modelos concretos en la información; por tamaño, Q8_0 encaja en GPUs de 16 GB (RTX 4080/5080, A4000), Q4_K_M (5,03 GB) en GPUs de 8-12 GB (RTX 4060 Ti, RTX 4070), e IQ3_M (3,90 GB) o IQ3_S (3,79 GB) en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp (comando documentado `llama-mtmd-cli -hf Xylolabs/InternVL3.5-8B-GGUF:Q4_K_M`), con sidecars mmproj; el tag `endpoints_compatible` sugiere uso en endpoints compatibles con el formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables con datos verificables; no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InternVL3.5-8B-GGUF (Xylolabs) | 8,19B | 32K (referencia de memoria) | Apache 2.0 | GGUF (18 cuantizaciones) | VLM cuantizado para llama.cpp |
| OpenGVLab/InternVL3_5-8B (modelo base) | 8,19B | no disponible | no disponible en la info | safetensors presumiblemente | Origen de la cuantización |
| Otros VLM 8B comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la info |

## Limitaciones y advertencias

- Las cuantizaciones agresivas (IQ2 y, sobre todo, IQ1) degradan mucho la fidelidad: IQ1_S cae al 39,53% de acuerdo top-1 en WikiText-2 y IQ2_XXS al 59,63%; no son recomendables para producción.
- La información proporcionada no detalla idiomas soportados, sesgos ni comportamiento en tareas de razonamiento; no hay benchmarks de tarea que permitan validar calidad más allá de la fidelidad frente al BF16.
- Posible riesgo de alucinación en la lectura de imágenes con texto pequeño o documentos densos; no hay datos en la card sobre este punto.
- Las métricas de fidelidad miden proximidad al modelo base, no la calidad absoluta del modelo base.
- La licencia Apache 2.0 permite uso comercial; se recomienda revisar `LICENSE` y `NOTICE` en el repositorio.
- El modelo base y el commit exacto (`9bb6a56a`) deben verificarse si se necesita reproducibilidad, ya que el GGUF depende de la conversión.
- El repositorio ocupa 75,5 GB: hay que descargar solo la cuantización deseada, no el repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/internvl3.5-8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks completos: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF/blob/main/BENCHMARKS.md
- Gráfica de divergencia KL: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF/resolve/main/accuracy-top1-dark.png
