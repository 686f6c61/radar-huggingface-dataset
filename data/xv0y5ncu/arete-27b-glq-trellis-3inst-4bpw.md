# xv0y5ncu/Arete-27B-GLQ-trellis-3inst-4bpw

## Resumen

Arete-27B-GLQ-trellis-3inst-4bpw es un checkpoint cuantizado a 4,0 bits por peso del modelo NousResearch/Arete-27B, publicado por el usuario xv0y5ncu. La cuantizacion emplea GLQ, un metodo que combina cuantizacion con codigo de rejilla (QTIP TCQ, variante `3inst`), transformada de Hadamard aleatorizada (RHT) y LDLQ, con decodificacion en vuelo mediante un kernel CUDA fusionado. El resultado mantiene los pesos comprimidos en memoria y los decodifica al vuelo, con un SQNR medio de 22,00 dB sobre 400 capas cuantizadas.

El modelo base, Arete-27B, es Qwen3.8-27B tras un ajuste supervisado con datos de NousResearch/arete-data-pairs orientado a alineacion de valores, manteniendo la arquitectura sin cambios. Por tanto, se sirve igual que Qwen3.8-27B: activaciones en bf16, parser de tool calling `qwen3_xml` y parser de razonamiento `qwen3`. El checkpoint es relevante porque permite ejecutar un modelo de 27B en tarjetas de 24-32 GB con una ventana de contexto utilizable (16.384 tokens en 24 GB, 65.536 en 32 GB), algo inviable en bf16.

El repositorio ocupa 18,2 GB y los metadatos del Hub declaran 9.118.305.520 parametros de pesos completos. La licencia es Apache 2.0 y el pipeline declarado es text-generation, aunque el modelo base es multimodal (image-text-to-text) y GLQ solo cuantiza el decodificador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.8-27B sin cambios; decodificador de texto multimodal) |
| Parametros totales | 27B (9.118.305.520 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; en la practica limitada por VRAM (65.536 en 32 GB, 16.384 en 24 GB) |
| Tipos de cuantizacion | GLQ 4,0 bpw uniforme (trellis-coded, variante 3inst) + RHT + LDLQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `glq >= 0.7.0`, layout MMA-fragment) |

## Arquitectura y entrenamiento

El modelo base Arete-27B parte de Qwen3.8-27B y aplica un ajuste supervisado (SFT) con el dataset NousResearch/arete-data-pairs, orientado a alineacion de valores. La arquitectura del transformer no se modifica, por lo que conserva el comportamiento de Qwen3.8-27B en cuanto a plantilla de chat, parsers de herramientas y razonamiento, y configuracion de muestreo (temperatura 1,0, top_p 0,95, top_k 20, fijada en `generation_config.json` y aplicada por defecto en vLLM).

La innovacion tecnica del checkpoint es la cuantizacion GLQ: cuantizacion con codigo de rejilla trellis (QTIP TCQ, variante `3inst`) combinada con transformada de Hadamard aleatorizada y LDLQ, a una tasa nativa de 4,0 bits por peso en una sola pasada de decodificacion, sin apilado de residuos. La calibracion se realizo con 128 muestras de 2048 tokens de WikiText-2. Los pesos se almacenan en el layout de fragmentos MMA que consumen los kernels CUDA 3INST sin tabla de busqueda, y se decodifican al vuelo. Solo se cuantiza el decodificador de texto; las torres de vision y audio se mantienen en su formato nativo.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento gestionado por el parser `qwen3`.
- Tool calling y function calling mediante el parser `qwen3_xml` de Qwen.
- Uso en agentes de codigo de multiples pasos (soporte explicito via `glq-code` y el agente pi).
- Capacidades multimodales heredadas del modelo base (image-text-to-text); en este checkpoint las torres de vision y audio no estan cuantizadas, aunque el ejemplo de servicio en vLLM las desactiva para servir solo texto.
- Contexto largo de hasta 262.144 tokens en el modelo base, sujeto a la memoria disponible para KV cache.
- Multilingue: no se detallan los idiomas soportados en la informacion disponible.

## Casos de uso

