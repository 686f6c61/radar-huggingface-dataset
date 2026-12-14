# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es una distribución de pesos cuantizados en formato GGUF del modelo Qwen3.5-9B, desarrollado originalmente por el equipo Qwen (Alibaba) y convertido por Xylolabs para su uso con llama.cpp. El paquete incluye hasta 19 variantes de cuantización que van desde Q2_K (3,827 GB) hasta Q8_0 (9,515 GB), además de dos proyectores multimodales (mmproj) en BF16 y Q8_0, lo que permite inferencia de texto e imagen sobre una base de 8.953.803.264 parámetros.

El modelo base es un transformer de 9B parámetros con una ventana de contexto declarada de 256K tokens, licencia Apache 2.0 y soporte declarado para inglés y coreano. La relevancia de esta ficha radica en que el autor publica métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia, algo poco habitual en repositorios de cuantizaciones, lo que permite evaluar la pérdida de fidelidad de cada nivel de compresión antes de desplegar.

La versión Q4_K_M, la recomendada por el autor, ocupa 5,580 GB y reporta una KL de 0,015133 sobre WikiText-2 (top-1 del 94,603 %) y una KL de 0,014435 en held-out (top-1 del 95,069 %). El repositorio ocupa 86,6 GB en total y acumula 8.030 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B); pesos convertidos a GGUF |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según la tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de referencia en BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y de la existencia de un módulo de predicción multi-token (multi-token prediction) incluido en el archivo GGUF, que el autor menciona explícitamente en las instrucciones de ejecución. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos deberían consultarse en la model card original de Qwen/Qwen3.5-9B.

La aportación técnica de este repositorio es la cuantización. El autor indica que la versión Q4_K_M fue actualizada el 2026-12-06 aplicando OBS/GPTQ, y que las variantes Q8_0, Q6_K, Q5_K_M, IQ4_NL e IQ4_XS se generaron ajustando los tipos de tensor al tamaño de cuantizaciones públicas equivalentes. Los archivos por debajo de 4,5 bits por peso están marcados como destinados a entornos con memoria limitada. Se incluye además un módulo mmproj que habilita entrada multimodal a través de llama-mtmd-cli.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Entrada multimodal: los archivos mmproj-Qwen3.5-9B-BF16.gguf y mmproj-Qwen3.5-9B-Q8_0.gguf permiten procesar imágenes junto con texto mediante llama-mtmd-cli.
- Predicción multi-token integrada en el archivo GGUF, según indica el autor.
- Soporte de plantillas de chat vía `--jinja` en llama-cli.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Capacidades multilingües limitadas a inglés y coreano según los metadatos.
- No se documentan en la información disponible capacidades específicas de tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Despliegue en estación de trabajo con GPU de consumo: con Q4_K_M (5,6 GB) el modelo cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y permite sostener la ventana completa de 256K tokens, según la tabla de hardware del autor.
- Asistente conversacional local con contexto largo: la ventana de 256K permite mantener historiales extensos o resumir documentación completa sin truncar, ejecutando llama-cli con `--jinja`.
- Procesamiento de documentos con imágenes: usando llama-mtmd-cli junto con el archivo mmproj correspondiente, se pueden pasar capturas, diagramas o páginas escaneadas acompañadas de instrucciones en texto.
- Prototipado en hardware unificado: el autor lista DGX Spark, Mac Studio M5 Max y M5 Ultra como plataformas compatibles con Q4_K_M a contexto completo, lo que facilita pruebas en equipos Apple Silicon o estaciones con memoria unificada.
- Evaluación de compromiso precisión/memoria: las métricas KL y top-1 por archivo permiten seleccionar la cuantización adecuada para un presupuesto de VRAM concreto antes de desplegar en producción.
- Inferencia en servidores de gama alta: en una H100 de 80 GB o una B200 de 192 GB se puede servir Q4_K_M con contexto de 256K, dejando margen para batching o múltiples instancias.
- Experimentación multilingüe inglés-coreano: para aplicaciones dirigidas a esos dos idiomas, el modelo cubre generación de texto sin necesidad de infraestructura en la nube.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a los pesos BF16 de referencia, no benchmarks de tarea (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 5,580 GB | 0,015133 | 94,603 % | 0,014435 | 95,069 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite a BENCHMARKS.md del repositorio para la comparación completa entre archivos y rivales, y menciona que el Q4_K_M actualizado el 2026-12-06 presenta una KL media de 0,01478.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead de contexto. Q4_K_M son 5,580 GB; Q8_0 son 9,515 GB; las variantes IQ2 rondan 3,1-3,6 GB.
- GPU recomendadas por el autor: RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí. Q4_K_M ocupa 5,6 GB y el autor lo valida a contexto de 256K en RTX 4090, RTX 3090 y RTX 5090.
- Plataformas con memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (build concreto enlazado por el autor, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), llama-cli, llama-mtmd-cli para multimodal. El tag endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo endpoint, aunque no se detalla.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información disponible no incluye una comparativa con otros modelos de la misma categoría. El autor menciona comparaciones con "rivales" en BENCHMARKS.md, pero los datos concretos de esos rivales no se han facilitado. Como referencia estructural, esta distribución se posiciona frente a otras cuantizaciones GGUF del mismo Qwen3.5-9B y frente a modelos de tamaño similar (7-9B) en formato GGUF, pero no se dispone de cifras para establecer la comparación.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF | 8,95B | 256K | Apache 2.0 | GGUF | KL y top-1 de cuantización |
| Otras cuantizaciones de Qwen3.5-9B | 8,95B | 256K | Apache 2.0 | GGUF | no disponible en esta ficha |
| Modelos de 7-9B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran inglés y coreano; el rendimiento en castellano no está documentado y podría degradarse.
- Fidelidad de cuantización: las variantes por debajo de 4,5 bits por peso (Q3_K_M, Q2_K, IQ3, IQ2, IQ1) están marcadas por el autor como destinadas a entornos con memoria limitada, lo que implica una pérdida de calidad no cuantificada en la ficha más allá de las gráficas enlazadas.
- Archivos marcados como "pending": varias cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_S, IQ4_NL, IQ4_XS y todas las de 3 bits o menos) figuran con estado pendiente en la tabla del autor, por lo que su disponibilidad efectiva debe verificarse en el repositorio.
- Riesgo de alucinación: no se documenta en la información disponible; es un riesgo inherente a los modelos generativos y debe mitigarse con verificación en producción.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-9B y los términos de atribución.
- Dependencia de versión: el autor exige un build concreto de llama.cpp (o posterior) porque el archivo incluye el módulo de predicción multi-token; versiones anteriores pueden no cargar el modelo correctamente.
- Contexto: la cifra de 256K proviene de la tabla de hardware del autor; no se detalla en la información disponible si requiere técnicas de extensión de contexto o si es nativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/BENCHMARKS.md
- Gráfica de KL media por tamaño: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1 por tamaño: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/resolve/main/accuracy-top1-dark.png
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
