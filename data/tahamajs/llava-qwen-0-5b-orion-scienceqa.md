# tahamajs/llava-qwen-0.5b-orion-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-orion-scienceqa` es un checkpoint multimodal de tipo vision-lenguaje derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero ni un ajuste fino convencional: es un artefacto de "cirugia de atencion" (attention surgery) que sustituye las capas de autoatencion de 18 de las 24 capas del decodificador Qwen2 por el operador `ORIONAttention` (`orion`), un operador de la familia de modelos de espacio de estados (SSM) registrado en el "Attention Zoo" de NeuralOps.

El objetivo declarado es la compresion y modularizacion del bloque de atencion: el artefacto serializado (`attention_weights.safetensors`) ocupa 53,12 MB frente a los 1,66 GB del base completo en FP16, lo que supone un 96,9 % menos de disco. El modelo se evalua sobre el subconjunto con imagenes del benchmark ScienceQA (validacion), con resultados modestos: 26,88 % de exactitud y una perplejidad de 11,51, frente al 63,75 % y 2,45 del modelo maestro de referencia.

Su relevancia es mas metodologica que de rendimiento: sirve como ejemplo reproducible de sustitucion de atencion cuadratica por operadores SSM en un VLM pequeno (~0,5B de parametros en el decodificador) con destilacion de representaciones en una sola RTX 3090. No obstante, los numeros publicados (33 descargas, 0 likes, metrica sin verificar y sin mejora tras la destilacion) indican que se trata de un experimento de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atencion sustituida por `ORIONAttention` (familia SSM, patron `hybrid_3_1`) y 6 capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explicita; el modelo base `llava-interleave-qwen-0.5b-hf` corresponde a la clase 0,5B (decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 como formato de guardado; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo delta de atencion, `attention_only_fp16`, 336 tensores, 53,12 MB) + `surgical_manifest.json` (`schema_version=neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de vision SigLIP congelada con un proyector multimodal de dos capas MLP y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y `head_dim` 64. La intervencion de NeuralOps reemplaza las capas `self_attn` de 18 de las 24 capas del decodificador por `ORIONAttention` (clave de registro `orion`, familia `ssm`), definido en `neuralops/layers/ssm/orion.py`, manteniendo capas cuadraticas ancla en los indices 3, 7, 11, 15, 19 y 23 bajo un esquema `hybrid_3_1`. Se congelan y excluyen de la interpolacion los pesos de `vision_tower.*`, `multi_modal_projector.*`, los MLP del decodificador y los embeddings; si se entrenan las `layernorm` del decodificador junto a los pesos de atencion modificados.

El entrenamiento es una destilacion de conocimiento (knowledge distillation) mediante la "NeuralOps Offline Representation Caching Architecture", ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM ocupada por el maestro. Se realizaron 119 pasos de optimizacion (42 en la etapa 1 y 77 en la etapa 2) en 120,8 segundos, con un pico de VRAM de 14.782 MB. El dataset citado es `derek-thomas/ScienceQA`. No se reporta el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO. El resultado de la destilacion no produce mejora medible: el delta de exactitud y de perplejidad respecto a la evaluacion pre-destilacion es 0,00.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`, modalidad conversacional).
- Razonamiento visual y respuesta a preguntas sobre imagenes de contenido STEM (el checkpoint se evalua en el subconjunto con imagenes de ScienceQA).
- Formato de conversacion en un solo turno y multiturno segun la plantilla `chat_template.json` incluida.
- Procesamiento de imagen mediante preprocesador SigLIP (`preprocessor_config.json`).
- Solo ingles: la tarjeta declara `language: en`.
- No se documenta soporte de tool calling, function calling, modo agentico, modo razonamiento explicito, audio ni vision de video.

## Casos de uso

