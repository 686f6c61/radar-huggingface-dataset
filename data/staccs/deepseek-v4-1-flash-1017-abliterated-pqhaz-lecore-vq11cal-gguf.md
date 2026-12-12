# staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF es una cuantización vectorial del modelo base pqhaz/DeepSeek-V4.1-Flash-1017-heretic, una variante "abliterated" (sin rechazos) del modelo DeepSeek-V4.1-Flash. El autor de la cuantización es staccs, que aplica su propio esquema de cuantización vectorial denominado lecore-vq11cal sobre los pesos abliterated de pqhaz. El modelo conserva la arquitectura MoE (mezcla de expertos) del original, con 106.804 millones de parámetros totales según los safetensors del repo, aunque la model card menciona 763B de parámetros, una discrepancia que conviene tener en cuenta.

El interés principal de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de gran tamaño en hardware de consumo no convencional: concretamente, una Radeon 8060S (gfx1151) con 128 GB de memoria unificada bajo ROCm 7.2 en Windows, manteniendo las 40 capas del checkpoint residentes en memoria. El checkpoint completo ocupa 99,2 GB dentro de un pool HIP de 115,8 GB, con una velocidad de decodificación de aproximadamente 0,34 s/token en caliente.

Se trata de un artefacto de investigación y experimentación más que de un modelo listo para producción: el estado del "bake" es abierto, no hay manifiesto de circuitos, y el servidor compatible con OpenAI (ds4-server) es un fork no estándar. La licencia es MIT, lo que facilita su uso y redistribución, pero las limitaciones técnicas y la falta de benchmarks estándar aconsejan cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer, 40 capas |
| Parametros totales | 106.804.403.562 (safetensors); la model card declara 763B MoE |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ventana de servicio configurada es de 512 posiciones) |
| Tipos de cuantizacion | lecore-vq11cal, lecore VQ (vector quantization) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo de 103,43 GB / 96,3 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización vectorial del checkpoint abliterated de pqhaz, que a su vez deriva de DeepSeek-V4.1-Flash. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 40 capas, según se desprende de la referencia "40/40 layers resident in the GPU". El esquema de cuantización lecore-vq11cal aplica cuantización vectorial sobre los pesos, generando un único archivo GGUF de 103,43 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La model card menciona una evaluación de destilación respecto al modelo fuente (teacher = pqhaz/DeepSeek-V4.1-Flash-1017-heretic), con métricas de perplejidad y acuerdo top-1, lo que indica que la cuantización se calibró para preservar el comportamiento del modelo original. El proceso de "abliteration" elimina los rechazos del modelo, y la evaluación reporta 0/15 rechazos. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Razonamiento aritmético básico: la model card verifica `12+31` → "43".
- Conocimiento factual: verifica "capital of France" → "Paris".
- Modo thinking/reasoning desactivable (recomendado desactivarlo para uso con agentes).
- Sin rechazos (abliterated): 0/15 rechazos en la evaluación reportada.
- Servicio mediante API compatible con OpenAI (modelo `local-ds41`, ventana de 512 posiciones).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Visión, audio: no disponible.

## Casos de uso

- Experimentación con cuantización vectorial: el modelo sirve como banco de pruebas para evaluar el esquema lecore-vq11cal frente a cuantizaciones estándar, comparando perplejidad y acuerdo top-1 con el modelo fuente.
- Inferencia local en hardware AMD de memoria unificada: permite ejecutar un checkpoint de ~99 GB en una Radeon 8060S con 128 GB, útil para desarrolladores que trabajan con ROCm/HIP en Windows y quieren probar modelos grandes sin GPU de datacenter.
- Investigación sobre alineación y rechazos: al ser abliterated, permite estudiar el comportamiento del modelo sin mecanismos de rechazo en entornos controlados de evaluación.
- Servicio de API local para prototipos: el servidor compatible con OpenAI en `:8008` permite integrar el modelo en aplicaciones que ya usan la API de OpenAI, con una ventana de 512 posiciones.
- Pruebas de agentes con razonamiento desactivado: la configuración recomendada (temperatura 0,6, top_p 0,95, min_p 0,05, thinking off) está pensada para flujos de agentes, aunque con las cautelas de latencia y bucles.
- Evaluación de robustez de cuantizaciones: las métricas de masa basura en tokens reservados y masa de escape fuera del top-50 del modelo fuente permiten analizar la fidelidad de la cuantización en tareas de generación abierta.

