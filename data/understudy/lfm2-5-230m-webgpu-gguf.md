# understudy/LFM2.5-230M-WebGPU-GGUF

## Resumen

LFM2.5-230M-WebGPU-GGUF es una cuantización comunitaria en formato GGUF del modelo base LiquidAI/LFM2.5-230M, desarrollada por el usuario understudy para ejecución y entrenamiento experimental en navegador mediante WebGPU. El modelo original es un transformer de 229.693.184 parámetros (aproximadamente 230 millones) creado por Liquid AI, y esta variante lo comprime a 2 bits (Q2_K) con el objetivo de reducir el tamaño de descarga a 77.958.304 bytes, apto para demos de entrenamiento LoRA en el navegador.

La relevancia de esta ficha radica en que documenta una técnica concreta de cuantización extrema (Q2_K con matriz de importancia calibrada) aplicada a un modelo pequeño, junto con evidencia empírica de su degradación de calidad frente a una cuantización Q4_0. No es un modelo de propósito general para producción, sino una pieza experimental para validar flujos de entrenamiento en cliente.

El modelo conserva la licencia LFM Open License 1.0 del original, con condiciones de uso comercial, y se distribuye como un único archivo GGUF con pesos base, sin adaptador incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5 de Liquid AI; detalles de capas no disponibles) |
| Parametros totales | 229.693.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K (2 bits) en 83 matrices grandes, incluyendo el embedding atado; tensores pequeños de normalización y convolución en FP32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License 1.0 (lfm1.0), con condiciones de uso comercial |
| Formato de pesos | GGUF (un único archivo de 77.958.304 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2.5-230M, un transformer de aproximadamente 230 millones de parámetros. Esta variante no ha sido reentrenada: es una cuantización pura de los pesos BF16 originales mediante `llama-quantize` (build 9200 de llama.cpp) con `--pure` y `--token-embedding-type q2_k`. Se generó una matriz de importancia con `llama-imatrix` sobre texto sintético de calibración, cubriendo 82 proyecciones, y se aplicó Q2_K a las 83 matrices grandes, incluido el embedding atado. Cada bloque Q2_K almacena 256 códigos de 2 bits más escalas y offsets en 84 bytes.

El autor documenta un experimento de entrenamiento LoRA en Chrome WebGPU sobre Apple Silicon: 48 pasos, 30 capitales de estado de EE. UU., rango 8 en proyecciones de atención, alpha 16, batch 4, learning rate 0.001 y semilla 7. El adaptador PEFT resultante se exportó y se comparó con el modelo original QAD Q4_0. No se especifican datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Capacidad de ajuste fino en cliente mediante LoRA sobre proyecciones de atención, entrenando en el navegador con WebGPU.
- Exportación de adaptadores en formato PEFT tras el entrenamiento.
- Recuerdo de hechos simples tras ajuste fino (el experimento muestra 8/8 en prompts de entrenamiento y 3/20 en capitales de estado no vistas).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Demo educativa de entrenamiento LoRA en navegador: el archivo Q2_K permite descargar menos de 80 MB y ejecutar 48 pasos de entrenamiento en Chrome WebGPU sobre Apple Silicon, exportando un adaptador PEFT. Es adecuado porque el tamaño reducido facilita la carga inicial en el cliente.
- Validación de pipelines de cuantización extrema: investigadores pueden reproducir el flujo `llama-imatrix` + `llama-quantize --pure` con los comandos documentados y comparar la degradación frente a Q4_0 en tareas de recuerdo factual.
- Pruebas de concepto de asistentes conversacionales ligeros en el navegador: el modelo admite generación de texto y puede integrarse en demos web que no requieran alta precisión factual.
- Benchmarking de cuantización 2 bits: sirve como referencia para medir el impacto de Q2_K con embedding atado en modelos de ~230M, comparando 8/8 en entrenamiento frente a 3/20 en generalización.
- Investigación sobre sobreajuste y olvido catastrófico: el experimento con 30 capitales y evaluación en 40 preguntas fuera del conjunto permite estudiar cómo un adaptador LoRA de rango 8 afecta a un modelo base de 2 bits.
- Prototipado de flujos de despliegue GGUF en WebGPU: el archivo es compatible con el ecosistema GGUF y con la etiqueta `endpoints_compatible`, útil para probar integraciones de inferencia en cliente.

## Benchmarks y rendimiento

El autor publica una comparación empírica tras el entrenamiento LoRA, no benchmarks estándar (MMLU, HumanEval, GSM8K no están disponibles):

| Tarea tras entrenamiento | Q2_K | QAD Q4_0 original |
|---|---:|---:|
| Ocho prompts del conjunto de entrenamiento | 8/8 | 8/8 |
| Otras capitales de estado de EE. UU. | 3/20 | 3/20 |
| Capitales de país | 12/20 | 16/20 |

Las respuestas debían coincidir con la frase esperada tras normalizar acentos, énfasis, puntos y mayúsculas. Ambos adaptadores produjeron el formato solicitado en las 40 preguntas fuera del entrenamiento. El autor advierte que el modelo base de 2 bits a menudo se repite e inventa hechos, y que este ejercicio de una sola ejecución no mide calidad general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que la demo expande los pesos al cargar, por lo que la reducción de descarga (77,9 MB) no implica una reducción equivalente de memoria en GPU.
- GPU recomendadas: el experimento se ejecutó en Chrome WebGPU sobre Apple Silicon; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (~230M parámetros), aunque la memoria real depende de la expansión de pesos en el runtime.
- Opciones de despliegue: llama.cpp (build 9200 documentado), WebGPU en navegador; otras opciones como vLLM, Ollama o TGI no están documentadas para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento factual (capitales de país, tras LoRA) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| understudy/LFM2.5-230M-WebGPU-GGUF (Q2_K) | 229.693.184 | No disponible | 12/20 | LFM 1.0 | GGUF en Hugging Face |
| Demo QAD Q4_0 (mismo modelo base, otra cuantización) | 229.693.184 | No disponible | 16/20 | LFM 1.0 | Demo del autor |
| LiquidAI/LFM2.5-230M (BF16 original) | 229.693.184 | No disponible | No disponible | LFM 1.0 | Hugging Face |

La comparación disponible se limita al mismo modelo base en distintas cuantizaciones; no se han proporcionado datos de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- La cuantización Q2_K degrada la calidad: el autor reporta 12/20 en capitales de país frente a 16/20 del Q4_0, y advierte de repeticiones e invención de hechos.
- El archivo contiene solo los pesos base; no incluye adaptador LoRA. El usuario debe entrenar el suyo.
- La demo expande los pesos al cargar, por lo que el ahorro de descarga no se traduce en ahorro de VRAM.
- La evaluación es un ejercicio único con 30 ejemplos de entrenamiento y 40 preguntas de prueba; no mide calidad general ni robustez.
- No hay datos sobre sesgos, idiomas soportados, longitud de contexto ni rendimiento en tareas estándar.
- La licencia LFM Open License 1.0 incluye condiciones de uso comercial que deben revisarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-16; es un artefacto experimental sin validación comunitaria.
- El modelo base Q2_K "a menudo se repite e inventa hechos" según el propio autor, lo que lo desaconseja para aplicaciones factuales sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/understudy/LFM2.5-230M-WebGPU-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- GGUF BF16 original: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/blob/03502067c64ce32ac4fe87b0cec0310a1a13d3e9/LFM2.5-230M-BF16.gguf
- Demo de entrenamiento LoRA en navegador: https://optimizemyllm.com/?bits=2
- Licencia: LICENSE (en el repositorio de Hugging Face)
