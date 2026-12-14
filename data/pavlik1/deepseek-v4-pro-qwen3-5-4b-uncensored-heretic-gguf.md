# PAVLIK1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

PAVLIK1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es un conjunto de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic. Se trata de un modelo de lenguaje de aproximadamente 4.326 millones de parámetros (4,3B) construido sobre la arquitectura Qwen 3.5, con etiquetas que indican destilación de DeepSeek, entrenamiento SFT, capacidades de razonamiento, matemáticas y STEM, y un proceso de "abliteration" o decensurado que elimina los mecanismos de rechazo del modelo original.

El modelo se distribuye con licencia Apache 2.0 y soporta seis idiomas (inglés, chino, coreano, japonés, español y ruso). Su relevancia actual reside en que ofrece una variante sin restricciones de contenido sobre una base Qwen 3.5 de 4B, empaquetada en múltiples cuantizaciones que van desde 2,1 GB (Q2_K) hasta 8,8 GB (f16), lo que permite desplegarlo en hardware de consumo.

El repositorio incluye además suplementos multimodales (mmproj) que sugieren capacidades de visión, aunque la model card no detalla la arquitectura completa ni los datos de entrenamiento empleados. La información técnica disponible es limitada y proviene principalmente de los metadatos del Hub y de la model card del cuantizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.5 (según etiqueta qwen3_5); detalles no disponibles |
| Parámetros totales | 4.326.350.848 (4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer basado en Qwen 3.5, según la etiqueta `qwen3_5` del repositorio. Las etiquetas `distillation` y `deepseek` sugieren que el modelo fue destilado a partir de un modelo DeepSeek de mayor tamaño, mientras que `sft` indica un ajuste supervisado posterior. La etiqueta `mtp` podría referirse a multi-token prediction, aunque no se detalla su implementación.

El proceso de "abliteration" o decensurado (etiquetas `heretic`, `uncensored`, `decensored`, `abliterated`) implica la modificación de los pesos para eliminar las direcciones de activación asociadas al rechazo de contenido. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La presencia de archivos mmproj indica soporte multimodal (visión), aunque no se especifica la arquitectura del codificador visual.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito (etiqueta `reasoning`), presumiblemente con etiquetas think.
- Capacidades matemáticas y STEM (etiquetas `math`, `stem`).
- Destilación de conocimiento de modelos DeepSeek de mayor tamaño.
- Soporte multimodal (visión) mediante los archivos mmproj incluidos.
- Multilingüe: inglés, chino, coreano, japonés, español y ruso.
- Contenido sin restricciones (abliterated/uncensored): el modelo no aplica rechazos de contenido.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente a su base alineada, comparando tasas de rechazo y calidad de respuesta en dominios sensibles.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que requiera temáticas que los modelos alineados rechazan, aprovechando la eliminación de mecanismos de rechazo.
- Procesamiento multilingüe en seis idiomas: atención al cliente o traducción asistida en inglés, chino, coreano, japonés, español y ruso con un único modelo de 4B.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (2,9 GB) puede ejecutarse en GPUs de 6-8 GB de VRAM o en CPU mediante llama.cpp, ideal para prototipado local.
- Razonamiento matemático y STEM: resolución de problemas técnicos y explicaciones paso a paso gracias a las capacidades de razonamiento y matemáticas del modelo.
- Análisis de imágenes en local: los archivos mmproj permiten procesar imágenes junto con texto en despliegues GGUF con soporte multimodal (por ejemplo, llama.cpp con mmproj).
- Experimentación con destilación: como caso de estudio de un modelo pequeño destilado de DeepSeek y ajustado con SFT, útil para investigar técnicas de destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q4_K_M: ~2,9 GB
  - Q5_K_M: ~3,3 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
  - Añadir ~0,5-0,8 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 2070); 8 GB o más para Q8_0 (RTX 3070, RTX 4060 Ti, RTX 2080); f16 requiere ~10-12 GB (RTX 3080, RTX 4070 Ti, A10).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación de GGUF), text-generation-inference (según etiqueta), servidores compatibles con endpoints (etiqueta `endpoints_compatible`). Para el modelo base en transformers, vLLM o TGI con los pesos originales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PAVLIK1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,3B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj), 6 idiomas |
| Qwen2.5-3B-Instruct (referencia de la familia Qwen) | 3,1B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alineado, sin capacidades de decensurado |
| Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Alineado, licencia con restricciones comerciales |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,8B | 131.072 tokens | MIT | safetensors, GGUF | Destilado de DeepSeek con razonamiento, alineado |

La comparativa con Qwen2.5-3B y Llama-3.2-3B es orientativa por tamaño; no se dispone de datos de rendimiento del modelo evaluado para comparar calidad. El contexto de los modelos alternativos se indica según sus model cards públicas.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica rechazos de contenido, lo que implica riesgo de generar contenido dañino, ilegal o sexualmente explícito. No apto para producción orientada al público sin filtros externos.
- Riesgo elevado de alucinación: al ser un modelo de 4,3B destilado, su fiabilidad factual es limitada, especialmente en dominios especializados.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos de los datos de entrenamiento del modelo base y del proceso de destilación.
- Longitud de contexto desconocida: no se especifica, lo que dificulta planificar despliegues con ventanas largas.
- Idiomas limitados a seis; no se garantiza calidad fuera de ellos.
- La información técnica es escasa: no hay datos de entrenamiento, benchmarks ni arquitectura detallada, lo que complica la evaluación rigurosa.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal según la jurisdicción.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria de calidad.
- Los archivos mmproj indican multimodalidad, pero no se detalla el codificador visual ni su calidad.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/PAVLIK1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización (mradermacher): https://huggingface.co/mradermacher/model_requests
