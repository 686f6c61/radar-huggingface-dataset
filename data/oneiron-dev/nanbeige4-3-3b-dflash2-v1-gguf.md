# oneiron-dev/Nanbeige4.3-3B-DFlash2-v1-GGUF

## Resumen
Nanbeige4.3-3B-DFlash2-v1-GGUF es un conjunto de pesos GGUF para decodificación especulativa (speculative decoding) sobre el modelo base Nanbeige4.3-3B, publicado por el usuario oneiron-dev. No es un modelo generativo independiente: actúa como drafter (modelo borrador) que propone tokens que el modelo objetivo Nanbeige4.3-3B verifica en paralelo, acelerando la inferencia en llama.cpp sin alterar la distribución de salida del modelo objetivo en modo greedy.

El repositorio deriva del drafter oficial Nanbeige/Nanbeige4.3-3B-Dflash2 (licencia Apache 2.0) y se distribuye en cuantizaciones Q4_0_D2, Q4_K_M y variantes con cabeza LM de vocabulario completo (166K) en Q4_0 centrada. Según la model card, en una RTX 4090 con llama.cpp alcanza 272,42 tok/s frente a 125,89 tok/s del modelo objetivo sin decodificación especulativa (2,164x), con 3,35 tokens aceptados por paso y cero divergencias greedy específicas del drafter.

Su relevancia es práctica: permite a desarrolladores que ya sirven Nanbeige4.3-3B en llama.cpp duplicar el throughput en GPU de consumo con un incremento moderado de VRAM (de unos 3972 MiB a 5714 MiB en el caso medido), manteniendo la licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash2 (tipo pure-mask) sobre modelo objetivo Nanbeige4.3-3B; arquitectura interna del transformer no disponible |
| Parametros totales | 1.224.881.408 (metadatos del Hub para los pesos del drafter); el modelo objetivo Nanbeige4.3-3B tiene 3B según su nombre |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; las evaluaciones se realizaron con `-c 4096` |
| Tipos de cuantizacion | Q4_0_D2, Q4_K_M; cabeza LM Q4_0 (variantes full-166K C4 centrada, centered-balanced y d2t-114K) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un drafter DFlash2 entrenado on-policy con objetivo pure-mask, construido a partir de Nanbeige/Nanbeige4.3-3B-Dflash2. Incorpora una cabeza LM de vocabulario completo (166K) cuantizada en Q4_0 con centrado W-mu y optimal-LS (denominada C4), que se suma al cuerpo del drafter cuantizado en Q4_0_D2 o Q4_K_M. El drafter se empareja con el modelo objetivo Nanbeige4.3-3B en GGUF (por ejemplo, Nanbeige4.3-3B-Q6_K.gguf) y se ejecuta mediante el soporte `draft-dflash2` de llama.cpp.

El entrenamiento se describe como on-policy y pure-mask, con ajuste separado de los hiperparámetros de decodificación especulativa (`--spec-draft-n-max` y `--spec-draft-p-min`) por familia sobre un conjunto de desarrollo sintético de 8 dominios, antes de evaluar en `ifeval_input_data.jsonl`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Como innovación destacable, la cabeza LM full-166K C4 centrada mejora la tasa de aceptación frente a compartir la cabeza del objetivo, con cero divergencias greedy específicas del drafter en la evaluación reportada.

## Capacidades
- Decodificación especulativa para el modelo objetivo Nanbeige4.3-3B en llama.cpp, con soporte del tipo `draft-dflash2`.
- Aceleración de generación de texto en modo greedy y en muestreo no greedy (temperatura 0,6, top_p 0,95, top_k 20).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.
- Soporte de conversación (tag `conversational`) heredado del modelo base.
- Modo de muestreo probabilístico del drafter mediante `--spec-draft-sampling probabilistic`, que eleva el throughput medido de 239,97 a 255,44 tok/s.
- Capacidades de código y matemáticas verificadas de forma indirecta mediante paneles de evaluación (`humaneval_coding` y `gsm8k_math`) sobre el par drafter-objetivo.
- No dispone de capacidades propias de visión, audio, tool calling ni agentes: estas dependen exclusivamente del modelo objetivo Nanbeige4.3-3B.

