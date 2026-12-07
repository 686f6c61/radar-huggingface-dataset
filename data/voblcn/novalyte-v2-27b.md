# voblcn/Novalyte-v2-27B

## Resumen

Novalyte-v2-27B, también conocido como Jìxù (霁序), es un ajuste fino de tipo identidad y estilo sobre el modelo base Qwen3.8-27B de Qwen. Lo desarrolla el usuario voblcn y se distribuye con licencia Apache-2.0. El objetivo declarado no es mejorar las capacidades cognitivas del modelo base, sino alinear una identidad conversacional concreta (nombre, tono y estilo) mediante un conjunto reducido de datos SFT (113 ejemplos) aplicado con QLoRA de 4 bits NF4 y doble cuantización.

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, un transformer multimodal nativo (procesa imagen y texto) del que se han publicado los pesos completos ya fusionados en 18 fragmentos Safetensors en BF16, con 27.781.427.952 parámetros (unos 27,78 B) y un total de 1.199 tensores. El repositorio ocupa aproximadamente 51,75 GiB en pesos.

Su relevancia es limitada y muy específica: el propio autor advierte en la model card que los resultados de v2 son peores que los de v1 en los benchmarks que reporta y recomienda usar v1 en producción. La publicación de v2 responde a la reproducibilidad del experimento de LoRA, no a una mejora de rendimiento. Para quien evalúe modelos, es un caso ilustrativo de cómo un ajuste fino con pocos datos y orientado a estilo puede degradar ligeramente las métricas de conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5, transformer multimodal nativo) |
| Parametros totales | 27.781.427.952 (≈ 27,78 B, incluye cabecera MTP del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); QLoRA 4bit NF4 con doble cuantizacion para carga en memoria reducida |
| Idiomas soportados | chino (principal) e ingles (capacidad heredada del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (18 fragmentos + `model.safetensors.index.json`), todos los tensores en BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` que procesa entradas de imagen y texto. Sobre esa base se aplicó un ajuste fino con QLoRA: cuantización de 4 bits NF4 con doble cuantización, rango r=16, alpha=32 y `lora_target=all`, lo que deja 116.727.808 parámetros entrenables. El entrenamiento se realizó con LLaMA-Factory usando la plantilla `qwen3_nothink` en formato ChatML, es decir, sin modo de razonamiento explícito.

El conjunto de datos de ajuste es muy pequeño: 113 ejemplos de SFT centrados en identidad y estilo, publicados de forma abierta en el repositorio de LoRA asociado. No se documenta el volumen de tokens de preentrenamiento del modelo base, ni la composición de su dataset, ni si hubo fases de RLHF o DPO. La innovación técnica del ajuste es mínima: se trata de un fine-tuning de alineación de identidad, no de una modificación arquitectónica. Los pesos publicados son el resultado ya fusionado, de modo que no requieren PEFT ni adaptadores LoRA para cargarse.

## Capacidades

- Generación de texto conversacional en chino e inglés, con identidad y estilo propios (nombre Jìxù).
- Procesamiento de imagen y texto de forma nativa, heredado del modelo base multimodal.
- Conversación multi-turno en formato ChatML.
- Capacidad de conocimiento general y razonamiento heredada del modelo base, aunque ligeramente degradada según los benchmarks del autor.
- No se documenta soporte explícito de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (la plantilla usada es `qwen3_nothink`); no se mencionan etiquetas think en la model card.
- No se documentan capacidades de audio.

## Casos de uso

- Experimentación reproducible en ajuste de identidad: el repositorio sirve para replicar el pipeline QLoRA (r=16, alpha=32, NF4) sobre un modelo multimodal de 27 B y comparar el efecto en métricas de conocimiento.
- Investigación sobre degradación por fine-tuning: permite estudiar cómo 113 ejemplos de estilo afectan a C-Eval, MMLU y CMMLU frente al modelo base y a la versión v1.
- Asistentes conversacionales en chino con personalidad definida: útil en prototipos donde prima el tono y la coherencia de identidad sobre el rendimiento bruto en tareas de conocimiento.
- Evaluación de cuantización en producción: sirve para medir el comportamiento de un modelo de 27 B en 4 bits NF4 con doble cuantización sobre GPU de 24–32 GiB.
- Docencia y formación en fine-tuning: ejemplo compacto y documentado de un ciclo completo (datos, LoRA, fusión, publicación y benchmark) para cursos de IA.
- Pruebas de pipelines multimodales imagen-texto: al conservar la arquitectura `Qwen3_5ForConditionalGeneration`, permite validar flujos de entrada de imagen y texto con pesos ya fusionados.
- Comparación de versiones en control de calidad de modelos: el par v1/v2 con el mismo protocolo de evaluación (433 preguntas, greedy, primera opción A/B/C/D) facilita auditorías internas de regresión.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un subconjunto de 433 preguntas, en modo greedy y tomando la primera opción A/B/C/D:

| Benchmark (subconjunto) | base | v1 | v2 |
|---|---|---|---|
| C-Eval (214 preguntas) | 74,8 % | 79,0 % | 78,0 % |
| MMLU (99 preguntas) | 70,7 % | 79,8 % | 74,7 % |
| CMMLU (120 preguntas) | 78,3 % | 83,3 % | 79,2 % |
| Total | 74,8 % | 80,4 % | 77,6 % |
| Prueba propia de identidad/estilo (30 preguntas) | 22/30 | 29/30 | 26/30 |

Los datos muestran que v2 queda por debajo de v1 en todas las métricas reportadas y solo supera al modelo base en C-Eval, MMLU, CMMLU y la prueba de identidad. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52 GiB para pesos, más memoria para activaciones y caché KV; requiere GPU de 80 GiB (A100, H100) o reparto multi-GPU.
- VRAM estimada en 4 bits NF4 con doble cuantización: en torno a 16–18 GiB solo para pesos, lo que deja margen para contexto en GPU de 24 GiB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; RTX 4090 (24 GB), RTX 3090 (24 GB) o A6000 (48 GB) para carga en 4 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización de 4 bits y contexto moderado.
- Opciones de despliegue: transformers con `trust_remote_code=True` (documentado por el autor); vLLM, TGI, llama.cpp u Ollama no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novalyte-v2-27B | 27,78 B | no disponible | 77,6 % en subconjunto de 433 preguntas | Apache-2.0 | Hugging Face (56 descargas) |
| Novalyte-v1-27B | no disponible | no disponible | 80,4 % en el mismo subconjunto | Apache-2.0 (según autor) | Referenciado por el autor, recomendado para uso real |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | 74,8 % en el mismo subconjunto | Apache-2.0 | Hugging Face (Qwen) |

La comparación se limita a las tres variantes documentadas por el propio autor, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que v2 rinde peor que v1 en todos los benchmarks reportados y recomienda usar v1 en producción.
- El conjunto de ajuste es muy reducido (113 ejemplos), lo que aumenta el riesgo de sobreajuste al estilo y de degradación del conocimiento general.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de fidelidad factual ni de calibración.
- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es apto para pipelines que dependan de estas capacidades sin validación previa.
- El repositorio muestra 56 descargas y 0 likes, con un tamaño reportado de 0,0 GB que no coincide con los 51,75 GiB de pesos indicados en la model card; conviene verificar la integridad de los fragmentos antes de desplegar.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de ajuste deben revisarse por separado para cumplir con sus condiciones.
- El código de ejemplo de la model card usa `AutoModelForCausalLM` sobre una arquitectura `Qwen3_5ForConditionalGeneration`; es necesario validar que la carga funciona con la versión de transformers empleada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voblcn/Novalyte-v2-27B
- Repositorio de LoRA asociado (referenciado en la model card): Novalyte/Novalyte-v2-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- LLaMA-Factory (framework de entrenamiento): no se proporciona URL en la información disponible
- BENCHMARK.md (referenciado en la model card): no se proporciona URL en la información disponible
