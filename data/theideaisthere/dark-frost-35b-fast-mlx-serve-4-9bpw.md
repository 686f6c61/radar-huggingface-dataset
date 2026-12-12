# theideaisthere/Dark-Frost-35B-Fast-MLX-Serve-4.9bpw

## Resumen

Dark-Frost-35B-Fast-MLX-Serve-4.9bpw es un empaquetado cuantizado del modelo Blackfrost-AI/Dark-Frost-35B, un finetune en BF16 de Qwen4-35B-A3B, preparado por el usuario theideaisthere para su uso con la libreria mlx-serve sobre hardware Apple Silicon. El paquete aplica una conversion iQ-MLX de 4 bits calibrada con una matriz de importancia (imatrix) recogida especificamente sobre los pesos ya fusionados con el delta "Lucebox Fast", un ajuste de razonamiento conciso extraido de un GGUF Q8_0. El resultado ocupa 45,99 GB en disco, de los cuales 22,06 GB son 23 shards del tronco, 0,89 GB el fichero de vision y 23,04 GB un sidecar de tabla n-gramas mapeado en memoria.

Arquitectonicamente es un transformer MoE de tipo `qwen4_moe` con 40 capas, hidden de 2048, 256 expertos enrutados y top-8 routing. Treinta capas usan una ruta de atencion lineal gated-delta y las diez restantes atencion completa con un indexador QSA. El modelo base declara 36.342.803.091 parametros reales en safetensors y una ventana de contexto que no se detalla en la informacion disponible.

