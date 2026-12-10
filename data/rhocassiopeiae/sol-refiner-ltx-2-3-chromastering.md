# RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering

## Resumen

SoL-Refiner LTX-2.3 Chromastering es una cuantización comunitaria de los pesos de NVIDIA SoL-Refiner LTX-2.3 One-Step, un modelo de refinamiento de vídeo (video-to-video) derivado a su vez de Lightricks LTX-2.3. Lo publica el usuario RhoCassiopeiae y no es una versión oficial ni de NVIDIA ni de Lightricks: se trata de pesos cuantizados a formatos GGUF (Q4_K, Q6_K y Q8_0) para reducir los requisitos de almacenamiento y de memoria de inferencia, además de variantes "video-only" en las que se han eliminado los tensores de audio.

El modelo resuelve la restauración y el refinamiento generativo de vídeo: recibe un vídeo de entrada y produce una versión mejorada en un solo paso (one-step), sin necesidad de un pipeline iterativo de difusión. Con 13.850.422.513 parámetros en el checkpoint original (safetensors), la cuantización reduce el peso en disco desde los 117,3 GB del repositorio completo hasta ficheros de entre 8,46 GB (Q4_K video-only) y 21,6 GB (Q8_0 completo).

Es relevante para quienes quieran ejecutar refinamiento de vídeo con IA en hardware más modesto o integrarlo en flujos de posproducción: las variantes video-only eliminan los tensores de audio y los componentes de atención cruzada audio-vídeo no utilizados, lo que reduce el tamaño del fichero, la VRAM de los pesos y la sobrecarga de carga del modelo. La licencia es la LTX-2 Community License Agreement, con restricciones de uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión audio-vídeo (base LTX-2.3), variante one-step; las versiones video-only eliminan los tensores de audio y la atención cruzada audio-vídeo |
| Parametros totales | 13.850.422.513 (checkpoint original en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (variantes completas y video-only) |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | ltx-2-community-license-agreement (LTX-2 Community License Agreement) |
| Formato de pesos | GGUF (repositorio original en safetensors) |
| Tamano del repo | 117,3 GB |
| Pipeline | video-to-video |
| Modelo base | Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Lightricks LTX-2.3, un transformer de difusión para generación y edición de vídeo con componentes de audio, sobre el que NVIDIA construye SoL-Refiner en su variante One-Step: un refinador que produce la salida en una sola etapa en lugar de un muestreo iterativo completo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La modificación comunitaria consiste en dos operaciones: cuantización de los parámetros a Q4_K, Q6_K y Q8_0, y creación de variantes video-only mediante la eliminación de los tensores específicos de audio y de los componentes de atención cruzada audio-vídeo que no se usan en refinamiento exclusivamente visual. Según el autor, eliminar esos tensores no introduce pérdida de cuantización adicional, aunque la equivalencia numérica con las versiones completas depende de la implementación de inferencia. El repositorio no incluye la implementación privada de cuantización ni su flujo de trabajo.

## Capacidades

- Refinamiento de vídeo video-to-video en un solo paso (one-step), orientado a restauración generativa y mejora de calidad.
- Variante completa con arquitectura audio-vídeo original, que conserva los pesos relacionados con audio.
- Variante video-only optimizada para flujos que no requieren generación ni procesamiento de audio.
- Cuantizaciones Q4_K, Q6_K y Q8_0 para ajustar el equilibrio entre tamaño, VRAM y fidelidad numérica.
- Integración prevista en aplicaciones de posproducción y análisis de calidad de vídeo (el autor cita Chromastering como ejemplo de uso).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual; no es un modelo de lenguaje.

## Casos de uso

- Restauración de material de archivo: el modelo recibe un vídeo degradado y devuelve una versión refinada en un solo paso, lo que encaja en flujos de digitalización y recuperación de fondos audiovisuales.
- Remasterización y mejora de calidad en posproducción: la variante video-only Q8_0 (14,3 GB) permite refinar planos sin cargar los pesos de audio, reduciendo VRAM y tiempo de carga.
- Upstream de pipelines de encoding: integrado antes de la codificación final, el refinador puede mejorar la calidad percibida antes de aplicar códecs; el autor lo vincula a su aplicación Chromastering, que combina refinamiento con análisis de calidad perceptual.
- Procesamiento en hardware de gama alta de consumo: con Q4_K video-only (8,46 GB) el modelo puede caber en GPUs con 12-16 GB de VRAM, lo que facilita pruebas locales y prototipado.
- Limpieza de vídeo generado: refinar salidas de otros modelos de generación de vídeo para reducir artefactos y mejorar coherencia temporal en una sola pasada.
- Evaluación comparativa de cuantizaciones: usar Q4_K, Q6_K y Q8_0 sobre el mismo clip para medir la degradación numérica introducida por cada nivel de cuantización antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los pesos: Q4_K completo 12,4 GB; Q6_K completo 17,2 GB; Q8_0 completo 21,6 GB; Q4_K video-only 8,46 GB; Q6_K video-only 11,5 GB; Q8_0 video-only 14,3 GB. A estas cifras hay que sumar la memoria de activaciones y del decodificador de vídeo, no cuantificada en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, las variantes video-only Q4_K y Q6_K son las únicas plausibles en GPUs de consumo con 12-16 GB; las versiones completas Q6_K y Q8_0 requieren GPUs de 24 GB o superiores (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: sí, con las variantes video-only Q4_K y Q6_K en tarjetas de 12-16 GB, siempre que la memoria de activaciones lo permita.
- Opciones de despliegue: el formato GGUF sugiere motores compatibles con GGUF; el autor advierte que las variantes video-only requieren un motor de inferencia capaz de cargar el conjunto reducido de tensores. No se detallan motores concretos (llama.cpp, ComfyUI, etc.) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoL-Refiner LTX-2.3 Chromastering (esta ficha) | 13,85 mil M | GGUF Q4_K/Q6_K/Q8_0 | Refinamiento vídeo one-step, cuantizado comunitario | LTX-2 Community License | Hugging Face (RhoCassiopeiae) |
| Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step | 13,85 mil M | safetensors | Refinamiento vídeo one-step, original NVIDIA | LTX-2 Community License | Hugging Face (oficial) |
| Lightricks/LTX-2.3 | no disponible | safetensors | Generación/edición de vídeo con audio | LTX-2 Community License | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización puede alterar la precisión numérica y la calidad de salida; el autor no publica métricas de degradación por nivel.
- Las variantes video-only requieren una implementación de inferencia que no dependa de los tensores de audio eliminados; no son intercambiables con los motores que esperan el checkpoint completo.
- La equivalencia numérica entre versiones completas y video-only depende de la implementación, según advierte el propio autor.
- Es una modificación comunitaria, no una versión oficial de NVIDIA ni de Lightricks; no hay garantía de soporte ni de mantenimiento.
- La licencia LTX-2 Community License Agreement impone restricciones de uso y redistribución que deben revisarse antes de cualquier despliegue comercial.
- No se documentan sesgos, tasas de alucinación visual ni comportamiento en dominios concretos; no hay información sobre idiomas porque no es un modelo de texto.
- El repositorio no incluye la implementación de cuantización ni su flujo de trabajo, lo que dificulta reproducir los pesos.
- El modelo tiene 0 likes y un histórico de actualizaciones reciente; conviene validar los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering
- Repositorio de pesos GGUF: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
- Modelo base (NVIDIA): https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto SoL-Refiner (NVIDIA): https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicación Chromastering: https://www.chromastering.app
