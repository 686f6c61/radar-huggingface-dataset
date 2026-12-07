# RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering

## Resumen

SoL-Refiner LTX-2.3 Chromastering es una cuantización comunitaria en formato GGUF del modelo NVIDIA SoL-Refiner LTX-2.3 One-Step, que a su vez deriva de Lightricks LTX-2.3. Se trata de un modelo de difusión transformer audio-vídeo orientado a tareas de video-to-video, concretamente al refinado y mejora de vídeo en un solo paso (one-step). El autor de esta distribución es el usuario RhoCassiopeiae, no NVIDIA ni Lightricks, y los pesos se ofrecen en cuantizaciones Q4_K, Q6_K y Q8_0, tanto en variante completa (audio+vídeo) como en variante solo vídeo con los tensores de audio eliminados.

El modelo cuenta con 13.850.422.513 parámetros según los datos de safetensors, y el repositorio ocupa 117,3 GB en total. La relevancia de esta ficha radica en que permite ejecutar un refiner de vídeo de gama alta en hardware más modesto gracias a la cuantización: la variante solo vídeo en Q4_K ocupa 8,46 GB, lo que la hace viable en GPUs de consumo con VRAM suficiente. La variante completa en Q8_0 alcanza 21,6 GB.

La licencia es la LTX-2 Community License Agreement, con posibles restricciones adicionales si el checkpoint incorpora pesos de Gemma 3 (en cuyo caso aplican también los Gemma Terms of Use). Es un modelo exclusivamente de vídeo (con audio opcional en la variante completa), no un modelo de lenguaje, por lo que sus capacidades se centran en la generación y refinado de fotogramas, no en texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión audio-vídeo (derivado de LTX-2.3), refinado one-step |
| Parámetros totales | 13.850.422.513 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (variantes completa y solo vídeo) |
| Idiomas soportados | no disponible (modelo de vídeo) |
| Licencia | LTX-2 Community License Agreement (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Tamaños de archivo por variante:

| Variante | Q4_K | Q6_K | Q8_0 |
|---|---:|---:|---:|
| Completa (audio+vídeo) | 12,4 GB | 17,2 GB | 21,6 GB |
| Solo vídeo | 8,46 GB | 11,5 GB | 14,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para vídeo (y audio en la variante completa) que implementa refinado en un solo paso, según indica el nombre One-Step del checkpoint original de NVIDIA. La arquitectura conserva los componentes de atención cruzada audio-vídeo en la variante completa; la variante solo vídeo elimina los tensores específicos de audio y los componentes de atención cruzada audio-vídeo no utilizados, reduciendo el tamaño y la VRAM necesaria sin introducir pérdida de cuantización adicional según el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF o DPO, ya que la model card de esta distribución comunitaria no los detalla. La modificación respecto al checkpoint original consiste únicamente en la cuantización a GGUF y la eliminación de tensores de audio en la variante solo vídeo; el autor indica que no distribuye la implementación privada de cuantización ni su flujo de trabajo.

## Capacidades

- Refinado de vídeo video-to-video en un solo paso: mejora de calidad visual sobre un vídeo de entrada.
- Procesamiento de vídeo con posible componente de audio en la variante completa (audio+vídeo).
- Variante solo vídeo optimizada para flujos que no requieren audio.
- No es un modelo de texto: no genera lenguaje, no soporta tool calling ni razonamiento multi-step en el sentido de los LLM.
- Capacidades multilingües: no aplicables (modelo de vídeo).
- Modos especiales: refinado one-step, sin cadena de pensamiento ni etiquetas think.

## Casos de uso

- Postproducción y masterización de vídeo: el modelo refina fotogramas de un vídeo existente para mejorar nitidez y calidad perceptual; la variante Q8_0 solo vídeo (14,3 GB) es adecuada para estaciones con GPU de 24 GB.
- Restauración de material de archivo: aplicar refinado one-step sobre vídeos antiguos o comprimidos para reducir artefactos, usando Q4_K solo vídeo (8,46 GB) en GPUs de consumo.
- Preprocesado en pipelines de codificación: integrar el refiner antes de la codificación final para mejorar la calidad objetiva (PSNR, SSIM, métricas perceptuales) en herramientas como Chromastering.
- Mejora de vídeo generado por IA: refinar la salida de modelos de text-to-video para eliminar inconsistencias temporales y ruido.
- Flujos de análisis de calidad: combinar el refinado con evaluación perceptual en aplicaciones de control de calidad de vídeo.
- Prototipado en investigación: usar las cuantizaciones Q4_K/Q6_K para experimentar con refiner de vídeo en hardware limitado antes de escalar a la variante completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante solo vídeo Q4_K (8,46 GB) requiere al menos ~10-12 GB de VRAM; Q6_K (11,5 GB) ~13-15 GB; Q8_0 (14,3 GB) ~16-18 GB. La variante completa Q8_0 (21,6 GB) requiere ~24 GB o más.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 solo vídeo o Q4_K completa; RTX 3090/4080 para Q6_K solo vídeo; A100/H100 para la variante completa en producción.
- Cabe en GPU de consumo: sí, las variantes solo vídeo Q4_K y Q6_K en GPUs de 12-16 GB; Q8_0 solo vídeo en GPUs de 24 GB.
- Opciones de despliegue: motores de inferencia compatibles con GGUF y con el conjunto reducido de tensores para la variante solo vídeo; el autor advierte que la variante solo vídeo requiere un motor que no dependa de los tensores de audio eliminados. No se especifican motores concretos en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| SoL-Refiner LTX-2.3 Chromastering (esta ficha) | 13,85 B | no aplica | LTX-2 Community | GGUF cuantizado, comunidad |
| NVIDIA SoL-Refiner LTX-2.3 One-Step (base) | 13,85 B | no aplica | LTX-2 Community | safetensors oficial |
| Lightricks LTX-2.3 | no disponible | no aplica | LTX-2 Community | oficial |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una modificación comunitaria, no una versión oficial de NVIDIA ni Lightricks; la calidad puede diferir del checkpoint original.
- La cuantización puede alterar la precisión numérica y la calidad de salida; la equivalencia numérica con la versión completa depende de la implementación de inferencia.
- La variante solo vídeo no puede generar ni procesar audio y requiere un motor de inferencia adaptado al conjunto reducido de tensores.
- Licencia LTX-2 Community License Agreement con restricciones de uso y redistribución; si el checkpoint incluye pesos de Gemma 3, aplican además los Gemma Terms of Use y la Prohibited Use Policy.
- Los redistribuidores deben conservar las atribuciones y avisos de licencia.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión; no apto para tareas de texto.
- No se dispone de información sobre sesgos, idiomas ni límites de contexto al ser un modelo de vídeo.

## Enlaces

- Hugging Face (esta distribución): https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering
- Modelo base NVIDIA SoL-Refiner: https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto NVIDIA SoL-Refiner: https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicación Chromastering: https://www.chromastering.app
