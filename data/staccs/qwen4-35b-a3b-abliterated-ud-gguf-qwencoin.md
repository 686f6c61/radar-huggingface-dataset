# staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin es una derivación cuantizada en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. El autor del repositorio, staccs, parte del modelo base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, que a su vez es una versión "abliterated" (eliminación de la dirección de rechazo en el flujo residual) de la cuantización dinámica de Unsloth sobre los pesos oficiales de Qwen. La variante añade lo que el autor denomina "Qwencoin": un conjunto de artefactos de verificación (hash SHA-256 residente en pesos, consenso QWork/1 y un shard de garantía Lean 4) presentados como capas de auditoría, no como pesos entrenados.

El modelo conserva la arquitectura del Qwen4-35B-A3B: 35 000 millones de parámetros totales con aproximadamente 3000 millones activos por token, más 20 500 millones de parámetros por capa de n-gram PLE, visión y predicción multi-token (MTP). La abliteración se aplica sobre exactamente 78 proyecciones de escritura del flujo residual en las capas L8-L33, mientras que los 834 tensores restantes de los 912 totales permanecen idénticos a los oficiales.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización y modificación de pesos poco habitual (transplante de tensores dinámico con imatrix de Unsloth), y por otro ilustra una tendencia de repositorios que empaquetan el modelo con capas de "atestación" criptográfica y lógica formal. Conviene tratar las afirmaciones de la model card sobre "consenso" y "garantías" con escepticismo: no hay evidencia publicada de que estas capas alteren el comportamiento generativo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision y MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (MoE); 34 531 328 segun metadatos safetensors del repo |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible (el tag indica "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinamico (UD, Unsloth Dynamic) en 8 tiers; tipos GGML por capa preservados del original |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama-cpp); repo de 238,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos de Qwen con 35B parámetros totales y ~3B activos, complementado con un módulo de predicción multi-token (MTP), capacidades de visión (pipeline image-text-to-text) y una capa de n-gram PLE de 20,5B parámetros por capa. El proceso de este repositorio no entrena el modelo: parte de los pesos BF16 sin pérdida de la versión abliterated de SC117, aplica abliteración sobre 78 proyecciones de escritura del flujo residual en las capas L8-L33 y recuantiza con la imatrix oficial de Unsloth para devolver cada capa a su tipo GGML original. Los 834 tensores restantes quedan byte-idénticos.

El autor declara "zero fine-tuning, zero learned verifier weights": las supuestas capas de consenso (SHA-256, QWork/1) y el shard Leanify/1 (Lean 4 v4.36.0 + nanoda 0.4.17) se presentan como artefactos enteros en potencias de dos, no como parámetros aprendidos. No se especifica en la información disponible el volumen de tokens de entrenamiento original, la composición del dataset, ni si hubo RLHF/DPO en el modelo Qwen4 base. La innovación técnica destacable es el "tensor transplant" dinámico con imatrix, que preserva la fidelidad byte a byte del resto de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y modo "thinking" (el autor etiqueta el modelo como reasoning; la model card menciona etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica entrada multimodal.
- Prediccion multi-token (MTP) para decodificacion acelerada.
- Capacidad de contexto largo (tag long-context, sin cifra publicada).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Modo "uncensored"/abliterated: rechazo reducido ante peticiones que el modelo base rechazaria.
- Artefactos de atestacion declarados por el autor (hash SHA-256 en pesos, QWork/1, shard Lean 4); su efecto sobre el comportamiento generativo no esta verificado.

## Casos de uso

- Red-teaming y evaluacion de robustez: la variante abliterated permite estudiar como responde un MoE de 35B cuando se elimina la direccion de rechazo, util para auditar sesgos y comportamientos indeseados en pipelines de seguridad.
- Investigacion sobre abliteracion y cuantizacion: el repo documenta con precision que 78 de 912 tensores se modifican, lo que lo convierte en un caso de estudio reproducible para medir el impacto de la abliteracion sobre la calidad de cuantizaciones GGUF.
- Despliegue local en llama.cpp: al ser GGUF con 8 tiers de cuantizacion dinamica, permite ejecutar un MoE de 35B en hardware de consumo seleccionando el tier adecuado a la VRAM disponible.
- Asistencia conversacional multilingue EN/ZH: util para prototipos de atencion al cliente o asistentes internos en entornos donde se requiera chino e ingles, aunque sin garantias de produccion.
- Experimentos de vision-lenguaje: el pipeline image-text-to-text permite probar tareas de descripcion de imagenes o VQA en local con llama.cpp.
- Analisis de contexto largo: para tareas de resumen o extraccion sobre documentos extensos, siempre que se verifique empiricamente la ventana real soportada.
- Estudio de mecanismos de atestacion: el empaquetado Qwencoin sirve para evaluar si las capas de hash y logica formal aportan valor real o son solo metadata decorativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier GGUF elegido; el repo ocupa 238,4 GB en total, pero cada tier individual es sustancialmente menor (no se detallan tamanos por tier en la informacion disponible).
- Para un MoE de 35B con ~3B activos, los tiers bajos pueden caber en GPUs de consumo de 16-24 GB (RTX 4090, RTX 4080) si el tier seleccionado lo permite; los tiers altos requieren 48-80 GB (A100 80GB, H100, 2x RTX 4090).
- GPU recomendadas: A100 80GB o H100 para los tiers de mayor calidad; RTX 4090 para tiers medios; RTX 3090/4080 para tiers bajos.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama (compatible con GGUF), y potencialmente vLLM/SGLang si se convierte a safetensors; el autor afirma compatibilidad de carga estricta con vLLM, SGLang y Transformers para el modelo base sin modificar.
- Latencia y throughput: no disponibles. La arquitectura MoE con ~3B activos deberia ofrecer throughput alto relativo a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin | 35B MoE (~3B activos) | no disponible | Apache-2.0 | GGUF | Abliterated + capas Qwencoin |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE (~3B activos) | no disponible | Apache-2.0 | GGUF | Modelo base directo, sin Qwencoin |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE (~3B activos) | no disponible | Apache-2.0 | GGUF | Cuantizacion dinamica oficial, sin abliterar |
| Qwen/Qwen4-35B-A3B | 35B MoE (~3B activos) | no disponible | Apache-2.0 | safetensors | Modelo original de Alibaba Qwen |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del modelo; esto puede producir respuestas a peticiones daninas, sesgadas o inseguras que el modelo base rechazaria. No apto para produccion sin filtros externos.
- Riesgo elevado de alucinacion, agravado por la cuantizacion y la modificacion de pesos; no hay benchmarks que cuantifiquen la degradacion.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- La model card contiene afirmaciones grandilocuentes sobre "consenso", "garantias" y "notaria en el forward pass" sin evidencia tecnica publicada; tratar como marketing, no como funcionalidad verificada.
- El tag "uncensored" y el uso previsto de red-teaming implican que el modelo no debe desplegarse en aplicaciones orientadas al publico sin moderacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad ni la seguridad del modelo modificado.
- El tamano del repo (238,4 GB) y la presencia de multiples tiers dificultan la descarga y el versionado; verificar integridad de los GGUF antes de usar.
- No hay informacion sobre la ventana de contexto real, el soporte de tool calling ni el rendimiento en tareas de agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin
- Modelo base (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO del mismo autor: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Cuantizacion Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
