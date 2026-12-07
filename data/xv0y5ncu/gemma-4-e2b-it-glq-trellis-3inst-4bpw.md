# xv0y5ncu/gemma-4-E2B-it-GLQ-trellis-3inst-4bpw

## Resumen

Esta ficha describe `xv0y5ncu/gemma-4-E2B-it-GLQ-trellis-3inst-4bpw`, una cuantización de 4 bits por peso del modelo multimodal `google/gemma-4-E2B-it`, publicada por el usuario independiente `xv0y5ncu`. No se trata de un modelo nuevo, sino de un checkpoint cuantizado del modelo base de Google, orientado a reducir el espacio en memoria y el ancho de banda necesario durante la inferencia manteniendo una calidad cercana al original. El método empleado es GLQ (trellis-coded quantization con variante `3inst`, transformada de Hadamard aleatorizada y LDLQ), que mantiene los pesos comprimidos en memoria y los decodifica al vuelo mediante un kernel CUDA fusionado.

El modelo base `gemma-4-E2B-it` es un modelo multimodal de tipo any-to-any (texto, imagen, audio y vídeo) con aproximadamente 2.453 millones de parámetros totales, según los safetensors del repo. La cuantización reduce el peso cargado en vLLM a 5,04 GiB frente a los aproximadamente 10,2 GB de la referencia en bf16, es decir, en torno a la mitad. Es relevante porque permite desplegar un modelo multimodal de esta familia en GPUs de consumo con 24-32 GB de VRAM, donde la versión en bf16 no cabría con comodidad junto al caché KV.

El checkpoint se publicó en agosto de 2026 y se actualizó en noviembre del mismo año, acumulando 58 descargas. La licencia es Apache 2.0 según los metadatos del repo, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial. El autor advierte que las métricas publicadas corresponden a una única ejecución en una RTX PRO 6000 Blackwell y no constituyen una comparación pareada contra bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, audio y vídeo) del modelo base Gemma 4 E2B; el decodificador de texto se cuantiza con GLQ |
| Parametros totales | 2.453.008.963 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `max_model_len=4096`; el modelo base podría soportar más) |
| Tipos de cuantizacion | GLQ a 4,0 bits por peso (trellis-coded QTIP TCQ variante `3inst` + RHT + LDLQ); torres de visión y audio en formato nativo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers; requiere `glq >= 0.8.0`) |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo desde cero: parte de `google/gemma-4-E2B-it` y aplica una cuantización post-entrenamiento de 4,0 bits por peso sobre 276 capas del decodificador de texto. El esquema GLQ combina una cuantización con código de trellis (QTIP TCQ, variante `3inst`), una transformada de Hadamard aleatorizada (RHT) para redistribuir la energía de los pesos y LDLQ para compensar el error de cuantización. El resultado es una tasa uniforme de 4,0 bpw sin apilamiento de residuos, de modo que cada peso se decodifica en una sola pasada mediante kernels CUDA 3INST sin tabla de búsqueda. La calibración se realizó con 128 muestras de 2048 tokens de WikiText-2, y el SQNR medio de los pesos medido en este checkpoint es de 22,10 dB.

Las torres de visión y audio del modelo base se mantienen en su formato nativo, por lo que la cuantización afecta únicamente al decodificador de texto. El autor menciona además un caché KV cuantizado con E8 (aproximadamente 4 veces más pequeño), que permitiría ampliar el contexto efectivo dentro de la misma VRAM, aunque la información proporcionada se interrumpe antes de detallar su funcionamiento. No se dispone de datos sobre el volumen de tokens de entrenamiento del modelo base ni sobre las etapas de RLHF o DPO aplicadas por Google.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es any-to-any, con soporte de entrada de imagen, vídeo y audio junto a texto.
- Modo de razonamiento extendido: la model card confirma el uso de etiquetas think en las generaciones de AIME-2026, con una media de 6.680 tokens generados por respuesta.
- Razonamiento matemático: evaluado en AIME-2026 con un 29,2% de acierto (avg@8) en este checkpoint.
- Generación de código: el autor documenta su uso con agentes de programación como pi-code y opencode a través de un endpoint compatible con la API de OpenAI.
- Servicio de texto sin componentes multimodales: el ejemplo de vLLM desactiva imagen, vídeo y audio con `limit_mm_per_prompt`, lo que permite servir solo texto.
- Integración con vLLM y transformers: plugin de cuantización registrado automáticamente y soporte de `AutoModelForImageTextToText`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 5,04 GiB de pesos cargados, el modelo cabe en tarjetas de 24 GB junto a un caché KV razonable, lo que permite desplegar un chatbot multimodal en una estación de trabajo sin servidores dedicados.
- Agentes de programación en local: el autor documenta la configuración de pi-code y opencode contra un endpoint compatible con OpenAI servido por vLLM, de modo que el modelo puede actuar como backend de un agente de código que opere sobre el repositorio del desarrollador.
- Razonamiento matemático con presupuesto de tokens amplio: el modo de razonamiento con etiquetas think y un presupuesto de 32k tokens permite abordar problemas de competición, como demuestra la evaluación en AIME-2026.
- Procesamiento de documentos con imagen y texto: al conservar las torres de visión nativas, el modelo puede recibir capturas o páginas escaneadas junto a instrucciones textuales para extracción y resumen de información.
- Servicio de inferencia con vLLM en producción: el checkpoint se integra mediante el plugin de GLQ y expone una API compatible con OpenAI, lo que facilita su despliegue tras un gateway existente.
- Experimentación con cuantización de bajo bit: investigadores que evalúen técnicas de cuantización post-entrenamiento pueden usar este checkpoint como referencia de GLQ a 4 bpw con métricas publicadas de SQNR y decodificación.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| AIME-2026 (avg@8, thinking) | 29,2% | 30 problemas × 8 muestras, presupuesto 32k, temperature 1.0, top_p 0.95, top_k 64, seed 0 |
| AIME-2026 pass@8 | 16/30 problemas | Mismas condiciones; 0 truncamientos, 40/240 generaciones sin `\boxed{}` parseable |
| Tokens generados (media) | 6.680 | Por respuesta en el modo de razonamiento |
| SQNR medio de pesos | 22,10 dB | Sobre 276 capas cuantizadas |
| Decodificacion, batch 1 | 170,8 tok/s | RTX PRO 6000 Blackwell (sm_120), vLLM 0.25.1 |
| Pesos cargados | 5,04 GiB | Referencia bf16: aproximadamente 10,2 GB |

