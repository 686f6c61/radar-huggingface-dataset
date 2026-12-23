# xv0y5ncu/Arete-27B-GLQ-trellis-3inst-3bpw

## Resumen

Arete-27B-GLQ-trellis-3inst-3bpw es una cuantizacion de 3.0 bits por peso del modelo NousResearch/Arete-27B, publicada por el usuario xv0y5ncu. Arete-27B es, segun la model card, Qwen3.8-27B tras un proceso de supervised fine-tuning orientado a alineacion de valores, con la arquitectura sin cambios respecto al modelo base. Esta version aplica GLQ (trellis-coded quantization con la variante QTIP TCQ `3inst`, transformada de Hadamard aleatorizada y LDLQ) para reducir el peso en memoria manteniendo los pesos comprimidos y decodificandolos al vuelo mediante un kernel CUDA fusionado.

El checkpoint ocupa 15.2 GB en el Hub y declara 7.597.870.320 parametros en los metadatos, aunque la nomenclatura del autor lo etiqueta como 27B. La cuantizacion se aplica unicamente al decodificador de texto: el modelo base es multimodal (image-text-to-text) y los torres de vision y audio se conservan en su formato nativo. La relevancia practica esta en que permite servir un modelo de esta familia en GPUs de consumo (24-32 GB) con ventanas de contexto de 32K a 131K tokens, a costa de una perdida de calidad que el propio autor advierte que no esta medida con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8 / qwen3_5), multimodal image-text-to-text; decodificador de texto cuantizado con GLQ |
| Parametros totales | 7.597.870.320 (metadatos del Hub); el autor lo denomina 27B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo base; en la practica limitada por memoria (32.768 en GPU de 24 GB, 131.072 en GPU de 32 GB) |
| Tipos de cuantizacion | GLQ a 3.0 bits/peso uniforme (trellis-coded QTIP TCQ variante `3inst` + RHT + LDLQ); requiere `glq >= 0.7.0` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato trellis en layout de fragmento MMA para los kernels 3INST) |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B parte de Qwen3.8-27B y aplica supervised fine-tuning sobre el dataset NousResearch/arete-data-pairs con el objetivo declarado de alineacion de valores. La arquitectura es la de Qwen3.8, sin modificaciones: activaciones en bfloat16, parser de herramientas `qwen3_xml` y parser de razonamiento `qwen3`, con configuracion de muestreo temperatura 1.0, top_p 0.95 y top_k 20 incluida en el `generation_config.json` del repositorio.

La innovacion tecnica de este checkpoint es la cuantizacion GLQ: cuantizacion con codebook trellis-coded (QTIP TCQ, variante `3inst`) combinada con transformada de Hadamard aleatorizada y LDLQ, a una tasa nativa de 3.0 bits por peso en una sola pasada de decodificacion, sin apilamiento de residuales. El autor reporta un SQNR medio de 16.14 dB sobre 400 capas cuantizadas, con calibracion de 128 muestras de 2048 tokens de WikiText-2. Los pesos permanecen comprimidos en memoria y se decodifican al vuelo mediante un kernel CUDA fusionado. Solo se cuantiza el decodificador de texto; las torres de vision y audio mantienen su formato original.

## Capacidades

