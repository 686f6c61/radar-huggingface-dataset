# Xylolabs/kanana-2-o-1.3b-MLX-3bit

## Resumen

kanana-2-o-1.3b-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo omnimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs. El modelo original es un modelo compacto (aproximadamente 1,53 mil millones de parametros incluyendo los codificadores de vision y audio) disenado para entender texto, imagen y audio y responder en texto, con foco en coreano e ingles. Esta version concreta es solo texto: se han eliminado el codificador visual (`model.visual`) y el de audio (`model.audio_tower`), por lo que unicamente conserva el decodificador de texto.

La relevancia de esta ficha radica en que muestra un caso de cuantizacion agresiva (3 bits por peso, por debajo del umbral habitual de 4,5 bits) orientada a entornos con memoria limitada en Apple Silicon. El repo ocupa 0,84 GB y esta calibrado mediante Full-Hessian OBS con un refit acoplado de `(scale, bias)` por Gauss-Seidel sobre un corpus bilingue coreano-ingles y de codigo. La arquitectura subyacente es `step3p5`, con atencion de ventana deslizante 3:1 combinada con atencion completa YaRN.

Se trata de un artefacto de cuantizacion, no de un modelo nuevo: hereda las capacidades del decodificador de texto del modelo base, pero pierde por completo las capacidades multimodales del original. Es adecuado para experimentacion en local sobre Mac con memoria unificada de 8 GB o mas, y no para produccion con requisitos de fidelidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder `step3p5` (atencion de ventana deslizante 3:1 + atencion completa YaRN) |
| Parametros totales | 1.455.663.872 (solo decodificador de texto en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card indica que cabe con contexto de 32K+ en 8 GB de memoria unificada |
| Tipos de cuantizacion | 3 bits `g64` en proyecciones del decodificador; `embed_tokens` y `lm_head` a 8 bits `g64`; normas en `bfloat16` |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm >= 0.31.3` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder con arquitectura `step3p5`, que combina atencion de ventana deslizante en proporcion 3:1 con atencion completa equipada con YaRN para la extension de contexto. El modelo original de Kakao es omnimodal: acopla el LLM `kanana-2-1.3b-instruct` con los codificadores `kanana-2-vision-encoder-tiny` y `kanana-2-audio-encoder-tiny`. Esta cuantizacion de Xylolabs descarta ambos codificadores y conserva unicamente el decodificador de texto.

El proceso de cuantizacion emplea Full-Hessian OBS (Optimal Brain Surgeon) con un refit acoplado de `(scale, bias)` mediante Gauss-Seidel sobre un corpus de calibracion bilingue (coreano, ingles y codigo) de 192 secuencias de 1024 tokens. Las proyecciones del decodificador se cuantizan a 3 bits con grupo 64 y escalas/sesgos en `bfloat16`; los embeddings de entrada y la cabeza de salida se mantienen a 8 bits para preservar fidelidad. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento general y respuesta a preguntas (el ejemplo de la model card es una pregunta sobre la capital de Corea del Sur).
- Generacion de codigo (el corpus de calibracion incluye codigo, aunque no se detallan benchmarks especificos).
- Capacidad multilingue limitada a coreano e ingles.
- Al ser una cuantizacion solo-texto, no conserva vision, audio, reconocimiento de voz ni traduccion en streaming del modelo original.
- No se documenta soporte de tool calling ni de agentes en esta version cuantizada; el modelo base original si lo soporta, pero esta ficha no puede confirmarlo para el artefacto cuantizado.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Experimentacion local en Mac con memoria limitada: el repo de 0,84 GB cabe en equipos con 8 GB o mas de memoria unificada, lo que permite probar el modelo en portatiles Apple Silicon sin GPU dedicada.
- Chat conversacional bilingue coreano-ingles en prototipos: util para validar flujos de conversacion multi-turno antes de invertir en el modelo completo o en una cuantizacion de mayor fidelidad.
- Generacion de texto en aplicaciones de escritorio nativas de macOS: al integrarse via `mlx-lm`, puede embeberse en herramientas locales que requieran inferencia sin conexion.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir la degradacion de KL y top-1 frente a las versiones de 4, 6 y 8 bits del mismo autor.
- Filtrado y clasificacion de texto en pipelines ligeros: para tareas de baja exigencia donde la perdida de fidelidad (top-1 en torno al 80%) sea aceptable.
- Educacion e investigacion: permite estudiar el comportamiento de un modelo coreano-ingles compacto en hardware de consumo sin necesidad de infraestructura cloud.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion frente a la referencia BF16 en `mlx-lm 0.31.3`, medidas sobre WikiText-2 (80×512), Chat (33×512) y un conjunto bilingue de validacion (39×512). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Validacion KL | top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

La model card indica ademas que la KL media a 3 bits es 0,168831 con 6/7 respuestas correctas, frente a `Q4_K_M` estandar con KL 0,076006 y 6/7 respuestas.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 0,84 GB en disco; la model card indica que cabe comodamente en memoria unificada de 8 GB o mas de Apple Silicon con contexto de 32K+.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y posteriores) por el uso de MLX; no es compatible con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.31.3` mediante `mlx_lm.generate` y `mlx_lm.chat`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (este) | 1,46B (texto) | 32K+ (segun memoria) | KL 0,153 / top-1 79,5% (WikiText-2) | kanana-open-license | MLX, 0,84 GB |
| Xylolabs MLX 4-bit | 1,46B (texto) | 32K+ | KL 0,033 / top-1 90,1% | kanana-open-license | MLX, 0,98 GB |
| Xylolabs MLX 8-bit | 1,46B (texto) | 32K+ | KL 0,001 / top-1 97,5% | kanana-open-license | MLX, 1,58 GB |
| kakaocorp/kanana-2-o-1.3b (base) | ~1,53B (omnimodal) | no disponible | referencia BF16 | kanana-open-license | safetensors, multimodal |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: la KL en WikiText-2 es 0,153 frente a 0,001 de la version de 8 bits, y el top-1 cae al 79,5%. No es recomendable para tareas que exijan precision alta.
- Se han eliminado los codificadores de vision y audio: el modelo no puede procesar imagenes ni audio, a diferencia del modelo base omnimodal.
- Solo soporta coreano e ingles; no hay soporte documentado de castellano.
- Riesgo de alucinacion inherente al modelo base, agravado por la perdida de fidelidad de la cuantizacion.
- La licencia kanana-open-license no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Requiere `mlx-lm >= 0.31.3` y hardware Apple Silicon; no es desplegable en CUDA ni en entornos x86.
- No se documentan sesgos especificos del modelo base en la informacion disponible.
- El modelo es un artefacto de cuantizacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Version MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- LLM base kanana-2-1.3b-instruct: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador visual: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv:2605.27984): https://arxiv.org/abs/2605.27984
- Paper referenciado (arxiv:2604.19782): https://arxiv.org/abs/2604.19782
