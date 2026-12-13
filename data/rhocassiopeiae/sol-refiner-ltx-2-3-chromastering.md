# RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering

## Resumen

SoL-Refiner LTX-2.3 Chromastering es una cuantización comunitaria en formato GGUF del modelo NVIDIA SoL-Refiner LTX-2.3 One-Step, que a su vez deriva de Lightricks LTX-2.3. Se trata de un modelo de video a video (video-to-video) especializado en refinamiento y restauración de vídeo: recibe un vídeo de entrada y produce una versión mejorada del mismo en un solo paso de inferencia. El autor de esta ficha, RhoCassiopeiae, publica dos variantes: una completa que conserva la arquitectura transformer audio-vídeo original y otra solo vídeo que elimina los tensores de audio para reducir tamaño y VRAM.

El modelo resuelve el problema del refinamiento generativo de vídeo con requisitos de memoria prohibitivos para el hardware de consumo. Con 19.714.944.369 parámetros en safetensors y un repositorio de 207 GB en precisión original, la cuantización a Q4_K, Q6_K y Q8_0 permite ejecutarlo en GPUs de consumo, algo inviable con los pesos sin cuantizar.

Es relevante ahora porque combina la técnica one-step (una sola pasada de difusión, sin muestreo iterativo) con cuantización GGUF y una variante optimizada para flujos de solo vídeo. La licencia es la LTX-2 Community License Agreement, con restricciones de uso y redistribución que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión audio-vídeo (derivado de LTX-2.3), one-step |
| Parámetros totales | 19.714.944.369 (safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (en variantes completa y solo vídeo) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (ltx-2-community-license-agreement) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para generación y refinamiento de vídeo, con componentes de atención cruzada audio-vídeo en la variante completa. La versión One-Step de NVIDIA reduce el proceso de difusión a un único paso de inferencia, lo que elimina la necesidad de muestreo iterativo y reduce drásticamente la latencia frente a modelos de difusión convencionales. La arquitectura incluye tensores específicos de audio que, en la variante solo vídeo de esta ficha, se han eliminado junto con los componentes de atención cruzada audio-vídeo no utilizados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica únicamente que los pesos han sido cuantizados y que se han creado variantes solo vídeo mediante la eliminación de tensores de audio, sin detallar el pipeline de cuantización (el autor declara que no redistribuye la implementación privada de cuantización). La eliminación de tensores de audio no introduce pérdida de cuantización adicional según el autor, aunque la equivalencia numérica con las versiones completas depende de la implementación de inferencia.

## Capacidades

- Refinamiento de vídeo video-to-video en un solo paso de inferencia (one-step).
- Restauración generativa de vídeo: mejora de calidad, reducción de artefactos y reconstrucción de detalle.
- Procesamiento de vídeo con arquitectura transformer de difusión derivada de LTX-2.3.
- Variante completa con soporte de componentes audio-vídeo (atención cruzada audio-vídeo).
- Variante solo vídeo optimizada para flujos que no requieren audio.
- Cuantización GGUF para inferencia con menor huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni multilingüismo de texto; el modelo es específicamente de vídeo.

## Casos de uso

- Restauración de metraje antiguo o degradado: el modelo recibe un vídeo con ruido, compresión o baja resolución y genera una versión refinada en un solo paso, adecuado para archivos y digitalizaciones.
- Remasterización de contenido audiovisual: integrado en flujos de posproducción, permite mejorar la calidad perceptual del vídeo antes de la codificación final con códecs avanzados.
- Limpieza de vídeo comprimido: útil para reducir artefactos de bloque y banding en material con bitrate bajo, como el que se distribuye en plataformas de streaming.
- Preprocesado para pipelines de análisis de calidad: la aplicación Chromastering lo integra junto a evaluación perceptual de calidad y visualización HDR nativa, de modo que el refinamiento alimenta métricas posteriores.
- Refinamiento por lotes en estaciones de trabajo con GPU de consumo: las variantes Q4_K solo vídeo (9,16 GB) caben en GPUs consumer de gama alta, lo que permite procesar colas de vídeo sin infraestructura de centro de datos.
- Restauración de vídeo de vigilancia o domótica: la variante solo vídeo reduce la VRAM y el tiempo de carga, adecuada para procesar grabaciones con recursos limitados.
- Investigación en restauración generativa de vídeo: sirve como punto de partida cuantizado para experimentar con refinamiento one-step sin necesidad de los 207 GB del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante. Q4_K solo vídeo (9,16 GB de pesos) requiere aproximadamente 10-12 GB de VRAM para pesos más activaciones; Q6_K solo vídeo (12,5 GB) en torno a 14-16 GB; Q8_0 solo vídeo (15,6 GB) en torno a 17-20 GB. Las variantes completas con audio elevan el requisito: Q4_K 12,8 GB, Q6_K 17,5 GB y Q8_0 22,0 GB de pesos.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 solo vídeo o Q6_K completo; RTX 4080/4070 Ti Super (16 GB) para Q6_K solo vídeo; RTX 4060 Ti 16 GB o RTX 4070 (12 GB) para Q4_K solo vídeo. Para las variantes completas de mayor cuantización se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, las variantes solo vídeo en Q4_K y Q6_K, y la completa Q4_K en GPUs de 16 GB o más.
- Opciones de despliegue: el formato GGUF es compatible con motores de inferencia que soporten este formato; la variante solo vídeo requiere un motor capaz de cargar el conjunto reducido de tensores. No se especifican motores concretos (llama.cpp, vLLM, etc.) en la información disponible.
- Latencia y throughput: no disponibles. Al ser one-step, la latencia debería ser sustancialmente menor que la de modelos de difusión multi-paso, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoL-Refiner LTX-2.3 Chromastering (esta ficha) | 19,7 B | no disponible | GGUF Q4_K/Q6_K/Q8_0 | LTX-2 Community License | Hugging Face, 7.018 descargas |
| NVIDIA SoL-Refiner LTX-2.3 One-Step (base) | 19,7 B | no disponible | safetensors | LTX-2 Community License | Hugging Face (Efficient-Large-Model) |
| Lightricks LTX-2.3 | no disponible | no disponible | no disponible | LTX-2 Community License | Hugging Face (Lightricks) |

La comparación con alternativas de la misma categoría (restauración de vídeo generativa) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una modificación comunitaria, no una versión oficial de NVIDIA ni de Lightricks; no hay garantía de soporte ni de equivalencia numérica con el modelo base.
- La cuantización puede alterar la precisión numérica y la calidad de salida; Q4_K introduce más pérdida que Q8_0.
- La variante solo vídeo requiere un motor de inferencia que no dependa de los tensores de audio eliminados; no puede usarse para generación de audio.
- Licencia LTX-2 Community License Agreement con restricciones de uso y redistribución; es imprescindible revisar el texto completo antes de un uso comercial.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones de idioma; al ser un modelo de vídeo, los riesgos se refieren a artefactos y distorsiones en el resultado generado.
- El repositorio ocupa 207 GB; conviene descargar solo la variante y cuantización necesarias.
- No se dispone de información sobre el pipeline de cuantización ni sobre los datos de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering
- Repositorio GGUF del autor: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
- Modelo base NVIDIA SoL-Refiner LTX-2.3 One-Step: https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto NVIDIA SoL-Refiner: https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicación Chromastering: https://www.chromastering.app