- Generacion de texto conversacional y razonamiento, con parser de razonamiento `qwen3` (etiquetas think) y parser de herramientas `qwen3_xml`.
- Soporte de tool calling y function calling mediante el parser `qwen3_xml`; el autor advierte que un parser mal configurado falla de forma silenciosa.
- Capacidad de agente multi-paso, con integracion documentada en agentes de codigo como pi-code y opencode.
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque la cuantizacion solo cubre el decodificador de texto y la configuracion recomendada de vLLM en la model card desactiva imagen, video y audio (`limit_mm_per_prompt` a 0).
- Ventana de contexto larga: hasta 262.144 tokens en el modelo base, con 16.3 GiB de KV cache para una secuencia completa de 262.144 tokens.
- Muestreo determinista disponible (`temperature=0` en los ejemplos de la model card).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de contexto de hasta 131.072 tokens en una GPU de 32 GB, lo que permite mantener el historial completo de una sesion sin truncar.
- Agentes de codigo en local: mediante `glq-code --model xv0y5ncu/Arete-27B-GLQ-trellis-3inst-3bpw`, que arranca un servidor vLLM configurado con el parser de herramientas correcto y ejecuta el agente pi contra el, con ventana de 32.768 tokens en GPU de 24 GB.
- Despliegue en GPU de consumo: el checkpoint de 15.2 GB cabe en tarjetas de 24 GB (por ejemplo RTX 4090) con `max_model_len=32768`, lo que permite servir generacion de texto en infraestructura de un solo nodo.
- Asistente conversacional con razonamiento: el parser `qwen3` permite separar el bloque de razonamiento (etiquetas think) de la respuesta final, util en aplicaciones que quieren mostrar solo la respuesta al usuario.
- Pipelines de generacion de texto en produccion con vLLM: la integracion via plugin de vLLM permite desplegar el modelo como servidor compatible con la API de OpenAI, con muestreo fijado en servidor (temperatura 1.0, top_p 0.95, top_k 20).
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio de GLQ a 3 bpw, con SQNR medio de 16.14 dB reportado, para comparar calidad frente a builds de 4 bpw o al modelo en bfloat16.
- Integracion en entornos con Transformers: mediante `glq.hf_integration` y `AutoModelForImageTextToText`, adecuado para prototipado e investigacion que no requiera el rendimiento de vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de este build de 3 bpw no esta medida con benchmarks y que el resultado de AIME-2026 del build de 4 bpw no es extrapolable a este checkpoint. El unico dato cuantitativo de calidad es el SQNR medio de pesos de 16.14 dB sobre 400 capas cuantizadas.

## Requisitos de hardware

- Peso del checkpoint: 15.2 GB en el repositorio del Hub.
- KV cache: aproximadamente 16.3 GiB para una secuencia completa de 262.144 tokens (medido por la comprobacion de arranque de vLLM).
- GPU de 24 GB: ventana recomendada de 32.768 tokens (`max_model_len=32768`).
- GPU de 32 GB: ventana recomendada de 131.072 tokens.
- Por debajo de 70 GiB de VRAM, la model card recomienda `max_num_batched_tokens=2048` para el paso de prefill de `vllm serve`.
- Despliegue recomendado con vLLM (`quantization="glq"`, `dtype="bfloat16"`), con `glq >= 0.7.0` y el extra `glq[vllm]`.
- Ruta alternativa con Transformers: `pip install 'glq[hf]'` (anade transformers y accelerate) y `device_map="cuda"`.
- No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Arete-27B-GLQ-trellis-3inst-3bpw | 7.597.870.320 (metadatos) | Hasta 262.144 (limitado por VRAM) | GLQ 3.0 bpw | Apache 2.0 | Requiere `glq >= 0.7.0` y kernels CUDA propios |
| NousResearch/Arete-27B | No disponible | Hasta 262.144 | bfloat16 nativo | No disponible en la informacion | Modelo base sin cuantizar; mayor huella de memoria |
| Qwen3.8-27B | No disponible | No disponible | No aplica | No disponible en la informacion | Arquitectura original sobre la que se hace el SFT |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de este build de 3 bpw no esta evaluada con benchmarks; el autor advierte que los resultados del build de 4 bpw no se trasladan a este checkpoint.
- La cuantizacion solo cubre el decodificador de texto: las torres de vision y audio no estan cuantizadas, y la configuracion recomendada de vLLM desactiva imagen, video y audio para servir solo texto.
- El coste de contexto en memoria es alto: 16.3 GiB de KV cache para 262.144 tokens, lo que obliga a reducir `max_model_len` en GPUs de 24-32 GB.
- Dependencia estricta de la version de GLQ: se requiere `glq >= 0.7.0` para el checkpoint y `glq >= 0.8.36` para `glq-code` y `glq-chat`; versiones anteriores rechazan el modelo en glq-code o lo sirven en fp16 sin parser de razonamiento.
- Riesgo de fallo silencioso en tool calling si el parser de herramientas no coincide con el marcado del modelo (`qwen3_xml`).
- Los scripts que usan vLLM deben incluir el guard `if __name__ == "__main__":`, ya que vLLM cambia al metodo de multiprocesamiento `spawn` tras inicializar CUDA.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales documentadas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/Arete-27B-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Repositorio de GLQ: https://github.com/cnygaard/glq
- Paper referenciado en los tags (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