No se han publicado resultados de WikiText-2 perplexity, MMLU-Pro ni una ejecución pareada en bf16 bajo el mismo arnés, por lo que la tabla no debe interpretarse como un delta de cuantización. El propio autor advierte que la tasa de decodificación depende de la GPU y que la ventaja de GLQ es mayor en tarjetas con poco ancho de banda (24-32 GB) y prácticamente nula en una Blackwell de 96 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,04 GiB de pesos cargados en vLLM; hay que sumar el caché KV y las activaciones, que dependen de la longitud de contexto y del lote.
- GPU recomendadas: RTX PRO 6000 Blackwell (medición publicada); por tamaño, cualquier GPU con 24 GB o más debería alojar los pesos con holgura.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) y de 32 GB (RTX 5090), que es donde el autor sitúa la mayor ventaja de velocidad de GLQ.
- Opciones de despliegue: vLLM con `quantization="glq"` (recomendado) y transformers con `glq.hf_integration`. No se mencionan llama.cpp, Ollama ni TGI.
- Versiones: requiere `glq >= 0.8.0` y `transformers >= 5.13.1, < 5.15`; la 5.15.0 rompe la carga en vLLM por un cambio en la configuración por capa de gemma-4.
- Latencia y throughput: 170,8 tok/s en decodificación con lote 1 sobre RTX PRO 6000 Blackwell; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B-it-GLQ-trellis-3inst-4bpw (este) | 2.453 M | no disponible | GLQ 4,0 bpw | apache-2.0 | Hugging Face, 58 descargas |
| google/gemma-4-E2B-it (base) | 2.453 M | no disponible | bf16 nativo | licencia Gemma 4 | Hugging Face |
| Otras cuantizaciones del mismo base | 2.453 M | no disponible | no disponible | depende del autor | no disponible |

No se dispone de datos de benchmarks comparables de alternativas en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento entre modelos.

## Limitaciones y advertencias

- Los benchmarks publicados proceden de una única ejecución en una RTX PRO 6000 Blackwell y no incluyen una ejecución pareada en bf16, por lo que no cuantifican la pérdida de calidad introducida por la cuantización.
- El 40/240 de las generaciones en AIME-2026 no produjeron un `\boxed{}` parseable, lo que indica cierta fragilidad en el formato de respuesta en modo de razonamiento.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables antes de un uso comercial.
- El modelo base puede alucinar y hereda los sesgos de sus datos de entrenamiento; no se han publicado evaluaciones de sesgo para este checkpoint.
- La información sobre idiomas soportados y longitud de contexto no está disponible, lo que limita la planificación de despliegues multilingües o de contexto largo.
- La cuantización solo afecta al decodificador de texto; el rendimiento multimodal depende de las torres nativas y no está evaluado en la model card.
- Requiere versiones específicas de `glq` y `transformers`; la 5.15.0 de transformers rompe la carga en vLLM, también con el modelo base en bf16.
- El autor advierte que la ventaja de velocidad de GLQ se reduce a la paridad en GPUs con mucho ancho de banda, por lo que las cifras de throughput no son extrapolables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-E2B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper de referencia citado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Paper de referencia citado (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
