# rubixhacker/caveling-2-mini-exl3-3.60bpw

## Resumen

Caveling-2-Mini EXL3 (3.60 bpw) es un checkpoint cuantizado en formato EXL3 del modelo Caveling 2 Mini, un modelo de lenguaje con arquitectura MoE con capas recurrentes ("looped MoE") desarrollado en el ecosistema de johnlockejrr. El checkpoint lo publica el usuario rubixhacker y está empaquetado para su uso con Loom, el runtime asociado al proyecto. El modelo base es `johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom`, lo que indica que la variante original incorpora capacidades de visión.

La relevancia de esta publicación es fundamentalmente técnica: se trata de un ejercicio de cuantización agresiva (3,60 bits por peso de media) sobre una arquitectura MoE de 48 capas con 128 expertos por capa y 24 bloques físicos visitados dos veces. El resultado es un repositorio de 12,4 GB en safetensors que empaqueta los pesos EXL3 (trellis QTIP más escalas Hadamard) junto con un manifiesto de metadatos por capa.

No obstante, la información pública es muy limitada: no hay model card funcional sobre capacidades, no se declaran benchmarks, licencia ni idiomas, y el repositorio no registra descargas ni interacciones. Esta ficha refleja exclusivamente lo que el autor documenta en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas recurrentes (48 capas, 24 bloques fisicos x 2 visitas, 128 expertos por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (QTIP trellis + Hadamard), media de 3,60 bpw; densa 5 bpw, expertos 3,5-4 bpw, LM head 6 bpw, embeddings/norms/routers en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EXL3 trellis + escalas Hadamard, zero-copy) |

## Arquitectura y entrenamiento

La arquitectura descrita es un transformer MoE con recurrencia de bloques: 48 capas organizadas en 24 bloques físicos que se visitan dos veces, con 128 expertos por capa. Esta configuración de "looped MoE" implica que los parámetros de los bloques se reutilizan en dos pasadas, lo que incrementa la profundidad efectiva sin duplicar el coste de memoria de los pesos. El modelo base incorpora además un proyector de visión según se deduce del nombre del repositorio de origen (`...-vision-loom`).

Sobre el entrenamiento no hay información pública: no se documentan tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. La model card se centra exclusivamente en el esquema de cuantización: las proyecciones densas de atención Q/K/V/O se cuantizan a 5 bpw, los expertos MoE de los bloques 0, 1, 22 y 23 a 4 bpw, los expertos de los bloques 2 a 21 a 3,5 bpw, y el LM head a 6 bpw, mientras que embeddings, normas, routers y convoluciones cortas permanecen sin cuantizar. El checkpoint incluye un manifiesto `exl3_manifest.json` con el ancho de bits y el stride por capa.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no está documentada explícitamente en la model card.
- Visión: el modelo base se denomina "vision-loom" e incluye un proyector de visión, por lo que se infiere soporte multimodal de imagen, si bien el checkpoint cuantizado no detalla su configuración.
- Razonamiento multi-paso: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Investigación en cuantización extrema: el checkpoint sirve para estudiar el impacto de EXL3 a 3,60 bpw sobre una arquitectura MoE recurrente, comparando la calidad frente al modelo base en BF16.
- Despliegue con el runtime Loom: el paquete está diseñado para ejecutarse con Loom, por lo que el caso natural es servir el modelo en ese entorno con el checkpoint zero-copy y el manifiesto de capas.
- Evaluación de trade-offs de bits por capa: la asignación diferenciada (5 bpw en atención, 3,5 bpw en expertos intermedios, 6 bpw en LM head) permite analizar qué componentes toleran mayor compresión.
- Experimentación con modelos de visión: al derivar de una variante con proyector visual, puede emplearse para probar pipelines de imagen-texto en un entorno de investigación.
- Reproducción de artefactos: el manifiesto `exl3_manifest.json` facilita auditorías de reproducibilidad del proceso de cuantización.
- Prototipado en hardware limitado: con 12,4 GB de pesos, el checkpoint es viable en GPUs de consumo para pruebas de inferencia, siempre que se use el runtime compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 12,4 GB en el repositorio; se necesita margen adicional para el contexto, el proyector de visión y las estructuras del runtime Loom, por lo que conviene reservar al menos 16-24 GB de VRAM.
- GPU recomendadas: no disponible en la model card; por tamaño, una RTX 4090 (24 GB) o A100/H100 son opciones razonables para pruebas.
- GPU de consumo: probablemente cabe en RTX 4090 y, con margen ajustado, en GPUs de 16 GB; no confirmado por el autor.
- Opciones de despliegue: runtime Loom (según la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caveling-2-Mini EXL3 3.60 bpw | no disponible | no disponible | EXL3 3,60 bpw | no disponible | Hugging Face (0 descargas) |
| johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom | no disponible | no disponible | BF16 (base) | no disponible | Hugging Face |
| rubixhacker/caveling-2-mini-exl3-loom | no disponible | no disponible | EXL3 (paquete Loom) | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- Sin benchmarks ni evaluación publicada: no hay evidencia de calidad tras la cuantización a 3,60 bpw.
- Cuantización agresiva: los expertos de los bloques 2 a 21 están a 3,5 bpw, lo que puede degradar tareas sensibles a precisión (matemáticas, código).
- Dependencia de runtime propietario: el formato EXL3 trellis + Hadamard requiere Loom; no hay soporte documentado en ecosistemas estándar.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado por el autor.
- Idiomas y sesgos: no documentados.
- Repositorio sin tracción: 0 descargas y 0 likes, sin señales de validación por la comunidad.
- Fecha de creación futura en los metadatos: el repositorio figura creado el 2026-12-07, lo que conviene verificar antes de usarlo en producción.

## Enlaces

- Checkpoint: https://huggingface.co/rubixhacker/caveling-2-mini-exl3-3.60bpw
- Paquete Loom: https://huggingface.co/rubixhacker/caveling-2-mini-exl3-loom
- Modelo base: https://huggingface.co/johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom
