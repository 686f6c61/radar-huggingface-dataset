# RoundRobin237/Qwen4-35B-A4B-Balanced-Heretic-ARA

## Resumen

Qwen4-35B-A4B-Balanced-Heretic-ARA es un checkpoint cuantizado en precision mixta del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba Qwen. Esta version la publica el usuario RoundRobin237 y combina dos intervenciones: una cuantizacion "Balanced" del empaquetado Strata, que asigna precisiones S3_K a S8_K expert a experto, y un merge ARA (activation-based refusal ablation) de la herramienta Heretic, orientado a reducir rechazos innecesarios en peticiones benignas. El resultado es un checkpoint de 22,64 GB por fichero (45,3 GB de repo) que conserva el enrutamiento y la arquitectura del modelo base.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de despliegue poco convencional (Strata) que no es compatible con los runtimes habituales como vLLM o llama.cpp sin conversiones. Por otro, ilustra una practica creciente: la publicacion de variantes "abliterated" o "heretic" que modifican el comportamiento de rechazo del modelo, con las implicaciones eticas y de seguridad que ello conlleva. La model card reporta 0 rechazos en 32 peticiones benignas tanto antes como despues del merge, lo que sugiere que el efecto medido en esa muestra concreta es nulo.

El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) mediante una torre de vision separada, y declara solo ingles y coreano como idiomas soportados, aunque el autor advierte de mezcla de idiomas no deseada en pruebas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capas decodificadoras y torre de vision opcional; enrutamiento del Qwen4-35B-A3B |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | A3B en el modelo base; la etiqueta de release "A4B" no implica un cambio de enrutamiento segun la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta Strata por experto: S3_K, S4_K, S5_K, S6_K, S8_K (asignacion Balanced sobre 10.240 expertos enrutados); matrices ARA repackadas como S8_K; sidecar PLE-Q4 |
| Idiomas soportados | en, ko (con advertencia de mezcla con chino, japones y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (22,64 GB) y `.safetensors` con layout empaquetado `strata_qwen4_packed_v1` (22,64 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con expertos enrutados; esta variante conserva esa arquitectura y el enrutamiento original. La cuantizacion parte de los tensores BF16 oficiales y aplica la asignacion de precision del pack Balanced publico de Strata: se extrajeron la precision experto a experto, las escalas SmoothQuant y el orden de carga de expertos, y se replico la asignacion sobre los 10.240 expertos enrutados. El proceso usa rotacion Hadamard H128 y los codecs S-K originales. A diferencia del pack de referencia de Strata, que incluyo entrenamiento consciente de cuantizacion (QAT), esta release aplica una cuantizacion directa de los pesos BF16, sin QAT propio.

Sobre el checkpoint cuantizado se aplica un merge ARA de rango 16 en las 40 capas decodificadoras, dirigido a las salidas de atencion y a las proyecciones down del experto compartido: 80 matrices en total. Las activaciones se recogieron de 24 ejemplos de control y 24 ejemplos de rechazo cortes. El merge publicado aplica hasta un 6% del delta ARA candidato por matriz, con un tope del 2% en norma relativa del tensor antes del repacking y preservando las normas de fila; esas matrices se reempaquetan como S8_K. La model card no detalla el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, y no se menciona RLHF ni DPO en esta release.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Entrada de imagen y texto (image-text-to-text) mediante torre de vision opcional, que requiere el pack de vision de Strata y un lector de vision en CPU o GPU.
- Soporte de modo "thinking" (razonamiento extendido), desactivable; las pruebas del autor usan thinking off.
- Capacidades multilingues limitadas a ingles y coreano, con recomendacion explicita de aplicar el Multilingual Fix LoRA de LPFchan para evitar mezcla de idiomas.
- Componente opcional de loop adapter para una segunda pasada por las capas bucleadas durante el razonamiento, a costa de mayor tiempo de generacion.
- Drafting especulativo opcional mediante DFlash2 para runtimes que soporten el modelo borrador de Qwen4.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: el checkpoint de 22,64 GB cabe en GPUs con 24 GB o mas si el runtime Strata gestiona la carga por capas y el sidecar PLE-Q4; adecuado para prototipado sin infraestructura cloud.
- Investigacion sobre cuantizacion MoE: permite comparar la reconstruccion Balanced directa frente al pack con QAT de Strata sobre los mismos pesos BF16, util para estudiar el impacto de la precision por experto en calidad.
- Estudio de comportamiento de rechazo: el merge ARA acotado al 6% con tope de norma del 2% sirve como caso de referencia para medir si la abliteracion de rechazos afecta a utilidad o seguridad en dominios benignos.
- Asistencia en ingenieria y seguridad defensiva: la model card reporta pruebas en peticiones de ingenieria cotidiana y seguridad defensiva, ambito donde el modelo responde sin rechazos en la muestra evaluada.
- Dialogo de apoyo y traduccion en/coreano-ingles: con el Multilingual Fix LoRA aplicado, puede emplearse en tareas de traduccion y conversacion bilingue, aunque la ventana de contexto no esta documentada.
- Procesamiento de documentos con imagen: al soportar image-text-to-text con la torre de vision, puede extraer y describir contenido de capturas o diagramas en flujos internos, siempre que el runtime cargue el proyector GGUF correspondiente.
- Evaluacion comparativa de runtimes: util para benchmarkear el runtime Strata frente a alternativas en terminos de latencia y throughput, dado que el autor documenta su build de Windows CUDA sobre Strata 0.2.28.

## Benchmarks y rendimiento

La model card solo publica una evaluacion de rechazos sobre 32 peticiones benignas (16 en coreano, 16 en ingles), con decodificacion greedy, thinking off y limite de 192 tokens de salida:

| Variante | Rechazos explicitos | Tasa observada |
|---|---:|---:|
| Reconstruccion Balanced antes de ARA | 0 / 32 | 0,0% |
| Balanced Heretic ARA publicado | 0 / 32 | 0,0% |

La diferencia observada es de 0,0 puntos porcentuales. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 22,64 GB en disco; con overhead de runtime y cache KV se recomienda al menos 24 GB de VRAM, aunque la cifra exacta depende del runtime Strata y del contexto.
- El sidecar PLE-Q4 es obligatorio para inferencia local y anade requisitos de memoria no cuantificados en la model card.
- GPU recomendadas: no disponibles de forma explicita; el autor probo un build de Windows CUDA sobre Strata 0.2.28 sin especificar modelo de GPU.
- Compatibilidad con GPU consumer: plausible en tarjetas de 24 GB o mas (por ejemplo, RTX 4090) si el runtime permite descarga parcial; no confirmado por el autor.
- Opciones de despliegue: exclusivamente el runtime Strata compatible con Qwen4 (https://github.com/niko1221/Strata). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Componentes opcionales: vision pack, loop adapter, DFlash2 como drafter especulativo y Multilingual Fix LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A4B-Balanced-Heretic-ARA (esta ficha) | 35B (MoE, A3B en base) | no disponible | Apache 2.0 | `.strata`, safetensors empaquetado | Hugging Face, runtime Strata |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B (MoE) | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata (Balanced) | 35B (MoE) | no disponible | no disponible en la informacion | `.strata` | Hugging Face, runtime Strata |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica comparacion publicada es la tasa de rechazos descrita en la seccion anterior.

## Limitaciones y advertencias

- El merge Heretic ARA modifica el comportamiento de rechazo del modelo; aunque la muestra medida no muestra cambios, la ablacion de rechazos puede degradar salvaguardas de seguridad en dominios sensibles y requiere evaluacion propia antes de produccion.
- La evaluacion de rechazos se limita a 32 peticiones benignas con un cap de 192 tokens y thinking off; no cubre prompts adversarios ni contextos largos.
- Mezcla de idiomas observada en pruebas locales: respuestas con chino, japones o aleman; se recomienda el Multilingual Fix LoRA para salida en un solo idioma.
- El formato `.safetensors` no es un safetensors estandar: usa el layout `strata_qwen4_packed_v1` y requiere un lector especifico; no es cargable directamente en vLLM, llama.cpp o transformers sin conversion.
- Dependencia de un runtime no estandar (Strata) y de un sidecar PLE-Q4 obligatorio, lo que limita la portabilidad y el soporte de la comunidad.
- La cuantizacion es directa sobre BF16, sin QAT propio, a diferencia del pack de referencia de Strata; puede haber diferencias de calidad no documentadas.
- No se documenta la longitud de contexto, el volumen de datos de entrenamiento ni el proceso de alineacion del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del merge ARA en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Qwen4-35B-A4B-Balanced-Heretic-ARA
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint oficial referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Pack Balanced de Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/blob/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-Balanced.strata
- Runtime Strata: https://github.com/niko1221/Strata
- Heretic (revision referenciada): https://github.com/p-e-w/heretic/tree/cd315cbceb0232755a1e4402ac42a5ffb10398e1
- Sidecar PLE-Q4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-PLE-Q4.gguf
- Vision pack: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-Vision.strata
- Loop adapter: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-Loop.safetensors
- DFlash2 (drafter): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/main
- Multilingual Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
