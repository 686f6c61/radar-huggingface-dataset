# TachyHealthResearch/gemma-4-31B-it-qat-w4a16-ct-gguf

## Resumen

Este repositorio contiene una conversión a formato GGUF del modelo `google/gemma-4-31B-it-qat-w4a16-ct`, un Gemma 4 de 31B de parámetros en su variante instruction-tuned y cuantizada con Quantization-Aware Training (QAT). La conversión la publica TachyHealthResearch, un perfil de investigación sanitaria, y su valor principal es permitir la ejecución del modelo en entornos de inferencia basados en llama.cpp con un peso de aproximadamente 19,6 GB, frente a los ~64 GB que ocuparía en precisión completa.

El modelo hereda las capacidades conversacionales de la familia Gemma 4 instruction-tuned, con una ventana de contexto que no se detalla en la información disponible. La etiqueta `endpoints_compatible` sugiere que el repositorio está preparado para servirse a través de la infraestructura de endpoints de Hugging Face, y la model card indica explícitamente cómo servir el GGUF con vLLM usando el tokenizer del repositorio fuente.

La relevancia de esta ficha es doble: documenta una ruta práctica de despliegue (GGUF Q4_0 sobre llama.cpp o vLLM) para un modelo de 31B, y advierte de las limitaciones de trazabilidad de la conversión, ya que el autor no publica benchmarks, licencia ni idiomas en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; transformer decoder-only, según el modelo base, no confirmado en la información) |
| Parámetros totales | 32.106.631.740 (~32,1B según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (GGUF); origen: 4 bits, group_size 32, simétrico (w4a16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversión desde safetensors del repo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 de Google y de su variante instruction-tuned (`-it`). El sufijo `qat-w4a16-ct` indica que el checkpoint de origen fue entrenado con Quantization-Aware Training para pesos de 4 bits y activaciones de 16 bits, con un esquema de cuantización de 4 bits, grupo de 32 y simetría. El sufijo `ct` no se explica en la model card.

El repositorio en sí no documenta el proceso de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp y posteriormente se cuantizó a Q4_0 con `llama-quantize`. No se especifica qué ficheros GGUF concretos contiene el repositorio ni sus nombres.

## Capacidades

- Generación de texto conversacional: el sufijo `-it` y la etiqueta `conversational` confirman el ajuste para diálogo multi-turno.
- Razonamiento y matemáticas: capacidades esperables de un modelo Gemma 4 de 31B, aunque no se documentan resultados que lo confirmen.
- Generación de código: no confirmada explícitamente en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Modo thinking: no disponible.
- Visión o audio: no disponible; el modelo se presenta como conversacional de texto.

## Casos de uso

- Despliegue en servidores sin GPU de gran VRAM: al ser un GGUF Q4_0 de ~19,6 GB, permite servir un modelo de 31B en una única GPU de 24 GB o en configuraciones con offloading parcial a CPU, algo inviable con el checkpoint de precisión completa.
- Inferencia en local con llama.cpp u Ollama: el formato GGUF es el nativo de estas herramientas, lo que facilita prototipado rápido en estaciones de trabajo sin infraestructura de servidor dedicada.
- Servicio con vLLM para endpoints compatibles con OpenAI: la etiqueta `endpoints_compatible` y la instrucción de servir con `vllm serve <repo>:<file>.gguf --tokenizer google/gemma-4-31B-it-qat-w4a16-ct` permiten montar una API compatible con clientes existentes.
- Asistentes conversacionales de dominio sanitario: dado el perfil del autor (TachyHealthResearch), encaja como base para prototipos de triaje o soporte informativo, siempre con validación humana y sin sustituir criterio clínico.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de un modelo QAT w4a16 al pasar a Q4_0 en tareas de razonamiento y generación.
- Fine-tuning ligero sobre GGUF: aunque no es el flujo habitual, permite experimentar con adaptadores y despliegues de bajo coste antes de invertir en el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20-22 GB con Q4_0 (pesos de ~19,6 GB más overhead de contexto y KV cache). El tamaño exacto de la KV cache depende de la longitud de contexto, que no se documenta.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para carga completa en una sola tarjeta; RTX A6000 (48 GB) con margen amplio.
- ¿Cabe en GPU consumer? Sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado; en GPUs de 16 GB requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con tokenizer del repo fuente), y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 31B QAT GGUF Q4_0) | ~32,1B | no disponible | GGUF | no disponible | Hugging Face |
| google/gemma-4-31B-it-qat-w4a16-ct (base) | ~32,1B | no disponible | safetensors | no disponible | Hugging Face |
| Alternativas de 30B en GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial sin verificar la licencia del modelo base de Google.
- No se documentan idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas distintas del inglés.
- No se publican benchmarks ni evaluaciones de la cuantización Q4_0, por lo que se desconoce la degradación respecto al checkpoint QAT original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; en dominios sanitarios (perfil del autor) requiere supervisión experta obligatoria.
- El tamaño del repo (19,6 GB) y la ausencia de nombres de fichero en la model card dificultan saber qué variantes GGUF exactas se incluyen.
- La instrucción de servir con vLLM exige usar el tokenizer del repo base; un tokenizer incorrecto puede producir degradación silenciosa en la generación.
- No se especifica la longitud de contexto efectiva del GGUF, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TachyHealthResearch/gemma-4-31B-it-qat-w4a16-ct-gguf
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
- llama.cpp (herramienta de conversión y cuantización): https://github.com/ggerganov/llama.cpp
- vLLM (servidor de inferencia): https://github.com/vllm-project/vllm
