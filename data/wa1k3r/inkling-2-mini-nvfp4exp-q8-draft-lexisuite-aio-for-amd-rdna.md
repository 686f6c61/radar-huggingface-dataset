# Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA

## Resumen

Inkling-2-Mini NVFP4exp Q8 draft con LexiSuite es una distribución empaquetada del modelo base thinkingmachines/Inkling-2-Mini (Thinking Machines Lab), preparada por el usuario Wa1k3r para su ejecución local sobre GPUs AMD RDNA mediante el motor de inferencia LexiEngine, escrito en Rust. El repositorio no contiene únicamente pesos cuantizados, sino una imagen de arranque completa (LexiOS) que incluye sistema operativo, kernel, motor de inferencia, panel de control y el propio modelo en formato GGUF, todo en una única imagen USB de 24,3 GB descomprimida.

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) y diseño "looped-transformer", con 26.706.544.272 parámetros totales según los safetensors del modelo original, y una ventana de contexto declarada de 524.288 tokens. La versión aquí publicada aplica cuantización de 8 bits (q8_0) con un esquema NVFP4 experimental, incorpora una cabeza de borrador (draft head) para decodificación especulativa y, en una de sus variantes, incluye la torre de visión para entrada de imágenes.

La relevancia de esta ficha es doble: por un lado documenta un modelo de contexto extremadamente largo (524k tokens) y arquitectura MoE; por otro, ilustra un patrón de despliegue poco habitual, orientado a hardware AMD Radeon mediante Vulkan en lugar de CUDA, con mediciones de rendimiento publicadas sobre una RX 7900 XTX de 24 GB. La licencia es propia (lexisuite-license), no Apache-2.0, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y diseño looped-transformer |
| Parámetros totales | 26.706.544.272 |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (524k); medición con prompt de 261.632 tokens en la versión 2922c5c |
| Tipos de cuantización | q8_0 (8 bits) con esquema NVFP4 experimental; caché KV de 4 bits y de 8 bits |
| Idiomas soportados | inglés (en) |
| Licencia | lexisuite-license (licencia propia, enlazada en el repositorio LexiSuite) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con un diseño denominado looped-transformer, según las etiquetas del repositorio. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el número de parámetros activos por token, dato relevante en un MoE y que la información disponible no cubre.

La innovación técnica destacable en esta distribución es la combinación de tres elementos: una cabeza de borrador (draft head) para decodificación especulativa, que eleva la generación de 50,1 a 64,9 tok/s según las mediciones del autor; un kernel de atención nuevo introducido en la versión 2922c5c, cuyo resultado no es idéntico bit a bit al de la versión anterior (mismo token superior en el 98,8% de 510 posiciones), con la posibilidad de revertir al kernel antiguo mediante la variable LEXI_INKLING_ATTN_FLASH=0; y un modo de paralelismo tensorial experimental que reparte los expertos entre varios rangos Vulkan, desactivado por defecto y más lento que un solo rango en una sola tarjeta.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado de text-generation.
- Razonamiento de múltiples pasos y modo de pensamiento (thinking), según las etiquetas del modelo base.
- Procesamiento de imágenes en la variante con torre de visión (Inkling-2-Mini-NVFP4exp-Q8-draft-vision.gguf), que añade 0,64 GB y se ejecuta en CPU, sin ocupar VRAM.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante cabeza de borrador integrada.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni capacidades de audio.
- Capacidad multilingüe limitada al inglés según el campo language del repositorio.

## Casos de uso

