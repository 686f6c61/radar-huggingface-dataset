# openmodelkit/LFM3-1.7B-Omarchy-LoRA-Q4_K_M-llamacpp-OMK

## Resumen

LFM3-1.7B-Omarchy-LoRA-Q4_K_M-llamacpp-OMK es un "kit" de despliegue empaquetado por openmodelkit que combina el modelo base LiquidAI/LFM3-1.7B (en su cuantización Q4_K_M oficial de Liquid AI) con el adaptador LoRA experimental Omarchy de 0xSero, junto con una versión concreta del motor llama.cpp (build b12977) y una receta de ejecución medida. No se trata de un modelo entrenado desde cero, sino de una distribución reproducible que fija pesos, motor y parámetros para que el resultado sea determinista.

El modelo subyacente es LFM3-1.7B de Liquid AI, un transformer de aproximadamente 1.700 millones de parámetros. El adaptador Omarchy es un LoRA de investigación orientado a tareas de escritorio y automatización, según se desprende de la advertencia del autor original sobre mantener aprobación humana en cambios de escritorio. El kit aplica el adaptador sobre la cuantización Q4_K_M en tiempo de arranque, por lo que los pesos base permanecen intactos.

La relevancia de esta ficha es doble: por un lado documenta un caso de uso de despliegue local en Apple Silicon con cifras de rendimiento medidas; por otro, ilustra las precauciones necesarias al aplicar adaptadores LoRA sobre cuantizaciones, ya que el autor original evaluó el adaptador en BF16 y aquí se aplica sobre Q4_K_M, con posible divergencia de resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3-1.7B); adaptador LoRA aplicado en carga |
| Parámetros totales | Aproximadamente 1.700 millones (modelo base LFM3-1.7B; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16384 tokens (receta del kit) |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (modelo); licencia del motor incluida en su archivo de release |
| Formato de pesos | GGUF (1,1 GB) más adaptador LoRA convertido de PEFT safetensors a GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B es un transformer de 1.700 millones de parámetros desarrollado por Liquid AI. Sobre él se aplica el adaptador LoRA Omarchy de 0xSero, un adaptador de investigación que modifica el comportamiento del modelo sin alterar los pesos base. En este kit, llama.cpp fusiona el adaptador en tiempo de arranque sobre la cuantización Q4_K_M, de modo que los pesos originales de Liquid AI permanecen sin cambios en disco.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición de los datos ni si hubo RLHF o DPO. Tampoco se detalla el dataset del adaptador LoRA. La innovación técnica destacable del kit es la reproducibilidad: fija una build concreta de llama.cpp (b12977), una receta (contexto 16384, repeat_penalty 1.1, temperatura 0.1, top_k 50) y publica mediciones de rendimiento con un procedimiento estándar (tres prompts, reinicio del motor entre cada uno, 512 tokens de salida).

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 16384 tokens.
- Soporte de tool calling / function calling (la model card indica "Capabilities: tools").
- Automatización de tareas de escritorio mediante el adaptador Omarchy (uso experimental, con supervisión humana recomendada).
- Ejecución local en Apple Silicon mediante llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de escritorio supervisada: el adaptador Omarchy está orientado a cambios en el entorno de escritorio; se usaría en un entorno desechable con aprobación humana en cada acción, tal como advierte el autor original.
- Asistente de terminal integrado: el kit arranca un chat en el terminal con `omk run`, útil para consultas rápidas y tareas de línea de comandos en macOS.
- Pruebas de tool calling en local: al soportar herramientas, sirve para validar pipelines de function calling sin depender de APIs externas.
- Evaluación de adaptadores LoRA sobre cuantizaciones: permite comparar el comportamiento del adaptador en Q4_K_M frente a la evaluación original en BF16.
- Prototipado de agentes con contexto medio: sus 16384 tokens permiten mantener historiales de conversación y resultados de herramientas en memoria.
- Desarrollo en equipos de gama consumer: con 1,1 GB de pesos y 1,4 GB de memoria pico medida en un M2 Pro, es viable en portátiles con 8 GB o más.
- Reproducción de experimentos: al fijar build de motor y receta, facilita la replicación de resultados en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican mediciones de rendimiento del kit en hardware concreto:

| Máquina | Motor | Prompt 130 / 4K / 14K tokens (tok/s) | Generación (tok/s) | Memoria pico | Fecha |
|---|---|---|---|---|---|
| Apple M2 Pro, 32 GB | llama.cpp b12977 | 886,2 / 1215,8 / 1102,5 | 83,2 / 103,1 / 95,6 | 1,4 GB | 2026-12-13 |

Medido con `omk test`: tres prompts, reinicio del motor entre cada uno, 512 tokens de salida.

## Requisitos de hardware

- VRAM/memoria estimada: 1,4 GB de memoria pico medida en Apple M2 Pro con 32 GB (Q4_K_M).
- Requisito mínimo declarado: Apple Silicon con 8 GB o más y macOS 14 o superior.
- GPU recomendadas: Apple Silicon (M1/M2/M3 en adelante); no se han publicado mediciones para GPU NVIDIA o AMD en esta información.
- ¿Cabe en GPU consumer? Sí, por tamaño (1,1 GB de pesos) es apto para GPUs consumer con suficiente memoria, aunque las mediciones publicadas son solo para Apple Silicon.
- Opciones de despliegue: llama.cpp build b12977 (fijada por el kit); el formato GGUF permite también otros runners compatibles, aunque no están validados en la información disponible.
- Latencia y throughput: 83,2 a 103,1 tok/s de generación y 886,2 a 1215,8 tok/s de procesamiento de prompt según longitud, en M2 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Omarchy-LoRA-Q4_K_M (este kit) | ~1,7B | 16384 | lfm1.0 | GGUF, kit OMK |
| LiquidAI/LFM3-1.7B-GGUF (base sin adaptador) | ~1,7B | No disponible | lfm1.0 | GGUF en Hugging Face |
| 0xSero/LFM3-1.7B-Omarchy-LoRA (adaptador en BF16) | ~1,7B | No disponible | No disponible | PEFT safetensors |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Adaptador experimental: el autor original advierte que es un adaptador de investigación; se recomienda aprobación humana en cambios de escritorio y entorno desechable.
- Divergencia por cuantización: el adaptador se evaluó en BF16 y aquí se aplica sobre Q4_K_M, por lo que los resultados pueden diferir de los reportados por el autor.
- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; debe revisarse antes de producción.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de este tamaño.
- Sin benchmarks estándar publicados: la evaluación se limita a métricas de throughput y memoria.
- Dependencia de una build concreta de llama.cpp (b12977): cambios de motor pueden alterar el comportamiento.
- Recuento de parámetros no verificado según la propia información de Hugging Face.

## Enlaces

- Hugging Face del kit: https://huggingface.co/openmodelkit/LFM3-1.7B-Omarchy-LoRA-Q4_K_M-llamacpp-OMK
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Adaptador original: https://huggingface.co/0xSero/LFM3-1.7B-Omarchy-LoRA
- Repositorio Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