## Casos de uso
- Servicio de chat de baja latencia en GPU de consumo: desplegar Nanbeige4.3-3B con este drafter en una RTX 4090 permite pasar de 125,89 a 272,42 tok/s en greedy, lo que reduce el tiempo hasta el primer token completo en respuestas largas y mejora la experiencia en conversaciones multi-turno.
- Generación de código en pipelines de CI/CD: en el panel `humaneval_coding` el par alcanza 278,65 tok/s (2,224x frente al objetivo plano), adecuado para tareas de autocompletado o generación de parches donde el throughput importa.
- Resolución de problemas matemáticos por lotes: en `gsm8k_math` se miden 348,89 tok/s (2,770x), útil para procesar grandes volúmenes de problemas aritméticos en modo offline.
- Evaluación de instrucciones a escala: el benchmark principal usa 80 prompts de google/IFEval con contexto de 4096 tokens, escenario representativo de evaluaciones automáticas de seguimiento de instrucciones donde el coste por prompt se reduce a menos de la mitad.
- Servidores de inferencia self-hosted con llama.cpp: integración directa mediante los flags `--spec-draft-n-max` (7) y `--spec-draft-p-min` (0,05), sin necesidad de infraestructura adicional ni de cambiar el modelo objetivo.
- Prototipado en estaciones de trabajo con una sola GPU: el pico de VRAM medido es de 5714 MiB con la cabeza full-166K, lo que deja margen en tarjetas de 8 GB o superiores para servir el par completo.
- Despliegue con muestreo estocástico: para aplicaciones creativas o de resumen con temperatura 0,6, el modo probabilístico del drafter mantiene 2,032x de aceleración con 3,28 tokens aceptados por paso.

## Benchmarks y rendimiento
Evaluación en RTX 4090 con llama.cpp sobre 80 prompts estratificados de google/IFEval, decodificación greedy, `-c 4096` y caché KV `q8_0`, en ejecución pareada A/B/B/A:

| Brazo | Repositorio / tipo | tok/s ponderados | vs plano | vs más rápido público | Long. aceptada | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frío) | Nanbeige/Nanbeige4.3-3B-GGUF | 125,89 | base | — | — | 3972 |
| ngram-mod | llama.cpp upstream | 127,85 | 1,016x | — | — | 3976 |
| DFlash2 oficial Q4_K_M (más rápido público) | Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF | 265,75 | 2,111x | base | 3,41 | 4984 |
| DFlash2 oficial Q8_0 | Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF | 263,35 | 2,092x | — | 3,42 | 5382 |
| aj9o9 DFlash2 Q4_K_M | aj9o9/Nanbeige4.3-3B-Dflash2-GGUF | 264,82 | 2,104x | — | 3,32 | 4984 |
| NE-425 On-Policy Q4_0_D2 + cabeza full-166K C4 centrada | este repositorio | 272,42 | 2,164x [2,099; 2,236] | 1,025x [1,015; 1,035] | 3,35 | 5714 |
| NE-425 Q4_0_D2 + cabeza centered-balanced | este repositorio | 270,78 | 2,151x | 1,019x | 3,36 | 5714 |
| NE-425 Q4_0_D2 con cabeza compartida Q6_K | este repositorio | 264,18 | 2,099x | 0,994x | 3,38 | 5116 |
| NE-425 Q4_K_M con cabeza compartida Q6_K | este repositorio | 258,92 | 2,057x | 0,974x | 3,38 | 4984 |
| NE-425 Q4_0_D2 + cabeza d2t-114K | este repositorio | 259,37 | 2,060x | 0,976x | 3,29 | 5530 |
| Control: DFlash2 oficial Q4_0_D2 + cabeza full-166K C4 | control | 264,54 | 2,101x | 0,996x | 3,39 | 5714 |

Paneles adicionales en la misma ejecución:

| Panel | Plano (tok/s) | Más rápido público (tok/s) | Ganador (tok/s) | vs plano | vs más rápido público | Long. aceptada |
|---|---:|---:|---:|---:|---:|---:|
| humaneval_coding (20 prompts) | 125,30 | 272,73 | 278,65 | 2,224x | 1,022x [1,008; 1,038] | 3,60 |
| gsm8k_math (20 prompts) | 125,97 | 344,22 | 348,89 | 2,770x | 1,014x [0,993; 1,036] | 4,55 |

Muestreo no greedy (T=0,6, top_p=0,95, top_k=20, 16 prompts): objetivo plano 125,71 tok/s; más rápido público 236,26 tok/s (1,879x); drafter ganador 239,97 tok/s (1,909x, 1,016x frente al más rápido público); con `--spec-draft-sampling probabilistic`, 255,44 tok/s (2,032x, 3,28 tokens aceptados). La dispersión A/A de las dos ejecuciones planas en frío fue del 0,38%. Las divergencias greedy específicas del drafter fueron 0 en los brazos marcados.

## Requisitos de hardware
- VRAM pico medida: 5714 MiB con la cabeza full-166K C4 (drafter Q4_0_D2) y 4984 MiB con variantes Q4_K_M o cabeza compartida; el objetivo plano consume 3972 MiB. El repositorio completo ocupa 4,3 GB.
- GPU de referencia en las mediciones: NVIDIA RTX 4090. No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6 GB de VRAM libres para el par completo en las configuraciones medidas; en tarjetas de 8 GB o superiores hay margen.
- Opciones de despliegue: llama.cpp upstream con soporte `draft-dflash2` (única vía documentada); no se mencionan vLLM, Ollama ni TGI.
- Throughput estimado en RTX 4090: 272,42 tok/s en greedy sobre IFEval, 278,65 tok/s en código y 348,89 tok/s en matemáticas; 255,44 tok/s con muestreo probabilístico del drafter.
- Latencia: no se han publicado mediciones de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tok/s en IFEval (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Nanbeige4.3-3B-DFlash2-v1-GGUF (este) | 1,22B (drafter) | no disponible (evaluado a 4096) | 272,42 | Apache 2.0 | GGUF en Hugging Face |
| Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF (oficial Q4_K_M) | no disponible | no disponible | 265,75 | Apache 2.0 | GGUF en Hugging Face |
| aj9o9/Nanbeige4.3-3B-Dflash2-GGUF (Q4_K_M) | no disponible | no disponible | 264,82 | no disponible | GGUF en Hugging Face |
| Nanbeige/Nanbeige4.3-3B (objetivo sin drafter) | 3B | no disponible | 125,89 | Apache 2.0 | GGUF en Hugging Face |

La ventaja de este drafter frente al más rápido público es de 1,025x con intervalo de confianza del 95% [1,015; 1,035], a costa de 730 MiB adicionales de VRAM pico (5714 frente a 4984 MiB).

## Limitaciones y advertencias
- Es un drafter, no un modelo autónomo: requiere emparejarse con Nanbeige4.3-3B en GGUF y con una versión de llama.cpp que soporte `draft-dflash2`; no puede usarse solo para generar texto.
- Los hiperparámetros de especulación (`--spec-draft-n-max` y `--spec-draft-p-min`) deben ajustarse por familia de modelo; los valores reportados (7 y 0,05) son los óptimos encontrados en el conjunto de desarrollo del autor y pueden no transferirse a otros dominios.
- Las mediciones proceden de una única configuración de hardware (RTX 4090) y de un conjunto de 80 prompts de IFEval; no hay datos en otras GPU, otros contextos ni cargas de producción.
- El modelo solo declara inglés (`en`) como idioma soportado; el rendimiento en castellano no está evaluado.
- El modelo base Nanbeige4.3-3B puede presentar sesgos y alucinaciones propios de un modelo de 3B; el drafter no los corrige y, en modo greedy, la model card reporta cero divergencias específicas del drafter en la evaluación, pero no se garantiza en otros escenarios.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del drafter oficial de Nanbeige antes de un uso comercial en producción.
- La cabeza LM full-166K añade 730 MiB de VRAM frente a compartir la cabeza del objetivo; en entornos con memoria ajustada puede ser preferible la variante con cabeza compartida, a costa de rendimiento (264,18 frente a 272,42 tok/s).
- No se han publicado datos de entrenamiento, composición del dataset ni evaluaciones de seguridad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Nanbeige4.3-3B-DFlash2-v1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF del modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Drafter oficial de Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- GGUF del drafter oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- Drafter alternativo aj9o9: https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
- Organización Nanbeige: https://huggingface.co/Nanbeige
