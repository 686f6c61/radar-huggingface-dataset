# WaveCut/Edge0-145B-NVFP4-NInfer-v3

## Resumen

Edge0-145B-NVFP4-NInfer-v3 es un artefacto de inferencia en formato propio del motor NInfer, generado por WaveCut a partir del modelo multimodal Edge0-145B-NVFP4 de Edge0. No es un modelo entrenado desde cero ni un ajuste fino: es una conversión de pesos a un contenedor único (`.ninfer`) que empaqueta el modelo de texto, la torre de visión y el bloque MTP en un solo fichero de 54,41 GiB, con los expertos enrutados cuantizados a NVFP4 mediante bloques ggml.

El modelo subyacente hereda la arquitectura de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding n-gram, router, experto compartido y bloque MTP), pero sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes: cada experto pertenece a uno de 8 grupos y computa en el ancho latente de su grupo (1792), que un codificador y un decodificador de grupo proyectan desde y hacia los 2560 del modelo. Se trata, por tanto, de un MoE latente de 145B parámetros totales con pipeline `image-text-to-text`.

Su relevancia es práctica: permite ejecutar un modelo de 145B en una sola GPU manteniendo los expertos en memoria de host fijada (47,6 GB) y cacheando en la GPU los más usados, gracias a la representación NVFP4 de 64 valores en 36 bytes con cuatro escalas UE4M3. Requiere NInfer-all (rama `master` de `iamwavecut/ninfer-all`) desde el commit `72d1d8e04`; las builds estándar de NInfer rechazan el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atencion dispersa, hyper-connections, bloque MTP, torre de vision) |
| Parametros totales | 145B (denominacion del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio (`--max-context 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bloques `gguf_nvfp4`), Q8_0 (codificadores/decodificadores de grupo, matrices MTP), Q2_0 (expertos MTP), BF16 (torre de vision), FP8 o IQ4_NL (tabla n-gram, fichero aparte) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (`license: other`) |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer v3); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

La arquitectura combina el esqueleto de Qwen3.8-Flash-Next con una modificación estructural en las capas de texto: los 512 expertos enrutados de cada una de las 48 capas se agrupan en 8 grupos, y cada experto computa en el ancho latente de su grupo (1792) en lugar del ancho del modelo (2560). Un codificador de grupo proyecta la activación al espacio latente y un decodificador la devuelve al espacio de 2560. El resto de componentes (Gated DeltaNet, atención dispersa, hyper-connections, router, experto compartido, cabeza de salida, tabla de tokens y bloque MTP) se conserva del modelo base. La torre de visión es la de Qwen3.8-Flash-Next: 27 bloques de anchura 1152 en BF16 (0,9 GB) que fusionan parches 2×2 sobre los 2560 del modelo de texto, con los preprocesadores de imagen y vídeo de Qwen.

No se dispone de información sobre el entrenamiento del modelo base Edge0-145B-NVFP4 (número de tokens, composición del dataset, RLHF/DPO). Lo que sí documenta la model card es el proceso de conversión: los bloques se mantienen byte a byte respecto al release y el motor los multiplica in situ; los expertos enrutados se empaquetan como bloques NVFP4 con los multiplicadores FP32 de las colas de registro del release, y la tabla n-gram no se incluye en el fichero (se referencia por el SHA-256 de sus filas, `57496326706760c5...`, y se publica aparte).

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text`, con torre de visión capaz de procesar imágenes y, según la configuración del preprocesador de Qwen3.8-Flash-Next, vídeo.
- Razonamiento multi-paso: el bloque MTP (multi-token prediction) está incluido en el artefacto, lo que habilita decodificación especulativa o predicción de varios tokens.
- Capacidades de modelo base Qwen3.8-Flash-Next: herencia del tokenizador, plantilla de chat y vocabulario de Qwen, lo que implica soporte multilingüe amplio (idiomas concretos no disponibles).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidad especial: uso de una tabla n-gram externa por hash para mejorar la perplejidad (3,067910 con tabla FP8 frente a 3,094717 con la tabla IQ4_NL de Flash-Next, +0,87 % en los primeros 40 KB de WikiText con KV INT8).

## Casos de uso

- Inferencia de un modelo de 145B en una sola GPU: el artefacto permite servir el modelo con los expertos en memoria de host fijada (47,6 GB) y cachear en la GPU los más usados, lo que hace viable desplegar un MoE de este tamaño en hardware de una sola tarjeta con suficiente VRAM para el esqueleto y la caché de expertos.
- Análisis de imágenes y documentos: al incluir la torre de visión de Qwen3.8-Flash-Next en BF16, se puede usar para descripción de imágenes, extracción de información de capturas o documentos escaneados y respuesta a preguntas visuales, con contexto de hasta 32.768 tokens.
- Procesamiento de vídeo: el preprocesador de vídeo de Qwen3.8-Flash-Next incluido permite tareas de comprensión de secuencias de vídeo, útil en moderación de contenido o análisis de escenas.
- Generación asistida con decodificación especulativa: el bloque MTP incluido permite acelerar la generación token a token en despliegues de producción donde la latencia importa.
- Investigación en arquitecturas MoE latentes: el artefacto expone la representación exacta de los expertos latentes (8 grupos, ancho 1792) y los codificadores/decodificadores Q8_0, lo que facilita estudiar el comportamiento de esta variante frente al MoE original.
- Evaluación comparativa de cuantizaciones: la posibilidad de sustituir la tabla n-gram por otra del mismo hash y geometría (FP8 o IQ4_NL) permite medir el impacto de la cuantización en perplejidad sobre un mismo modelo.
- Despliegue en entornos con VRAM limitada: el modo `--expert-residency host` permite servir el modelo en GPUs consumer de gama alta con suficiente memoria para el esqueleto, delegando los expertos a RAM del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la perplejidad sobre los primeros 40 KB de WikiText con KV INT8: 3,067910 con la tabla n-gram FP8 y 3,094717 con la tabla IQ4_NL de Qwen3.8-Flash-Next (+0,87 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El fichero completo ocupa 54,41 GiB; en modo `--expert-residency host`, los expertos enrutados (47,6 GB) residen en memoria de host fijada y solo el esqueleto, la torre de visión (0,9 GB), los codificadores/decodificadores (3,74 GB) y la caché de expertos ocupan VRAM.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del esqueleto y la caché de expertos, se requiere una GPU de datacenter (A100/H100) o una consumer de gama alta con VRAM suficiente; el modo host permite reducir el requisito de VRAM a costa de latencia.
- Cabe en consumer GPU: sí, en el modo `--expert-residency host`, siempre que la VRAM alcance para el esqueleto y la caché; el modelo concreto de GPU no está indicado.
- Opciones de despliegue: únicamente `ninfer-serve` de NInfer-all (rama `master`, desde el commit `72d1d8e04`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` y los bloques `gguf_*` con expertos latentes son específicos de NInfer-all.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-NVFP4-NInfer-v3 | 145B (MoE latente) | 32.768 (ejemplo) | `.ninfer` (NInfer v3) | edge0-community-model-license-1.0 | Hugging Face, requiere NInfer-all |
| Edge0/Edge0-145B-NVFP4 (base) | 145B (MoE latente) | no disponible | release original | edge0-community-model-license-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors/GGUF | no disponible | Hugging Face |
| WaveCut/Edge0-ngram-table-FP8-NInfer-v3 | tabla n-gram (no es un modelo) | n/a | `.ninfer` | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: las builds estándar de NInfer rechazan el fichero; solo funciona con NInfer-all desde el commit `72d1d8e04`. No es utilizable con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de un fichero externo: la tabla n-gram no está incluida y debe descargarse por separado; sin ella, el modelo no reproduce el comportamiento documentado.
- Licencia `other` (edge0-community-model-license-1.0): es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; las condiciones concretas no están disponibles en la información proporcionada.
- Idiomas soportados no documentados: aunque hereda el tokenizador de Qwen3.8-Flash-Next, no hay confirmación de la cobertura idiomática real del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; se aplican los riesgos habituales de los modelos generativos multimodales.
- Sesgos: no documentados.
- Contexto máximo nativo no confirmado: el ejemplo de servicio usa 32.768 tokens, pero no se especifica si es el límite de la arquitectura o una elección de configuración.
- Cuantización agresiva: los expertos enrutados están en NVFP4 y los del bloque MTP en Q2_0, lo que puede degradar la calidad frente al release original; no se han publicado evaluaciones de esta degradación.
- Artefacto de conversión, no modelo original: cualquier problema de calidad debe atribuirse al release base o a la cuantización, no a un entrenamiento propio de WaveCut.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia con torre de visión: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Contacto del autor (patrocinio): https://selit.ski/#contact
