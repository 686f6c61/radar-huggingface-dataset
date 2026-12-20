# Useruser2statsaltalt/Eclipse-0.2-1.1M

## Resumen

Eclipse-0.2-1.1M es un modelo de lenguaje de escala extrema (SLM, *small language model*) de 1,1 millones de parametros, desarrollado por el usuario de Hugging Face `Useruser2statsaltalt`. Se trata de un transformer tipo Llama de apenas 3 capas y dimension oculta de 128, disenado explicitamente para ejecutarse en CPU y servir como experimento de investigacion sobre los limites minimos de capacidad en modelos de lenguaje.

El modelo fue entrenado sobre 99.000 documentos del dataset `HuggingFaceTB/cosmopedia-100k` (con 1.000 reservados para validacion) durante 11 minutos en una GPU T4. Su relevancia es fundamentalmente academica y experimental: sirve para estudiar el comportamiento de modelos ultrapequenos, validar pipelines de entrenamiento y evaluar hasta que punto un modelo de ~1M de parametros puede producir texto minimamente coherente.

Con un vocabulario de 4.096 tokens y una longitud de contexto de solo 128 tokens, Eclipse-0.2-1.1M esta muy por debajo de los modelos de produccion actuales en cuanto a capacidad, pero su licencia Apache 2.0 y su reducidisimo tamano lo convierten en una pieza util para demos, tests de infraestructura y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) |
| Parametros totales | 1.134.208 (~1,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp) |
| Idiomas soportados | no disponible (entrenado con cosmopedia-100k, mayoritariamente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Eclipse-0.2-1.1M sigue una arquitectura transformer decoder-only de estilo Llama con las siguientes caracteristicas: vocabulario de 4.096 tokens, 3 capas, dimension oculta de 128, dimension intermedia de 358, 4 cabezas de atencion, activacion SwiGLU, normalizacion RMSNorm y codificacion posicional RoPE. El optimizador empleado fue AdamW.

El entrenamiento se realizo sobre 99.000 documentos de `HuggingFaceTB/cosmopedia-100k` durante 11 minutos en una GPU T4. El conjunto de validacion (1.000 documentos, 985.743 tokens) arrojo una perdida de validacion de 3,5671, una perplejidad de 35,41, una precision top-1 del 34,99 %, top-5 del 54,51 % y top-10 del 61,62 %. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La model card indica que el autor planea futuras versiones con datasets mayores y cambios arquitectonicos.

## Capacidades

- Generacion de texto autoregresiva basica en ingles.
- Razonamiento y coherencia muy limitados: las generaciones de ejemplo en la model card muestran divagaciones y perdida de contexto tras pocas palabras.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el entrenamiento con cosmopedia-100k sugiere predominio del ingles.
- No dispone de modo de razonamiento explicito (etiquetas think), vision, audio ni capacidades multimodales.
- Ejecutable en CPU por su reducido tamano.

## Casos de uso

- Educacion e investigacion sobre SLM: permite estudiar el efecto del tamano, la profundidad y el dataset en la calidad de las generaciones con un coste de entrenamiento de minutos en una GPU T4.
- Pruebas de infraestructura de inferencia: util para validar pipelines de despliegue (llama.cpp, vLLM, TGI) con un modelo que ocupa menos de 5 MB en disco antes de pasar a modelos reales.
- Benchmarking de cuantizacion: al ser tan pequeno, permite comparar rapidamente tecnicas de cuantizacion (int8, int4) y medir su impacto en perplejidad sin grandes recursos.
- Generacion de texto de relleno en prototipos: para demos de UI o tests de integracion donde se necesita un modelo real pero el contenido no importa.
- Experimentos de destilacion o inicializacion: puede servir como punto de partida para estudiar tecnicas de inicializacion o curricula de entrenamiento en modelos ultrapequenos.
- Ensenanza de tokenizacion y arquitectura transformer: su vocabulario de 4.096 tokens y 3 capas lo hacen manejable para inspeccionar pesos y activaciones en clase.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados en la informacion disponible son de la tarea `arc_easy`:

| Tarea | Metrica | Valor |
|---|---|---|
| arc_easy | acc | 0,2803 |
| arc_easy | acc_stderr | 0,0092 |
| arc_easy | acc_norm | 0,2904 |
| arc_easy | acc_norm_stderr | 0,0093 |
| Validacion | loss | 3,5671 |
| Validacion | perplexity | 35,41 |
| Validacion | top-1 accuracy | 34,99 % |
| Validacion | top-5 accuracy | 54,51 % |
| Validacion | top-10 accuracy | 61,62 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en fp32 (1,13 M de parametros x 4 bytes), por lo que cabe en cualquier GPU, iGPU o incluso CPU.
- GPU recomendadas: ninguna en particular; el modelo fue entrenado en una T4 y puede ejecutarse en cualquier hardware.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU sin problemas.
- Opciones de despliegue: llama.cpp, transformers de Hugging Face, Ollama (previa conversion a GGUF) y TGI. vLLM es tecnicamente posible pero sobredimensionado para este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la latencia sera del orden de milisegundos en CPU y sub-milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eclipse-0.2-1.1M | 1,1 M | 128 | Apache 2.0 | Hugging Face |
| TinyStories-1M (Microsoft) | ~1 M | 512 | MIT | Hugging Face |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face |

Eclipse-0.2-1.1M es comparable en escala a TinyStories-1M, aunque este ultimo se entrena con un dataset especifico de cuentos y suele mostrar mejor coherencia narrativa en ese dominio. Frente a GPT-2 small o SmolLM-135M, Eclipse-0.2-1.1M es dos ordenes de magnitud menor y no es competitivo en calidad general. No se dispone de comparativas directas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de generacion muy baja: los ejemplos de la model card muestran texto incoherente y divagante incluso en prompts triviales.
- Contexto de solo 128 tokens, insuficiente para la mayoria de tareas practicas.
- Vocabulario de 4.096 tokens, muy reducido, lo que limita la cobertura lexica y la calidad de la tokenizacion.
- Riesgo elevado de alucinacion y de perdida de coherencia; no apto para uso en produccion ni para tareas que requieran fiabilidad.
- Sesgos desconocidos: no se documenta analisis de sesgos; el dataset cosmopedia-100k es sintetico y mayoritariamente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es funcional para aplicaciones reales.
- Entrenado en 11 minutos con 99k documentos; no hay evidencia de convergencia ni de estabilidad de entrenamiento.
- No se documentan idiomas soportados; asumir solo ingles es lo prudente.

## Enlaces

- Hugging Face: https://huggingface.co/Useruser2statsaltalt/Eclipse-0.2-1.1M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
