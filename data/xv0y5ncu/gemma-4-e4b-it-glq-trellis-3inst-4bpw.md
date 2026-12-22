# xv0y5ncu/gemma-4-E4B-it-GLQ-trellis-3inst-4bpw

## Resumen

`xv0y5ncu/gemma-4-E4B-it-GLQ-trellis-3inst-4bpw` es una cuantizacion de 4.0 bits por peso del modelo multimodal `google/gemma-4-E4B-it`, publicada por el usuario xv0y5ncu. Emplea GLQ, un metodo que combina cuantizacion con codigo de trellis (QTIP TCQ, variante `3inst`), transformada de Hadamard aleatorizada (RHT) y LDLQ, con los pesos comprimidos en memoria y decodificados al vuelo mediante un kernel CUDA fusionado.

El checkpoint ocupa 6.6 GB en el repositorio y declara 3.295.349.322 parametros en los metadatos del Hub, frente a los aproximadamente 16.0 GB de la referencia en bf16. La cuantizacion se aplica unicamente al decodificador de texto: las torres de vision y audio se mantienen en su formato nativo. La licencia declarada es Apache 2.0.

Su relevancia practica es la reduccion de huella de memoria: segun el autor, la ventaja de velocidad de GLQ proviene de mover cuatro veces menos bytes de pesos, por lo que es mayor en tarjetas con poco ancho de banda (24-32 GB) y aproximadamente equivalente en una GPU Blackwell de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto cuantizado; torres de vision y audio nativas) |
| Parametros totales | 3.295.349.322 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `max_model_len=4096` |
| Tipos de cuantizacion | GLQ 4.0 bpw uniforme (trellis-coded QTIP TCQ variante `3inst` + RHT + LDLQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), con trellis en layout de fragmento MMA para kernels CUDA 3INST |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un modelo multimodal de tipo any-to-any con decodificador de texto y torres de vision y audio. Esta publicacion no entrena el modelo: aplica una compresion post-entrenamiento sobre los pesos del decodificador de texto. El esquema GLQ usa un codebook de trellis (QTIP TCQ) con la variante `3inst`, una transformada de Hadamard aleatorizada y LDLQ, a una tasa nativa de 4.0 bits por peso en una sola pasada de decodificacion, sin apilamiento de residuales.

