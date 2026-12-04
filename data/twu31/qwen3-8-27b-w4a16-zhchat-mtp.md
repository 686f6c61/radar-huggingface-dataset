# Twu31/Qwen3.8-27B-W4A16-ZhChat-MTP

## Resumen

Qwen3.8-27B-W4A16-ZhChat-MTP es una compilación cuantizada a INT4 (W4A16) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario Twu31. No se trata de un modelo entrenado desde cero, sino de un checkpoint comprimido con `compressed-tensors` y optimizado específicamente para servir conversaciones interactivas en vLLM con latencia por turno baja, modo "thinking off" y decodificación especulativa activada. El autor conserva intacta la cabeza MTP (multi-token prediction) del modelo base y cuantiza `lm_head` a INT8, lo que permite mantener la decodificación especulativa funcionando sobre pesos de 4 bits.

La relevancia de esta ficha radica en que la mayoría de checkpoints de 4 bits se optimizan para throughput o precisión de benchmarks, mientras que este apunta al régimen opuesto: agentes de voz, asistentes encarnados e interfaces de chat donde una sola GPU debe convertir un prompt de ~1,5 k tokens en una respuesta de 20 a 60 tokens con TTFT y latencia por turno muy bajas. El autor reporta cifras medidas de extremo a extremo en una RTX 6000 Ada, no picos de throughput.

