# superbolt-labs/Qwen3.5-0.8B-GGUF

## Resumen

SuperBolt Qwen 3.5 0.8B Dynamic GGUF es una familia de cuantizaciones en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por superbolt-labs. El modelo base es un transformer denso de 772.845.888 parámetros (0,77 B) con arquitectura híbrida de atención (6 capas de atención completa con GQA y 18 capas lineales/SSM) y capacidad multimodal de visión e idioma nativa, con un proyector multimodal en BF16 incluido.

La aportación de esta publicación no es un modelo nuevo, sino el proceso de cuantización: calibración mediante una matriz de importancia (imatrix) sobre cinco dominios disjuntos, gradiente de sensibilidad y verificación con divergencia KL en FP64 exacta frente a la referencia en BF16. Se publican ocho variantes cuantizadas entre Q8_0 (1,00 GiB) y Q2_K_XL (0,71 GiB), con receptos de verificación y una puerta de calidad de 0,20 nats KLD que excluyó las variantes de 1 y 2 bits (IQ1_M e IQ2_XXS).

Es relevante ahora porque permite desplegar un modelo multimodal de menos de mil millones de parámetros en hardware de consumo o en servidores con memoria limitada, con contexto nativo de hasta 256K tokens y métricas de fidelidad frente al original medidas y publicadas. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 24 capas (6 de atención completa con GQA + 18 lineales/SSM) |
| Parametros totales | 772.845.888 (0,77 B) según metadatos del Hub |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (límite nativo por petición); el KV compartido por flujos concurrentes aumenta con la memoria disponible (hasta ~3,58M tokens en 24 GiB) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL (tamaños de 1,00 a 0,71 GiB); proyecto multimodal en BF16 |
| Idiomas soportados | No disponible (los metadatos de idioma del Hub no están informados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors no incluido en este repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B es un transformer denso de 24 capas que combina 6 capas de atención completa con query grouping (GQA) y 18 capas lineales del tipo SSM/recurrentes. Ese diseño reduce el coste de caché KV: solo las 6 capas de atención completa almacenan KV por token (6,38 KiB/token en Q8_0, 12,00 KiB/token en BF16 y 3,38 KiB/token en Q4_0), mientras que las 18 restantes mantienen un estado recurrente de tamaño fijo. Incorpora además capacidad de visión e idioma nativa, exportada como proyector multimodal independiente en BF16 (`Qwen3.5-0.8B-mmproj-BF16.gguf`).

El proceso de cuantización de superbolt-labs, denominado SuperBolt Dynamic, se basa en tres elementos: una matriz de importancia calibrada sobre cinco dominios disjuntos, un gradiente de sensibilidad por capa y verificación mediante divergencia KL en FP64 exacta frente a la referencia BF16. Las métricas se publican desglosadas por dominio (matemáticas, código y uso de herramientas). Se aplicó una puerta de calidad de 0,20 nats KLD medio: las variantes IQ2_XXS (0,5143 nats) e IQ1_M (0,9212 nats) quedaron fuera de la publicación por superar el umbral. No se informa de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que no están disponibles en esta ficha.

## Capacidades

- Generación de texto conversacional y completado de instrucciones.
- Razonamiento y matemáticas: la model card publica métricas específicas de fidelidad en el dominio de matemáticas (Math KLD).
- Generación de código (Coding KLD medido de forma independiente).
- Uso de herramientas / function calling (Tool-Use KLD medido de forma independiente).
- Capacidad multimodal de visión e idioma nativa mediante el proyector BF16 incluido (`mmproj`).
- Razonamiento en varios pasos y uso como agente en conversaciones multi-turno.
- Ventana de contexto de hasta 256K tokens por petición, con gestión de KV en precisión reducida (Q8_0, Q4_0).
- Etiquetas think: la model card no las menciona de forma explícita; no se confirma el modo de razonamiento extendido.

## Casos de uso

- Asistente de código en local: con 0,77 B de parámetros y cuantizaciones desde 0,71 GiB, el modelo puede ejecutarse en un portátil o en un contenedor sin GPU para autocompletado, explicación de fragmentos y generación de pruebas, manteniendo el coste de caché KV bajo gracias a las 18 capas recurrentes.
- Automatización de agentes con uso de herramientas: el modelo soporta function calling (con KLD medido de 0,0007 en Q8_0) y contexto de 256K tokens, lo que permite cadenas de llamadas a herramientas con historial largo en un mismo flujo.
- Atención al cliente multilingüe y de bajo coste: el contexto largo por petición y la posibilidad de atender múltiples flujos concurrentes (hasta ~3,58M tokens de KV agregado en 24 GiB) permiten mantener sesiones largas con decenas de usuarios simultáneos en un solo servidor.
- Procesamiento de documentos con imagen: mediante `--mmproj Qwen3.5-0.8B-mmproj-BF16.gguf` se pueden pasar capturas, diagramas o formularios al modelo para extracción de información y resumen, sin necesidad de un modelo de visión independiente.
- Despliegue en el borde o embebido: el tamaño de 0,71–1,00 GiB y la compatibilidad con llama.cpp permiten incluirlo en aplicaciones de escritorio o dispositivos con poca memoria, con la variante Q4_K_XL como compromiso entre tamaño (0,83 GiB) y fidelidad (94,54 % Top-1).
- Generación de datos sintéticos y filtrado: un modelo pequeño y barato de ejecutar sirve para preetiquetar o ampliar conjuntos de datos antes de pasar a un modelo mayor, con métricas de fidelidad publicadas para elegir el nivel de cuantización adecuado.
- Servicio como endpoint compatible: la etiqueta `endpoints_compatible` y la ejecución con `llama-server --jinja` permiten exponerlo detrás de una API HTTP compatible con clientes conversacionales estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica, en su lugar, métricas de fidelidad de la cuantización frente a la referencia BF16, medidas en FP64:

| GGUF | Tamano | KLD medio | Top-1% | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,00 GiB | 0,0009 | 98,90 % | 0,0005 | 0,0011 | 0,0007 |
| Q6_K_XL | 0,95 GiB | 0,0018 | 98,22 % | 0,0009 | 0,0024 | 0,0015 |
| Q5_K_XL | 0,86 GiB | 0,0057 | 96,91 % | 0,0027 | 0,0078 | 0,0046 |
| Q4_K_XL | 0,83 GiB | 0,0159 | 94,54 % | 0,0086 | 0,0205 | 0,0141 |
| IQ4_XS | 0,81 GiB | 0,0232 | 93,74 % | 0,0121 | 0,0259 | 0,0205 |
| Q3_K_XL | 0,77 GiB | 0,0534 | 90,78 % | 0,0305 | 0,0597 | 0,0493 |
| IQ3_XXS | 0,75 GiB | 0,1026 | 87,35 % | 0,0599 | 0,1133 | 0,0899 |
| Q2_K_XL | 0,71 GiB | 0,1936 | 82,74 % | 0,1261 | 0,2053 | 0,1779 |

Las variantes IQ2_XXS (0,5143 nats) e IQ1_M (0,9212 nats) no se publicaron por superar el límite de calidad de 0,20 nats KLD.

## Requisitos de hardware

- VRAM mínima de pesos: 0,71 GiB (Q2_K_XL) hasta 1,00 GiB (Q8_0); añadir el proyector multimodal en BF16 si se usa visión.
- Cabe en cualquier GPU de consumo: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB, así como en CPU con llama.cpp.
- Memoria de caché KV: 6,38 KiB/token en Q8_0 (12,00 KiB/token en BF16 y 3,38 KiB/token en Q4_0) para las 6 capas de atención completa; las 18 capas recurrentes usan estado de tamaño fijo.
- En 8 GiB se reportan ~6,2–6,5 GB de KV disponible (≈1,02M–1,07M tokens agregados); en 24 GiB, ~21,5–21,8 GB (≈3,54M–3,58M tokens agregados). El límite nativo por petición es de 256K tokens.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con soporte GGUF nativo; también compatible con endpoints estándar. No se informa de soporte concreto en vLLM, TGI u Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen 3.5 0.8B SuperBolt Dynamic GGUF | 0,77 B | 256K | Vision + idioma | Apache 2.0 | GGUF (8 cuantizaciones) |
| Qwen/Qwen3.5-0.8B (original) | 0,77 B | 256K | Vision + idioma | Apache 2.0 | Pesos originales en BF16 |
| Otros modelos <1 B cuantizados en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada; la comparación se limita al modelo base del que derivan estas cuantizaciones. No se han identificado otros modelos comparables con datos verificables en el material disponible.

## Limitaciones y advertencias

- El tamaño de 0,77 B impone un techo claro de capacidad de razonamiento y conocimiento factual frente a modelos de mayor escala; no debe usarse como fuente de verdad sin verificación.
- Riesgo de alucinación: inherente a modelos de este tamaño, especialmente en preguntas abiertas, matemáticas y código complejo.
- La model card no informa de los datos de entrenamiento ni del proceso de alineación (RLHF/DPO), por lo que no se pueden evaluar sesgos conocidos ni la composición del corpus.
- Idiomas soportados no declarados en los metadatos del Hub; no se confirma cobertura multilingüe fuera do lo indicado por el modelo base.
- Las cuantizaciones de 2 y 3 bits (Q2_K_XL con KLD medio 0,1936 y Top-1 82,74 %; IQ3_XXS con 0,1026 y 87,35 %) degradan de forma notoria la fidelidad; para uso en producción se recomienda Q4_K_XL o superior.
- La puerta de calidad de 0,20 nats KLD es un criterio del publicador, no un estándar externo; su interpretación depende del caso de uso.
- El contexto nativo por petición es de 256K tokens; los totales superiores que aparecen en la tabla son capacidad agregada de KV entre flujos concurrentes, no contexto de una sola petición.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero conviene conservar los avisos de atribución del modelo base Qwen.
- Medidas de calidad basadas en KLD frente a BF16: no miden rendimiento en tareas concretas ni garantizan ausencia de regresiones en tareas fuera de los cinco dominios calibrados.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen35-08b-6b3585a1e161c688934cc47f
- Recetas de servicio y lanzadores: https://github.com/superbolt-labs/recipes
