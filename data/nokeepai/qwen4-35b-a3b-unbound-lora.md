# nokeepai/Qwen4-35B-A3B-Unbound-LoRA

## Resumen

Qwen4-35B-A3B-Unbound-LoRA es un adaptador LoRA publicado por nokeep labs (usuario `nokeepai`) que permite reconstruir los pesos BF16 de Qwen4-35B-A3B-Unbound v1.4 a partir de la versión BF16 de v1.3. El modelo base es una variante "abliterated" y sin censura (uncensored) de Qwen4-35B-A3B, un modelo de lenguaje de tipo mixture-of-experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del nombre del repositorio.

La relevancia de este repositorio es que no es un modelo completo, sino un delta de actualización de 110,17 MB en formato propietario `q4lora`: solo se aplica sobre la versión 1.3 exacta del modelo base y produce siete shards modificados (22,73 GB) con hashes verificables. La actualización 1.4 corrige principalmente la deriva de idioma en las respuestas, la estabilidad del tool calling y el comportamiento de razonamiento posterior a las etiquetas think. El repositorio ocupa 12,5 GB y se publica bajo licencia Apache 2.0, con un término adicional de atribución para uso hospedado.

Es importante señalar que este adaptador no es un modelo desplegable por sí mismo: requiere descargar los pesos de v1.3 y ejecutar el script de reconstrucción incluido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, según la nomenclatura del modelo (Qwen4-35B-A3B); detalles de la arquitectura del base no disponibles |
| Parámetros totales | 35.000 millones (derivado del nombre del modelo base) |
| Parámetros activos | 3.000 millones (derivado del sufijo A3B del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Adaptador en safetensors (FP32/BF16 durante la fusión); el modelo base dispone de variantes BF16, FP8, NVFP4, GGUF y MLX en 4, 6 y 8 bits |
| Idiomas soportados | Etiqueta "multilingual"; lista explícita de idiomas no disponible |
| Licencia | Apache 2.0 (con término de atribución adicional para uso hospedado; ver NOTICE) |
| Formato de pesos | Adaptador LoRA en safetensors (formato `q4lora`); los pesos reconstruidos son 33 shards safetensors en BF16 |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B de arquitectura mixture-of-experts, con 35.000 millones de parámetros y 3.000 millones activos por token. La variante Unbound aplica un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original, y la versión 1.4 se obtiene mediante una actualización LoRA (adaptador 14 de la serie, archivo `14_v1_4_dpo.safetensors`) aplicada sobre los pesos BF16 de v1.3. El nombre del archivo sugiere entrenamiento con DPO, aunque la model card no detalla el pipeline completo ni la composición del dataset.

La innovación técnica principal es el proceso de reconstrucción reproducible: el script `reconstruct_v1_4.py` suma el delta en FP32 y redondea a BF16 una sola vez, y verifica el adaptador, el índice de entrada y los 33 shards. El autor reporta que reprodujo los hashes de los 250 tensores modificados y de los 33 shards finales con PyTorch 2.14.0+cu132 y safetensors 0.8.0. No se indica número de tokens de entrenamiento ni detalles del dataset del modelo base en la información disponible.

## Capacidades

- Generación de texto en modo conversacional, con etiquetas think para razonamiento explícito y espacio de respuesta posterior a ellas.
- Soporte de tool calling y function calling, con mejoras de estabilidad reportadas en la versión 1.4 (Tool-Eval-Bench de 87,0% a 91,7% en tres ejecuciones emparejadas sobre el checkpoint BF16 de referencia).
- Codificación y escritura creativa, según las etiquetas del repositorio (`coding`, `creative-writing`).
- Capacidad multilingüe: la versión 1.4 reduce las respuestas en el idioma equivocado respecto a las versiones anteriores, según la model card; lista de idiomas no disponible.
- Sin mecanismos de rechazo (abliterated/uncensored): puede responder a solicitudes dañinas, según el propio aviso de seguridad del autor.
- Integración mediante adaptador LoRA en formato `q4lora` con script de reconstrucción reproducible.

## Casos de uso

- Actualización de despliegues existentes de Qwen4 Unbound v1.3: si ya se sirve el modelo base 1.3 en BF16, aplicar el adaptador de 110 MB evita descargar de nuevo el modelo completo y los shards no modificados se enlazan al directorio original.
- Auditoría de reproducibilidad de pesos: el kit incluye `SHA256SUMS_v1_4.txt`, `v1_4_hashes.json` y el script de reconstrucción, lo que permite verificar la integridad de cada tensor modificado en entornos regulados.
- Investigación sobre alineación y abliteration: el delta DPO entre 1.3 y 1.4 documenta cómo cambia el comportamiento del modelo tras un ajuste de preferencias, útil para estudios comparativos de técnicas de desactivación de rechazos.
- Pipelines de tool calling en producción: la mejora de Tool-Eval-Bench (87,0% a 91,7%) hace a la versión 1.4 más fiable en flujos de agentes con llamadas a funciones, siempre con moderación externa.
- Generación de texto creativo sin restricciones de plantilla de rechazo, para entornos controlados como escritura de ficción o simulaciones de personajes.
- Despliegue en múltiples plataformas gracias a los derivados publicados del modelo base (GGUF para llama.cpp, MLX para Apple Silicon, FP8/NVFP4 para GPUs modernas), eligiendo la cuantización según el presupuesto de memoria.
- Uso mediante API gestionada: el autor ofrece el modelo v1.4 a través de su propia API facturada por token, alternativa a fusionar y hospedar los pesos.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el checkpoint BF16 de referencia:

| Benchmark | Versión 1.3 | Versión 1.4 | Nota |
|---|---|---|---|
| Tool-Eval-Bench | 87,0% | 91,7% | Media de tres ejecuciones emparejadas |
| MMLU | 233 aciertos de 300 | 244 aciertos de 300 | Aciertos sobre un subconjunto de 300 preguntas |

El informe completo (`docs/BENCHMARKS.md`) separa los resultados sobre BF16 de las comprobaciones en runtime. No se han publicado otros resultados (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo completo en BF16: aproximadamente 70 GB de pesos más overhead de KV cache, por lo que requiere GPU de 80 GB (A100, H100) o distribución en varias GPUs. Cifra orientativa derivada de los 35.000 millones de parámetros; no consta en la model card.
- El adaptador LoRA por sí solo ocupa 110,17 MB, pero la reconstrucción requiere disponer de los 33 shards de v1.3 (unos 70 GB en BF16) y, con la opción `--copy`, aproximadamente 114 GB de espacio en disco.
- Despliegue en GPU de consumo: las variantes especializadas del modelo base (GGUF para llama.cpp, MLX 4/6/8 bits para Apple Silicon, FP8 y NVFP4 para GPUs compatibles) permiten inferencia en hardware consumer, aunque los requisitos exactos no están publicados. No se dispone de datos concretos para RTX 4090.
- Opciones de despliegue: vLLM o TGI con los pesos BF16 reconstruidos; llama.cpp con la variante GGUF; MLX en macOS con las variantes MLX; NVFP4 en hardware NVIDIA reciente.
- Latencia y throughput: no disponibles. La naturaleza MoE con 3.000 millones de parámetros activos sugiere un coste por token inferior al de un modelo denso de 35.000 millones, pero no hay mediciones publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 LoRA | 35B / 3B (por nomenclatura) | no disponible | Tool-Eval-Bench 91,7%, MMLU 244/300 | Apache 2.0 (con atribución para uso hospedado) | Hugging Face, API del autor |
| Qwen4-35B-A3B (original) | 35B / 3B (por nomenclatura) | no disponible | no disponible | Licencia del modelo base no disponible en esta ficha | Hugging Face |
| Qwen4-35B-A3B-Unbound v1.3 (modelo base de reconstrucción) | 35B / 3B (por nomenclatura) | no disponible | Tool-Eval-Bench 87,0%, MMLU 233/300 | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de modelos MoE similares | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de resultados comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona sobre el Qwen4 original: aplicar el delta directamente sobre el modelo de Qwen produce un modelo distinto, según advierte el autor. Es obligatorio partir de v1.3 BF16.
- Requisito de versión exacta: la reconstrucción está ligada a la revisión `488cdfe13bc814abd8f1594ec67c59c814f237d3` de v1.3 y verificada con PyTorch 2.14.0+cu132 y safetensors 0.8.0; otras combinaciones pueden no coincidir bit a bit.
- El modelo es uncensored y puede responder a solicitudes dañinas. El propio autor recomienda añadir moderación independiente y control de aprobación para acciones con efectos externos.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como en cualquier LLM de este tamaño, debe validarse la salida en aplicaciones críticas.
- Idiomas: aunque se etiqueta como multilingüe, la lista concreta de idiomas y su calidad por idioma no están disponibles; la versión 1.4 reduce la deriva de idioma respecto a 1.3, lo que implica que en 1.3 era un problema conocido.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0 con un término adicional de atribución para uso hospedado recogido en NOTICE; conviene revisarlo antes de ofrecer el modelo como servicio.
- Procedencia mixta: el modelo base es un derivado "abliterated" de un modelo de Qwen; el cumplimiento de la licencia upstream del modelo original debería verificarse antes de uso comercial.

## Enlaces

- Repositorio LoRA en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Modelo base (v1.4 completo): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variantes MLX (4, 6 y 8 bits): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Variantes Basalt y Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Revisión v1.3 de los adaptadores previos: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA/tree/v1.3
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Página del modelo en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- API gestionada del autor: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
- Comunidad: https://x.com/nokeepai · https://x.com/nikshepsvn · https://x.com/mad3man0 · https://discord.gg/DPyCnbFE6b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