- Investigacion en sustitucion de atencion: usar el checkpoint como referencia reproducible para medir el impacto de reemplazar atencion cuadratica por un operador SSM en un VLM de 0,5B, comparando con el maestro y con las 6 capas ancla cuadraticas.
- Pruebas de infraestructura de destilacion: validar el flujo de "Offline Representation Caching" de NeuralOps, que permite destilar en una sola GPU consumer de 24 GB sin mantener al maestro cargado en memoria.
- Prototipado de asistentes educativos sobre STEM muy acotados: con un alcance limitado a preguntas de ciencias con imagen y en ingles, aunque la exactitud del 26,88 % obliga a supervisar las respuestas.
- Benchmarking interno de cuantizacion y compresion: el delta de atencion de 53,12 MB (96,9 % menor que el base) permite validar pipelines de carga con `surgical_manifest.json` antes de escalar a modelos mayores.
- Analisis de degradacion por poda quirurgica: el salto de perplejidad de 2,45 a 11,51 y de exactitud de 63,75 % a 26,88 % lo convierte en un caso de estudio de hasta donde aguanta un VLM con 18 de sus 24 capas de atencion sustituidas.
- Integracion como componente en un sistema multimodal experimental: cargando solo el delta con la API `neuralops.hub.load_surgeried_model` y el base congelado, util en entornos de evaluacion con espacio de disco reducido.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados: `verified: false`). Evaluacion sobre `derek-thomas/ScienceQA`, subconjunto con imagenes, split de validacion:

| Metrica | Maestro (baseline) | Pre-destilacion / zero-shot | Post-destilacion | Delta |
|---|---|---|---|---|
| Exactitud (%) | 63,75 | 26,88 | 26,88 | +0,00 |
| Perplejidad | 2,45 | 11,51 | 11,51 | +0,00 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explicita. El artefacto de atencion serializado ocupa 53,12 MB; para inferencia real hay que cargar ademas la torre de vision SigLIP, el proyector y el resto del decodificador Qwen2 0,5B, que en FP16 suman del orden de 1,66 GB de pesos (dato del base citado en la model card), mas el estado de KV cache segun el contexto.
- GPU empleada en el desarrollo: NVIDIA GeForce RTX 3090 (24 GB), con pico de 14.782 MB durante el entrenamiento por destilacion.
- Cabe en GPU consumer: si, la familia de modelos de 0,5B en FP16 encaja en cualquier GPU con 6-8 GB o mas; no se publican mediciones concretas por modelo de GPU.
- Opciones de despliegue: carga via `neuralops.hub.load_surgeried_model` (libreria `neuralops`), biblioteca y formato propios del proyecto; no se documenta exportacion a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-orion-scienceqa` | 0,5B (decodificador) | No disponible | 26,88 % exactitud / 11,51 PPL en ScienceQA (val) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B (decodificador) | No disponible en la informacion | 63,75 % exactitud / 2,45 PPL en ScienceQA (val), segun el mismo informe | No disponible en la informacion | Hugging Face |
| Otras variantes de LLaVA-Qwen 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La exactitud cae de 63,75 % a 26,88 % frente al base y la perplejidad sube de 2,45 a 11,51: la destilacion no recupera el rendimiento perdido por la sustitucion de 18 capas de atencion.
- La metrica del `model-index` esta marcada como `verified: false`; son resultados autodeclarados por el autor y sin validacion independiente.
- No se documenta la longitud de contexto soportada, lo que impide planificar tareas con contexto largo.
- Modelo solo en ingles; el soporte multilingue no esta documentado ni validado.
- Riesgo de alucinacion: con mayor perplejidad y solo 119 pasos de destilacion, la generacion libre es poco fiable; el uso debe limitarse a recuperacion supervisada.
- El artefacto contiene unicamente los pesos delta de atencion: no es un checkpoint autonomo y requiere el modelo base y la libreria `neuralops` para cargarse.
- Licencia MIT, por lo que el uso comercial esta permitido siempre que se conserve el aviso de copyright; el enlace de licencia apunta al repositorio `tahamajs/NeuralOps`.
- Adopcion practicamente nula (33 descargas, 0 likes): no hay comunidad ni soporte, y el mantenimiento del proyecto `neuralops` no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-orion-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador ORION: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/orion.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (copia en Hub): https://huggingface.co/datasets/derek-thomas/ScienceQA
