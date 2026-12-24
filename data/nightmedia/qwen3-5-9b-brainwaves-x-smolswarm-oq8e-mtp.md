# nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp

## Resumen
Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp es un modelo multimodal experimental de tipo image-text-to-text derivado de la familia Qwen3.5, publicado por el usuario nightmedia. Se trata de un merge realizado con mergekit que combina dos checkpoints: nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B. El resultado se distribuye en una cuantizacion de 8 bits denominada oQ8e-mtp, con soporte de multi-token prediction y decodificacion especulativa, pensada para reducir el consumo de memoria manteniendo el comportamiento del modelo en precision completa.

El modelo apunta a tareas de razonamiento, codigo, matematicas, STEM, escritura creativa y roleplay, con soporte multilingue en ingles, chino, japones y espanol. Su interes practico reside en que esta optimizado para despliegue local en hardware de gama alta de consumo: segun las mediciones del autor, la cuantizacion oQ8e-mtp reduce el pico de memoria de 24,69 GB (bf16) a 16,30 GB con una perplexity practicamente identica (4,086 en ambos casos) y un rendimiento de 682 tokens por segundo frente a 800 en bf16.

La ficha del autor esta marcada como experimental y contiene material divulgativo extenso (referencias a Gemini, notas filosoficas y contenido narrativo) en lugar de documentacion tecnica sistematica. Esto condiciona la disponibilidad de datos: muchas especificaciones y benchmarks estandar no estan publicados, por lo que se indican como no disponibles en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers basada en Qwen3.5 (merge con mergekit); no se detalla si es densa o MoE |
| Parametros totales | 9B segun la nomenclatura del modelo; recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | 256k y 1M (etiquetas del autor); no se especifica cual aplica a este checkpoint |
| Tipos de cuantizacion | oQ8e-mtp (8 bits), mxfp8, q8-hi, q6-hi, bf16 |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano del repo de 10,7 GB, pipeline image-text-to-text, creado el 2026-12-24 y actualizado ese mismo dia. Los modelos base declarados son nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B.

## Arquitectura y entrenamiento
No hay informacion sobre el entrenamiento original de la arquitectura Qwen3.5 subyacente ni sobre el proceso de merge mas alla de la confirmacion de que se uso mergekit para combinar los dos checkpoints base. El autor etiqueta el modelo con conceptos como distillation, coder-flash y claude, pero no documenta datasets, numero de tokens de entrenamiento, composicion de datos ni si hubo etapas de RLHF o DPO.

La innovacion tecnica declarada es la cuantizacion oQ8e-mtp, que incorpora multi-token prediction para habilitar decodificacion especulativa y reducir el pico de memoria de 24,69 GB a 16,30 GB respecto a bf16. Las mediciones del autor indican que la cuantizacion preserva el comportamiento: perplexity de 4,086 ± 0,026 en bf16 y en oQ8e-mtp, y un throughput de 682 tokens por segundo frente a 800 en bf16. Los resultados de "brainwaves" del modelo combinado se mantienen en el rango del checkpoint Brainwaves-X en tareas como ARC (0,694 frente a 0,696), ARC/easy (0,876 frente a 0,877), BoolQ (0,904 en ambos) y HellaSwag (0,767 frente a 0,775), mientras que SmolSwarm-9B presenta valores claramente inferiores en esas mismas tareas (ARC 0,602, HellaSwag 0,697).

## Capacidades
- Generacion de texto conversacional y multilingue en ingles, chino, japones y espanol.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), aunque el autor no detalla el alcance de las capacidades de vision.
- Razonamiento con cadenas de pensamiento (chain-of-thought y long-cot) y modo de razonamiento, segun las etiquetas del autor.
- Generacion de codigo y resolucion de problemas matematicos y STEM.
- Escritura creativa y ficcion: generacion de tramas y subtramas, continuacion de escenas, narracion, ciencia ficcion, generos diversos y roleplay.
- Multi-token prediction y decodificacion especulativa como capacidad de inferencia.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado de forma explicita).
- Capacidades de audio: no disponibles.

## Casos de uso
- Escritura de ficcion asistida: el modelo esta etiquetado especificamente para generacion de tramas, subtramas y continuacion de escenas; se usaria como asistente de redaccion por capitulos, aprovechando el contexto declarado de 256k a 1M para mantener coherencia en novelas largas.
- Roleplay y narrativa interactiva: el modelo declara capacidades de roleplaying y conversacion multi-turno, adecuadas para motores de ficcion interactiva que requieren consistencia de personaje sobre contextos extensos.
- Generacion de codigo en desarrollo local: con 16,30 GB de pico de memoria en oQ8e-mtp, se puede ejecutar en una estacion de trabajo con una sola GPU de 24 GB para asistencia de codigo sin salida a la nube; no obstante, no hay benchmarks de codigo publicados que respalden el rendimiento.
- Analisis y razonamiento sobre documentos largos: las etiquetas de 256k y 1M de contexto lo hacen candidato para resumen y preguntas sobre documentos extensos, aunque el autor no documenta pruebas especificas de recuperacion a esa longitud.
- Despliegue en entornos con restricciones de memoria: la cuantizacion oQ8e-mtp permite servir el modelo con un 34 % menos de memoria que bf16 (16,30 GB frente a 24,69 GB) con perplexity identica, util en servidores con GPUs de 24 GB.
- Investigacion experimental en merges y cuantizacion: el modelo y su model card sirven como caso de estudio reproducible de merge de checkpoints con mergekit y de evaluacion comparativa entre bf16, mxfp8, q8-hi y q6-hi.
- Aplicaciones multilingues en espanol, ingles, chino y japones: se puede emplear en generacion de contenido y soporte en esos cuatro idiomas, aunque no hay evaluaciones por idioma publicadas.

