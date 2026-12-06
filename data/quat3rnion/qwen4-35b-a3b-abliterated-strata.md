# Quat3rnion/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es un repositorio reservado por el usuario Quat3rnion para alojar checkpoints en formato nativo `.strata`, derivados del modelo Qwen4-35B-A3B de Qwen (Alibaba) tras un proceso de edición de pesos BF16 denominado "abliteration" que elimina los mecanismos de rechazo del modelo original. El repositorio no contiene pesos en el momento de redactar esta ficha: la model card indica explícitamente que el primer paquete previsto, denominado Balanced text pack, se publicará una vez superadas las pruebas estructurales y de runtime nativo.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B del identificador, y licencia Apache 2.0. La relevancia de esta ficha es limitada por ahora: se trata de un artefacto en preparación, sin pesos descargables, sin benchmarks publicados y sin pipeline declarado, por lo que cualquier evaluación práctica debe remitirse al modelo BF16 intermedio o al checkpoint original de Qwen.

La cadena de derivación es relevante para entender el artefacto: Qwen/Qwen4-35B-A3B (original) → Quat3rnion/Qwen4-35B-A3B-BF16-abliterated (edición BF16 con la herramienta Model Brewery) → este repositorio (conversión a formato Strata). No se trata de un merge ni de una cuantización directa de los pesos originales, según aclara el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), según tags del repositorio |
| Parámetros totales | 35B (35.000 millones, según identificador) |
| Parámetros activos | 3B (3.000 millones, según identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato nativo `.strata`; GGUF en repositorio separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (nativo); GGUF en repositorio aparte; BF16 en el modelo intermedio |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con capas de mezcla de expertos (MoE), con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la convención de nombres del identificador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original de Qwen incorporó RLHF, DPO u otras técnicas de alineamiento, ya que la model card de este repositorio no lo detalla.

La innovación técnica de este artefacto concreto es el proceso de abliteration aplicado sobre los pesos BF16 mediante la herramienta Model Brewery, que modifica direcciones de activación asociadas a rechazos en el modelo original. Posteriormente, los pesos editados se convierten al formato nativo `.strata`, cuyo runtime no está descrito en la información disponible. El autor indica que la edición no es un merge ni una cuantización directa del checkpoint de Qwen.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan capacidades específicas en este repositorio.
- Modo "abliterated": los mecanismos de rechazo del modelo original han sido editados, lo que previsiblemente reduce las negativas a generar contenido que el modelo base rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Estado de publicación: sin pesos disponibles; el primer paquete previsto es el Balanced text pack.

## Casos de uso

- Investigación sobre abliteration: el repositorio permite estudiar cómo la edición de direcciones de activación afecta al comportamiento del modelo, comparando el checkpoint Strata con el BF16 intermedio y con el original de Qwen.
- Evaluación de formatos de pesos alternativos: sirve para probar el runtime nativo `.strata` frente a GGUF o safetensors en términos de latencia y fidelidad numérica, una vez publicados los pesos.
- Experimentación con modelos MoE de 35B/3B activos: el tamaño permite explorar el equilibrio entre capacidad total y coste de inferencia por token en entornos de investigación con recursos limitados.
- Reproducción de pipelines de edición de pesos: la cadena documentada (Qwen original → BF16 abliterated → Strata) permite replicar el proceso con Model Brewery sobre otros checkpoints.
- Desarrollo de contenido sin restricciones de rechazo: en entornos controlados de investigación sobre seguridad y alineamiento, para analizar qué tipo de solicitudes acepta un modelo abliterated frente al original.
- Base para futuras cuantizaciones: el repositorio GGUF separado sugiere que el modelo podrá desplegarse con llama.cpp u Ollama una vez completada la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia teórica, un MoE de 35B totales y 3B activos en BF16 requeriría del orden de 70 GB solo para pesos, aunque el requisito real depende del runtime `.strata`, que no está documentado.
- GPU recomendadas: no disponible. Por tamaño, un MoE de 35B en BF16 encajaría en A100 80 GB o H100 80 GB; una RTX 4090 de 24 GB no sería suficiente en BF16 sin cuantización.
- ¿Cabe en GPU consumer?: no disponible para el formato Strata. La existencia de un repositorio GGUF separado sugiere que habrá opciones cuantizadas para GPU consumer, pero no se confirma en la información disponible.
- Opciones de despliegue: runtime `.strata` nativo (no documentado); llama.cpp u Ollama a través del repositorio GGUF; vLLM o TGI no confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 35B | 3B | no disponible | Apache 2.0 | Sin pesos (reservado) |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache 2.0 | Pesos publicados |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B | 3B | no disponible | Apache 2.0 | Pesos BF16 publicados |
| Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF publicado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier uso práctico debe dirigirse al modelo BF16 intermedio o al GGUF.
- El proceso de abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin filtros; no es adecuado para producción orientada al usuario final sin capas de moderación adicionales.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el del modelo base, sin datos concretos.
- Sesgos conocidos: no documentados en la model card; el proceso de edición de pesos puede alterar el comportamiento del modelo de formas no medidas.
- Idiomas soportados: no especificados, lo que impide garantizar calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado ni sobre la legalidad del contenido que pueda generar.
- El formato `.strata` es propietario y su runtime no está documentado públicamente en la información disponible, lo que limita la portabilidad.
- Fecha de creación del repositorio: 6 de diciembre de 2026; el proyecto está en estado inicial y puede cambiar sin aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Strata
- Modelo BF16 intermedio: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/ef7fef290f00f6ee7677fd324508a32acf41d4d1
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Repositorio GGUF: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
