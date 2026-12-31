# tensorwire/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-nvfp4

## Resumen

Nemotron-3.5-Super-VL-120B-A12B en formato NVFP4 es un modelo multimodal de tipo imagen-texto desarrollado originalmente por NVIDIA. Esta ficha concreta corresponde a una redistribución realizada por el usuario tensorwire, que ha reorganizado los pesos en el layout de ficheros propio del motor Tensorwire sin recuantizar los pesos de NVIDIA. El modelo resuelve tareas de razonamiento visual y generación de texto condicionada por imagen, con arquitectura híbrida Nemotron-H orientada a visión (tag `nemotron_h_omni`).

La relevancia de esta variante es de infraestructura: los ficheros `.safetensors` pueden abrirse con cualquier lector safetensors, pero transformers y vLLM no pueden cargar este layout como modelo, por lo que solo es utilizable con el motor Tensorwire. El repositorio ocupa 77,5 GB e incluye 88 capas separadas en ficheros individuales, una torre de visión (`vision.safetensors`), un `skeleton.safetensors` con embedding y cabeza de salida, y un directorio `mtp-draft-head/` con capas de borrador MTP para decodificación especulativa.

La nomenclatura (120B totales, A12B activos) indica arquitectura de mezcla de expertos (MoE), aunque el engordado de parámetros figura como "no verificado" en la información disponible y no debe inferirse de él el tamaño real de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H omni (híbrida, con capas Mamba y atención; MoE según nomenclatura A12B) |
| Parametros totales | 120B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 12B (según nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, grupos de 16 pesos con escala FP8 E4M3 y escala FP32 por matriz), FP8 (E4M3), FP16, FP32, entero pequeño |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors en layout Tensorwire (88 ficheros de capa `L00000.safetensors` a `L00087.safetensors`, `skeleton.safetensors`, `vision.safetensors`, `mtp-draft-head/`) |

Distribución de tipos almacenados en el repositorio:

| Tipo almacenado | Tensores | GB |
|---|---|---|
| NVFP4 | 246 | 65,00 |
| NVFP4 y FP8, más un tensor entero pequeño | 197 | 6,76 |
| F32 | 635 | 3,38 |
| F16 | 266 | 3,15 |

Tamaño total del conjunto: 79,11 GB según la model card; 77,5 GB según el tamaño del repositorio en Hugging Face.

## Arquitectura y entrenamiento

La arquitectura es una variante multimodal `nemotron_h_omni` de la familia Nemotron-3.5. La distribución de tipos de Cuantización revela componentes concretos: los expertos (incluido el experto compartido de cada capa) están en NVFP4; las matrices de atención, las matrices grandes de las capas Mamba y la cabeza de salida están en FP8; el router, las dos matrices latentes, el embedding, la normalización previa a cada capa y las matrices BF16 de las capas de borrador están en FP16; los tensores pequeños de las capas Mamba y la torre de visión están en FP32. Existen 88 capas y un módulo `mtp-draft-head/` con embedding y cabeza de salida propios, destinado a proponer tokens en decodificación especulativa.

Los datos de entrenamiento (tokens, composición del dataset, RLHF o DPO) no están disponibles en la información proporcionada. Tampoco hay datos sobre innovaciones de entrenamiento o de ajuste. La redistribución de tensorwire no recuantizó los pesos: combinó los códigos y escalas NVFP4 de todos los expertos de cada capa en un único tensor, eliminó `input_scale`, `k_scale` y `v_scale`, truncó a FP16 valores BF16 de las capas de borrador y también el sesgo del router (`e_score_correction_bias`), y eliminó el prefijo `language_model.` de los nombres de tensor.

## Capacidades

- Generación de texto multimodal imagen-texto (`image-text-to-text` según pipeline tag).
- Razonamiento visual: comprensión de imágenes combinada con generación de texto.
- Conversación multi-turno (`conversational`).
- Decodificación especulativa mediante cabezas MTP incluidas en el repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio o pensamiento explícito ("thinking mode"): no disponible.

## Casos de uso

