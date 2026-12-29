# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_nll

## Resumen
`Llama-3.1-8B-twinpath-14b8b-merge-ctpd_nll` es un checkpoint de destilacion de conocimiento entre tokenizadores distintos (cross-tokenizer knowledge distillation) publicado por el usuario `vukien2301`. Se obtiene destilando un profesor `Qwen/Qwen2.5-14B-Instruct` (revision `cf98f3b3bbb4`) sobre un estudiante `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (revision `0deaf1b0b334`), en el marco de un run denominado TwinPath con identificador `14b8b-merge` y semilla de entrenamiento 0.

El modelo resuelve un problema concreto: transferir capacidades de un modelo de 14B (familia Qwen) a un modelo de 8B (familia Llama) pese a que ambos usan tokenizadores diferentes, lo que complica la destilacion clasica a nivel de logits. Para ello emplea prompts de preferencia extraidos de `HuggingFaceH4/ultrafeedback_binarized` y una variante de optimizacion de preferencias con perdida NLL (`ctpd_nll`). Los pesos se publican integros en `bfloat16` junto al tokenizador.

El checkpoint es relevante como artefacto de investigacion sobre cross-tokenizer distillation y merge de modelos, no como un modelo de produccion: apenas lleva dos horas de vida en el Hub, no tiene descargas ni likes, y su model card se limita a documentar el origen del run. El archivo `training.json` del repositorio recoge los hiperparametros y la evolucion de la perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.1; detalles de atencion no disponibles) |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible (derivado de Llama 3.1, que soporta hasta 128 000 tokens; en la info del checkpoint no se declara) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF/INT4/INT8) |
| Idiomas soportados | no disponibles (el autor no los declara) |
| Licencia | no disponible (texto de la card: sujeta a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y del modelo Meta Llama del que deriva) |
| Formato de pesos | safetensors (bfloat16) + tokenizador; libreria `transformers` |

## Arquitectura y entrenamiento
El checkpoint mantiene la arquitectura del estudiante, un Llama 3.1 de 8B afinado via `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`. El entrenamiento lo enmarca el autor en un procedimiento TwinPath con destilacion cross-tokenizer: profesor `Qwen2.5-14B-Instruct` (revision `cf98f3b3bbb4`), estudiante de 8B (revision `0deaf1b0b334`), run `14b8b-merge`, semilla 0. La distinta tokenizacion entre Qwen y Llama es el eje tecnico del experimento: al no compartir vocabulario, la destilacion debe alinearse de forma distinta que el simple match de distribuciones sobre el mismo indice de token.

La variante de destilacion del checkpoint es `ctpd_nll` (optimizacion de preferencias cross-tokenizer con perdida NLL), aplicada sobre prompts de preferencia de `HuggingFaceH4/ultrafeedback_binarized`. El autor indica que esta es la tasa de aprendizaje elegida para `ctpd_nll` en los prompts de desarrollo (sin especificar el valor). El repositorio incluye `training.json` con los ajustes de entrenamiento y la perdida de cada actualizacion, pero los datos concretos (numero de pasos, tokens, lr, batch) no se reproducen en la informacion disponible.

## Capacidades
- Generacion de texto autoregresiva en formato conversacional, heredada del prefijo `Llama-3.1-MIG-Tulu-3-8B-SFT` y del pipeline declarado (`text-generation`).
- Seguimiento de instrucciones generales y respuesta a prompts de chat (el dataset de preferencia es ultrafeedback, orientado a alineamiento conversacional).
- Razonamiento y conocimiento general heredados del modelo base Llama 3.1 de 8B y parcialmente del profesor Qwen2.5-14B mediante destilacion.
- No hay declaracion explicita de tool calling, function calling, vision, audio ni modo de razonamiento en la informacion disponible.
- Soporte multiidioma no declarado; depende de la capacidad del modelo base Llama 3.1, no verificada por el autor en este checkpoint.
- Capacidades especiales (thinking, agentes multi-paso): no disponibles en la model card.

## Casos de uso
- Investigacion en destilacion cross-tokenizer: el checkpoint sirve como referencia reproducible de un run `TwinPath` con profesor Qwen2.5-14B y estudiante Llama-3.1-8B, y su `training.json` permite analizar la curva de perdida de `ctpd_nll`.
- Estudio de tecnicas de optimizacion de preferencias: al usar prompts de `HuggingFaceH4/ultrafeedback_binarized`, puede integrarse en comparativas de DPO frente a variantes NLL/CP y medir como cambian las respuestas del estudiante tras el alineamiento.
- Experimentos de destilacion de 14B a 8B en entornos con VRAM limitada: permite evaluar cuanto del comportamiento del profesor se traslada a un modelo de 8B que cabe en GPU de consumo (bfloat16 o cuantizado).
- Generacion conversacional en banca experimental: como chatbot de uso interno, el modelo puede recibir prompts de chat y generar respuestas multi-turno; las ventanas de contexto reales dependen de lo que el usuario configure en `tokenizer.model_max_length`.
- Base para abliteration o merge posterior: al ser un checkpoint intermedio de un run de investigacion, sirve como punto de partida para combos de mergeo con otros checkpoints Llama 3.1 8B afinados via Tulu.
- Fine-tuning posterior en dominio: al estar en safetensors bfloat16 y formato `transformers`, se integra directamente en pipelines LoRA/QLoRA sin conversion previa.
- Evaluacion comparativa de alucinacion: resulta util como sujeto de prueba para medir si la destilacion con perdida NLL sobre preferencias incrementa o reduce la tendencia a inventar respecto al Tulu-SFT de partida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bfloat16: ~16,1 GB de pesos en repositorio (8,03 B parametros x 2 bytes mas tokenizador y ficheros auxiliares); en la practica, entre 18 y 20 GB de VRAM con margen para activaciones de contexto corto y cache KV.
- VRAM estimada cuantizado a 8 bits: ~8-10 GB (no se publican cuantizaciones, habria que generarlas con `llama.cpp` o `bitsandbytes`).
- VRAM estimada cuantizado a 4 bits (Q4_K_M): ~5-6 GB, lo que permite ejecucion en GPU de consumo de 8-12 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para cargas en bfloat16; RTX 4090/3090 (24 GB) tambien ejecutan el modelo sin cuantizar; RTX 3060/4060 (8-12 GB) requieren cuantizacion.
- Opciones de despliegue: `transformers` (formato nativo safetensors, bfloat16), vLLM y TGI (el tag `text-generation-inference` y `endpoints_compatible` estan declarados en los metadatos del Hub), llama.cpp/Ollama tras convertir a GGUF (no se incluyen GGUF en el repo).
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destilacion / metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-twinpath-14b8b-merge-ctpd_nll | 8,03 B | no disponible | Cross-tokenizer KD Qwen2.5-14B + CTPD-NLL | no disponible (sujeta a cadena Llama) | Hub, 0 descargas |
| xsample/Llama-3.1-MIG-Tulu-3-8B-SFT | 8,03 B (base) | no disponible | SFT Tulu 3 | cadena Llama | Hub, publico |
| Qwen/Qwen2.5-14B-Instruct (profesor) | 14,7 B (aprox.) | 131 072 tokens (segun Qwen) | Instruct sin KD | Qwen License | Hub, publico |
| Meta Llama 3.1 8B Instruct | 8,03 B | 131 072 tokens (segun Meta) | Instruccion oficial | Llama 3.1 Community License | Hub, publico |

## Limitaciones y advertencias
- Licencia: el autor no declara licencia propia; la card remite a la de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y a la Llama Community License de Meta, con sus restricciones de uso comercial y politica de uso aceptable. Para uso comercial hay que verificar contractualmente la cadena completa.
- Riesgo de alucinacion: al ser un checkpoint de investigacion con pocos pasos declarados y optimizado sobre preferencias, no hay evaluacion de fidelidad factual publicada.
- Evaluacion ausente: no hay benchmarks en la informacion disponible; no se puede afirmar rendimiento en tareas concretas.
- Idiomas: no declarados; se asume herencia de Llama 3.1, sin verificacion.
- Estado experimental: publicacion reciente (creada y actualizada el 29 de diciembre de 2026), 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Dependencia de contexto: la longitud efectiva que acepta el tokenizador y el modelo no se ha documentado; usar ventanas largas sin probar puede provocar comportamientos degradados.
- Reproducibilidad: se proporciona `training.json`, pero no se han detallado seed, pasos ni hiperparametros en la model card; cualquier replicacion requiere inspeccionar ese fichero.
- Fecha de lanzamiento reciente: cualquier despliegue debe validarse contra tests propios antes de confiar en el comportamiento conversacional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_nll
- Modelo base (estudiante): https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Repositorio de pesos y `training.json`: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_nll/tree/main
- Paper TwinPath y metodologia CTPD-NLL: no disponible en la informacion proporcionada.
