# queve-ai/Qwen4-35B-A3B-FP8-multilingual

## Resumen

Qwen4-35B-A3B-FP8-multilingual es un merge de pesos publicado por el usuario queve-ai que combina la cuantización FP8 oficial de Qwen4-35B-A3B (modelo mixto de arquitectura MoE de Qwen) con una LoRA correctora de idioma de LPFchan, ya fusionada en los pesos. El objetivo es resolver un problema concreto: el modelo base mezcla ocasionalmente palabras en otros idiomas (casi siempre chino o inglés) dentro de respuestas en español, y la LoRA reduce esa tasa de mezcla del 68,8 % al 10,0 % en pruebas de texto libre en español sin razonamiento.

El merge se hace porque algunos motores de inferencia no cargan LoRA sobre modelos MoE, de modo que integrar la corrección en los pesos permite desplegarlo directamente en vLLM u otros motores compatibles. El modelo conserva las capacidades del base: pipeline image-text-to-text, contexto declarado de hasta 131 072 tokens en la configuración de ejemplo, y soporte de tool calling y modo de razonamiento con parsers específicos `qwen4`. Está pensado para equipos que despliegan Qwen4-35B-A3B en producción y necesitan respuestas más limpias en español sin renunciar al formato FP8.

Es relevante ahora porque muestra un patrón práctico de adaptación de modelos abiertos: fusionar LoRA de corrección lingüística sobre cuantizaciones ya existentes sin recuantizar, con medición explícita de mejoras y de efectos secundarios (el inglés con razonamiento empeora). La licencia es Apache 2.0 y el repo ocupa 60,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, familia qwen4_moe |
| Parametros totales | 56 823 261 843 (metadatos del Hub); el nombre indica 35B totales y 3B activos |
| Parametros activos | aproximadamente 3B (según el nombre del modelo, no confirmado en metadatos) |
| Longitud de contexto | hasta 131 072 tokens en la configuración de ejemplo de vLLM |
| Tipos de cuantizacion | FP8 en los pesos principales; `lm_head` en BF16 (no cuantizado); KV cache en FP8 en el ejemplo |
| Idiomas soportados | español e inglés (medidos por el autor del merge); la LoRA declara corrección multilingüe según su autora |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos, uno de ellos modificado por el merge) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un modelo de mezcla de expertos de Qwen con 35B parámetros totales y aproximadamente 3B activos por token, distribuido en formato FP8. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación de esta publicación no está en la arquitectura sino en el procedimiento de merge: se parte de `Qwen/Qwen4-35B-A3B-FP8` (revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e`) y se aplica la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (revisión `b34eb577a3a488f593a992c8f7a2f82cbf940a67`, v3.2) con la fórmula `W + scale · (alpha / r) · B · A` y `scale = 1.0`. La LoRA solo afecta a `lm_head`, que en esta cuantización permanece en BF16, por lo que no se recuantizó ningún peso. El único archivo modificado es `model-00032-of-00033.safetensors` (SHA-256 antes: `3673dc5c3af753b83c52a1e654b7c5fd2337f9d8d43b5d90b406050f73293c6e`; después: `b7769ebfe4e57501ab41b5b4540b0fefffe8917cf35566efbe5796ecabef6cfa`). El componente de decodificación especulativa MTP se conserva y su tasa de aceptación no cambia según el autor.

## Capacidades

- Generación de texto en español e inglés con menor tasa de mezcla de idiomas que el modelo base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Modo de razonamiento con parser `qwen4` en vLLM.
- Tool calling y elección automática de herramientas (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Decodificación especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos en la configuración de ejemplo.
- Capacidades de agente y razonamiento multi-paso: en la medición en NVFP4 del mismo merge se resolvieron 212 de 216 tareas de agente.
- Caché de prefijos y KV cache en FP8 soportados en vLLM.

## Casos de uso

- Atención al cliente en español: el modelo gestiona conversaciones multi-turno con hasta 131 072 tokens de contexto y reduce la aparición de palabras en chino o inglés, lo que mejora la coherencia de respuestas largas en producción.
- Generación de código asistida: con tool calling y modo de razonamiento, puede integrarse en pipelines de CI/CD como generador de parches o revisor de cambios, siempre que el idioma de trabajo sea español o inglés.
- Agentes autónomos multi-paso: los 212/216 tareas resueltas en la medición en NVFP4 indican viabilidad para flujos de agente con varias herramientas encadenadas.
- Análisis de documentos con imagen: al ser un modelo image-text-to-text, puede extraer información de capturas, formularios o diagramas y responder en español.
- Asistente de soporte técnico bilingüe español-inglés: el merge está medido en ambos idiomas sin razonamiento, adecuado para bases de conocimiento mixtas.
- Despliegue con decodificación especulativa: el MTP conservado permite reducir latencia en entornos vLLM con `--speculative-config` y 3 tokens especulativos.
- Sustitución directa de Qwen4-35B-A3B-FP8 en motores que no cargan LoRA sobre MoE: al estar fusionada, se despliega como un checkpoint único en vLLM.

## Benchmarks y rendimiento

| Prueba | Sin LoRA | Con LoRA (estos pesos) |
|---|---|---|
| Español sin razonamiento, respuestas con alguna palabra de otro idioma (`presence_penalty` 0) | 68,8 % | 10,0 % |
| Tareas de agente resueltas (medido en NVFP4, mismo merge) | 208 / 216 | 212 / 216 |

Notas de medición aportadas por el autor: 80 respuestas por condición en español, preguntas de texto libre; el inglés y las respuestas con razonamiento no se midieron en FP8. En NVFP4 con la misma LoRA, el español con razonamiento pasa de 29,4 % a 7,7 % y el inglés con razonamiento empeora de 6,2 % a 11,5 %. Con `scale = 1.5` no hubo diferencia clara en español (5,2 % frente a 6,7 %, p = 0,13) y el daño en inglés con razonamiento casi se duplicó (21,5 % frente a 11,5 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 60,2 GB en safetensors FP8; el autor reporta despliegue en H100 de 94 GB con `--gpu-memory-utilization 0.94`, `--max-model-len 131072`, `--max-num-seqs 512` y KV cache FP8.
- GPU recomendadas: H100 de 94 GB para el caso completo con contexto máximo; en NVFP4 el mismo merge se cargó en una GB10 con 33,5 GB de memoria compartida en uso.
- Cabe en GPU de consumo: no hay datos publicados para este FP8 en GPU de consumo; el autor menciona una medición en Tesla V100S solo para NVFP4.
- Memoria del host: vLLM mantiene la tabla de n-gramas del modelo (unos 20 GB) en RAM del sistema, no en GPU.
- Opciones de despliegue: vLLM con imagen que incluya los parsers `qwen4` (la versión 0.35.0 no los tiene); requiere `--trust-remote-code`.
- Latencia y throughput: no disponibles; solo se indica que la tasa de aceptación del MTP no cambia respecto al base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Mezcla de idiomas en español (sin razonamiento) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 35B totales / ~3B activos, FP8 | 131 072 tokens en configuración de ejemplo | Apache 2.0 | 68,8 % | Hugging Face |
| Qwen4-35B-A3B-NVFP4-multilingual (mismo merge en NVFP4) | 35B / ~3B activos, NVFP4 | no disponible | Apache 2.0 | 7,7 % con razonamiento (medido en NVFP4) | Hugging Face |
| Qwen4-35B-A3B-FP8-multilingual (este) | 56,8B según metadatos / ~3B activos declarados, FP8 | 131 072 tokens | Apache 2.0 | 10,0 % | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre el base | depende del base | según autora (no disponible en detalle) | reduce la mezcla; requiere motor con soporte LoRA en MoE | Hugging Face |

## Limitaciones y advertencias

- La LoRA reduce la mezcla de idiomas pero no la elimina: queda un 10,0 % de respuestas con alguna palabra de otro idioma en español sin razonamiento.
- En inglés con razonamiento el merge empeora respecto al base: 11,5 % frente a 6,2 % en la medición en NVFP4. El autor recomienda usar el original si el uso principal es inglés con razonamiento.
- El efecto en idiomas distintos del español y el inglés no está medido; solo lo afirma la autora de la LoRA.
- La calidad con y sin LoRA no se comparó en FP8; la comparación de calidad (212 frente a 208 tareas de agente) es en NVFP4.
- `presence_penalty` debe quedar en 0: con 1,5 la mezcla de idiomas aumenta según la medición en NVFP4.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible.
- Restricción de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución; no hay restricciones adicionales declaradas.
- Requiere `--trust-remote-code` y una versión de vLLM con parsers `qwen4`; la versión 0.35.0 no los incluye.
- Consumo extra de RAM del host (unos 20 GB) por la tabla de n-gramas del modelo en vLLM.
- El modelo no es de queve-ai: el base es de Qwen y la LoRA de LPFchan; queve-ai solo realizó el merge.
- No hay datos públicos de benchmarks estándar ni de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/queve-ai/Qwen4-35B-A3B-FP8-multilingual
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base (sin FP8): https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA correctora: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Versión NVFP4 del merge: https://huggingface.co/queve-ai/Qwen4-35B-A3B-NVFP4-multilingual
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