- Evaluación de inferencia NVFP4 en el motor Tensorwire: cargar los 88 ficheros de capa, `skeleton.safetensors` y `vision.safetensors` para medir el rendimiento real de una cuantización a 4 bits con escalas FP8 por grupo de 16 pesos.
- Pruebas de decodificación especulativa: usar `mtp-draft-head/` para cuantificar la aceleración frente a decodificación autoregresiva estándar en tareas imagen-texto.
- Investigación de arquitecturas híbridas Mamba-atención con MoE: analizar el reparto de precisión entre capas (Mamba grandes en FP8, expertos en NVFP4, router en FP16) para entender compromisos de calidad y memoria.
- Prototipado de comprensión de documentos con imagen: descripción de capturas de pantalla o páginas escaneadas en entornos donde el motor Tensorwire ya esté desplegado.
- Integración de referencia para verificar integridad de modelos: el repositorio incluye `MANIFEST.md5` y `chain-freeze.json`, útiles para pipelines de validación de artefactos antes de desplegar.
- Base de comparación experimental: comparar respuestas contra el repositorio original de NVIDIA para medir el impacto del truncado a FP16 de los tensores de borrador y del sesgo del router.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte expresamente de que las puntuaciones del modelo original pertenecen a esos pesos y a ese software, no a esta redistribución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El conjunto de pesos ocupa 77,5 GB en el repositorio (79,11 GB según la model card), lo que da un suelo absoluto de memoria para los pesos; la memoria adicional para caché KV, activaciones y la torre de visión no está documentada.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible. El tamaño de los pesos supera ampliamente la VRAM de las GPU de consumo habituales (24 GB en RTX 4090), aunque el reparto exacto por capa no está documentado.
- Opciones de despliegue: exclusivamente el motor Tensorwire. Los `.safetensors` son legibles por cualquier lector safetensors, pero transformers y vLLM no pueden cargar este layout. Para esas herramientas hay que usar el repositorio original de NVIDIA. El formato NVFP4 requiere además hardware con soporte para FP4 nativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-nvfp4 | 120B (A12B, sin verificar) | no disponible | NVFP4, FP8, FP16, FP32 | OpenMDW-1.1 | en Hugging Face, solo motor Tensorwire |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 | 120B (A12B, sin verificar) | no disponible | NVFP4 (original de NVIDIA) | OpenMDW-1.1 | en Hugging Face, transformers y vLLM |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B | 120B (A12B, sin verificar) | no disponible | no disponible | OpenMDW-1.1 | en Hugging Face |

Las únicas alternativas identificables en la información proporcionada son el modelo original de NVIDIA y su cuantización NVFP4 oficial; no hay datos de rendimiento para comparar.

## Limitaciones y advertencias

- Requiere el motor Tensorwire: transformers y vLLM no pueden cargar este layout como modelo. No es un fichero GGUF para llama.cpp.
- Los valores FP16 no son siempre idénticos a los originales, porque se truncaron desde BF16; las respuestas pueden diferir del modelo de NVIDIA.
- El sesgo del router (`e_score_correction_bias`) se truncó de FP32 a FP16, lo que altera ligeramente su valor y puede cambiar la selección de expertos en casos límite.
- Se eliminaron `input_scale`, `k_scale` y `v_scale` (escalas de entrada y de caché de atención), no utilizadas por el motor Tensorwire; cualquier herramienta que las espere no las encontrará.
- Faltan `preprocessor_config.json` y `processor_config.json` del autor original; el motor Tensorwire aplica su propia configuración de imagen, que debe corresponder a la del original.
- Las puntuaciones de benchmarks del repositorio original no son aplicables a esta redistribución.
- Este trabajo es de Tensorwire y NVIDIA no lo ha revisado.
- Licencia OpenMDW-1.1: el repositorio declara la licencia pero no incluye fichero `LICENSE`; el fichero `LICENSE` presente es el texto de la licencia de su proyecto. Revisar los términos de uso comercial antes de producción.
- Sin datos disponibles sobre sesgos, idiomas soportados, riesgos de alucinación específicos ni longitud de contexto.
- El recuento de parámetros del nombre (120B totales, 12B activos) está sin verificar; no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/tensorwire/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-nvfp4
- Modelo base (cuantización NVFP4 de NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Revisión del origen citada en la model card: `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4` en la revisión `da5b2650a835292c678994a1fa3fb653250fb508`
- Repositorio del motor Tensorwire: no disponible
