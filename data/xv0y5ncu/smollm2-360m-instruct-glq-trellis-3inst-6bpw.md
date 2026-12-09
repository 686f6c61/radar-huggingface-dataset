# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw

## Resumen

Este repositorio contiene una versión cuantizada de SmolLM2-360M-Instruct, el modelo de lenguaje compacto de Hugging Face, publicada por el usuario xv0y5ncu. La cuantización se ha realizado con GLQ (Global Linear Quantization) empleando un codebook trellis de estilo QTIP (TCQ) a 6 bits por peso, en la variante "3INST" sin tablas de búsqueda y con tasa uniforme en todas las capas. El resultado es un checkpoint de aproximadamente 0,31 GiB de pesos cargados que reduce el espacio ocupado frente al bf16 original manteniendo una perplejidad prácticamente idéntica.

El modelo base, SmolLM2-360M-Instruct, es un transformer decoder-only de 360 millones de parámetros entrenado por Hugging Face sobre 4 billones de tokens (FineWeb-Edu, DCLM, The Stack y datasets filtrados propios), con un post-entrenamiento basado en SFT y DPO sobre UltraFeedback. Está pensado para ejecución en dispositivo y entornos con recursos muy limitados, y esta variante cuantizada rebaja aún más la huella de memoria.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización reciente (trellis/TCQ con GLQ) aplicada a un modelo pequeño; por otro, ofrece métricas medidas de forma reproducible en vLLM sobre una RTX PRO 6000 Blackwell, lo que permite evaluar el compromiso entre perplejidad, velocidad y tamaño de pesos en un rango de 3 a 6 bits por peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), pesos cuantizados con GLQ trellis (TCQ) |
| Parámetros totales | 165.755.840 (según safetensors del checkpoint cuantizado); el modelo base se denomina 360M |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada para esta variante cuantizada |
| Tipos de cuantización | 6 bits por peso (bpw), trellis/TCQ, variante 3INST, tasa uniforme en todas las capas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `trellis`, runtime validado en vLLM con `glq`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del SmolLM2-360M-Instruct original, que es un transformer decoder-only denso de la familia Llama. La cuantización sustituye los pesos bf16 por un codebook trellis de estilo QTIP (trellis-coded quantization, TCQ) con 6 bits por peso, variante 3INST y sin tablas de búsqueda ("lookup-free"), aplicada de forma uniforme a todas las capas. El proceso se ejecutó con la herramienta GLQ mediante el comando `glq-quantize` con `--codebook trellis --bpw 6 --nsamples 128 --seqlen 2048`, usando 128 muestras de calibración de 2048 tokens.

El modelo base se entrenó con 4 billones de tokens sobre FineWeb-Edu, DCLM, The Stack y datasets filtrados adicionales; el post-entrenamiento incluyó SFT con datos públicos y propios (smol-smoltalk) y DPO con UltraFeedback binarizado. La model card del autor de la cuantización no aporta detalles adicionales sobre el pipeline de entrenamiento del modelo original más allá de lo heredado de Hugging Face, y no se documentan innovaciones de decodificación especulativa ni atención lineal en esta variante.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (el autor verifica salida coherente en la prueba de humo con chat-template).
- Instrucciones generales, reescritura de texto y resumen, heredadas del SFT del modelo base.
- Conocimiento y razonamiento básico a escala de 360M parámetros.
- Generación de código limitada, derivada del entrenamiento sobre The Stack; sin garantías de calidad para tareas complejas.
- Soporte de function calling: la model card original lo atribuye explícitamente al modelo de 1.7B, no al de 360M.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Inferencia en dispositivo y edge: con 0,31 GiB de pesos cargados a 6 bpw, el modelo cabe holgadamente en GPUs de consumo y en entornos con memoria muy restringida, lo que permite desplegar asistentes locales sin conexión.
- Prototipado rápido de pipelines de chat: la integración con vLLM mediante `--quantization glq` permite levantar un servidor compatible con la API de OpenAI en minutos para validar flujos conversacionales.
- Servicio de alto throughput en lote: con 4.466 tok/s agregados a B=32 en una RTX PRO 6000 Blackwell, es adecuado para tareas de clasificación, etiquetado o generación masiva de texto corto donde la latencia por petición no es crítica.
- Generación de texto auxiliar en aplicaciones móviles o de escritorio: reescritura de frases, resúmenes breves y respuestas a preguntas frecuentes con un consumo de memoria inferior a 1 GiB.
- Evaluación de técnicas de cuantización: sirve como banco de pruebas reproducible para comparar GLQ trellis a 3, 4, 5 y 6 bpw frente a bf16 en perplejidad y velocidad.
- Filtrado y preprocesado de datos: generación de descripciones cortas o reformateo de registros en pipelines de datos donde el coste por token debe ser mínimo.
- Docencia e investigación en eficiencia de modelos: permite experimentar con cuantización TCQ en hardware asequible sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a perplejidad en wikitext-2 (secuencia de 2048, 128 ventanas no solapadas) medida a través de vLLM, junto con throughput en una RTX PRO 6000 Blackwell con vLLM 0.27.1, glq 0.8.8, CUDA graphs completas y decodificación de 256 tokens.

