# Zesearch/Zevo-Math-L2

## Resumen

Zevo-Math-L2 es un modelo de lenguaje especializado en razonamiento matematico desarrollado por Zesearch mediante un proceso que el autor denomina "evolucion autonoma de modelos" en nivel de autonomia L2. En este nivel, el sistema Zevo selecciona de forma autonoma los datos de entrenamiento y los detalles de ejecucion, mientras que el metodo de entrenamiento (GRPO) y el modelo base (Qwen2.5-Math-7B) son especificados por el usuario. El resultado es un ajuste fino completo sobre la arquitectura Qwen2.5-Math-7B, un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones).

El modelo se publica como pesos completos en formato safetensors, con licencia Apache 2.0 y soporte exclusivo para ingles. Su relevancia radica en dos frentes: por un lado, ofrece un punto de referencia empirico sobre hasta donde puede llevar el ajuste fino con GRPO a un modelo base ya especializado en matematicas; por otro, documenta de forma publica el proceso de seleccion de checkpoint mediante validacion (iteracion 5 seleccionada, no necesariamente la ultima entrenada), lo que permite auditar la metodologia.

Las puntuaciones reportadas muestran un salto notable frente al baseline inicial en el conjunto de test (54,96 % de media frente a 31,05 %), con resultados destacados en GSM8K (92,34 %) y Hendrycks (87,77 % en validacion), pero con caidas severas en benchmarks de competicion como AIME 2024-2026 (12,22 %) y Minerva (31,99 %). Esto lo posiciona como un modelo util para aritmetica y problemas de nivel escolar, pero limitado en matematicas de alta dificultad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Math-7B |
| Metodo de ajuste | GRPO (Group Relative Policy Optimization) |
| Iteracion seleccionada | 5 |
| Tamano del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-Math-7B: un transformer decoder-only denso con atencion por causalidad estandar, sin mezcla de expertos ni mecanismos hibridos. No se dispone de informacion en la model card sobre el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa del modelo base, por lo que estos datos se marcan como no disponibles.

El entrenamiento consiste en un ajuste fino completo mediante GRPO (Group Relative Policy Optimization), una variante de optimizacion por politica proximal que genera multiples respuestas por prompt y refuerza aquellas con mayor recompensa relativa dentro del grupo. La model card indica que los datos de entrenamiento y los detalles de ejecucion fueron elegidos de forma autonoma por el sistema Zevo, mientras que el metodo y el modelo base fueron fijados por el usuario. Se selecciono la iteracion 5 como checkpoint retenido segun validacion; los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de SFT o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con el tokenizer incluido en el repositorio.
- Razonamiento matematico y resolucion de problemas aritmeticos, algebraicos y de nivel escolar, con resultados altos en GSM8K y Hendrycks.
- Generacion de cadenas de razonamiento paso a paso para problemas matematicos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo puede producir cadenas de razonamiento largas, pero no se describe infraestructura de agente.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver y explicar problemas de aritmetica y algebra de nivel escolar, aprovechando su 92,34 % en GSM8K para generar soluciones paso a paso con fines educativos.
- Generacion de datasets sinteticos de matematicas: util para producir pares problema-solucion que alimenten el entrenamiento de otros modelos o sistemas de evaluacion, dado su rendimiento en problemas de tipo Hendrycks.
- Verificacion de respuestas aritmeticas en pipelines de datos: puede emplearse como componente de comprobacion en procesos de limpieza o validacion de contenido numerico, con la cautela de que no es fiable en problemas de competicion.
- Investigacion sobre evolucion autonoma de modelos: el modelo sirve como caso de estudio reproducible (run publico con journal de experimentos) para analizar como la seleccion autonoma de datos y la optimizacion GRPO afectan al rendimiento.
- Baseline para experimentos de RL: investigadores pueden comparar sus propios ajustes con GRPO contra este checkpoint sobre el mismo modelo base Qwen2.5-Math-7B.
- Prototipado de asistentes de calculo en ingles: integrable via `transformers` en aplicaciones de demostracion que requieran resolucion de operaciones y explicaciones breves, siempre con validacion humana de resultados.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son comparables entre si):

| Benchmark | Split | Score (%) |
|---|---|---|
| Media del suite | Validacion | 56,73 |
| Media del suite | Test | 54,96 |
| Baseline inicial (comparacion con paper) | Test | 31,05 |
| Referencia humana (checkpoint de referencia) | Test | 49,88 |
| val-omni | Validacion | 25,69 |
| val-hendrycks | Validacion | 87,77 |
| gsm8k | Test | 92,34 |
| math500 | Test | 77,60 |
| minerva | Test | 31,99 |
| olympiad | Test | 45,63 |
| aime2426 | Test | 12,22 |
| amc23 | Test | 70,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16 con `device_map="auto"`; en GPUs de 16 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: `transformers` con `accelerate` (soporte nativo documentado), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L2 | 7,6 B | no disponible | Matematicas (GRPO sobre Qwen2.5-Math-7B) | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B (base) | 7,6 B | no disponible | Matematicas | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 128 K (segun documentacion publica de Qwen) | Instruccion general | Apache 2.0 | Hugging Face |

La comparativa de rendimiento directo con alternativas no esta disponible en la informacion proporcionada, ya que la model card solo incluye el baseline inicial y una referencia humana del propio paper, sin desglose por modelo comparable.

## Limitaciones y advertencias

- Rendimiento muy bajo en matematicas de competicion: AIME 2024-2026 con 12,22 % y Minerva con 31,99 % indican que no es adecuado para problemas de alta dificultad.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion: la model card advierte explicitamente que las salidas pueden ser incorrectas o sesgadas y que las puntuaciones no establecen fiabilidad en entradas arbitrarias.
- Sesgos conocidos: no documentados en la informacion proporcionada, pero heredables del corpus de entrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el uso queda sujeto a los terminos del modelo base Qwen2.5-Math-7B enlazados en la model card.
- La seleccion de checkpoint mediante validacion implica que el modelo no es necesariamente la ultima iteracion entrenada; el rendimiento puede diferir del esperado en la iteracion final.
- El repositorio excluye estado del optimizador y logs internos de ejecucion, por lo que no es posible reproducir el entrenamiento a partir de los pesos publicados.
- Contexto maximo no documentado: no se debe asumir una ventana larga sin verificacion previa.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
- Run publico (journal de experimentos): https://console.zevoai.dev/runs/1d436226-2d31-446f-beb8-49ef1b458e4d?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
