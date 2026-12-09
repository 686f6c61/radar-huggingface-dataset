# nightmedia/Qwen3.5-9B-Latinum-mxfp8-mlx

## Resumen

Qwen3.5-9B-Latinum-mxfp8-mlx es un modelo experimental de 9.410 millones de parametros publicado por nightmedia (NightmediaAI), un laboratorio independiente con sede en Montana, Estados Unidos. Se trata de un merge de modelos (no de un entrenamiento desde cero) construido mediante tecnicas de fusion sobre cinco componentes: dos derivados propios de la familia Qwen3.5-9B (USS-Emergent y Brainwaves), allenai/molmoweb2_9B, apple/LensVLM-9B y amazon/LAR-9B. La variante publicada esta cuantizada en mxfp8 y empaquetada en formato MLX, orientada a ejecucion en hardware Apple Silicon.

El modelo se presenta como un sistema multimodal de tipo image-text-to-text con capacidades declaradas de razonamiento con cadena de pensamiento larga, generacion de codigo, matematicas, escritura creativa y roleplay. La model card menciona ventanas de contexto de 256k y 1M de tokens, decodificacion especulativa y prediccion multi-token, aunque estos datos no se acompanan de especificaciones tecnicas verificables ni de una descripcion del pipeline de entrenamiento.

La relevancia de esta ficha es acotada: el modelo acumula 89 descargas y 0 likes, su documentacion mezcla resultados de evaluacion con texto narrativo no tecnico, y el autor lo etiqueta explicitamente como experimental. Debe tratarse como un artefacto de investigacion reproducible en local, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), merge de modelos; sin detalle de capas ni atencion en la model card |
| Parametros totales | 9.409.813.744 (9.410 millones, dato de safetensors) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 256k y 1M tokens segun etiquetas del autor; no verificado tecnicamente |
| Tipos de cuantizacion | mxfp8 (esta variante); el autor publica tambien referencias a bf16 y q8-hi en sus mediciones |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); empaquetado MLX para esta variante |
| Tamano del repositorio | 10,2 GB |
| Modelo base | nightmedia/Qwen3.5-9B-USS-Emergent, nightmedia/Qwen3.5-9B-Brainwaves, allenai/molmoweb2_9B, apple/LensVLM-9B, amazon/LAR-9B |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) de cinco checkpoints, no de un entrenamiento propio. Segun la model card, la fusion emplea una tecnica que el autor denomina NuSLERP, descrita como una interpolacion esferica normalizada sobre una variedad latente, con el objetivo de suavizar la transicion entre conceptos aprendidos por cada componente. Los componentes de origen incluyen dos derivados de Qwen3.5-9B (USS-Emergent y Brainwaves, presumiblemente ajustados con SFT y LoRA segun las etiquetas), un modelo de molmoweb2 de AllenAI, un VLM de Apple (LensVLM-9B) y un modelo de Amazon (LAR-9B). La combinacion de un VLM y modelos de texto explica el pipeline image-text-to-text declarado, aunque no se detalla como se preservan las capacidades visuales tras la fusion.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. Las etiquetas mencionan distillation, claude-distillation, SFT y LoRA, lo que sugiere que alguno de los componentes se entreno destilando de modelos tipo Claude, pero el autor no aporta detalles. Tampoco se documentan innovaciones verificables como decodificacion especulativa o atencion lineal: las etiquetas multi-token-prediction y speculative-decoding aparecen sin respaldo tecnico en el cuerpo de la model card.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles, chino, japones y espanol.
- Razonamiento con cadena de pensamiento larga (etiquetas think) segun las etiquetas del autor.
- Generacion de codigo y resolucion de problemas de matematicas y STEM (declarado, sin benchmarks especificos).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado presumiblemente de LensVLM-9B.
- Escritura creativa: ficcion, generacion de trama y subtramas, continuacion de escenas, ciencia ficcion y roleplay.
- Soporte declarado de contexto largo (256k y 1M tokens), no verificado.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: mencionado via etiquetas, sin documentacion de activacion o desactivacion.

## Casos de uso

- Escritura creativa asistida en local: el modelo esta afinado para ficcion, tramas y continuacion de escenas, por lo que puede usarse como asistente de narrativa en un Mac con suficiente memoria unificada, sin depender de APIs externas.
- Roleplay y generacion de dialogos: las etiquetas de roleplaying y conversational lo orientan a sistemas de personajes interactivos; su contexto declarado largo permitiria mantener consistencia de personaje en sesiones extensas.
- Prototipado de asistentes multilingues: con soporte declarado de en, zh, ja y es, sirve para experimentar con interfaces conversacionales en esos cuatro idiomas antes de invertir en un modelo mayor.
- Investigacion sobre tecnicas de merge: al ser un artefacto de fusion documentado con resultados por componente, es util para estudiar como afecta la interpolacion de pesos a las metricas de razonamiento (ARC, BoolQ, HellaSwag, etc.).
- Experimentacion con cuantizacion MLX: la variante mxfp8 permite medir el impacto de la cuantizacion de 8 bits en perplexity y velocidad sobre hardware Apple Silicon, con datos de referencia del propio autor.
- Descripcion de imagenes y tareas image-text-to-text basicas: el pipeline declarado permite probar flujos multimodales sencillos en local, aunque la calidad visual no esta documentada.
- Evaluacion comparativa de merges: util como linea base secundaria en estudios que comparen fusiones de modelos de 9B frente al Qwen3.5-9B Instruct original.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el autor en la model card, correspondientes a tareas de eleccion multiple y a mediciones de perplexity y velocidad en su propio hardware. No se aportan MMLU, HumanEval ni GSM8K.

