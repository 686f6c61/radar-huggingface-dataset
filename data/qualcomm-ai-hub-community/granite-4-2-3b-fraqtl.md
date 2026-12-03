# qualcomm-ai-hub-community/granite-4.2-3b-fraQtl

## Resumen

Granite-4.2-3b-fraQtl es una cuantización GGUF en formato Q4_0 del modelo IBM Granite 4.2 3B, publicada por el colaborador fraQtl a través de la organización qualcomm-ai-hub-community. No se trata de un modelo nuevo, sino de una conversión optimizada del modelo base de IBM que preserva la licencia Apache 2.0 y el pipeline de generación de texto. Su relevancia radica en el método de cuantización empleado: en lugar del redondeo clásico al vecino más cercano, utiliza redondeo GPTQ ponderado por Hessiano con una importance matrix calibrada con conversaciones de chat y tool use renderizadas con la plantilla nativa de Granite.

El resultado es un archivo de 2.169.464.640 bytes que, según las mediciones del autor, altera menos respuestas del modelo original que la cuantización Q4_0 de referencia de bartowski, manteniendo un rendimiento igual o superior en tool calling. El modelo base cuenta con 3.659.737.600 parámetros y está orientado a generación de texto conversacional y uso de herramientas.

La ficha se centra en las características verificables del artefacto publicado. Cualquier dato no presente en la información disponible se indica explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.2 3B; detalles internos no disponibles) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (único archivo publicado); el autor menciona un build Q4_K_M no publicado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es una cuantización del modelo ibm-granite/granite-4.2-3b, por lo que hereda la arquitectura del modelo base, si bien la información proporcionada no detalla su configuración interna (número de capas, dimensiones ocultas, mecanismo de atención, etc.). El proceso de cuantización aplica redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar de round-to-nearest, usando una importance matrix construida a partir de una mezcla de calibración de conversaciones de chat y de tool use renderizadas con la plantilla de chat propia de Granite. Todos los tensores se fijan al mapa de tipos Q4_0 de bartowski, de modo que el archivo resultante ocupa los mismos bytes que la referencia.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención específicas más allá del método de cuantización descrito.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla nativa de Granite.
- Tool calling y function calling: evaluado en las categorías no-live de BFCL v4 (simple, multiple, parallel, parallel-multiple e irrelevance) con 1.240 prompts.
- Razonamiento y respuesta a preguntas de conocimiento general: evaluado en MMLU-Pro con 12.026 preguntas en modo thinking off.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la evaluación se realizó con thinking off; no se detalla el comportamiento con etiquetas think activas.
- Capacidades de visión o audio: no disponibles (el autor indica que es un modelo solo de texto).

## Casos de uso

- Asistentes conversacionales en producción: el modelo puede gestionar diálogos multi-turno con la plantilla de chat de Granite, y su cuantización Q4_0 reduce el espacio en disco a unos 2,2 GB, lo que facilita el despliegue en entornos con recursos limitados.
- Integración de tool calling en agentes: al mantener un rendimiento no inferior en BFCL v4 frente a la referencia Q4_0 (766 frente a 721), es adecuado para pipelines que requieren invocación de funciones simples, múltiples y en paralelo.
- Despliegue en dispositivos de borde o estaciones de trabajo sin GPU dedicada: el tamaño del archivo y el formato GGUF permiten ejecución con llama.cpp en CPU o GPU de gama media.
- Prototipado rápido de aplicaciones de chat: la licencia Apache 2.0 y el formato GGUF simplifican la experimentación sin restricciones comerciales.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia para estudiar el impacto del redondeo GPTQ con importance matrix frente al round-to-nearest en modelos de 3B.
- Filtrado y clasificación de conversaciones: el modelo puede emplearse para tareas de respuesta corta o primera letra, como en la evaluación MMLU-Pro descrita, en escenarios de clasificación de opciones múltiples.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones del autor sobre el archivo publicado, comparado con la cuantización Q4_0 de bartowski del mismo modelo base.

| Benchmark | bartowski Q4_0 | fraQtl Q4_0 (este repo) |
|---|---|---|
| MMLU-Pro (respuestas cambiadas vs original) | 3.487 | 2.333 |
| MMLU-Pro (respuestas correctas rotas) | 811 | 513 |
| MMLU-Pro (respuestas correctas) | 3.511 | 3.657 |
| BFCL v4 no-live (total sobre 1.240 prompts) | 721 | 766 |

El autor reporta una prueba de McNemar exacta bilateral frente a bartowski Q4_0: 937 solo-nuestras frente a 2.091 solo-suyas, p = 6 × 10⁻¹⁰⁰, con la misma dirección en cada mitad del conjunto (par 1.176 frente a 1.733; impar 1.157 frente a 1.754). Para BFCL v4, el límite inferior del 95 % bilateral es +45 [+22.5], considerado no inferior. No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para los pesos en Q4_0; hay que añadir el espacio para la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo), y por extensión entornos compatibles con GGUF como Ollama o servidores basados en llama.cpp. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica explícitamente que no se ha medido en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| fraQtl Q4_0 (este repo) | 3,66 B | no disponible | GGUF Q4_0 | Apache 2.0 | MMLU-Pro 3.657 correctas; BFCL v4 766 |
| bartowski Q4_0 (mismo base) | 3,66 B | no disponible | GGUF Q4_0 | Apache 2.0 | MMLU-Pro 3.511 correctas; BFCL v4 721 |
| IBM Granite 4.2 3B (original) | 3,66 B | no disponible | safetensors | Apache 2.0 | Referencia de comparación; métricas no publicadas en la información disponible |

No se dispone de datos de otros modelos de 3B comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, pueden persistir los sesgos de este.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución; el autor acredita a IBM por el modelo base, a bartowski por el archivo comparador y a llama.cpp por el formato.
- El build Q4_K_M del mismo autor no se publicó porque, aunque cambiaba menos respuestas, no superó su guardia de tool calling.
- Las mediciones se limitan a MMLU-Pro y BFCL v4 no-live, con un único build del archivo y sin medición en dispositivo.
- Modelo solo de texto; no soporta visión ni audio.
- La evaluación se realizó con thinking off y respuesta de primera letra, lo que puede no reflejar el comportamiento en otros modos de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/granite-4.2-3b-fraQtl
- Repositorio canónico del contribuidor: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Imagen de referencia del repositorio: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF/resolve/main/granite-4.2-3b-GGUF.png