| Variante | Pesos cargados | PPL wikitext-2 | Delta PPL | SQNR medio | tok/s B=1 | tok/s agregado B=32 |
|---|---|---|---|---|---|---|
| bf16 (referencia) | — | 12,735 | — | — | — | — |
| 6 bpw (este modelo) | 0,31 GiB | 12,755 | +0,16 % | 33,20 dB | 264 | 4.466 |
| 5 bpw | 0,27 GiB | 12,834 | +0,78 % | 27,67 dB | 264 | 4.383 |
| 4 bpw | 0,24 GiB | 13,085 | +2,7 % | 22,04 dB | 303 | 6.478 |
| 3 bpw | 0,20 GiB | 14,173 | +11,3 % | 16,19 dB | 294 | 6.650 |

El TTFT fue de 16 ms a B=1 en todas las variantes. No se ejecutaron evaluaciones de tareas (MMLU, HumanEval, GSM8K) a este tamaño de modelo, por lo que no hay resultados de benchmarks de tareas disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,31 GiB solo de pesos a 6 bpw; con caché KV y overhead del runtime, el consumo total se mantiene por debajo de 1-2 GiB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GiB de VRAM; el autor validó en RTX PRO 6000 Blackwell, pero el modelo cabe en GTX 1650, RTX 3050, RTX 4060 y similares.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU discretas modernas y en iGPU con memoria unificada suficiente.
- Opciones de despliegue: vLLM con `glq >= 0.8.8` y `--quantization glq` (ruta validada). La ruta de Hugging Face transformers no está probada para este checkpoint. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 16 ms a B=1; 264 tok/s a B=1 y 4.466 tok/s agregados a B=32 en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolLM2-360M-Instruct GLQ 6 bpw) | 165,7 M en safetensors | No disponible | 6 bpw trellis/TCQ | Apache 2.0 | Hugging Face, runtime vLLM con glq |
| SmolLM2-360M-Instruct (bf16) | 360 M | No disponible en la información | bf16 | Apache 2.0 | Hugging Face, transformers/vLLM |
| SmolLM2-135M-Instruct | 135 M | No disponible en la información | bf16 | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | No disponible en la información | bf16 | Apache 2.0 | Hugging Face |

La comparación cuantitativa con alternativas de cuantización (por ejemplo, GPTQ o AWQ a 4 bits) no está disponible en la información proporcionada, ya que el autor solo publica la escalera de variantes GLQ del mismo modelo.

## Limitaciones y advertencias

- Modelo de 360M parámetros: capacidad de razonamiento, conocimiento factual y calidad de código muy por debajo de modelos de varios miles de millones; riesgo alto de alucinación en preguntas factuales.
- La variante a 6 bpw mantiene la perplejidad prácticamente igual a bf16 (+0,16 %), pero no se han medido tareas downstream, por lo que el impacto en calidad de instrucciones no está cuantificado.
- El soporte de function calling solo está documentado para el modelo de 1.7B, no para el de 360M.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- La ruta de transformers no está probada para este checkpoint; el uso en producción requiere vLLM con glq >= 0.8.8, lo que limita las opciones de despliegue.
- Las cifras de perplejidad se midieron a través de vLLM en una sesión concreta y no son directamente comparables con series de PPL medidas con transformers.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el checkpoint derivado; conviene validar el comportamiento antes de desplegarlo.
- Sesgos: no se documentan análisis de sesgo específicos para esta variante; hereda los del modelo base, entrenado principalmente con datos web en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio de GLQ: https://github.com/cnygaard/glq
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Recetas de alineamiento: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Variante 5 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Variante 4 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
- Variante 3 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw
