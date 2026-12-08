# nightmedia/Qwen3.5-9B-Lore-mxfp8-mlx

## Resumen

Qwen3.5-9B-Lore-mxfp8-mlx es un merge experimental de tipo "model merge" publicado por nightmedia, un laboratorio independiente con sede en Montana (EE. UU.) que trabaja sobre un único MacBook Pro de 128 GB. El modelo combina dos componentes: nightmedia/Qwen3.5-9B-Brainwaves-OneJev1.6 (a su vez derivado de la familia Qwen3.5) y amazon/LAR-9B, y se distribuye cuantizado en formato mxfp8 para su uso con MLX en hardware Apple Silicon. Cuenta con 9.409.813.744 parámetros totales y un repositorio de 10,2 GB.

El objetivo declarado es doble: por un lado, conservar las capacidades de razonamiento, código y matemáticas de la rama Qwen3.5; por otro, incorporar el sesgo hacia escritura creativa, narrativa de ficción y roleplay que aporta el componente LAR-9B. El resultado se etiqueta como "image-text-to-text" en el pipeline de Hugging Face y declara soporte para inglés, chino, japonés y español.

La relevancia de esta ficha es acotada: se trata de un experimento de la comunidad, sin paper asociado, sin evaluación estándar publicada y con solo 83 descargas en el momento de la consulta. Resulta útil como caso de estudio de merges con mergekit y de cuantización mxfp8 sobre MLX, pero no debe tratarse como un modelo de producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), merge de dos checkpoints |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible con verificacion; las etiquetas mencionan "1M context" y "256k context" |
| Tipos de cuantizacion | mxfp8 (esta publicacion), q8-hi y bf16 (referenciados en la model card) |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 10,2 GB, libreria transformers, orientado a MLX) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de la pertenencia a la familia Qwen3.5 y de la etiqueta qwen3_5 en los metadatos. Se trata de un merge construido con mergekit a partir de dos checkpoints: nightmedia/Qwen3.5-9B-Brainwaves-OneJev1.6 y amazon/LAR-9B. El primero es una variante afinada de Qwen3.5-9B con SFT y LoRA, segun las etiquetas del autor; el segundo aporta el componente creativo y narrativo. No se especifica el metodo exacto de merge (SLERP, TIES, DARE u otro), ni la proporcion de mezcla, ni el numero de tokens de entrenamiento.

Las etiquetas del repositorio mencionan tecnicas de inferencia como multi-token-prediction y speculative-decoding, ademas de chain-of-thought y long-cot, pero no se aporta detalle tecnico sobre como se implementan ni sobre si el modelo base las soporta de forma nativa. Tampoco hay informacion sobre RLHF, DPO o composicion del dataset de entrenamiento. La model card incluye unicamente una tabla de evaluacion interna denominada "brainwaves" con tareas tipo ARC, BoolQ, HellaSwag, OpenBookQA, PIQA y Winogrande, ademas de perplejidad, memoria pico y tokens por segundo para distintas cuantizaciones.

## Capacidades

- Generacion de texto conversacional e instruction-tuned, segun las etiquetas del autor.
- Razonamiento con chain-of-thought y long-cot (etiquetas think mencionadas en los tags).
- Codigo y matematicas: el autor etiqueta explicitamente coding, math y stem.
- Escritura creativa: ficcion, generacion de trama y subtrama, continuacion de escenas, storytelling y ciencia ficcion en todos los generos.
- Roleplay y conversacion multi-turno.
- Capacidades multilingues declaradas en ingles, chino, japones y espanol.
- Pipeline image-text-to-text declarado, aunque no se documenta que modulo de vision incorpora ni como se activa.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.

## Casos de uso

- Escritura de ficcion asistida: el merge incorpora el sesgo narrativo de LAR-9B, por lo que resulta adecuado para generar tramas, subtramas y continuaciones de escena con coherencia de genero; conviene validar la calidad con muestras propias antes de integrarlo en un flujo editorial.
- Roleplay y personajes conversacionales: las etiquetas de roleplaying y conversational sugieren uso en prototipos de chatbots con personalidad, siempre con moderacion externa y sin exponerlo directamente a usuarios finales sin filtros.
- Generacion de codigo en prototipos: al heredar la rama Qwen3.5, puede emplearse para autocompletar y explicar fragmentos en entornos de desarrollo locales sobre Apple Silicon con MLX, aunque no hay benchmarks de HumanEval publicados que respalden el rendimiento.
- Razonamiento matematico y STEM en cuadernos locales: util para resolver problemas paso a paso en un Mac con 128 GB de memoria unificada, aprovechando el formato mxfp8 para reducir la huella de memoria a unos 16 GB.
- Experimentacion con merges y cuantizacion: sirve como referencia practica para estudiar el efecto de mxfp8 frente a q8-hi y bf16 en perplejidad y velocidad, ya que la model card publica esas tres configuraciones.
- Traduccion y asistencia multilingue entre en, zh, ja y es: uso viable en herramientas internas, con la advertencia de que no hay evaluacion de calidad por idioma.
- Investigacion sobre destilacion y estilos: las etiquetas claude-distillation y distillation lo hacen interesante para estudiar como se transfieren estilos conversacionales en merges, no para producir contenido atribuido a terceros.

## Benchmarks y rendimiento

Los unicos datos publicados son la tabla interna "brainwaves" del autor y las metricas de cuantizacion. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar comparables.

| Tarea | Qwen3.5-9B-Lore (mxfp8) | Brainwaves-OneJev1.6 (mxfp8) | amazon/LAR-9B (mxfp8) | Qwen3.5-9B Instruct (mxfp8) |
|---|---|---|---|---|
| ARC | 0,700 | 0,701 | 0,558 | 0,571 |
| ARC-e | 0,876 | 0,880 | 0,711 | 0,719 |
| BoolQ | 0,904 | 0,905 | 0,893 | 0,895 |
| HellaSwag | 0,768 | 0,775 | 0,689 | 0,683 |
| OpenBookQA | 0,512 | 0,518 | 0,440 | 0,426 |
| PIQA | 0,801 | 0,804 | 0,768 | 0,770 |
| Winogrande | 0,719 | 0,735 | 0,681 | 0,671 |

| Cuantizacion | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 4,093 ± 0,026 | 24,69 GB | 813 |
| q8-hi | 4,096 ± 0,026 | 16,86 GB | 658 |
| mxfp8 | 4,100 ± 0,026 | 16,02 GB | 662 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 16 GB en mxfp8 y q8-hi; unos 24,7 GB en bf16, segun las mediciones del autor.
- Hardware de referencia: MacBook Pro de 128 GB con memoria unificada y soporte MLX; el autor no documenta pruebas en GPU NVIDIA.
- GPU recomendadas: no disponible; no hay datos de despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 24 GB o mas (RTX 3090, 4090) en cuantizaciones de 8 bits, pero no hay validacion publicada.
- Opciones de despliegue: MLX es la via natural por el formato mxfp8; transformers aparece como libreria declarada. vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: 662 tokens/s en mxfp8, 658 en q8-hi y 813 en bf16, medidos en el equipo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Lore-mxfp8-mlx | 9,41 B | no verificado (tags: 256k/1M) | Apache 2.0 | Hugging Face, 83 descargas | Merge experimental, solo mxfp8 |
| Qwen3.5-9B Instruct (base) | ~9 B | no disponible | Apache 2.0 | Hugging Face | Referencia del autor; mejor HellaSwag y Winogrande en mxfp8 |
| amazon/LAR-9B | ~9 B | no disponible | no disponible | Hugging Face | Componente creativo del merge; peor en tareas de sentido comun |
| Brainwaves-OneJev1.6 | ~9 B | no disponible | no disponible | Hugging Face | Componente principal; mejor perplejidad que el merge (4,115 frente a 4,100) |

## Limitaciones y advertencias

- Modelo experimental sin paper, sin evaluacion estandar y con muy poca traccion (83 descargas, 0 likes): no hay evidencia externa de calidad.
- El merge degrada ligeramente las metricas del componente principal en HellaSwag (0,768 frente a 0,775) y Winogrande (0,719 frente a 0,735), y empeora la perplejidad (4,100 frente a 4,115 del componente, aunque la comparacion exacta depende de la configuracion).
- La model card no documenta sesgos, filtros de seguridad ni evaluaciones de toxicidad; el sesgo hacia roleplay y ficcion puede aumentar el riesgo de contenido inapropiado sin moderacion externa.
- Riesgo de alucinacion no cuantificado; al ser un merge de dos modelos con estilos distintos, puede producir respuestas inconsistentes o derivar hacia narrativa donde se espera precision factual.
- El contexto declarado en las etiquetas (256k y 1M) no esta verificado ni se corresponde con una arquitectura documentada; no debe asumirse en produccion.
- El soporte de vision implicito en el pipeline image-text-to-text no esta descrito; no hay garantia de que funcione.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 y LAR-9B conviene revisar las condiciones de los modelos base antes de desplegar.
- El formato mxfp8 esta orientado a MLX; usarlo fuera de Apple Silicon requiere conversion y no hay guia publicada.
- El modelo incluye etiquetas de destilacion de Claude y Qwen3.6 que no se corresponden con la realidad verificable del checkpoint; tratarlas como ruido de metadata.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Lore-mxfp8-mlx
- Modelo base principal: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-OneJev1.6
- Modelo base secundario: https://huggingface.co/amazon/LAR-9B
- Apoyo al autor: https://buymeacoffee.com/nightmedia
