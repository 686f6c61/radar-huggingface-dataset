# xv0y5ncu/Arete-27B-GLQ-trellis-3inst-3bpw

## Resumen

Arete-27B-GLQ-trellis-3inst-3bpw es una versión cuantizada a 3,0 bits por peso del modelo NousResearch/Arete-27B, publicada por el usuario xv0y5ncu. Arete-27B es a su vez un ajuste fino supervisado (SFT) de Qwen3.8-27B orientado a alineamiento de valores, con la arquitectura del modelo base intacta, de modo que se sirve exactamente igual que un Qwen3.8-27B. Esta ficha cubre el checkpoint cuantizado, que mantiene los pesos comprimidos en memoria y los decodifica al vuelo mediante un kernel CUDA fusionado.

La cuantización emplea GLQ con un libro de códigos codificado en trellis (QTIP TCQ, variante `3inst`), transformada de Hadamard aleatorizada (RHT) y LDLQ, a una tasa uniforme de 3,0 bpw en una sola pasada de decodificación, sin apilamiento de residuos. El autor reporta un SQNR medio de 16,14 dB sobre 400 capas cuantizadas, con calibración de 128 muestras de 2048 tokens de WikiText-2. El resultado es un checkpoint de 15,2 GB que reduce de forma agresiva los requisitos de memoria frente al modelo en bf16.

Es relevante porque el rango de 2-4 bits por peso es donde, según el autor, la relación tamaño-precisión de GLQ es más favorable, y porque permite servir un modelo de 27B (7.597.870.320 parámetros reales según safetensors) en GPUs de consumo con contexto configurable. La licencia es Apache 2.0 y el pipeline declarado es text-generation, aunque el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B, sin cambios); cuantizacion GLQ sobre el decodificador de texto |
| Parametros totales | 7.597.870.320 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; en la practica limitada por VRAM (32.768 en tarjeta de 24 GB, 131.072 en tarjeta de 32 GB segun glq-code) |
| Tipos de cuantizacion | GLQ 3,0 bits/peso (trellis-coded QTIP TCQ variante 3inst + RHT + LDLQ); activaciones en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis en layout MMA-fragment para kernels 3INST); requiere `glq >= 0.7.0` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo NousResearch/Arete-27B, que a su vez es Qwen3.8-27B tras un ajuste fino supervisado con el dataset NousResearch/arete-data-pairs orientado a alineamiento de valores. La arquitectura del transformer no se modifica respecto al base. La innovacion de este checkpoint es puramente de compresion: GLQ combina un libro de codigos trellis (QTIP TCQ) con una transformada de Hadamard aleatorizada y LDLQ, almacenando el trellis en el layout de fragmentos MMA que consumen los kernels CUDA 3INST sin tabla de busqueda. Los pesos permanecen comprimidos en memoria y se decodifican en una unica pasada fusionada.

Solo se cuantiza el decodificador de texto; las torres de vision y audio se conservan en su formato nativo. El autor no detalla el numero de tokens de entrenamiento del SFT original ni la composicion completa del dataset, y no se han publicado resultados de benchmarks para esta build de 3 bpw; el propio autor advierte que el resultado AIME-2026 de la build de 4 bpw no es trasladable a esta.

## Capacidades

- Generacion de texto y conversacion multi-turno, con parsers de razonamiento `qwen3` y de tool calling `qwen3_xml`.
- Tool calling / function calling mediante el parser XML de Qwen; requiere un parser emparejado con el marcado del modelo o las llamadas fallan en silencio.
- Razonamiento multi-paso y uso como agente de codigo (integracion con pi-code y opencode via `glq-code`).
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3.8-27B (sin benchmarks publicados para esta build).
- Capacidades multimodales del modelo base (image-text-to-text); las torres de vision y audio se conservan, aunque el ejemplo de servicio de la model card desactiva imagen, video y audio para servir solo texto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo recomendado: temperature 1.0, top_p 0.95, top_k 20 (en `generation_config.json`, aplicado por vLLM por defecto).

## Casos de uso

