# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es la colección de cuantizaciones en formato GGUF del modelo multimodal OpenGVLab/InternVL3_5-8B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) desarrollado por OpenGVLab (Shanghai AI Laboratory), orientado a tareas de visión-lenguaje y generación de texto conversacional. Esta versión GGUF incluye tanto los pesos del modelo de lenguaje como los proyectores multimodales (archivos `mmproj`) necesarios para el procesamiento de imágenes.

La relevancia de esta publicación radica en que ofrece una escalera completa de cuantizaciones calibradas con imatrix, desde Q2_K (3,28 GB) hasta Q8_0 (8,71 GB), lo que permite desplegar un modelo de 8B con capacidades multimodales en hardware de consumo como una RTX 4090 o incluso en equipos con menos de 8 GB de VRAM usando cuantizaciones agresivas. La licencia Apache 2.0 facilita el uso comercial sin restricciones significativas.

El repositorio incluye además cuantizaciones IQ de baja precisión (IQ1_S hasta IQ4_NL) marcadas como pendientes, destinadas a entornos con memoria muy limitada, y métricas de divergencia KL frente a la referencia BF16 para evaluar la pérdida de calidad de cada nivel de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 8.190.735.360 (aproximadamente 8,2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (pendientes); mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj separados para el proyector multimodal |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base OpenGVLab/InternVL3_5-8B más allá de que se trata de un modelo de 8,2B parámetros con capacidades multimodales (visión-lenguaje) y una ventana de contexto de 32K. El pipeline declarado en el Hub es `text-generation`, aunque la presencia de archivos `mmproj` (proyector multimodal) confirma el soporte de entrada de imágenes.

Respecto al proceso de cuantización, Xylolabs emplea calibración con imatrix (importance matrix) para reducir la pérdida de calidad en cuantizaciones de baja precisión. La model card reporta métricas de divergencia KL y coincidencia top-1 frente a una referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que permite evaluar objetivamente el impacto de cada nivel de cuantización. No se dispone de información sobre los datos de entrenamiento del modelo base, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Procesamiento de imágenes mediante el proyector multimodal incluido en los archivos `mmproj` (BF16 y Q8_0).
- Razonamiento visual-lenguaje: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Capacidades de razonamiento y generación de código propias de un modelo de 8B de la familia InternVL 3.5 (no se detallan benchmarks específicos en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual local en estación de trabajo: desplegando Q4_K_M (5,03 GB) con llama.cpp en una RTX 4090, el modelo puede analizar capturas de pantalla, diagramas o documentos escaneados y responder preguntas en local sin enviar datos a la nube, gracias a sus 32K tokens de contexto.
- Atención al cliente con soporte de imágenes: integrado en un chatbot que recibe fotos de productos defectuosos, el modelo puede describir el problema y generar una respuesta estructurada; la cuantización Q5_K_M (5,85 GB) mantiene un 94,66% de coincidencia top-1 frente a BF16.
- Análisis de documentos técnicos con figuras: con 32K de contexto, el modelo puede procesar manuales o papers con gráficos e imágenes intercaladas y extraer información relevante en una sola pasada.
- Prototipado de pipelines de visión por computador: investigadores pueden usar IQ4_XS (4,56 GB) para iterar rápidamente en experimentos de VQA (visual question answering) en hardware de consumo antes de escalar a modelos mayores.
- Despliegue en equipos con VRAM limitada: las cuantizaciones IQ2/IQ1 (entre 2,1 y 3,0 GB) permiten ejecutar el modelo en GPUs de 4 GB o en CPU, sacrificando calidad (KL de 0,37 en Q2_K frente a 0,0013 en Q8_0) pero manteniendo funcionalidad básica.
- Generación de descripciones accesibles: el modelo puede generar texto alternativo para imágenes en aplicaciones de accesibilidad, ejecutándose en local con Q4_K_S (4,80 GB) en una GPU de 8 GB.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten a desarrolladores elegir el punto óptimo entre tamaño y calidad para su caso de uso concreto.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16 (divergencia KL y coincidencia top-1 en WikiText-2 y en prosa reservada):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,370268 | 76,19% | 0,563895 | 72,51% |
| Q3_K_M | 4,12 GB | 0,244798 | 83,60% | 0,273383 | 82,15% |
| IQ4_XS | 4,56 GB | 0,105761 | 90,08% | 0,059973 | 90,21% |
| Q4_K_S | 4,80 GB | 0,043666 | 91,81% | 0,052669 | 90,51% |
| Q4_K_M | 5,03 GB | 0,030895 | 92,77% | 0,066071 | 91,47% |
| Q5_K_M | 5,85 GB | 0,020468 | 94,66% | 0,013339 | 94,79% |
| Q6_K | 6,73 GB | 0,012574 | 96,12% | 0,013232 | 95,63% |
| Q8_0 | 8,71 GB | 0,001352 | 98,19% | 0,002113 | 97,68% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden únicamente la fidelidad de la cuantización respecto al modelo en BF16, no el rendimiento absoluto del modelo en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2,1 GB (IQ1_S) hasta 8,71 GB (Q8_0) solo para los pesos; hay que añadir el proyector multimodal (0,365 GB en Q8_0 o 0,679 GB en BF16) y la memoria para el contexto KV (variable según longitud de contexto).
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB). En todos los casos la model card indica Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: sí. Con Q4_K_M (5,03 GB) o Q5_K_M (5,85 GB) es viable en GPUs de 8 GB; con cuantizaciones IQ2/IQ3 es viable en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (comando de ejemplo: `llama-cli -hf Xylolabs/InternVL3.5-8B-GGUF:Q4_K_M`). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-8B-GGUF (Xylolabs) | 8,2B | 32K | Apache 2.0 | GGUF | Hugging Face, llama.cpp |
| OpenGVLab/InternVL3_5-8B (base) | 8,2B | 32K (según esta ficha) | Apache 2.0 | Safetensors (presumible) | Hugging Face |
| Otros modelos de 8B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas (por ejemplo, Qwen2-VL-7B, LLaVA-1.6-7B o Llama-3.2-Vision-11B) en parámetros, contexto, rendimiento o licencia. La comparativa se limita al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4 (especialmente Q2_K y las IQ2/IQ1) presentan pérdidas notables de calidad: Q2_K alcanza un 76,19% de coincidencia top-1 en WikiText-2 frente al 98,19% de Q8_0. No se recomiendan para tareas sensibles a la precisión.
- Las cuantizaciones IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S están marcadas como "pending" en la model card, lo que indica que pueden no estar finalizadas o validadas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base OpenGVLab/InternVL3_5-8B por si existieran términos adicionales.
- El pipeline declarado es `text-generation`, pero el modelo tiene capacidades multimodales; es necesario cargar los archivos `mmproj` correctamente en llama.cpp para aprovechar la entrada de imágenes.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, etc.) en la información disponible, por lo que el rendimiento absoluto del modelo no puede evaluarse con los datos proporcionados.
- El tamaño del repositorio (75,5 GB) incluye todas las cuantizaciones; descargar solo el archivo deseado para evitar consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Recursos gráficos de la model card: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
