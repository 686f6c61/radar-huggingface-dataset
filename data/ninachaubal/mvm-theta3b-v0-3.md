# ninachaubal/mvm-theta3b-v0.3

## Resumen

`ninachaubal/mvm-theta3b-v0.3` es el checkpoint del generador latente de Model Vending Machine (`mvm`), un proyecto de investigacion experimental que sintetiza pesos neuronales directamente a partir de una especificacion en texto. No es un modelo de lenguaje convencional: es una red hiperred (`LapeFlowTransformer`) que recibe un prompt o un documento Markdown de hasta 8.192 tokens y produce checkpoints completos de modelos `transformers` o adaptadores PEFT `peft` listos para cargar sin instalar `mvm`.

El sistema se apoya en dos modelos base: `weightspacelabs/theta-3B` como modelo fundacional de espacio de pesos sobre el que opera la sintesis, y `google/embeddinggemma-2` como codificador de especificaciones de contexto largo (una unica pasada nativa de 8.192 tokens). La generacion de pesos utiliza rectified flow / flow matching sobre variedades tangentes normalizadas con RMS.

La relevancia del proyecto es conceptual: explora la sintesis directa de pesos sin dataset externo de entrenamiento, con capacidad declarada de generar modelos causales de clase 1B (Llama-3.2-1B, Gemma-3-1B, Qwen3-0.6B, OLMo-2-1B), clasificadores de vision, texto y audio, morfologia bidireccional de topologia y adaptadores LoRA universales. Es un prototipo de investigacion temprana, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LapeFlowTransformer` (hiperred de sintesis de pesos basada en rectified flow / flow matching) |
| Parametros totales | no disponible (el checkpoint sintetiza modelos de 0,60B a 1,48B; el tamano del generador no se indica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la especificacion de entrada (via `google/embeddinggemma-2`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors / directorios `transformers` y `peft` (repo de 2,2 GB) |

## Arquitectura y entrenamiento

El componente central es `LapeFlowTransformer`, una hiperred que mapea representaciones de especificacion (codificadas por `google/embeddinggemma-2` en una pasada de 8.192 tokens) a pesos de modelos objetivo situados sobre variedades tangentes de `weightspacelabs/theta-3B` con normalizacion RMS. La generacion emplea rectified flow / flow matching, lo que permite decodificar latentes en aproximadamente 30 segundos y entre 2 y 3 minutos si se activa la destilacion de contexto autosupervisada `spec_closed`.

El proyecto declara que no requiere dataset externo de entrenamiento: la sintesis es zero-shot a partir de la especificacion. Incluye mecanismos de expansion y compresion de profundidad (`SlidingBlockFlowNet`, con `--layers`) y de anchura oculta (`--hidden-size`, por ejemplo 1,24B a 1,85B o 1,48B a 2,19B) mediante reemplazo CKA sin datos, denominado Network of Theseus. Para adaptadores LoRA, `AutoLoRA` descubre proyecciones lineales en cualquier `AutoModelForCausalLM` de Hugging Face y destila la especificacion en pesos PEFT de rango `r`, aplicando equilibrado de gauge PEFT exacto sobre la variedad de pesos de `Theta-3B` (valor 0,030). No se dispone de datos sobre el numero de tokens de entrenamiento del propio generador ni sobre la composicion de su dataset.

## Capacidades

- Sintesis de checkpoints `AutoModelForCausalLM` de clase 1B: Llama-3.2-1B (1,24B, 16 capas, vocabulario 128K), Gemma-3-1B (1,00B, 26 capas, vocabulario 262K), Qwen3-0.6B (0,60B, 28 capas, vocabulario 152K) y OLMo-2-1B (1,48B, 16 capas, vocabulario 100K), con tokenizadores BPE oficiales.
- Sintesis de clasificadores `AutoModelFor*Classification`: ViT-Base 224x224 (85,8M), ModernBERT-Base de 8.192 de contexto (149,6M) y Whisper-Small 16 kHz (88,4M), con listas arbitrarias de clases `--labels`.
- Generacion de adaptadores LoRA universales (`--lora --base-model <repo>`) para cualquier CausalLM de Hugging Face, con rango configurable.
- Morfologia de topologia: deslizamiento continuo de profundidad (`--layers`) y expansion o compresion de anchura oculta (`--params`, `--hidden-size`).
- Los modelos vendidos se cargan con `trust_remote_code=False` y `USE_HUB_KERNELS=0`, sin dependencia de `mvm` en inferencia.
- Capacidades declaradas en evaluacion: prosa fluida, JSON de tool calling, planificacion algorítmica paso a paso y reescritura editorial concisa.
- No se declaran capacidades multilingues especificas ni modos de razonamiento con etiquetas think.

## Casos de uso

- Prototipado rapido de asistentes especializados: a partir de un `spec.md` de hasta 8.192 tokens se sintetiza un Llama-3.2-1B o Gemma-3-1B con el perfil descrito (por ejemplo, edicion tecnica concisa) en menos de tres minutos, sin entrenar con datos propios.
- Investigacion en espacio de pesos: el modelo permite estudiar como varian los pesos sintetizados segun la especificacion, con metricas de separacion L2 (1,93 en Llama-3.2-1B entre especificaciones distintas de 8K) y R2 de variedad (0,953 en Llama, 0,972 en Qwen3-0.6B).
- Generacion de adaptadores LoRA sin datos: `AutoLoRA` compila un adaptador PEFT de rango `r` para un modelo existente (por ejemplo, `unsloth/Llama-3.2-1B-Instruct`) a partir de una especificacion, util cuando no hay corpus etiquetado.
- Clasificacion de imagenes a medida: sintetizar un ViT-Base de 224x224 con clases arbitrarias (por ejemplo, airplane, ship, truck) para tareas de triaje visual sin reentrenamiento.
- Clasificacion de texto de contexto largo: un ModernBERT-Base de 8.192 tokens sintetizado con etiquetas personalizadas para moderacion o categorizacion documental.
- Clasificacion de audio: un Whisper-Small de 88,4M con clases personalizadas para etiquetado de clips de 16 kHz.
- Ajuste de tamano de modelo: usar `--layers` o `--hidden-size` para comprimir o expandir un checkpoint (por ejemplo, 1,24B a 1,85B) sin datos, para ajustar presupuesto de memoria o capacidad.

## Benchmarks y rendimiento

Los datos publicados son metricas de evaluacion solo con especificacion (sin dataset externo), no benchmarks estandar como MMLU o HumanEval.

| Familia / modo | Cargador | Parametros | NLL Python (held-out) | NLL JSON-tool | R2 de variedad |
|---|---|---:|---:|---:|---:|
| Llama-3.2-1B (16L, vocab 128K) | `AutoModelForCausalLM` | 1,24B | 1,32 | 3,38 | 0,953 |
| Gemma-3-1B (26L, vocab 262K) | `AutoModelForCausalLM` | 1,00B | 1,63 | 3,91 | 0,930 |
| Qwen3-0.6B (28L, vocab 152K) | `AutoModelForCausalLM` | 0,60B | 1,17 | 2,98 | 0,972 |
| OLMo-2-1B (16L, vocab 100K) | `AutoModelForCausalLM` | 1,48B | 1,38 | no disponible (NLL prosa cientifica 3,31) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del generador `mvm`: no disponible de forma explicita; el repositorio ocupa 2,2 GB y el modelo base asociado es `weightspacelabs/theta-3B`.
- VRAM para los modelos sintetizados: aproximadamente 2,5-3 GB en bfloat16 para un checkpoint de 1,24B, y alrededor de 1,2-1,5 GB para Qwen3-0.6B; no se publican cifras oficiales.
- GPU recomendadas: no disponible. El codigo requiere PyTorch >= 2.2 con soporte CUDA, ROCm o CPU.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano, los checkpoints de 0,6B a 1,5B en bfloat16 caben en GPUs de consumo con 8-16 GB, pero es una estimacion no verificada.
- Opciones de despliegue: los checkpoints vendidos se cargan con `transformers` (`AutoModelForCausalLM`, `AutoModelFor*Classification`) y `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion latente de aproximadamente 30 segundos; 2-3 minutos con destilacion `spec_closed`. No se publica throughput de inferencia de los modelos sintetizados.