- Análisis de documentación técnica extensa: con 524k tokens de contexto, el modelo puede ingerir manuales completos, bases de código o expedientes y responder preguntas sobre ellos sin fragmentación por troceado.
- Asistente local en estación de trabajo AMD: el paquete all-in-one permite arrancar desde USB en una máquina con Radeon RX 7900 XTX y disponer de un asistente conversacional sin conexión ni dependencia de la nube.
- Evaluación de modelos de contexto largo en hardware de consumo: útil para investigadores que quieran medir comportamiento y latencia con prompts de más de 260k tokens en una GPU de 24 GB.
- Prototipado de pipelines de inferencia en Rust: LexiEngine sirve como referencia de integración de un motor propio con cuantización q8_0 y decodificación especulativa.
- Procesamiento de imágenes con descripción textual: la variante con torre de visión permite tareas de captioning o extracción de información de capturas y documentos escaneados, con la torre ejecutándose en CPU.
- Despliegue en entornos con Secure Boot: la imagen está firmada con certificado de desarrollo y el panel acepta su inscripción, lo que facilita pruebas en equipos con arranque seguro activado.
- Instalación en disco interno: desde la versión 2922c5c el panel permite instalar LexiOS en un disco interno desde la pestaña Storage, útil para convertir la estación en un equipo dedicado a inferencia.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Lectura de prompt | 1.525,7 tok/s | Prompt de 261.632 tokens, caché de 4 bits, versión 2922c5c |
| Lectura de prompt | 1.483,8 tok/s | Prompt de 261.632 tokens, caché de 8 bits, versión 2922c5c |
| Generación | 50,1 tok/s | Sin cabeza de borrador, versión 2922c5c |
| Generación | 64,9 tok/s | Con cabeza de borrador, versión 2922c5c |
| Generación | 43,7 tok/s | Segunda medición reportada, versión 2922c5c |
| Lectura de prompt (versión anterior) | 1.152,7 tok/s | Caché de 4 bits, versión 45f8ce5 |
| Lectura de prompt (versión anterior) | 1.140,4 tok/s | Caché de 8 bits, versión 45f8ce5 |

Todas las mediciones se realizaron sobre una Radeon RX 7900 XTX de 24 GB, con una ejecución por configuración, el 30 de noviembre de 2026. No se han publicado en la información disponible resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM estimada: el contexto de 524.288 tokens se declara alcanzable en 24 GB, según la insignia del repositorio; el archivo GGUF de texto ocupa 18,26 GB y el de visión 18,90 GB.
- GPU objetivo: AMD Radeon RDNA, con soporte Vulkan; la referencia medida es una RX 7900 XTX de 24 GB (RDNA3).
- No se documenta compatibilidad con GPUs NVIDIA ni CUDA en la información disponible.
- Almacenamiento: imagen all-in-one descomprimida de 24,3 GB, requiere stick USB de 32 GB o superior; la imagen sin modelo ocupa 4,2 GB.
- Despliegue: LexiEngine sobre LexiOS, arranque desde USB o instalación en disco interno; no se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas para esta distribución.
- Paralelismo tensorial entre varias GPUs: disponible como interruptor experimental, desactivado por defecto y no evaluado en máquinas con dos tarjetas rápidas.
- Latencia y throughput: ver tabla de benchmarks; 64,9 tok/s de generación con draft head en una RX 7900 XTX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta distribución) | 26,7 mil millones | 524.288 | lexisuite-license | AMD RDNA / Vulkan | Cuantización q8_0, draft head, visión opcional |
| Inkling-2-Mini (base) | 26,7 mil millones | 524.288 | Apache-2.0 | No especificado | Modelo original de Thinking Machines Lab |
| Otras alternativas de contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La única comparación fundamentada con los datos disponibles es frente al modelo base, del que esta distribución hereda arquitectura y contexto pero cambia licencia (de Apache-2.0 a lexisuite-license) y formato (de safetensors a GGUF cuantizado). No se han proporcionado datos de otros modelos de la misma categoría para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: lexisuite-license sustituye a la Apache-2.0 del modelo base; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni documentado.
- Estado de desarrollo: la versión 2922c5c se etiqueta como development y, según el autor, ninguna máquina física ha arrancado ni instalado esta versión; las nueve comprobaciones de arranque y la instalación se ejecutaron en una máquina virtual.
- El nuevo kernel de atención no es idéntico bit a bit al anterior (coincidencia del token superior en el 98,8% de 510 posiciones), lo que introduce variabilidad en las salidas respecto a versiones previas.
- Las mediciones de rendimiento son de una sola ejecución por configuración, sin repetición ni intervalos de confianza.
- El paralelismo tensorial es experimental, desactivado por defecto y más lento que un solo rango en una tarjeta.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la información proporcionada.
- Dependencia de hardware AMD RDNA con Vulkan; no hay soporte declarado para NVIDIA ni para ecosistemas CUDA.
- El tamaño del repositorio (131,4 GB) y de la imagen (24,3 GB descomprimida) exigen planificación de almacenamiento y ancho de banda considerables.
- La torre de visión se ejecuta en CPU, lo que puede añadir latencia en el procesamiento de imágenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite en Hugging Face: https://huggingface.co/Wa1k3r/LexiSuite
- Licencia LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite/blob/main/LICENSE
