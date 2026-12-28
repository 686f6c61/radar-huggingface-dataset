# quant-mind/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite es un borrador (drafter) cuantizado en formato MXFP6 para el motor de inferencia Granite, derivado del checkpoint tlwu/NemoChonk-Nano-95B-A7B-DFlash2 y publicado por quant-mind. Su función es acelerar la decodificación especulativa de la pareja principal (`quant-mind/NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite`) cuando se limpia con `--drafter drafter.granite --spec 8` o parámetros equivalentes en el motor Granite.

Granite es un motor de inferencia diseñado para dos RTX 3090 en tensor paralelo. Un archivo `.granite` no es ni GGUF ni safetensors: solo Granite sabe leerlo, por lo que este repositorio de 0,7 GB no es un checkpoint autónomo. La relevancia práctica del artefacto es doble: comprime una de las proyecciones críticas a MXFP6 (error RMS relativo del 2,83 %), reduciendo el coste de memoria del drafter en consumidores con dos GPU de 24 GB, y lo ata a una versión concreta del motor (commit `876105ec` o superior), lo que obliga a controlar versiones en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con drafter especulativo (DFlash 2) sobre el modelo base NemoChonk-Nano-95B-A7B; atención y MLP proyectados a MXFP6 |
| Parametros totales | no disponible (borrador; el modelo base es de ~95B nominales, el drafter no detalla su tamaño) |
| Parametros activos | no disponible (el modelo base es A7B, ~7B activos por token; sin dato del drafter) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP6 en proyecciones de atención, MLP y selector; resto de tensores en los valores originales del checkpoint |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.granite` (propietario del motor Granite); no compatible con GGUF ni safetensors |
| Repo | quant-mind/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite |
| Tamaño del repositorio | 0,7 GB |
| Modelo base | tlwu/NemoChonk-Nano-95B-A7B-DFlash2 (revisión `9ab9d4aa`) |
| SHA-256 del archivo | `3400d59e51f39d40a4ea81da6822ccbd010481b6322d2dc9358177e293e811a4` |
| Libreria | granite |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificación especulativa DFlash 2 asociado al modelo NemoChonk-Nano-95B-A7B (arquitectura base MoE presumiblemente por el sufijo A7B, aunque el autor no publica la configuración). El autor cuantiza una sola vez las proyecciones de atención, MLP y selector a MXFP6, con un error RMS relativo declarado del 2,83 %; el resto de tensores conserva los valores del checkpoint original `tlwu/NemoChonk-Nano-95B-A7B-DFlash2` en su revisión `9ab9d4aa`. No se han publicado detalles sobre el dataset de entrenamiento, número de tokens, composición ni uso de RLHF/DPO.

La innovación destacable es la combinación de decodificación especulativa (speculativa DFlash 2) con cuantización MXFP6 en el drafter, empaquetada en el formato `.granite` para el motor Granite sobre dos RTX 3090 en tensor paralelo. La decodificación especulativa sola es una técnica conocida; lo relevante aquí es la restricción del formato: el drafter no se puede usar fuera de Granite, ni cargarse en llama.cpp, vLLM u Ollama. Para su uso requiere el motor en el commit `876105ec` o posterior, y depende del pack principal para el token embedding y la cabeza de salida, por lo que no funciona de forma aislada.

## Capacidades

- Decodificación especulativa para acelerar la generación de texto del pack Granite al que acompaña.
- Uso en modo borrador (drafter): propone tokens que el modelo principal valida, sin generar salida final por sí mismo.
- Opera en formato `.granite` y solo con el motor Granite sobre dos RTX 3090 en tensor paralelo.
- Depende del token embedding y la cabeza de salida del pack principal (no self-contained).
- Capacidades multilingües: no disponibles.
- Tool calling, agentes, razonamiento multietapa, visión o audio: no disponibles como capacidades propias del drafter; heredadas, en su caso, del pack principal.

## Casos de uso

- Aceleración de inferencia con el pack principal: ejecutar Granite con `--drafter drafter.granite --spec 8` sobre el pack `quant-mind/NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite` para reducir la latencia por token en despliegues con dos RTX 3090.
- Servicio de chat en local con dos GPU de 24 GB: asignar el pack principal a la VRAM disponible y usar el drafter MXFP6 (0,7 GB) para amortizar la memoria con una propuesta de tokens reducida, manteniendo el flujo de atención al cliente o asistencia en un entorno sin cloud.
- Validación de pipelines de cuantización: comparar la calidad del borrador con y sin MXFP6 (error RMS relativo del 2,83 %) para decidir si la ganancia en memoria compensa la pérdida de aceptación de tokens.
- Reproducibilidad en investigación: fijar el SHA-256 `3400d59e...` y el commit del motor `876105ec` para reproducir experimentos de decodificación especulativa con la pareja DFlash 2.
- Integración en CI de despliegue: comprobar que el motor Granite instalado es ≥ `876105ec` y que el SHA-256 del `.granite` coincide antes de desplegar, evitando mezclar versiones de drafter y pack.
- Evaluación de licencias en producto: revisar la `mistral-5-ecosystem-open-weight-license` (no la licencia de Mistral estándar) antes de distribuir cualquier salida generada por la pareja, dado que la licencia etiquetada como "other" es restrictiva y exige revisión legal.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible."

## Requisitos de hardware

- VRAM estimada para el drafter: 0,7 GB de repositorio; al cargar en el motor Granite, el consumo exacto no está publicado.
- Requisito global del sistema: Granite está diseñado para dos RTX 3090 (24 GB cada una) en tensor paralelo; el pack principal `NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite` ocupa la mayor parte de esa VRAM.
- GPU recomendadas: dos RTX 3090; otras configuraciones no están documentadas por el autor.
- Cabe en consumer GPU: sí, en el sentido de que el motor está pensado para dos RTX 3090; no está documentado en una sola GPU consumer.
- Opciones de despliegue: únicamente el motor Granite en el commit `876105ec` o posterior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de aceptación de tokens ni de aceleración.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño repo | Motor | Licencia | Notas |
|---|---|---|---|---|---|
| quant-mind/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite (este) | `.granite` | 0,7 GB | Granite ≥ `876105ec` | mistral-5-ecosystem-open-weight-license | Drafter MXFP6 para el pack GSQ-IQ3_S |
| quant-mind/NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite | `.granite` | no disponible | Granite ≥ `876105ec` | no disponible | Pack principal; aporta embedding y cabeza de salida |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | safetensors (checkpoint) | no disponible | requiere conversión | no disponible | Checkpoint base de este drafter (revisión `9ab9d4aa`) |
| DFlash 2 de referencia (tlwu) | no disponible | no disponible | no disponible | no disponible | No hay datos públicos de benchmarks de aceptación |

No hay datos de rendimiento publicados para comparar la tasa de aceptación de tokens frente a drafters alternativos, como por ejemplo el draft de speculative decoding de otros motores.

## Limitaciones y advertencias

- El artefacto no es autónomo: depende del token embedding y de la cabeza de salida del pack principal; ejecutarlo solo no produce texto.
- El formato `.granite` es propietario del motor Granite; no es portable a llama.cpp, vLLM, Ollama ni TGI.
- Requiere Granite en el commit `876105ec` o posterior; versiones anteriores no lo cargan.
- La cuantización MXFP6 introduce un error RMS relativo del 2,83 % en atención, MLP y selector; la tasa de aceptación de tokens especulativos puede degradarse frente al checkpoint original, y el autor no publica mediciones.
- Licencia "other" con nombre `mistral-5-ecosystem-open-weight-license`: no es la licencia open weight estándar de Mistral; requiere revisión legal antes de uso comercial o redistribución.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitudes de contexto; esos riesgos quedan delegados al pack principal y a su model card.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta; no hay evidencia comunitaria de funcionamiento ni de la integración con el commit indicado.
- El agua y la fecha de creación (2026-12-28) indican un artefacto recién publicado; conviene verificar el SHA-256 y probar la pareja antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite
- Pack principal: https://huggingface.co/quant-mind/NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite
- Modelo base: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Motor Granite: https://github.com/quantforge-br/granite
- Licencia: LICENSE.md dentro del repositorio del drafter (no se proporciona URL directa)