| Metrica | bf16 | q8-hi | mxfp8 |
|---|---|---|---|
| ARC | 0,698 | 0,699 | 0,695 |
| ARC-e | 0,874 | 0,874 | 0,873 |
| BoolQ | 0,903 | 0,904 | 0,905 |
| HellaSwag | 0,772 | 0,772 | 0,771 |
| OpenBookQA | 0,520 | 0,518 | 0,512 |
| PIQA | 0,803 | 0,801 | 0,802 |
| Winogrande | 0,714 | 0,713 | 0,712 |
| Perplexity | 4,088 ± 0,026 | 4,090 ± 0,026 | 4,094 ± 0,026 |
| Memoria pico | 24,69 GB | 16,86 GB | 16,02 GB |
| Tokens/s | 823 | 680 | 664 |

Comparativa con el modelo base declarado (Qwen3.5-9B Instruct, mxfp8): ARC 0,571, ARC-e 0,719, BoolQ 0,895, HellaSwag 0,683, OpenBookQA 0,426, PIQA 0,770, Winogrande 0,671. El merge supera al base en todas las tareas reportadas, con la mayor diferencia en ARC (+0,124) y HellaSwag (+0,088). Estas cifras proceden exclusivamente del autor y no han sido replicadas de forma independiente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,02 GB en mxfp8 (memoria pico reportada por el autor); 16,86 GB en q8-hi; 24,69 GB en bf16.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (MacBook Pro con 32 GB o mas de memoria unificada; el autor trabaja con un MacBook Pro de 128 GB). Para GPUs NVIDIA no se proporcionan pesos ni recetas de despliegue especificas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) usando cuantizacion de 8 bits, siempre que se conviertan los pesos a un formato compatible; en Apple Silicon, en equipos con 24-32 GB de memoria unificada.
- Opciones de despliegue: MLX (formato nativo de esta variante) y transformers. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput: 664 tokens/s en mxfp8, 680 en q8-hi y 823 en bf16, medidos por el autor en su hardware (no se especifica el equipo exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Latinum (este) | 9.410 M | 256k/1M declarado | Apache 2.0 | Hugging Face, formato MLX | Merge experimental; metricas solo del autor |
| Qwen3.5-9B Instruct (base) | 9.000 M aprox. | no disponible | Apache 2.0 (presumible) | Hugging Face | Referencia oficial de la familia; el merge lo supera en las metricas del autor |
| allenai/molmoweb2_9B | 9.000 M aprox. | no disponible | no disponible | Hugging Face | Componente del merge; ARC 0,631 en mxfp8 |
| amazon/LAR-9B | 9.000 M aprox. | no disponible | no disponible | Hugging Face | Componente del merge; ARC 0,558 en mxfp8 |
| apple/LensVLM-9B | 9.000 M aprox. | no disponible | no disponible | Hugging Face | Componente multimodal; solo se reportan ARC, ARC-e y BoolQ |

No se dispone de comparaciones con modelos de la misma categoria fuera del ecosistema de componentes del merge, ni de datos de MMLU o HumanEval que permitan situarlo frente a alternativas generalistas.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y no documenta el proceso de fusion con suficiente detalle para reproducirlo.
- Benchmarks no verificados: todas las metricas provienen del autor, sin replicacion independiente, y se limitan a tareas de eleccion multiple.
- Riesgo de alucinacion: sin datos de entrenamiento ni de alineacion (RLHF/DPO) documentados, el riesgo de respuestas plausibles pero falsas es alto, especialmente en matematicas y codigo.
- Contexto no verificado: las etiquetas de 256k y 1M tokens no se acompanan de pruebas de aguja en pajar ni de evaluacion de degradacion con contexto largo.
- Capacidades multimodales inciertas: aunque el pipeline es image-text-to-text, no se documenta la calidad de la comprension visual tras el merge.
- Sesgos: no hay informacion sobre composicion del dataset ni evaluaciones de sesgo; los modelos subyacentes pueden arrastrar sesgos de sus corpus originales.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de modelos de terceros (AllenAI, Apple, Amazon) conviene verificar que las licencias de los componentes sean compatibles.
- Soporte limitado: 89 descargas y 0 likes indican una comunidad practicamente inexistente; no hay issues resueltos ni guias de integracion.
- Hardware: el formato MLX restringe el despliegue a Apple Silicon salvo conversion manual de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Latinum-mxfp8-mlx
- Componente USS-Emergent: https://huggingface.co/nightmedia/Qwen3.5-9B-USS-Emergent
- Componente Brainwaves: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves
- Componente molmoweb2: https://huggingface.co/allenai/molmoweb2_9B
- Componente LensVLM: https://huggingface.co/apple/LensVLM-9B
- Componente LAR: https://huggingface.co/amazon/LAR-9B
- Apoyo al autor: https://buymeacoffee.com/nightmedia
