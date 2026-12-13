# RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT2

## Resumen

RISTA-Gemma-4-26B-A4B-SFT2 es un checkpoint intermedio del pipeline de entrenamiento RISTA, desarrollado por RISys-Lab (Khalifa University, UAE) para inteligencia de amenazas ciberneticas (CTI). Se construye sobre google/gemma-4-26B-A4B-it mediante ajuste fino completo en cuatro etapas: mid-training en dominio CTI, SFT1 con respuestas cortas sin thinking, SFT2 con trazas de razonamiento (esta release) y RL con GRPO (que da lugar al modelo final RISTA).

El modelo conserva la arquitectura multimodal image-text-to-text de Gemma 4, con 25.805.936.206 parametros totales y un esquema de mezcla de expertos (la denominacion A4B indica aproximadamente 4.000 millones de parametros activos). Su interes radica en que documenta el estado intermedio del pipeline: ha aprendido razonamiento CTI y general con thinking activado, pero aun no ha pasado por la etapa de refuerzo verificable.

Esta release esta pensada exclusivamente para investigacion sobre las etapas de entrenamiento; el autor recomienda usar el modelo final RISTA-Gemma-4-26B-A4B para aplicaciones. Los pesos estan en bfloat16 y la plantilla de chat activa thinking por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos, base Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0, con referencia a la licencia Gemma 4 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer multimodal de tipo image-text-to-text con mezcla de expertos y aproximadamente 4.000 millones de parametros activos sobre 25.800 millones totales. La tokenizacion, la plantilla de chat y la arquitectura son las de la release RISTA; la plantilla activa thinking por defecto.

El entrenamiento es un ajuste fino completo sobre texto en cuatro etapas. La primera, MT (mid-training), cubre texto del dominio CTI mas replay general, con 591.333 filas de chat y 1 epoca. La segunda, SFT1, ajusta sobre 301.203 filas de respuestas CTI cortas y directas con thinking desactivado, 1 epoca. La tercera, SFT2 (esta release), ajusta sobre 92.500 filas con trazas de razonamiento durante 2 epocas, partiendo de SFT1. La cuarta, RL, aplica GRPO con recompensas verificables durante 200 pasos y produce el modelo final RISTA. El entrenamiento se realizo con Halo 1.3.0 en el marco de la competicion White Circle Halo, track ft-gemma.

## Capacidades

- Generacion de texto y razonamiento con thinking activado, incluyendo trazas de razonamiento aprendidas en la etapa SFT2.
- Razonamiento especializado en ciberinteligencia y amenazas (CTI): analisis de indicadores, contexto de actores y tecnicas.
- Procesamiento de entrada imagen-texto heredado de la base Gemma 4 (pipeline image-text-to-text).
- Conversacion multi-turno mediante la plantilla de chat de Gemma 4.
- Capacidades generales de razonamiento preservadas parcialmente por el replay general del mid-training.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Analisis de informes de amenazas: el modelo puede resumir y estructurar informes CTI en ingles, aprovechando el mid-training sobre 591.333 filas de dominio y su capacidad de razonamiento con thinking.
- Enriquecimiento de indicadores de compromiso: dado un conjunto de IoCs en texto, el modelo razona sobre su contexto y posibles campanas asociadas, util como apoyo a analistas SOC.
- Investigacion sobre etapas de entrenamiento: al ser un checkpoint intermedio, permite estudiar el efecto de SFT2 frente a SFT1 y frente al modelo final con GRPO en tareas de razonamiento CTI.
- Generacion de resumenes tecnicos de vulnerabilidades: a partir de descripciones y capturas (entrada imagen-texto), el modelo puede producir explicaciones en ingles para equipos de seguridad.
- Evaluacion comparativa de ajuste fino: sirve como referencia para medir cuanto aporta la etapa RL (GRPO) sobre el mismo pipeline, comparando con RISTA.
- Formacion y simulacion: generacion de escenarios y preguntas de razonamiento CTI para entrenamiento de analistas, siempre con verificacion contra fuentes primarias.

## Benchmarks y rendimiento

Resultados publicados en la model card con el arnes del autor y semillas 42 a 44, thinking activado:

| Modelo | CTI-15 (15 benchmarks, peso igual) | CTI-15 (ponderado por item) | Media general |
|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-SFT2 | 69,9 | 77,5 | 90,7 |
| Gemma 4 26B-A4B-it (base) | 63,1 | 69,5 | 91,9 |
| RISTA (final, tras GRPO) | 70,5 | 77,7 | 91,0 |

El checkpoint SFT2 supera a la base en CTI-15 pero queda ligeramente por detras del modelo final RISTA y algo por debajo de la base en la media general. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 52 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda un minimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16 sin cuantizar.
- En GPU de consumo (RTX 4090, 24 GB) no cabe en bfloat16; requeriria cuantizacion a 4 bits (aproximadamente 13-15 GB de pesos), no publicada oficialmente para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada), con endpoints compatibles segun los tags del Hub; vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-SFT2 | 25,8 B totales / ~4 B activos | no disponible | CTI con thinking (checkpoint intermedio) | Apache 2.0 (Gemma 4) | Hugging Face |
| RISTA-Gemma-4-26B-A4B | 25,8 B totales / ~4 B activos | no disponible | CTI con thinking (modelo final tras GRPO) | Apache 2.0 (Gemma 4) | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,8 B totales / ~4 B activos | no disponible | Multimodal general | Apache 2.0 (Gemma 4) | Hugging Face |

No se dispone de datos de otros modelos especializados en CTI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion; el autor recomienda usar el modelo final RISTA para aplicaciones.
- Con thinking desactivado y prompts que exigen respuesta solo en JSON, el modelo responde sin razonar y pierde precision en tareas de razonamiento, igual que RISTA.
- Las respuestas factuales pueden ser erroneas o estar desactualizadas; deben verificarse contra fuentes primarias.
- Solo soporta ingles segun los metadatos; no se documenta cobertura multilingue.
- No se documentan sesgos especificos, pero al derivar de Gemma 4 hereda los del modelo base.
- Licencia Apache 2.0 con referencia a la pagina de licencia de Gemma 4; conviene revisar los terminos de uso comercial de Gemma 4 antes de desplegar en produccion.
- Los datasets de entrenamiento (RISTA-Datasets) estan en preparacion, lo que limita la reproducibilidad por el momento.
- No hay paper ni codigo publicados todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT2
- Modelo final RISTA: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Datasets (en preparacion): https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Perfil del team lead: https://github.com/naufalso
