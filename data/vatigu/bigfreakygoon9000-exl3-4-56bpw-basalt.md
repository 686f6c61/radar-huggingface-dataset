# Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt

## Resumen

BigFreakyGoon9000-EXL3-4.56bpw-Basalt es un paquete de cuantización en formato `.basalt` de un finetune experimental denominado BigFreakyGoon-9000, derivado a su vez del modelo base `Qwen/Qwen3.8-Flash-Next`. El finetune, la abliteración y la model card original corresponden a UltimateIntent; el repositorio de Vatigu únicamente reempaqueta esos pesos en el formato del motor basalt con cuantización EXL3 a 4,56 bits por peso (bpw).

El modelo está orientado a roleplay, escritura creativa y narrativa conversacional, con etiquetas explícitas de contenido NSFW y «not-for-all-audiences», y se distribuye como un único archivo de aproximadamente 121 GiB que carga en torno a 76 GiB de VRAM más RAM de host. Incluye el drafter MTP, la torre de visión y la tabla de n-gramas tal como los entrega la release original, lo que lo sitúa en la categoría de modelos multimodal imagen-texto con decodificación especulativa.

Su relevancia ahora es acotada pero concreta: muestra el estado del ecosistema de cuantización de modelos Qwen de gran tamaño para GPU de 96 GB (RTX PRO 6000 Blackwell), con medidas de throughput y aceptación de especulación publicadas, aunque sin ninguna evaluación de capacidades, rechazo o calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con expertos enrutados (MoE), torre de vision y drafter MTP incluidos |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no se infiere de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se midio prefill a 16k, pero no se declara el maximo) |
| Tipos de cuantizacion | EXL3 a 4,56 bpw en proyecciones y expertos; embedding, head y norms en GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Qwen Community License 1.0 (campo `license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | Basalt (`.basalt`, un solo archivo); existe hermana en EXL3/GGUF para exllamav3 y TabbyAPI |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: el paquete separa `dense` y `dense.index` para las proyecciones densas cuantizadas en EXL3 a 4,56 bpw, `experts` y `experts.layout` para los expertos enrutados, y un bloque `gguf` con embeddings, head y normas. Se incluyen además el drafter MTP (`mtp/*`, con dense, index, experts y draft_vocab), la torre de visión (`vision/mmproj`, `vision/text_vocab`) y los coeficientes de hiperconexión (`hc8`). No se detalla en la información disponible el número de capas, dimensiones ocultas ni el número de expertos por capa.

Sobre el entrenamiento no hay datos publicados en la información proporcionada: no se especifica el volumen de tokens, la composición del dataset, ni si hubo RLHF, DPO u otra etapa de alineamiento. Sí consta que el autor original aplicó abliteración y LoRA sobre el modelo base antes de la cuantización, y que el resultado se etiqueta como experimental. La innovación técnica medible es la decodificación especulativa mediante el drafter MTP, con ventana de especulación configurable: la aceptación medida es del 98,2 % en decodificación estructurada, 81,0 % en conversacional y 66,6 % en prosa con `--spec 8`.

## Capacidades

- Generación de texto conversacional multi-turno orientada a roleplay y escritura creativa.
- Narración y storytelling con énfasis en estilo y continuidad de personaje.
- Entrada multimodal imagen-texto: el paquete incluye torre de visión y proyección multimodal.
- Decodificación especulativa integrada mediante drafter MTP, con ventanas de 6 a 8 tokens de borrador.
- Generación estructurada: la tasa de aceptación más alta (98,2 %) se observa en salidas estructuradas.
- Capacidad de seguir plantillas de chat conversacionales; el repo se etiqueta como `conversational`.
- Uso de etiquetas think en la plantilla del modelo base (no verificado en este paquete).
- Soporte de tool calling / function calling: no confirmado en la información disponible.

## Casos de uso

- Roleplay y personajes interactivos: el modelo está finetuneado específicamente para `erp` y roleplay, y la ventana de especulación de 6 drafts mantiene 411–418 tokens/s en decodificación conversacional, lo que permite mantener fluidez perceptible en sesiones largas de chat.
- Escritura creativa y narrativa asistida: con 324 tokens/s en prosa y una aceptación del 66,6 % en ese tipo de salida, es adecuado para generar capítulos o borradores largos donde el coste por token es el factor dominante.
- Generación estructurada de texto (plantillas, diálogos con formato, fichas de personaje) en pipelines por lotes: es el caso donde el modelo rinde mejor, con 609 tokens/s y 98,2 % de aceptación a `--spec 8`.
- Descripción de imágenes para narrativa o generación de prompts de imagen: la inclusión de `vision/mmproj` y `vision/text_vocab` permite entrada imagen-texto, usando el modelo para condicionar la continuación textual a partir de una imagen.
- Evaluación de técnicas de abliteración en investigación: el modelo es una muestra etiquetada `abliteration` + `experimental` sobre una base Qwen, útil para comparar comportamiento antes y después de la intervención, siempre que el investigador asuma que no hay evaluaciones de rechazo publicadas.
- Benchmarking de cuantización y motores de inferencia: el repositorio aporta cifras reproducibles de throughput, aceptación y prefill (5.513 tokens/s a 16k con `--spec 0`) que sirven para calibrar EXL3 y basalt frente a vLLM o llama.cpp.
- Servicio local de escritura con una única GPU de 96 GB: al cargar en 75,4–76,2 GiB sin paginar expertos a SSD, es viable como endpoint privado dedicado a escritura creativa sin navegar el problemático reparto de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor declara explícitamente que no se ejecutó ninguna evaluación de rechazo, de «softening» ni de capacidad.

Las únicas mediciones disponibles son de rendimiento en basalt, sobre una RTX PRO 6000 Blackwell de 96 GB, 125,6 GiB de RAM de host, 600 W, build `basalt-bench` `1b7ed2f163`, con `--seed 1 -r 3`:

| Prueba | `--spec 0` | `--spec 6` | `--spec 8` |
|---|---|---|---|
| Decodificación estructurada | 188 ± 1 | 550 ± 4 | **609 ± 2** |
| Decodificación conversacional | 187 ± 5 | 411 ± 19 | 418 ± 24 |
| Decodificación de prosa | 187 ± 5 | 324 ± 13 | 324 ± 14 |
| Prefill 16k | 5.513 ± 463 | 5.509 ± 512 | 5.506 ± 450 |
| Aceptación struct / conv / prosa | — | 98,1 / 80,5 / 66,7 % | 98,2 / 81,0 / 66,6 % |
| Tokens por ventana struct / conv / prosa | — | 5,06 / 3,02 / 2,11 | 6,93 / 3,20 / 2,14 |

## Requisitos de hardware

- VRAM estimada: 75,4–76,2 GiB medidos en carga, sin paginar expertos a SSD (según el autor).
- GPU recomendadas: una RTX PRO 6000 Blackwell de 96 GB es el escenario medido. No hay datos para A100, H100 ni GPUs consumer.
- GPU consumer: no es viable en GPUs de 24–48 GB con este empaquetado, dado que el paquete ocupa 130,9 GB en el repositorio y 121 GiB el archivo `.basalt`.
- RAM de host: 125,6 GiB en el equipo de medida; el autor advierte que el rendimiento es sensible al ancho de banda de la memoria de host porque los expertos se transmiten.
- Opciones de despliegue: motor basalt (este paquete) o exllamav3 / TabbyAPI mediante el repositorio hermano `-EXL3-4.56bpw`; GGUF con llama.cpp u Ollama a partir de `UltimateIntent/BigFreakyGoon9000-GGUF`.
- Latencia y throughput: 609 tokens/s en estructurado y 324 tokens/s en prosa a `--spec 8`; 5.506–5.513 tokens/s de prefill a 16k. Valores medidos en una sola máquina, no garantizados en otro hardware.
- Recomendación de ventana de especulación: `--spec 8` para trabajo estructurado (+11 % frente a `--spec 6`); `--spec 6` es suficiente para prosa y conversación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BigFreakyGoon9000-EXL3-4.56bpw-Basalt | no disponible | no disponible | 609 t/s struct, 324 t/s prosa (96 GB Blackwell) | Qwen Community License 1.0 | Basalt (este repo) |
| BigFreakyGoon9000-EXL3-4.56bpw | no disponible | no disponible | no disponible | Qwen Community License 1.0 | exllamav3 / TabbyAPI |
| BigFreakyGoon9000-GGUF | no disponible | no disponible | no disponible | Qwen Community License 1.0 | GGUF, llama.cpp / Ollama |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Qwen Community License 1.0 | pesos originales en el Hub |

Los tres derivados comparten los mismos pesos subyacentes y difieren únicamente en el formato de empaquetado y el motor de inferencia asociado; el modelo base representa el punto de partida sin abliteración ni finetune para roleplay. No hay en la información disponible otros modelos comparables de la misma categoría con datos medidos.

## Limitaciones y advertencias

- Riesgo de alucinación: no se ha ejecutado ninguna evaluación de capacidades ni de calidad; el autor declara explícitamente que sus cifras no constituyen ninguna afirmación sobre el comportamiento del modelo.
- Sin evaluación de rechazo ni de «softening»: la abliteración puede haber degradado salvaguardas; el uso desatendido en producción exige filtros propios.
- Contenido para adultos: las etiquetas `not-for-all-audiences`, `nsfw` y `erp` implican contenido explícito; el uso debe ser lícito y conforme a la política aplicable.
- Idioma: solo inglés declarado, sin capacidades multilingües verificadas.
- Contexto máximo no declarado: solo hay medidas de prefill a 16k; no se garantiza el comportamiento más allá de ese punto.
- Licencia: Qwen Community License 1.0, no MIT; los derivados heredan la licencia y hay que revisar las condiciones del archivo `LICENSE` incluido antes de uso comercial.
- Experimental: el propio modelo se etiqueta como `experimental`, por lo que no hay garantías de estabilidad de salida.
- Hardware: 76 GiB de VRAM más ~126 GiB de RAM de host excluyen su despliegue en GPU consumer; el rendimiento depende del ancho de banda de memoria de host.
- Se trata de una cuantización y reempaquetado, no de un modelo nuevo; los bugs o el comportamiento derivados de la cuantización EXL3 a 4,56 bpw no están evaluados en la información disponible.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.

## Enlaces

- Repositorio: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt
- Modelo original (finetune, GGUF): https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF
- Licencia: https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Hermana para exllamav3 / TabbyAPI: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw
