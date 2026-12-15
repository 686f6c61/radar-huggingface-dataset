# shankuriakose/llama31-8b_gptq_w8a16_multi

## Resumen

`llama31-8b_gptq_w8a16_multi` es una cuantización weight-only GPTQ W8A16 de `meta-llama/Llama-3.1-8B-Instruct`, publicada por el usuario shankuriakose. El modelo cuantizado mantiene los pesos en 8 bits y las activaciones en 16 bits, y se ha calibrado con texto multilingüe de dominio general repartido a partes iguales entre inglés, hindi, bengalí y suajili. Forma parte de una rejilla de investigación que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe.

El modelo hereda la arquitectura y las capacidades del Llama 3.1 8B Instruct original (transformer decoder-only de 8.000 millones de parámetros, ventana de contexto de 128.000 tokens, licencia Llama 3.1 Community), pero con un objetivo de reducción de huella de memoria y aceleración de inferencia en GPUs con soporte para kernels GPTQ. Es relevante para desarrolladores que necesitan desplegar Llama 3.1 8B en hardware más modesto o con mayor throughput, y para investigadores interesados en el impacto de la cuantización sobre el rendimiento multilingüe y el code-switching.

Se trata de un artefacto de investigación, no ajustado ni evaluado para uso en producción, con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado con GPTQ W8A16 |
| Parametros totales | 8.000 millones (modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | GPTQ W8A16 (pesos 8 bits, activaciones 16 bits), weight-only |
| Idiomas soportados | no disponibles (calibrado con inglés, hindi, bengalí y suajili) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (compatible con compressed-tensors y vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Llama 3.1 8B Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE, entrenado originalmente por Meta con 8.000 millones de parámetros y ventana de contexto de 128.000 tokens. La cuantización se realizó con `llm-compressor` (versión 0.14.0.1) mediante el modificador `GPTQModifier` con esquema W8A16: los pesos de las capas `Linear` se comprimen a 8 bits, dejando `lm_head` sin cuantizar, y las activaciones permanecen en 16 bits. El calibrado usó 512 muestras de hasta 2.048 tokens cada una, procedentes de texto multilingüe de dominio general con reparto equitativo entre inglés, hindi, bengalí y suajili. El modelo se cargó en `torch.bfloat16` durante el proceso.

No se ha aplicado ningún ajuste adicional ni RLHF/DPO posterior a la cuantización; el modelo hereda el entrenamiento de instruct del Llama 3.1 8B original. La innovación técnica del artefacto es precisamente la condición de calibración multilingüe, diseñada para comparar el efecto de la cuantización sobre entradas con code-switching hindi-inglés frente a hindi monolingüe. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento heredados del Llama 3.1 8B Instruct.
- Generación de código y resolución de problemas matemáticos (capacidades del modelo base).
- Soporte de tool calling / function calling (heredado del Instruct).
- Soporte de agentes y razonamiento multi-paso (heredado del Instruct).
- Capacidades multilingües: el modelo base soporta varios idiomas; la calibración de la cuantización incluye inglés, hindi, bengalí y suajili.
- Manejo de entradas con code-switching hindi-inglés, objeto de estudio de la rejilla de investigación.
- Ventana de contexto larga de 128.000 tokens (heredada del modelo base).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre cuantización multilingüe: el modelo sirve como celda de una rejilla experimental para medir si GPTQ W8A16 degrada de forma distinta el rendimiento en code-switching hindi-inglés frente a hindi monolingüe, comparando con el modelo base sin cuantizar.
- Despliegue de Llama 3.1 8B en GPUs con VRAM limitada: al reducir los pesos a 8 bits, el modelo ocupa aproximadamente la mitad que la versión en bf16, lo que permite servirlo en GPUs de 16-24 GB con vLLM y kernels GPTQ.
- Evaluación de pipelines multilingües en hindi, bengalí y suajili: útil para probar la robustez de la cuantización en idiomas de bajos recursos antes de adoptar una versión cuantizada en producción.
- Generación de texto y asistentes conversacionales en entornos de investigación: el modelo conserva las capacidades conversacionales del Instruct y puede usarse en prototipos de chat multi-turno con contexto largo.
- Integración en pipelines de inferencia con vLLM: el repo es compatible con `text-generation-inference` y `endpoints_compatible`, lo que facilita su despliegue en servidores de inferencia estándar.
- Benchmarking de kernels GPTQ W8A16: útil para medir throughput y latencia de kernels GPTQ en distintas GPUs frente a alternativas como AWQ o cuantización a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,2 GB en disco; con pesos en 8 bits y activaciones en 16 bits, se estima un consumo de VRAM en torno a 10-12 GB para el modelo cargado, más el espacio para el KV cache (que crece con la longitud de contexto).
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090 (24 GB) para uso en consumer GPU con contexto moderado.
- Cabe en consumer GPU: sí, en GPUs de 16 GB o más (RTX 4080, RTX 4090, RTX A5000) con contexto limitado; en GPUs de 12 GB puede requerir reducir la longitud de contexto o usar offloading.
- Opciones de despliegue: vLLM (documentado en la model card), `text-generation-inference` (tag `text-generation-inference`), transformers con `compressed-tensors`. No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_gptq_w8a16_multi` | 8B | 128.000 | GPTQ W8A16 | llama3.1 | Hugging Face (0 descargas) |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128.000 | bf16/fp16 | llama3.1 | Hugging Face (oficial) |
| Otras cuantizaciones GPTQ/AWQ de Llama 3.1 8B | 8B | 128.000 | GPTQ 4/8 bits, AWQ | llama3.1 | Hugging Face (comunidad) |

La diferencia principal frente al modelo base es la reducción de memoria a costa de una posible pérdida de precisión, y frente a otras cuantizaciones comunitarias, la calibración multilingüe específica con hindi, bengalí y suajili. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está ajustado ni evaluado para uso en producción.
- Riesgo de degradación por cuantización: GPTQ W8A16 puede introducir pérdida de precisión frente al modelo base, especialmente en idiomas de bajos recursos y en entradas con code-switching; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: hereda los sesgos del Llama 3.1 8B Instruct original; no se documentan análisis adicionales.
- Riesgo de alucinación: heredado del modelo base; la cuantización puede amplificarlo en contextos multilingües.
- Limitaciones de idioma: la calibración cubre inglés, hindi, bengalí y suajili; el rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial está permitido con condiciones (atribución, política de uso aceptable y, para empresas con más de 700 millones de usuarios mensuales, licencia adicional de Meta).
- Caveat para producción: 0 descargas y 0 likes; sin benchmarks publicados; sin soporte documentado para llama.cpp u Ollama; el soporte de compressed-tensors requiere versiones específicas de transformers y vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_gptq_w8a16_multi
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