## Comparativa con modelos similares

No hay modelos directamente comparables: `mvm` no es un modelo de lenguaje sino un generador de pesos. Como referencia de los modelos que sintetiza:

| Modelo sintetizado | Parametros | Contexto | Licencia del generador | Disponibilidad |
|---|---:|---|---|---|
| Llama-3.2-1B | 1,24B | 128K vocab | MIT (mvm) | sintetizable con `mvm` |
| Gemma-3-1B | 1,00B | 262K vocab | MIT (mvm) | sintetizable con `mvm` |
| Qwen3-0.6B | 0,60B | 152K vocab | MIT (mvm) | sintetizable con `mvm` |
| OLMo-2-1B | 1,48B | 100K vocab | MIT (mvm) | sintetizable con `mvm` |

Las licencias de los modelos base (`weightspacelabs/theta-3B`, `google/embeddinggemma-2`) y de los modelos sintetizados no se detallan en la informacion disponible y deben verificarse antes de uso comercial.

## Limitaciones y advertencias

- Prototipo de investigacion experimental: el autor advierte de interfaces en evolucion, asperezas y iteracion activa entre versiones.
- El identificador del repositorio es `v0.3` pero la model card describe `v0.6.0`; hay que confirmar que version corresponde al checkpoint descargado.
- No hay datos sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: los modelos sintetizados se generan zero-shot desde una especificacion, sin dataset de entrenamiento, por lo que su fiabilidad en tareas abiertas no esta garantizada.
- Las metricas publicadas son NLL sobre conjuntos held-out y R2 de variedad, no benchmarks estandar; no permiten comparar directamente con modelos entrenados de forma convencional.
- Restricciones de licencia: el generador es MIT, pero las licencias de `theta-3B`, `embeddinggemma-2` y de los checkpoints sintetizados no se especifican; revisar antes de uso comercial.
- Requiere instalar `mvm` y PyTorch >= 2.2 solo para sintetizar; la inferencia de los modelos vendidos no depende de `mvm`.
- No se declara soporte de tool calling nativo verificado mas alla de la metrica de NLL en JSON-tool.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b-v0.3
- Repositorio de codigo y CLI: https://github.com/ninachaubal/mvm
- Recetas y changelog: https://github.com/ninachaubal/mvm/blob/main/RECIPES.md · https://github.com/ninachaubal/mvm/blob/main/CHANGELOG.md
- Modelo base de espacio de pesos: https://huggingface.co/weightspacelabs/theta-3B
- Codificador de especificaciones: https://huggingface.co/google/embeddinggemma-2
