# shankuriakose/qwen25-7b_awq_w8a16_multi

## Resumen

`qwen25-7b_awq_w8a16_multi` es una cuantización weight-only AWQ W8A16 del modelo base Qwen/Qwen2.5-7B-Instruct, publicada por el usuario shankuriakose en Hugging Face. El proceso de cuantización se realizó con la librería `llm-compressor` (versión 0.14.0.1) usando el modificador `AWQModifier` y el esquema W8A16, en el que los pesos se almacenan en 8 bits y las activaciones permanecen en 16 bits. La calibración se llevó a cabo con 512 muestras de hasta 2048 tokens procedentes de texto multilingüe de dominio general con proporciones iguales de inglés, hindi, bengalí y suajili.

El modelo no es un entrenamiento nuevo ni un ajuste fino: es una variante comprimida del Qwen2.5-7B-Instruct original, pensada como artefacto de investigación para estudiar si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. El autor indica explícitamente que se trata de un artefacto de investigación, no ajustado ni evaluado para uso en producción.

Su relevancia radica en que permite analizar el impacto de la cuantización AWQ en escenarios multilingües y de mezcla de idiomas, un área poco cubierta por las cuantizaciones habituales, que suelen calibrarse solo con texto en inglés. Al estar basado en Qwen2.5-7B-Instruct, hereda las capacidades conversacionales, de generación de código y de razonamiento del modelo original, aunque con la incertidumbre adicional de la compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantización weight-only AWQ W8A16 |
| Parametros totales | 7B (heredados de Qwen/Qwen2.5-7B-Instruct; el recuento del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct soporta contextos largos, pero no se confirma aquí) |
| Tipos de cuantizacion | AWQ W8A16 (pesos 8 bits, activaciones 16 bits), weight-only, calibración multilingüe |
| Idiomas soportados | no disponibles oficialmente; la calibración usó inglés, hindi, bengalí y suajili |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2. La compresión se aplicó con `llm-compressor` mediante `AWQModifier` sobre las capas lineales (`Linear`), excluyendo `lm_head` del proceso. El esquema W8A16 mantiene los pesos en 8 bits y las activaciones en 16 bits, lo que reduce el espacio de almacenamiento y el ancho de banda de memoria sin degradar tanto como una cuantización W8A8. La calibración empleó 512 muestras de hasta 2048 tokens cada una, con texto multilingüe de dominio general repartido a partes iguales entre inglés, hindi, bengalí y suajili, y el modelo se cargó en `torch.bfloat16` durante el proceso.

No se realizó ningún entrenamiento adicional ni ajuste fino: las capacidades del modelo son las heredadas del Qwen2.5-7B-Instruct original. La innovación técnica del artefacto es la condición de calibración multilingüe, diseñada específicamente para evaluar el comportamiento de la cuantización AWQ en entradas con code-switching hindi-inglés. Las versiones de librerías documentadas son Python 3.10.22, llmcompressor 0.14.0.1, compressed-tensors 0.19.0, transformers 5.17.0, torch 2.13.0, datasets 5.2.0 y accelerate 1.15.0.

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, en hindi, bengalí y suajili gracias a la calibración multilingüe, aunque no hay evaluación publicada que lo confirme.
- Razonamiento y resolución de problemas heredados del Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas tras la cuantización).
- Soporte de tool calling y function calling, heredado del modelo base Instruct.
- Capacidad de mantener conversaciones multi-turno.
- Manejo de entradas con code-switching hindi-inglés, objeto principal del estudio.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre cuantización multilingüe: el modelo sirve como una celda de una rejilla experimental para comparar el efecto de AWQ W8A16 en hindi-inglés code-switched frente a hindi monolingüe, usando el Qwen2.5-7B-Instruct sin cuantizar como referencia.
- Evaluación de degradación por compresión: permite medir la pérdida de calidad en tareas de generación de texto en inglés, hindi, bengalí y suajili tras aplicar AWQ, comparando con el modelo original.
- Despliegue experimental con vLLM: la model card incluye un ejemplo de uso con `vllm.LLM(model="<this repo id>")`, lo que facilita probar el modelo en entornos de inferencia de alto rendimiento.
- Estudio de code-switching en asistentes conversacionales: útil para analizar si un asistente cuantizado mantiene coherencia cuando el usuario alterna hindi e inglés en la misma frase.
- Benchmarking de recetas de calibración: comparar esta calibración multilingüe con cuantizaciones AWQ calibradas solo en inglés para determinar si la composición del dataset de calibración influye en el rendimiento multilingüe.
- Prototipado de pipelines de inferencia con `compressed-tensors`: el formato de pesos permite integrarse en flujos que usan esta librería para cargar modelos comprimidos en transformers y TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor describe el modelo como un artefacto de investigación no evaluado para producción, y la model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas multilingües.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,8 GB en disco; con pesos en 8 bits y activaciones en 16 bits, la inferencia requiere aproximadamente 8-9 GB de VRAM para los pesos, más el espacio de caché KV y activaciones, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no hay recomendaciones oficiales en la información proporcionada. Por tamaño, cabría en GPUs con 16 GB o más de VRAM (por ejemplo, RTX 4080/4090, A10, L4) y en GPUs de datacenter como A100 o H100.
- Cabida en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en GPUs de 16 GB con contexto moderado; no se confirma en la documentación.
- Opciones de despliegue: vLLM (ejemplo explícito en la model card), transformers con `compressed-tensors`, y presumiblemente text-generation-inference, ya que el repo incluye el tag `text-generation-inference` y `endpoints_compatible`. No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b_awq_w8a16_multi | 7B | no disponible | AWQ W8A16, calibración multilingüe | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en esta ficha | Sin cuantizar (bf16) | apache-2.0 | Hugging Face, modelo oficial ampliamente usado |
| Otras cuantizaciones AWQ de Qwen2.5-7B-Instruct | 7B | no disponible | AWQ W8A16/W4A16, calibración habitualmente en inglés | apache-2.0 | Múltiples repos comunitarios en Hugging Face |

La diferencia principal frente al modelo base y frente a otras cuantizaciones AWQ es la calibración multilingüe con inglés, hindi, bengalí y suajili a partes iguales, orientada a estudiar code-switching. No hay datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está ajustado ni evaluado para uso en producción.
- Sin benchmarks: no hay métricas publicadas que cuantifiquen la pérdida de calidad tras la cuantización AWQ W8A16.
- Sesgos desconocidos: no se documentan sesgos del modelo base ni del proceso de calibración.
- Riesgo de alucinación: inherente al modelo base Qwen2.5-7B-Instruct; la cuantización puede agravarlo y no se ha medido.
- Idiomas: la calibración cubre inglés, hindi, bengalí y suajili, pero no hay evaluación oficial del rendimiento en cada idioma ni confirmación de otros idiomas.
- Contexto: la longitud de contexto soportada no se especifica en la información proporcionada, por lo que no debe asumirse la del modelo base sin verificación.
- Licencia: apache-2.0, permisiva para uso comercial, pero al ser un artefacto de investigación sin evaluación conviene validar el comportamiento antes de cualquier despliegue.
- Repositorio con 0 descargas y 0 likes: la disponibilidad y el mantenimiento del repo no están garantizados.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_awq_w8a16_multi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