La relevancia de este paquete es doble: por un lado demuestra un flujo de cuantizacion especifico para MLX con calibracion post-fusion, midiendo el desplazamiento de activaciones que introduce el delta Fast (1,47% de mediana en los 725 tensores, 3,20% en los 120 tensores de expertos); por otro, conserva la cabeza MTP de draft de Qwen4 con 70 tensores, lo que habilita decodificacion especulativa dentro del propio motor. Es un artefacto de nicho, orientado a inferencia local en Mac, no un modelo de proposito general para servidores CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe: 40 capas, hidden 2048, 256 expertos enrutados, top-8; atencion lineal gated-delta en 30 capas y atencion completa con indexador QSA en 10 |
| Parametros totales | 36.342.803.091 (36,3 B) |
| Parametros activos | no disponible (top-8 sobre 256 expertos, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | iQ-MLX 4 bits con group_size 64 en expertos (4,5 bpw), 4,91 bpw ponderado global; capas no-expertas, embeddings, lm_head y expertos MTP a 8 bits; vision en BF16 pass-through |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + sidecar `ngram_table.bin` |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 256 expertos y enrutamiento top-8, sobre el que se superpone una ruta de atencion lineal gated-delta en 30 de las 40 capas. Las 10 capas restantes mantienen atencion completa con un indexador QSA, lo que reduce el coste cuadratico en la mayor parte de la profundidad. El paquete incluye ademas tensores de hyper-connections y una tabla de embeddings n-gramas de 23,04 GB que se mapea en memoria en lugar de residir en RAM. La cabeza MTP de draft de Qwen4 se conserva completa, con 70 tensores, lo que permite decodificacion especulativa.

El proceso de cuantizacion es el elemento diferencial. Se parte de los pesos BF16 de Dark-Frost-35B (114 GB, 33 shards) y se les aplica el delta Fast, extraido de LuceQwen4-35B-Fast-Q8_0 GGUF como diferencia contra los pesos stock: 690 tensores no nulos, de los cuales 661 modifican efectivamente el modelo; los 29 restantes son `linear_attn.A_log`, ya cubiertos por la edicion propia de Dark-Frost. Sobre los pesos fusionados se recogio una imatrix con 725 entradas y 402.618 tokens (agent 100.344, code 101.281, prose 100.804, math 100.189), en 26,2 minutos, con todas las capas reportando 256/256 expertos alcanzados salvo seis a 255/256. La conversion usa `weighted_affine_quant`, que resuelve por minimos cuadrados ponderados el par (scale, bias) de cada grupo usando la activacion media cuadratica por canal de entrada como peso. La justificacion de recalibrar es que la imatrix del pack original se recogio sobre pesos pre-fusion, y la comparacion post-fusion revela cambios de hasta 10,24% en `layers.16.mlp.experts.down_proj` y de 9,74% en tres tensores del shared expert de la capa 23.

## Capacidades

- Generacion de texto y razonamiento conciso, con el delta Fast orientado a respuestas breves.
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision en BF16.
- Codigo y matematicas, con peso explicito en el corpus de calibracion (101.281 y 100.189 tokens respectivamente).
- Razonamiento agéntico multi-paso, dado el sesgo del corpus hacia trazas de agente.
- Decodificacion especulativa mediante la cabeza MTP de draft conservada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete esta disenado para mlx-serve ≥ 26.11.4 y requiere 22,95 GB de carga efectiva, lo que encaja en equipos con 32 GB o 64 GB de memoria unificada. El sidecar de n-gramas se mapea en lugar de residente, lo que mantiene el pico de memoria controlado.
- Asistente de codigo en estacion de trabajo: el corpus de calibracion dedica un cuarto de los tokens a codigo, y el formato MLX permite ejecutarlo junto al editor sin GPU dedicada.
- Analisis de documentos con imagen: la torre de vision en BF16 permite pasar capturas, diagramas o paginas escaneadas junto a texto, con el tronco cuantizado a 4 bits para mantener el coste bajo.
- Prototipado de agentes con razonamiento conciso: el delta Fast reduce la verbosidad, adecuado para pipelines donde el coste por token de salida importa y se encadenan varias llamadas.
- Decodificacion especulativa en produccion ligera: la cabeza MTP de 70 tensores permite acelerar la generacion sin un modelo draft externo, util en servicios con latencia ajustada sobre mlx-serve.
- Evaluacion comparativa de recetas de cuantizacion: al publicar la imatrix, el diff pre/post-fusion y las metricas por tensor, sirve como referencia reproducible para quien disene sus propios packs iQ-MLX.
- Experimentacion con atencion hibrida: las 30 capas gated-delta y las 10 con QSA permiten estudiar el comportamiento de contextos largos en un modelo abierto de 36 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones estructurales y de calibracion: 45,99 GB en disco, 22,95 GB de carga, 4,5 bpw en expertos enrutados y 4,91 bpw ponderado, junto con el diff de la imatrix (1,47% de mediana global, 3,20% en expertos, maximo 10,24%). No hay cifras de MMLU, HumanEval, GSM8K ni latencia o throughput.

## Requisitos de hardware

- Memoria para carga: 22,95 GB segun la model card; el sidecar de 23,04 GB se mapea en memoria, no se suma al pico residente.
- Espacio en disco: 45,99 GB para el repositorio completo.
- GPU: exclusivamente Apple Silicon; requiere mlx-serve ≥ 26.11.4. No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) sin reconversion a otro formato.
- Memoria unificada recomendada: 32 GB como minimo practico, 64 GB para margen con contexto largo y vision.
- Despliegue: `mlx-serve --model theideaisthere/Dark-Frost-35B-Fast-MLX-Serve-4.9bpw --serve`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Frost-35B-Fast-MLX-Serve-4.9bpw | 36,3 B (MoE top-8) | no disponible | iQ-MLX 4,9 bpw | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw | mismo tronco Qwen4 | no disponible | iQ-MLX 4,9 bpw | Apache 2.0 | MLX / Apple Silicon |
| Blackfrost-AI/Dark-Frost-35B | 36,3 B | no disponible | BF16 | Apache 2.0 | safetensors, multiplataforma |
| Qwen/Qwen4-35B-A3B | 36,3 B | no disponible | BF16 | Apache 2.0 | safetensors, multiplataforma |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado al ecosistema MLX y a Apple Silicon; no es portable a CUDA sin reconversion.
- La cuantizacion a 4 bits en expertos introduce perdida de precision; la model card solo cuantifica el desplazamiento de la imatrix, no el impacto en calidad downstream.
- No hay benchmarks publicados que permitan validar la degradacion frente al BF16 original.
- El delta Fast prioriza respuestas concisas; puede ser inadecuado para tareas que requieran razonamiento extenso o explicaciones detalladas.
- La tabla de n-gramas de 23,04 GB condiciona el despliegue: aunque se mapea en memoria, exige el fichero presente en disco y puede afectar al rendimiento de E/S.
- El modelo base es un finetune de la comunidad sobre Qwen4, sin documentacion publica sobre datos de entrenamiento, RLHF o sesgos.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a un modelo de 36 B cuantizado sin evaluacion publicada.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento de las condiciones del modelo base Qwen4 debe verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Dark-Frost-35B-Fast-MLX-Serve-4.9bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Pack hermano de referencia: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw
- Delta Fast: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Fast-Delta
- Modelo stock: https://huggingface.co/Qwen/Qwen4-35B-A3B
