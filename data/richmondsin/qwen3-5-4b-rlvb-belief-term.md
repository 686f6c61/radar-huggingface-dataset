# richmondsin/Qwen3.5-4B-RLVB-Belief-Term

## Resumen

Qwen3.5-4B-RLVB-Belief-Term es un modelo derivado de Qwen/Qwen3.5-4B publicado por el usuario richmondsin en Hugging Face. No se trata de un entrenamiento desde cero ni de un modelo oficial de Alibaba: es el modelo base Qwen3.5-4B con un adaptador LoRA ya fusionado en los pesos, distribuido como modelo completo en formato safetensors. El autor lo etiqueta como `merged-lora` y documenta el hash SHA-256 del adaptador original, lo que permite verificar la procedencia de la mezcla.

El interés del modelo es acotado pero concreto: sirve como instantánea reproducible de un ajuste fino sobre Qwen3.5-4B, útil para quien quiera evaluar el efecto de ese adaptador sin tener que aplicar la fusión LoRA por su cuenta. Al conservar la arquitectura y el tokenizador del modelo base, hereda sus capacidades multimodales (image-text-to-text) y su ventana de contexto, aunque la model card no documenta ni los datos de entrenamiento del adaptador ni el propósito específico del ajuste.

La información publicada es muy escasa: no hay licencia declarada, no se listan idiomas soportados y no se aportan resultados de benchmarks ni detalles sobre el dataset de ajuste. Cualquier evaluación seria del modelo requiere contrastarlo directamente con Qwen3.5-4B en las tareas de interés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el repo no incluye variantes GGUF ni AWQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es una fusión de un adaptador LoRA sobre Qwen3.5-4B. Segun la model card, el adaptador tiene rango 16, `lora_alpha` 32 y afecta a 200 módulos LoRA. La regla de fusión aplicada es `W <- W + (lora_alpha / r) * B @ A`, es decir, escala 2, calculada en fp32 y almacenada en bf16. El autor publica el hash SHA-256 del adaptador (`b6382b718e482d1e589053d148c61e6429c87160fb2df091aea0da19c283425b`) para trazabilidad.

No se documenta el dataset de entrenamiento del adaptador, el número de tokens vistos, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se describe ninguna innovación técnica más allá de la propia fusión LoRA. La arquitectura subyacente (atención, capas, mecanismo multimodal) corresponde a Qwen3.5-4B y no se detalla en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento y matemáticas: presumiblemente heredados del base, sin verificación publicada.
- Generación de código: presumiblemente heredada del base, sin verificación publicada.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no documentadas.
- Modo thinking: no documentado.

## Casos de uso

- Evaluación de adaptadores LoRA fusionados: el modelo permite comparar directamente el efecto del adaptador sobre Qwen3.5-4B sin necesidad de reproducir la fusión, gracias al hash publicado.
- Reproducibilidad de experimentos: investigadores que necesiten una instantánea exacta del modelo fusionado pueden usar este repo como referencia verificable.
- Prototipado multimodal ligero: al ser un modelo de ~4,7 mil millones de parámetros con entrada de imagen y texto, cabe en GPUs de gama alta de consumo para pruebas de concepto.
- Fine-tuning posterior: sirve como punto de partida para nuevos ajustes sobre una base ya modificada, siempre que se respete la licencia del modelo base (no declarada aquí).
- Generación de descripciones de imagen en pipelines internos: el pipeline image-text-to-text permite tareas de captioning o VQA en entornos controlados.
- Comparación de linajes de modelos: útil en estudios que analicen cómo distintos adaptadores LoRA afectan al comportamiento de un mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB para inferencia cómoda con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 3-4 GB de pesos (requiere cuantizar el modelo, ya que el repo solo publica bf16).
- GPU recomendadas: A100 40 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) con margen ajustado; en GPUs de 8-12 GB sería necesario cuantizar.
- Opciones de despliegue: transformers (nativo), vLLM y TGI si el modelo base es compatible; llama.cpp/Ollama requerirían convertir los pesos a GGUF, no incluido en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| richmondsin/Qwen3.5-4B-RLVB-Belief-Term | ~4,66 B | no disponible | no disponible | Hugging Face, 92 descargas | LoRA fusionado, multimodal |
| Qwen/Qwen3.5-4B | ~4,66 B | no disponible en esta ficha | la del modelo base | Hugging Face, oficial | Modelo original sin adaptador |
| Otros derivados de Qwen3.5-4B | ~4,66 B | variable | variable | Hugging Face | Depende del adaptador aplicado |

La comparación relevante es contra el propio Qwen3.5-4B: este modelo solo se diferencia por el adaptador fusionado, cuyo efecto no está documentado con métricas.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial es incierto y depende de la licencia del modelo base Qwen3.5-4B, que debe consultarse por separado.
- No se documentan los datos de entrenamiento del adaptador, por lo que se desconocen sesgos introducidos.
- Riesgo de alucinación inherente a modelos de ~4,7 B, sin evaluación publicada que lo cuantifique.
- No se especifican idiomas soportados; el rendimiento fuera del inglés o chino es incierto.
- El propósito del ajuste ("Belief-Term") no se explica en la model card, lo que dificulta anticipar su comportamiento.
- Solo se publican pesos en bf16; no hay GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware modesto sin cuantización manual.
- Modelo con muy poca tracción (92 descargas, 2 likes): no hay evidencia comunitaria de calidad ni de estabilidad.
- La fusión LoRA en fp32 con almacenamiento en bf16 puede introducir diferencias numéricas menores respecto a aplicar el adaptador en tiempo de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB-Belief-Term
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