- Agente de codigo en local: servir el checkpoint con `glq-code` sobre una GPU de 24 o 32 GB permite ejecutar el agente pi contra un vLLM correctamente configurado, con ventana de 32.768 o 131.072 tokens respectivamente y parser de tool calling emparejado.
- Asistente conversacional de contexto largo: con hasta 262.144 tokens en el modelo base, se pueden procesar documentos extensos o historiales largos, ajustando `max_model_len` a la VRAM disponible (un contexto completo de 262.144 tokens exige unos 16,3 GiB de KV cache adicionales a los pesos).
- Despliegue en hardware de consumo: al ocupar 15,2 GB el repositorio y decodificar los pesos al vuelo, cabe en tarjetas de 24 GB con contexto reducido, algo inviable para el modelo en bf16.
- Automatizacion de tareas con function calling: el parser `qwen3_xml` permite integrar el modelo en pipelines que invocan herramientas externas, siempre que el runtime aplique el parser correcto.
- Prototipado de investigacion sobre alineamiento de valores: al derivar de un SFT con arete-data-pairs, sirve para experimentar con comportamiento alineado en un entorno de bajo coste de memoria.
- Evaluacion comparativa de cuantizacion: util para medir la degradacion real de un modelo de 27B a 3 bpw frente a la build de 4 bpw, dado que el autor no publica benchmarks de esta build.
- Servicio de solo texto en produccion: el ejemplo de vLLM desactiva modalidades no textuales (`limit_mm_per_prompt` a cero), adecuado para APIs de generacion de texto con throughput controlado por `max_num_batched_tokens`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es el SQNR medio de pesos de 16,14 dB sobre 400 capas cuantizadas. El autor indica explicitamente que la calidad de esta build de 3 bpw no esta evaluada con benchmarks y que el resultado AIME-2026 de la build de 4 bpw no se traslada a esta.

## Requisitos de hardware

- VRAM estimada: pesos de 15,2 GB en el repositorio; a ello se suma el KV cache, que para una secuencia de 262.144 tokens ronda los 16,3 GiB medidos por la comprobacion de arranque de vLLM.
- GPU recomendadas: el autor cita tarjetas de 24 GB (ventana de 32.768 tokens con glq 0.8.42) y de 32 GB (ventana de 131.072 tokens); en tarjeta de 32 GB conviene bajar `max_model_len` si se necesita mas margen.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con contexto reducido; el ejemplo de vLLM sugiere `max_model_len=32768` en 24 GB.
- Opciones de despliegue: vLLM (recomendado, con `quantization="glq"` y plugin automatico), Transformers con `glq.hf_integration` y `device_map="auto"`, y los wrappers `glq-chat` y `glq-code` (estos dos requieren `glq >= 0.8.36`).
- Latencia y throughput: no disponibles. El ejemplo usa `max_num_seqs=1` y `max_num_batched_tokens=2048`, lo que sugiere despliegues de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-GLQ-trellis-3inst-3bpw | 7.597.870.320 | 262.144 (base) | GLQ 3,0 bpw | Apache 2.0 | Hugging Face (2 descargas) |
| NousResearch/Arete-27B | no disponible | no disponible | bf16 | Apache 2.0 (segun este repo) | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | bf16 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de esta build de 3 bpw no esta evaluada con benchmarks; no se debe asumir el rendimiento de la build de 4 bpw.
- El contexto completo de 262.144 tokens consume unos 16,3 GiB de KV cache adicionales; en tarjetas de 32 GB hay que reducir `max_model_len`.
- El tool calling falla en silencio si el parser no coincide con el marcado del modelo; es imprescindible usar el parser `qwen3_xml` y un runtime que lo aplique.
- `glq-code` y `glq-chat` requieren `glq >= 0.8.36`; versiones anteriores rechazan el modelo en glq-code o lo sirven en fp16 sin parser de razonamiento.
- Requiere `glq >= 0.7.0` por el layout del trellis en fragmentos MMA; instalaciones antiguas no cargaran el checkpoint.
- Instalar `glq` sin el extra `[vllm]` deja `vllm` fuera del PATH y todos los ejemplos fallan.
- Al ejecutar vLLM como script es obligatorio el guard `__main__`, o el proceso se reimporta recursivamente y muere antes de cargar el modelo.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base NousResearch/Arete-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/Arete-27B-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Dataset de SFT: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Repositorio GLQ: https://github.com/cnygaard/glq
- Paper de referencia (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