La calibracion se realizo con 128 muestras de 2048 tokens de WikiText-2. El SQNR medio de los pesos cuantizados es de 22.12 dB sobre 343 capas cuantizadas. El checkpoint almacena el trellis en el layout de fragmento MMA que consumen los kernels CUDA 3INST sin busqueda en tablas, y requiere `glq >= 0.8.0`. No se dispone de informacion sobre el entrenamiento original de gemma-4-E4B-it (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento confirmado en las evaluaciones (etiquetas think).
- Entrada multimodal any-to-any: imagen, texto y audio en el modelo base; las torres de vision y audio no estan cuantizadas.
- Generacion de codigo y matematicas (se reporta AIME-2026).
- Capacidad de servir como backend compatible con OpenAI mediante vLLM, lo que habilita agentes de codigo como pi-code y opencode.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible explicitamente en la model card.
- Capacidad de agentes multi-paso: inferida por la integracion documentada con agentes de codigo, sin datos de evaluacion especificos.

## Casos de uso

- Servicio de inferencia local en GPU de 24-32 GB: el checkpoint carga 6.58 GiB de pesos, lo que permite ejecutar un modelo multimodal de 3.3B parametros en tarjetas consumer de gama alta donde la version bf16 (aproximadamente 16 GB) no dejaria margen para cache KV.
- Agentes de codigo locales: la model card documenta la configuracion de pi-code y opencode contra un endpoint `vllm serve` en el puerto 8000, de modo que el modelo puede actuar como backend de un asistente de programacion sin salida a la nube.
- Razonamiento matematico con modo thinking: con 32k de presupuesto de generacion se obtiene un 44.2% en AIME-2026 (avg@8), util para pipelines de resolucion de problemas con verificacion posterior.
- Atencion al cliente o asistentes conversacionales multiuso: al conservar las torres de vision y audio, el modelo puede procesar imagenes o audio del usuario junto con texto, siempre que se levante el limite de `limit_mm_per_prompt`.
- Prototipado de pipelines multimodales en investigacion: el checkpoint permite experimentar con un modelo any-to-any en una sola GPU de 24 GB, reduciendo el coste de iteracion frente a la referencia bf16.
- Servicio de texto de alto rendimiento con vLLM: el ejemplo de la model card desactiva imagen, video y audio (`limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`) para servir solo texto, con 119.5 tok/s en batch 1 sobre una RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| AIME-2026 (avg@8, thinking) | 44.2% | n=30 problemas x 8 muestras, presupuesto 32k, sin system message, temperatura 1.0, top_p 0.95, top_k 64, seed 0 |
| AIME-2026 pass@8 | 20/30 problemas | 0 truncamientos; 26/240 generaciones sin `\boxed{}` parseable; media de 6114 tokens generados |
| SQNR medio de pesos | 22.12 dB | 343 capas cuantizadas |
| Velocidad de decodificacion | 119.5 tok/s | Batch 1, RTX PRO 6000 Blackwell (sm_120), vLLM 0.25.1 |
| Pesos cargados | 6.58 GiB | Linea `Model loading took X GiB` de vLLM; referencia bf16 aproximadamente 16.0 GB |

No se han publicado resultados de WikiText-2 perplexity, MMLU-Pro ni una ejecucion emparejada en bf16 bajo el mismo harness, por lo que la tabla no puede leerse como delta de cuantizacion. La velocidad de decodificacion es especifica de la GPU indicada.

## Requisitos de hardware

- VRAM estimada: 6.58 GiB de pesos cargados en vLLM, mas cache KV y overhead del runtime; el autor recomienda combinar con la cache KV E8 (aproximadamente 4x menor) para ampliar el contexto en la misma VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (medicion reportada); el autor senala que la ventaja de velocidad es mayor en tarjetas con poco ancho de banda de 24-32 GB y aproximadamente equivalente en una Blackwell de 96 GB.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores, dado el tamano de pesos de 6.58 GiB.
- Opciones de despliegue: vLLM (recomendado, con `quantization="glq"` y plugin automatico de `glq`), transformers con `glq.hf_integration` y `AutoModelForImageTextToText`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119.5 tok/s en batch 1 sobre RTX PRO 6000 Blackwell con vLLM 0.25.1. No hay datos de batch mayor.
- Requisitos de software: `glq >= 0.8.0`, `transformers >= 5.13.1, < 5.15` (la 5.15.0 rompe gemma-4 por configuracion por capa), verificado con vLLM 0.27.1 y transformers 5.14.1. El guard `if __name__ == "__main__"` es obligatorio al ejecutar vLLM como script por el metodo de arranque `spawn`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xv0y5ncu/gemma-4-E4B-it-GLQ-trellis-3inst-4bpw | 3.295.349.322 | no disponible | GLQ 4.0 bpw | Apache 2.0 | Hugging Face, vLLM y transformers con `glq` |
| google/gemma-4-E4B-it | no disponible | no disponible | bf16 (referencia, aproximadamente 16.0 GB) | Apache 2.0 (license_link de Google) | Hugging Face |
| Otras cuantizaciones de gemma-4-E4B-it (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La unica comparacion con datos es frente a la referencia bf16 en huella de memoria (6.58 GiB frente a aproximadamente 16.0 GB). No hay datos de rendimiento emparejado con bf16 ni de otras cuantizaciones en la informacion disponible.

## Limitaciones y advertencias

- No existe una ejecucion emparejada en bf16 bajo el mismo harness, por lo que no se conoce el delta real de precision frente al modelo original.
- El SQNR medio de 22.12 dB sobre 343 capas es un indicador agregado; no se reportan metricas por capa ni evaluaciones de perplexity.
- La cuantizacion solo afecta al decodificador de texto; las torres de vision y audio se mantienen nativas y su comportamiento bajo este runtime no esta evaluado.
- En la evaluacion de AIME-2026, 26 de 240 generaciones no produjeron un `\boxed{}` parseable, lo que implica una tasa de fallo de extraccion de respuesta relevante para pipelines automatizados.
- La velocidad reportada (119.5 tok/s) es de una RTX PRO 6000 Blackwell; el autor advierte que no escala por un factor constante entre GPUs.
- Requiere versiones concretas de software: `glq >= 0.8.0` y `transformers < 5.15`; con 5.15.0 el modelo falla al cargar (tambien la version bf16).
- El checkpoint almacena el trellis en layout de fragmento MMA, por lo que no es portable a runtimes que no sean los kernels 3INST de GLQ.
- No se dispone de informacion sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0 declarada; conviene revisar el enlace de licencia de Google para gemma-4.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-E4B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia gemma-4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper QTIP (referencia arXiv): https://arxiv.org/abs/2406.11235
- Referencia arXiv adicional citada en tags: https://arxiv.org/abs/2607.02770
- Configuracion de pi-code y opencode: documentada en la model card del checkpoint