## Benchmarks y rendimiento

Los datos disponibles son métricas de destilación/cuantización, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Metrica | Contexto 2k | Contexto 16k |
|---|---:|---:|
| Perplejidad (WikiText-2) | 2,762 | 2,902 |
| KL medio vs fuente | 0,591 | 0,588 |
| KL mediano vs fuente | 0,042 | 0,089 |
| Acuerdo top-1 con fuente | 80,9% | 79,0% |
| Masa basura en ids reservados (media) | 1,51e-07 | 2,43e-07 |
| Masa basura en ids reservados (max) | 5,58e-05 | 9,95e-05 |
| Masa de escape fuera del top-50 fuente | 0,0341 | 0,0314 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,688 | 0,625 |

La model card indica además que el build actual (esqueleto q4_K) obtiene PPL 2,78 / top-1 0,804 a 2k y PPL 2,98 / top-1 0,781 a 16k, con 0/15 rechazos. Como referencia, el build anterior lecore-vq10sh12 del modelo original obtenía PPL 3,615, KL 0,797 medio / 0,195 mediano y top-1 74,5% a 2k.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 96,3 GiB de pesos y 99,2 GB residentes en el pool HIP; se necesitan al menos ~100 GB de memoria (unificada o VRAM) para mantenerlo residente.
- GPU recomendadas: Radeon 8060S (gfx1151) con 128 GB de memoria unificada, validada con ROCm 7.2 en Windows; no se documenta soporte para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo de 24 GB ni de 36 GB según la tabla de la model card (columnas 24 GB y 36 GB marcadas como "no").
- Opciones de despliegue: ds4-server (staccs/ds4-winhip) con API compatible con OpenAI en `:8008`; no es compatible con llama.cpp estándar. Requiere ~203 GB adicionales de shards Engram. TensorFold (ROCm/HIP) es la vía funcional actual; MLX/MPS pendiente.
- Latencia y throughput: decodificación ~0,34 s/token en caliente (~0,27 s/token con boost en frío), prefill ~0,32 s/pos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (staccs, lecore-vq11cal) | 106,8B (safetensors) / 763B declarados | no disponible | lecore-vq11cal | MIT | GGUF en HF |
| staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF | no disponible | no disponible | lecore-vq10sh12 | no disponible | GGUF en HF |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic (fuente) | no disponible | no disponible | sin cuantizar | no disponible | HF |

No se dispone de datos de benchmarks comparables entre estos modelos más allá de las métricas de perplejidad y KL ya citadas. No se han identificado alternativas de la misma categoría (mismo tamaño y tarea) en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: los safetensors declaran 106,8B mientras la model card afirma 763B MoE; conviene verificar antes de planificar recursos.
- Estado del bake abierto: no hay manifiesto de circuitos (`qwencoin-circuits.json`) y el archivo `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto.
- No es compatible con llama.cpp estándar; requiere ds4-server y shards Engram adicionales (~203 GB).
- Ventana de servicio configurada de solo 512 posiciones, muy inferior a contextos habituales en producción.
- Solo inglés declarado; sin capacidades multilingües documentadas.
- Riesgo de bucles: con temperatura 1,0 sin truncar el modelo degenera en "word salad" a partir de 14k tokens de prompt; greedy es coherente pero entra en bucles deterministas en turnos largos de herramientas. Se recomienda fijar max_tokens (por defecto 4096) para evitar bucles de hasta 19,5k tokens y 22 minutos.
- Modelo abliterated: elimina rechazos por diseño, lo que implica riesgos de contenido inapropiado y ausencia de salvaguardas; no apto para producción sin filtros externos.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad más allá de comprobaciones puntuales.
- Licencia MIT: permite uso comercial, pero el modelo base y el proceso de abliteration pueden tener condiciones adicionales no detalladas.
- Sin benchmarks estándar publicados; las métricas disponibles son de fidelidad a la cuantización, no de capacidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Build anterior lecore-vq10sh12: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Motor TensorFold AMD: https://huggingface.co/staccs/ds41-tensorfold-amd
- Servidor ds4-winhip: https://huggingface.co/staccs/ds4-winhip
- Repositorio TensorFold (rama ds41-vq-serve-loop): https://github.com/staccDOTsol/TensorFold/tree/ds41-vq-serve-loop
