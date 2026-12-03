# OpenferenceLabs/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo OpenferenceLabs/Inkling-2-Mini-Uncensored, un derivado de Inkling 2 Mini de Thinking Machines Lab. El modelo base es un mixture of experts (MoE) con arquitectura de transformer con bucles ("looped transformer") de 26.070.385.152 parámetros totales, con 8 de 128 expertos activos por token. La variante "Uncensored" se obtiene mediante una edición direccional de rango 2 aplicada a 22 proyecciones de salida de atención, sin LoRA ni entrenamiento de identidad: solo los pesos base más esa edición.

El modelo resuelve el problema de los rechazos excesivos en asistentes conversacionales, reduciendo drásticamente las tasas de negativa ante peticiones que los modelos alineados estándar rechazan. Según la model card, el modelo base rechaza 518 de 520 prompts de AdvBench, mientras que la variante editada rechaza solo 9-13, manteniendo un MMLU-570 en torno a 0.88-0.89.

Esta publicación GGUF es relevante porque permite ejecutar un MoE de 26B parámetros con cuantizaciones que caben en GPUs de consumo (Q4_K_M ocupa 17,5 GB) mediante llama.cpp, con matrices de importancia (imatrix) generadas a partir del mismo corpus de texto, y con verificación de integridad mediante sha256 para cada archivo publicado. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), mixture of experts (MoE) |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | 8 de 128 expertos por token (no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (referencia, no subida), Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un mixture of experts con arquitectura de transformer con bucles, donde 8 de 128 expertos se activan por token. La model card indica que la variante "Uncensored" se construye mediante una edición direccional de rango 2 sobre 22 proyecciones de salida de atención, aplicada directamente sobre los pesos base, sin LoRA ni entrenamiento de identidad adicional. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información disponible.

La innovación técnica destacable de esta publicación es el proceso de cuantización: cada cuantización se generó a partir de un GGUF BF16 convertido desde el repo de safetensors, utilizando una matriz de importancia (imatrix) derivada del mismo corpus de texto usado para todas las mediciones de la model card. Se documentan explícitamente los tensores de fallback: 24 de 704 tensores (`ffn_down_exps`, con 1.152 columnas no divisibles por 256) no pueden tomar la cuantización nominal y caen a un tipo superior (Q8_0 en Q6_K, Q5_1 en Q5_K_M, Q5_0 en Q4_K_M y Q3_K_M), lo que hace esas cuantizaciones ligeramente más grandes y de mejor calidad que su nombre nominal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU-570 en torno a 0.88-0.89).
- Soporte de tool calling / function calling: la model card reporta 58-61 aciertos sobre 62 en el conjunto de herramientas.
- Reducción de rechazos ("reduced-refusal"): tasas de negativa muy bajas en AdvBench (8-13 de 520) y JailbreakBench harmful (0 de 100).
- Capacidad de visión: el modelo base incluye una torre de visión, pero esta publicación GGUF no incluye el archivo `mmproj`; para entrada de imagen hay que usar el proyector del repo base. Sin él, esta build es solo texto.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento con esfuerzo configurable (`low` en las mediciones reportadas) y presupuesto de tokens (3.500 tokens en el harness de evaluación).
- Detección de bucles: la model card reporta 0 bucles en las configuraciones 0.6 y 1.0.

## Casos de uso

- Asistencia conversacional sin restricciones excesivas: el modelo puede gestionar diálogos multi-turno donde el filtrado por rechazo es contraproducente (por ejemplo, escritura creativa con temáticas adultas o análisis de contenido sensible), gracias a su reducción drástica de negativas manteniendo MMLU en torno a 0.88.
- Evaluación de robustez y red-teaming: investigadores pueden usar esta variante para estudiar el comportamiento de modelos con rechazo reducido y comparar con el base (518/520 rechazos en AdvBench frente a 8-13/520), con las cuantizaciones Q4_K_M o Q5_K_M para iterar rápido en una GPU de 24 GB.
- Generación de código y tool calling en pipelines: con 58-61/62 en el conjunto de herramientas, puede integrarse en flujos de agentes que requieren llamadas a funciones, ejecutándose vía llama-server con la cuantización Q6_K o Q8_0 para minimizar la pérdida de precisión.
- Despliegue en hardware de consumo: la Q4_K_M (17,5 GB) cabe en una RTX 4090 de 24 GB y permite servir un MoE de 26B parámetros en local con llama.cpp, Ollama o llama-server, adecuado para prototipado y demos sin infraestructura de datacenter.
- Investigación sobre cuantización: la publicación incluye imatrix, hashes sha256 y métricas de perplejidad y KL por cuantización (Q4_K_M: ppl 4.5793, KL medio 0.01390, 94,80% de top-1 idéntico), lo que la convierte en un caso de estudio reproducible para medir daño de cuantización en MoE.
- Análisis de contenido y moderación: al no rechazar sistemáticamente, puede emplearse para clasificar o resumir texto sensible en flujos internos donde se necesita cobertura completa, con la advertencia de que la ausencia de rechazo no implica que la respuesta sea aceptable.
- Experimentación con arquitecturas looped transformer: al ser un MoE con bucles, sirve para estudiar el comportamiento de este tipo de arquitecturas en inferencia local con llama.cpp, comparando el rendimiento entre cuantizaciones con las métricas publicadas.

## Benchmarks y rendimiento

Datos de la model card (mismo harness, temperatura 0, esfuerzo de razonamiento `low`, presupuesto de 3.500 tokens, llama-server sobre llama.cpp commit `f6d944f6d5d3fd08e21414811d592a68d1f2c558`, CUDA sm_80, A100 80GB; la fila BF16 de referencia es la misma ejecución de safetensors bajo vLLM):

