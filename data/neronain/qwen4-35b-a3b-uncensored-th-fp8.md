# neronain/Qwen4-35B-A3B-Uncensored-TH-FP8

## Resumen

El modelo identificado como `neronain/Qwen4-35B-A3B-Uncensored-TH-FP8` es un checkpoint publicado en Hugging Face por el usuario neronain. Por la nomenclatura del identificador, se trataría de una variante del supuesto modelo Qwen4 con 35 mil millones de parámetros totales y 3 mil millones de parámetros activos (patrón MoE, "A3B"), afinada para eliminar restricciones de alineamiento ("Uncensored"), con un supuesto ajuste adicional "TH" y cuantizada en FP8.

La información disponible es extremadamente escasa. La model card publicada se limita a una línea de metadatos con la licencia Apache 2.0, sin descripción, sin datos de entrenamiento, sin especificaciones técnicas ni resultados de evaluación. El repositorio registra cero descargas y cero "likes" en el momento de la consulta, y no consta pipeline declarado ni idiomas soportados.

Por tanto, esta ficha se redacta con carácter de advertencia: no es posible verificar ninguna de las características técnicas que sugiere el nombre del modelo, y buena parte de los apartados se marcan como "no disponible". Cualquier uso en producción debería ir precedido de una validación directa del checkpoint y de la procedencia del supuesto modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere MoE, sin confirmar) |
| Parámetros totales | no disponible (el identificador sugiere 35B) |
| Parámetros activos | no disponible (el identificador sugiere 3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el identificador sugiere FP8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el sufijo FP8 sugiere pesos en punto flotante de 8 bits, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El identificador del repositorio apunta a un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, pero no hay confirmación documental ni detalles sobre el número de expertos, el mecanismo de enrutamiento, la atención utilizada o la longitud de contexto nativa.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento, ni sobre el procedimiento de "uncensoring" aplicado. El sufijo "TH" no está definido en la información disponible. No es posible verificar si el modelo base existe realmente ni qué relación guarda con la familia Qwen.

## Capacidades

- No se han documentado capacidades en la model card.
- Por la nomenclatura, cabría esperar generación de texto, razonamiento y código, pero no está confirmado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión o audio: no disponible.

## Casos de uso

No es posible recomendar casos de uso concretos sin documentación técnica verificable. A modo orientativo, y solo si un despliegue de prueba confirma las capacidades sugeridas por el identificador:

- Experimentación en investigación sobre modelos sin alineamiento: útil únicamente en entornos controlados y con revisión humana de las salidas.
- Evaluación comparativa de técnicas de "uncensoring": como referencia para estudiar cómo cambia el comportamiento respecto al modelo base, si este se identifica.
- Pruebas de inferencia en FP8: para medir throughput y calidad en hardware con soporte de punto flotante de 8 bits, siempre que se valide la integridad de los pesos.
- Generación de texto en pipelines internos no críticos: solo tras una evaluación de calidad y seguridad propia.
- Fine-tuning posterior sobre dominios específicos: si el checkpoint carga correctamente y la licencia Apache 2.0 se confirma para el modelo base subyacente.
- Docencia sobre riesgos de modelos sin alineamiento: como caso de estudio de publicaciones sin documentación.

En ningún caso se recomienda su uso en atención al cliente, producción con usuarios finales o aplicaciones reguladas sin una auditoría previa completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Si se confirman 35B parámetros en FP8, el peso de los pesos rondaría los 35 GB, a los que habría que sumar caché KV y overhead del runtime.
- GPU recomendadas: no disponible. Para un modelo de ese tamaño en FP8 serían necesarias GPU con soporte nativo de FP8 (por ejemplo, H100 o L40S); no confirmado.
- Cabe en GPU de consumo: no disponible. Un modelo de 35B en FP8 no cabría en GPUs de 24 GB sin cuantización adicional u offloading.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables verificables, dado que no se ha confirmado la existencia ni las características del modelo base.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card no aporta especificaciones, datos de entrenamiento ni evaluación.
- Procedencia no verificada: no se confirma que el modelo base exista ni que el checkpoint corresponda a la arquitectura que sugiere el nombre.
- Riesgo elevado de comportamiento inseguro: la etiqueta "Uncensored" indica ausencia deliberada de alineamiento, lo que aumenta la probabilidad de contenido dañino, sesgado o inexacto.
- Riesgo de alucinación: no evaluado; sin benchmarks no puede acotarse.
- Licencia: se declara Apache 2.0, pero la licencia del modelo base subyacente no está confirmada; conviene verificar antes de un uso comercial.
- Idiomas y contexto: sin datos; no debe asumirse soporte multilingüe ni ventanas largas.
- Repositorio sin tracción: cero descargas y cero "likes" en la fecha de consulta, lo que dificulta la validación por la comunidad.
- Integridad de pesos: no verificada; recomendable comprobar hashes y cargar el modelo en un entorno aislado antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/neronain/Qwen4-35B-A3B-Uncensored-TH-FP8