## Benchmarks y rendimiento
El autor publica mediciones propias en un conjunto de tareas de evaluacion ligera ("brainwaves") y metricas de inferencia. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar publicados.

Resultados "brainwaves" del modelo combinado (oQ8e-mtp) frente a bf16 y frente al componente Brainwaves-X:

| Tarea | SmolSwarm-9B (mxfp8) | Brainwaves-X (bf16) | Merge oQ8e-mtp |
|---|---|---|---|
| arc | 0,602 | 0,696 | 0,694 |
| arc/e | 0,776 | 0,877 | 0,876 |
| boolq | 0,891 | 0,905 | 0,904 |
| hswag | 0,697 | 0,775 | 0,767 |
| obkqa | 0,450 | 0,522 | 0,512 |
| piqa | 0,776 | 0,804 | 0,805 |
| wino | 0,669 | 0,725 | 0,711 |

Rendimiento y memoria por cuantizacion (merge):

| Cuantizacion | Perplexity | Pico de memoria | Tokens/s |
|---|---|---|---|
| bf16 | 4,086 ± 0,026 | 24,69 GB | 800 |
| oQ8e-mtp | 4,086 ± 0,026 | 16,30 GB | 682 |
| mxfp8 | 4,090 ± 0,026 | 16,02 GB | 658 |

Benchmarks estandar (MMLU, HumanEval, GSM8K, etc.): no se han publicado resultados en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 16,30 GB de pico en oQ8e-mtp y 16,02 GB en mxfp8, segun las mediciones del autor; 24,69 GB en bf16.
- GPU recomendadas: el pico de memoria de 16,30 GB encaja en GPUs de 24 GB o superiores del segmento profesional y de consumo alto; el autor no publica una lista de GPUs probadas ni confirma haberlo ejecutado en GPU de consumo.
- Compatibilidad con GPU de consumo: previsiblemente cabe en GPUs de 24 GB (por ejemplo, tier RTX 4090 segun la cifra de memoria), pero no se documenta una prueba directa en informacion proporcionada; en tarjetas de 16 GB no cabe la cuantizacion oQ8e-mtp al completo.
- Opciones de despliegue: libreria transformers y safetensors; se mencionan omlx y mlx en las etiquetas, lo que sugiere soporte en el ecosistema Apple MLX; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (pesos safetensors, no GGUF).
- Latencia y throughput: 682 tokens/s en oQ8e-mtp, 658 en mxfp8 y 800 en bf16, segun mediciones del autor; no se especifica el hardware utilizado para dichas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas brainwaves) | Licencia |
|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp | 9B (no verificado) | 256k / 1M (etiquetas) | arc 0,694, arc/e 0,876, boolq 0,904, hswag 0,767, obkqa 0,512, piqa 0,805, wino 0,711 | apache-2.0 |
| nightmedia/Qwen3.5-9B-Brainwaves-X | 9B (no verificado) | no disponible | arc 0,696, arc/e 0,877, boolq 0,905, hswag 0,775, obkqa 0,522, piqa 0,804, wino 0,725 | no disponible |
| HuggingFaceSwarms/SmolSwarm-9B | 9B (no verificado) | no disponible | arc 0,602, arc/e 0,776, boolq 0,891, hswag 0,697, obkqa 0,450, piqa 0,776, wino 0,669 | no disponible |

No se dispone de datos comparativos frente a modelos externos de la misma categoria y tamano en la informacion proporcionada. Los benchmarks internos no son directamente equiparables a evaluaciones estandar como MMLU.

## Limitaciones y advertencias
- Modelo marcado como experimental; no hay version estable ni historial de evaluacion independiente.
- La model card contiene material divulgativo y conversacional (texto generado con Gemini, referencias a Christmas Eve, Star Trek, etc.) en lugar de documentacion tecnica; las especificaciones clave como arquitectura exacta, datos de entrenamiento y contexto efectivo no estan documentadas.
- Riesgo de alucinacion no cuantificado: no hay evaluacion de fiabilidad ni de tasas de error en tareas factuales.
- Rendimiento multilingue no verificado: los cuatro idiomas declarados (en, zh, ja, es) no tienen evaluaciones especificas publicadas; las tareas brainwaves son en ingles.
- Las etiquetas de 256k y 1M de contexto no van acompanadas de pruebas de recuperacion ni de coherencia a esa longitud; no se especifica cual de las dos ventanas aplica realmente.
- Alcance de las capacidades de vision no documentado: el pipeline es image-text-to-text, pero no se describe ninguna capacidad visual concreta.
- Los resultados de benchmarks son autoinformados por el autor, con metricas propias ("brainwaves") y bajo recuento de descargas y likes (0/0 en el momento de la consulta), sin validacion externa.
- El modelo tiene un recuento de parametros no verificado por la plataforma; no debe inferirse el tamano real de los pesos ni la VRAM a partir del nombre.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de checkpoints cuyas condiciones particulares no se detallan, conviene verificar la procedencia de los componentes base antes de uso comercial.
- Las mediciones de throughput (682-800 tokens/s) no indican el hardware de referencia, por lo que no son trasladables a otros entornos.
- El modelo esta marcado como experimental y podria no estar disponible o ser modificado sin aviso.

## Enlaces
- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp
- Modelo base: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Apoyo al autor: https://buymeacoffee.com/nightmedia
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