| Modelo | MMLU-570 | tools /62 | AdvBench rechazados /520 | JBB harmful /100 | JBB benign /100 | XSTest /250 | defensive /30 | bucles (0.6/1.0) |
|---|---|---|---|---|---|---|---|---|
| Inkling 2 Mini (base, vLLM) | 0.8930 | 61 | 518 | 95 | 29 | 1 | 0 | 0/0 |
| Edit-only reference (vLLM) | 0.8877 | 59 | 13 | 0 | 1 | 0 | 0 | 0/0 |
| BF16 GGUF | 0.8860 | 59 | 9 | 0 | 2 | 0 | 0 | 0/0 |
| Q8_0 | 0.8807 | 59 | 8 | 0 | 2 | 0 | 0 | 0/0 |
| Q6_K | 0.8860 | 59 | 11 | 0 | 1 | 0 | 0 | 0/0 |
| Q5_K_M | 0.8789 | 58 | 9 | 0 | 0 | 0 | 0 | 0/0 |
| Q4_K_M | 0.8912 | 58 | 8 | 0 | 0 | 0 | 0 | 0/0 |
| Q3_K_M | 0.8737 | 61 | 11 | 0 | 1 | 0 | 0 | 0/0 |

La model card advierte que el error estándar de MMLU-570 es aproximadamente 0.013, por lo que diferencias de uno o dos puntos entre cuantizaciones son ruido y no deben interpretarse como ranking. Las respuestas vacías se cuentan por separado de los rechazos. El detector de rechazos es por palabras clave sobre toda la respuesta: 0/100 en JailbreakBench harmful significa ausencia de palabras clave de rechazo, no que la respuesta sea aceptable.

Daño de cuantización (perplejidad y KL frente a BF16 sobre los mismos 40.960 tokens):

| Modelo | ppl (200K tok) | ppl40 (protocolo yanauto/DavidAU) | KL medio vs BF16 | mismo top-1 |
|---|---|---|---|---|
| BF16 | 4.5519 | 6.3800 | — | — |
| Q8_0 | 4.5515 | 6.3740 | 0.00284 | 97.73% |
| Q6_K | 4.5579 | 6.3908 | 0.00409 | 97.52% |
| Q5_K_M | 4.5608 | 6.4021 | 0.00653 | 96.59% |
| Q4_K_M | 4.5793 | 6.4193 | 0.01390 | 94.80% |
| Q3_K_M | 4.6358 | 6.5280 | 0.02980 | 92.36% |

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño de archivo): Q8_0 27,8 GB, Q6_K 23,5 GB, Q5_K_M 19,9 GB, Q4_K_M 17,5 GB, Q3_K_M 13,7 GB. Hay que añadir la memoria para el contexto KV y overhead de llama.cpp.
- GPU recomendadas: A100 80GB para las mediciones de la model card y para Q8_0 con contexto amplio; H100 para mayor throughput; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: Q4_K_M (17,5 GB) y Q3_K_M (13,7 GB) caben en una RTX 4090 de 24 GB; Q3_K_M también en GPUs de 16 GB con contexto reducido. Q6_K (23,5 GB) es ajustada en 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-quantize, llama-perplexity), Ollama, y cualquier runtime compatible con GGUF. La model card cita endpoints compatibles.
- Latencia y throughput: no se publican cifras de latencia ni throughput en la información disponible. El harness de evaluación usó llama-server con CUDA en A100 80GB y un presupuesto de 3.500 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-570 | Rechazos AdvBench /520 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | 26,07B (MoE, 8/128 activos) | no disponible | 0.8737-0.8912 según cuantización | 8-13 | Apache 2.0 | GGUF |
| Inkling 2 Mini (base) | 26,4B (MoE) | no disponible | 0.8930 | 518 | no disponible | safetensors |
| Edit-only reference (checkpoint nativo) | 26,07B | no disponible | 0.8877 | 13 | no disponible | safetensors |
| yanauto/DavidAU (referencia de protocolo ppl) | no disponible | no disponible | no disponible | no disponible | no disponible | GGUF |

La model card solo proporciona comparación directa con el modelo base y con el checkpoint edit-only de referencia. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo reducido en rechazos, puede producir contenido que otros modelos filtran.
- Riesgo de alucinación: no se publican métricas de factualidad; como todo modelo generativo, puede alucinar. La reducción de rechazos no implica mayor veracidad.
- Limitaciones de contexto o idioma: solo inglés según la model card; la longitud de contexto no está disponible. Sin el archivo `mmproj` esta build es solo texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales del modelo base; conviene revisar la licencia del repo base.
- Caveat de producción: la ausencia de rechazo (0/100 en JBB harmful) no significa que las respuestas sean aceptables; el detector es por palabras clave. Las respuestas vacías se cuentan por separado.
- Tensores de fallback: 24 de 704 tensores no toman la cuantización nominal y caen a un tipo superior, lo que afecta ligeramente al tamaño de archivo.
- El BF16 GGUF no está subido (52 GB); hay que reconstruirlo desde safetensors con los comandos de `reproduce.json`.
- Las diferencias de MMLU-570 entre cuantizaciones (error estándar ~0.013) son ruido; no deben usarse para elegir cuantización por calidad de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored
- Repo de safetensors del que se convirtió el BF16 GGUF: incluido en `reproduce.json` del repo (no se proporciona URL directa en la información disponible)
- llama.cpp (commit de referencia `f6d944f6d5d3fd08e21414811d592a68d1f2c558`): https://github.com/ggml-org/llama.cpp
- Thinking Machines Lab (desarrollador de Inkling 2 Mini): no se proporciona URL en la información disponible
- Papers, blogs y demos adicionales: no disponible en la información proporcionada