- Agentes de programacion en local: `glq-code --model xv0y5ncu/Arete-27B-GLQ-trellis-3inst-4bpw` arranca un servidor vLLM correctamente configurado (parser de tool calling y de razonamiento, muestreo fijado en servidor) y ejecuta el agente pi contra el. Es adecuado porque el tool calling depende de un parser ajustado al markup del modelo y `glq-code` evita el fallo silencioso de llamadas que no se parsean.
- Asistente conversacional con contexto medio en una GPU de 24 GB: con `max_model_len=16384` y `max_num_seqs=1` el modelo cabe en tarjeta consumer de gama alta, permitiendo conversaciones multi-turno con historial extenso.
- Servicio de texto en produccion con vLLM: el checkpoint se registra automaticamente como plugin de cuantizacion (`quantization="glq"`), con activaciones bf16 y `max_num_batched_tokens=2048` como paso de prefill recomendado por debajo de 70 GiB de VRAM.
- Razonamiento y generacion de codigo en estaciones de trabajo con 32 GB: en esa VRAM `glq-code` planifica una ventana de 65.536 tokens, suficiente para tareas de edicion de repositorios y analisis de ficheros largos.
- Evaluacion de alineacion de valores: el ajuste supervisado sobre arete-data-pairs hace del modelo un candidato para experimentos de comportamiento alineado, comparandolo con el Qwen3.8-27B original.
- Integracion en pipelines de Transformers: mediante `glq.hf_integration` y `AutoModelForImageTextToText` con `device_map="cuda"` y dtype bfloat16, para prototipado e investigacion sin desplegar un servidor.
- Despliegue multimodal en texto: aunque el modelo base es image-text-to-text, el ejemplo de vLLM desactiva imagen, video y audio (`limit_mm_per_prompt` a 0) para servir solo texto con menor consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es el SQNR medio de pesos de 22,00 dB sobre 400 capas cuantizadas con 128 muestras de calibracion de WikiText-2 (2048 tokens cada una).

## Requisitos de hardware

- VRAM para inferencia: el repositorio ocupa 18,2 GB en disco; en 32 GB cabe con ventana de 65.536 tokens y en 24 GB con 16.384 tokens (planificacion de `glq-code >= 0.8.38`).
- KV cache: una secuencia de 262.144 tokens requiere aproximadamente 16,3 GiB adicionales sobre los pesos, segun la comprobacion de arranque de vLLM; en una tarjeta de 32 GB hay que reducir `max_model_len`.
- GPU recomendadas: tarjetas de 24 GB (p. ej. RTX 4090) y 32 GB funcionan con ventanas reducidas; por encima de 70 GiB de VRAM se puede usar el paso de prefill por defecto de `vllm serve`.
- Cabe en GPU consumer: si, en modelos de 24 GB y 32 GB con los limites de contexto indicados.
- Opciones de despliegue: vLLM (recomendado, con `quantization="glq"` y plugin automatico), Transformers con `glq[hf]` (`transformers` y `accelerate`), y los wrappers `glq-chat` y `glq-code` (requieren `glq >= 0.8.36`; 0.8.38 en 24 GB). Requiere `glq >= 0.7.0` por el layout trellis en formato MMA-fragment.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-GLQ-trellis-3inst-4bpw | 27B (9.118.305.520 en metadatos) | 262.144 base; 16.384-65.536 en la practica | GLQ 4,0 bpw | Apache 2.0 | Hugging Face, 24.726 descargas |
| NousResearch/Arete-27B (base) | 27B | 262.144 | bf16 | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B (arquitectura original) | 27B | 262.144 | bf16 y otras | no disponible en la informacion | Hugging Face |

La comparativa se limita a estos tres porque la informacion proporcionada no incluye otros modelos de la misma categoria. Frente al base en bf16, la version GLQ reduce el peso en disco a 18,2 GB a 4,0 bpw, a costa de un SQNR de pesos de 22,00 dB; no hay datos de benchmarks que permitan comparar la perdida de calidad en tareas.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; el ajuste SFT de alineacion de valores no garantiza ausencia de alucinaciones.
- La cuantizacion a 4,0 bpw introduce error de pesos (SQNR medio 22,00 dB); el propio autor indica que GLQ rinde mejor en el rango de 2-4 bits, pero no se aportan metricas de degradacion en tareas.
- El contexto largo consume memoria: 262.144 tokens exigen unos 16,3 GiB de KV cache adicionales; en 24-32 GB hay que limitar `max_model_len`.
- Tool calling fragil si se configura mal: un parser ausente o incorrecto falla en silencio y produce llamadas que no se parsean; se recomienda `glq-code` o fijar `qwen3_xml`.
- Dependencia de versiones: el checkpoint exige `glq >= 0.7.0`; `glq-code` y `glq-chat` necesitan `glq >= 0.8.36` (0.8.38 en 24 GB) porque la tabla de servicio identifica el modelo por nombre y "Arete" no indica Qwen; versiones anteriores lo rechazan o lo sirven en fp16 sin parser de razonamiento.
- En scripts con vLLM es obligatorio el guard `if __name__ == "__main__":` por el metodo de arranque `spawn` de multiprocesamiento.
- El modelo base es multimodal, pero las torres de vision y audio no estan cuantizadas y el ejemplo de servicio las desactiva; el soporte multimodal real en este checkpoint no esta documentado.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue concreta.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base y el dataset de ajuste tienen sus propias condiciones no detalladas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Arete-27B-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Repositorio GLQ: https://github.com/cnygaard/glq
- Paper referenciado en tags: https://arxiv.org/abs/2406.11235