Arquitectura y tamaño presentan una discrepancia importante que conviene señalar: el nombre comercial indica "27B", pero el recuento real de parámetros en los safetensors del repositorio es de 6.260.690.960 (~6,26 mil millones). El repositorio ocupa 68,2 GB. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GDN (gated delta network) + atención, con cabeza MTP de decodificación especulativa; pipeline image-text-to-text |
| Parametros totales | 6.260.690.960 según safetensors del repo (el nombre comercial indica 27B; discrepancia no aclarada en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 12.288 tokens en las recetas de servicio recomendadas (`--max-model-len 12288`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | INT4 simétrica con grupo de 128 (W4A16) para el cuerpo; torre de visión y cabeza MTP en BF16; `lm_head` en INT8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con kernel Marlin en SM 8.0+ y Machete en Hopper) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina capas GDN (gated delta network, un tipo de modelo de estado recurrente) con capas de atención clásicas, lo que explica el interés del autor en el manejo de la caché Mamba-SSM durante el servicio (`--mamba-ssm-cache-dtype bfloat16`). Sobre esa base, esta compilación aplica cuantización de pesos a 4 bits en formato W4A16 con granularidad de grupo 128 y simetría, mediante `compressed-tensors`. La torre de visión y la cabeza MTP se mantienen en BF16, y la capa de salida `lm_head` se cuantiza a INT8, presumiblemente para preservar la calidad de la distribución de logits que alimenta la decodificación especulativa.

El autor indica que construyó el mismo modelo con tres algoritmos distintos (AutoRound, AWQ y GPTQ) sobre los mismos datos de calibración y los midió en paralelo; la rama `main` publica la variante AutoRound con `lm_head` INT8, mientras que las variantes AWQ y GPTQ viven en las ramas `awq-llmcompressor` y `gptq-llmcompressor`. Según la model card, la velocidad de servicio es idéntica entre las tres por construcción. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la preservación funcional de la cabeza MTP y su verificación empírica: el autor reporta una tasa de aceptación de borradores del 64 al 73 % en tráfico de chat, y también verifica el funcionamiento del draft DFlash2 oficial de z-lab (5 capas, 3,85 GB) contra el `lm_head` INT8 de este checkpoint.

## Capacidades

- Generación de texto conversacional multi-turno con modo "thinking off" por defecto, configurable mediante `enable_thinking` en el chat template.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión conservada en BF16.
- Decodificación especulativa con dos métodos verificados: MTP nativo (2 tokens especulativos) y DFlash2 con el draft oficial de z-lab (7 tokens especulativos).
- Razonamiento con parser dedicado (`--reasoning-parser qwen3`) para separar el contenido de razonamiento de la respuesta final.
- Soporte multilingüe limitado a inglés y chino según los metadatos declarados.
- Compatibilidad con endpoints estándar de vLLM (tag `endpoints_compatible`), lo que facilita su integración en pilas tipo OpenAI API.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso; tampoco se confirman capacidades de audio.

## Casos de uso

- Agentes de voz en tiempo real: con TTFT de 51 a 67 ms y turnos de 18 tokens en 235 a 273 ms sobre una RTX 6000 Ada, el modelo encaja en pipelines de reconocimiento de voz más generación más síntesis de voz donde el presupuesto de latencia por turno es de unos cientos de milisegundos.
- Asistentes encarnados y robótica interactiva: la combinación de entrada visual y respuestas cortas de baja latencia permite cerrar el bucle percepción-acción sin acumular retardos perceptibles.
- Interfaces de chat con prompt de sistema largo: la caché de prefijo con `--prefix-match-unit 16` y las correcciones de estado Mamba de vLLM 0.30 o superior permiten reutilizar un system prompt cacheado y responder la primera pregunta nueva con TTFT de 133 ms en vLLM 0.33.
- Servicio multi-tenant ligero: con `--max-num-seqs 8` y 18,2 GB de pesos, una sola GPU puede atender varias conversaciones concurrentes de pocos streams sin degradar la latencia por turno.
- Despliegue en hardware de gama profesional: el peso de 18,2 GB frente a los 55,6 GB en BF16 del modelo base permite ejecutar el modelo en una única GPU de 24 GB o más, reduciendo el coste por instancia frente a la versión sin cuantizar.
- Respuestas largas en un solo stream: la receta C con DFlash2 alcanza 10,0 ms por token con 2,7 tokens aceptados por paso, adecuada para generación de informes o resúmenes extensos donde prima el tiempo total de decodificación sobre el TTFT.
- Evaluación comparativa de algoritmos de cuantización: las tres ramas (AutoRound, AWQ, GPTQ) sobre la misma calibración permiten reproducir experimentos de calidad y latencia con un mismo harness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card reporta exclusivamente métricas de latencia medidas de extremo a extremo en una RTX 6000 Ada con un solo stream y el mismo harness:

| Configuración | Versión vLLM | TTFT | Latencia por turno (18 tokens) | ms/token |
|---|---|---|---|---|
| Receta A (MTP off) | 0.29 o superior | 51 ms | 396 ms | no disponible |
| Receta B (MTP on, sin calentar) | 0.30.0 | 67 ms | 273 ms | 11,0 |
| Receta B (MTP on, tras calentar prefijo) | 0.30.0 | 59 ms | 237 ms | 11,0 |
| Receta B | 0.29.0 | 141 ms | 388 ms | no disponible |
| Receta B (calentada) | 0.29.0 | 89 ms | 276 ms | no disponible |
| Receta B | 0.31.0 | 56 ms | 247 ms | 11,0 |
| Receta B | 0.32.0 | 58 ms | 237 ms | 11,0 |
| Receta B | 0.33.0 | 57 ms | 235 ms | 10,9 |
| Primera pregunta nueva tras prefijo cacheado | 0.33.0 | 133 ms (frente a 285 ms en versiones previas) | no disponible | no disponible |
| Receta C (DFlash2, K=7) | no especificada | ~84 ms con 0.33 (frente a ~240 ms previos) | 249 ms | 10,0 |

Además, el autor reporta tasas de aceptación de borradores MTP del 64 al 73 % en tráfico de chat y una tasa de acierto de caché del 95 al 98 % en turnos posteriores de una conversación.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT4 ocupan 18,2 GB; con caché KV, estado Mamba en BF16 y overhead de vLLM, se recomienda un mínimo de 24 GB para `--max-model-len 12288` y pocos streams concurrentes.
- GPU recomendadas: RTX 6000 Ada (referencia de todas las mediciones), A100, H100 (donde se usa el kernel Machete en lugar de Marlin) y cualquier GPU con SM 8.0 o superior.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más (RTX 3090, 4090, 5090), aunque todas las cifras publicadas proceden de una RTX 6000 Ada y no se ofrecen mediciones en GPU de consumo.
- Opciones de despliegue: vLLM 0.24 a 0.33 con configuración cero; las recetas óptimas requieren 0.29 o superior, y las correcciones de estado Mamba para reanudación especulativa llegan en 0.30. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 51 a 67 ms y 235 a 273 ms por turno de 18 tokens con MTP; 10,0 ms por token con DFlash2. El autor no publica cifras de throughput agregado con múltiples streams.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen3.8-27B-W4A16-ZhChat-MTP (esta ficha) | 6,26 B reales según safetensors | 12.288 configurado | INT4 W4A16, `lm_head` INT8, visión y MTP en BF16 | Apache 2.0 | Hugging Face, 953 descargas, 9 likes |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | BF16 (55,6 GB) | Apache 2.0 | Hugging Face, oficial |
| z-lab/Qwen3.8-27B-DFlash2 | 5 capas, 3,85 GB (draft) | no disponible | BF16 | no disponible | Hugging Face, draft oficial para decodificación especulativa |
| Ramas `awq-llmcompressor` y `gptq-llmcompressor` del mismo autor | idénticos al modelo base | 12.288 configurado | INT4 vía AWQ o GPTQ | Apache 2.0 | Hugging Face, mismas prestaciones de servicio según el autor |

No se dispone de datos de benchmarks que permitan comparar calidad frente a modelos de la misma categoría; la comparación disponible es de formato, licencia y latencia.

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre indica 27B pero el recuento real de safetensors es de 6,26 B; conviene verificar el modelo base antes de asumir capacidades asociadas a un modelo de 27 mil millones de parámetros.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano, por lo que su uso en producción en español no está validado.
- La cuantización INT4 puede degradar la precisión frente al modelo BF16; no se publican evaluaciones de calidad que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación en esta compilación.
- Las métricas de latencia proceden de una única GPU (RTX 6000 Ada), un único stream y un harness concreto; no deben extrapolarse a otros hardware ni a cargas concurrentes altas.
- DFlash2 desactiva los aciertos finos de caché de prefijo del modelo completo por el comportamiento de sus capas de ventana deslizante, lo que encarece el TTFT; el propio autor lo describe como un compromiso.
- El soporte óptimo depende de versiones muy concretas de vLLM (0.29 a 0.33) y de flags específicos; versiones anteriores pierden las correcciones de estado Mamba para decodificación especulativa.
- La licencia Apache 2.0 permite uso comercial, pero el autor enlaza a la licencia del modelo base; conviene revisar dicha licencia por si impone condiciones adicionales.
- No se documenta soporte de tool calling ni de flujos de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen3.8-27B-W4A16-ZhChat-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Draft DFlash2 oficial: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- PR de vLLM sobre correcciones de estado Mamba para reanudación especulativa: https://github.com/vllm-project/vllm/pull/53945
- PR de vLLM relacionado con la reanudación especulativa: https://github.com/vllm-project/vllm/pull/55178
- PR de vLLM sobre caché de prefijo en modelos híbridos: https://github.com/vllm-project/vllm/pull/61589
