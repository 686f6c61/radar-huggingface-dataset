# paralaif/Inkling-2-Mini-Uncensored-pi-preview-Strata

## Resumen

Inkling-2-Mini Uncensored + pi adapter (preview, effort none) es un modelo multimodal de tipo image-text-to-text derivado de la familia Inkling-2-Mini de Thinking Machines, publicado por el usuario paralaif en Hugging Face. Se trata de una fusión de dos linajes: por un lado, la variante Uncensored/abliterated de Inkling-2-Mini (que elimina los mecanismos de rechazo del modelo original) y, por otro, un adaptador LoRA entrenado con aprendizaje por refuerzo para que el modelo funcione como motor del agente de programación pi de Earendil Works en nivel de esfuerzo de razonamiento `none`.

El resultado se distribuye exclusivamente en formato `.strata` v1.1 (SQ-15, 14,35 GB), un formato propietario del motor Strata que no es compatible con vLLM, llama.cpp, Ollama ni transformers. Esto lo convierte en un artefacto de nicho pensado para desplegarse con el motor Strata en tarjetas de 16 GB, no en un checkpoint de propósito general.

La relevancia de esta ficha es doble: documenta un caso real de empaquetado de un modelo abliterated con un adaptador de agente fusionado a nivel de pesos, y expone las limitaciones prácticas de un ecosistema cerrado (Strata) frente al estándar safetensors/GGUF. El modelo base declarado es Inkling-2-Mini, de arquitectura no especificada en la información disponible, con 24 capas confirmadas por el proceso de fusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles. 24 capas confirmadas. |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | 98.304 tokens en la prueba reportada con `--max-context 98304`; máximo nativo no disponible |
| Tipos de cuantización | Formato propietario `.strata` SQ-15; matrices en BF16 y Q8_ROW (int8 con escala f32 por fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.1 (exclusivo del motor Strata); no safetensors, no GGUF |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. Sobre Inkling-2-Mini se aplicó primero un proceso de abliteration/uncensoring (variante OpenUncensored, commit `4e5f06d7`, que modifica 20 matrices `wo_ud` de las capas 4 a 23) y después se fusionó un adaptador PEFT LoRA de rango r=32 y alpha=64 aplicado exclusivamente a las proyecciones de atención `wq_du`, `wk_dv`, `wv_dv` y `wo_ud` de las 24 capas (96 matrices en total). El adaptador se entrenó con TRL AsyncGRPO (RL) para que el modelo opere como motor del agente pi con esfuerzo de razonamiento `none`.

La fusión se realizó con el script `tools/merge_lora_strata.py`, sumando `2·B·A` a cada matriz. En las matrices BF16 se recalculó `bf16(W + ΔW)` con redondeo al par más cercano (se conserva aproximadamente el 70% del cambio LoRA, la pérdida habitual de una fusión bf16). En las matrices Q8_ROW, dado que el cambio LoRA supone solo el 0,15% del peso y se perdía por completo al cuantizar de nuevo, se partió de los pesos completos en precisión original (Thinking Machines para matrices sin editar, OpenUncensored para las 20 matrices `wo_ud` modificadas) y se cuantizó una sola vez con el mismo encoder; se verificó que las 40 matrices Q8_ROW de origen se re-codificaban byte a byte idénticas. El módulo de visión (`Inkling-2-Mini-Vision.strata`, 0,64 GB) y el tokenizador son los oficiales sin cambios.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento con niveles de esfuerzo configurables (`none`, `low`, `high`); este adaptador está entrenado específicamente para `none`.
- Uso como agente de programación (coding agent) mediante el arnés pi, con soporte de tool calling a través de la API Chat Completions.
- Razonamiento multi-paso orientado a tareas de terminal y de ingeniería de software (Terminal-Bench 2.1, SWE-bench Pro).
- Modo "uncensored": se han eliminado los rechazos del modelo original mediante abliteration.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Agente de programación local en tarjeta de 16 GB: desplegado con Strata en una RTX 5060 Ti, el modelo actúa como backend de pi para tareas de edición de código y ejecución de comandos, con la ventaja de requerir un 27% menos de llamadas a herramientas en Terminal-Bench 2.1 y un 39% menos en SWE-bench Pro respecto al modelo base.
- Automatización de tareas de terminal: el adaptador está entrenado para reducir el número de tool calls (y un 37% menos de tokens generados en Terminal-Bench 2.1), lo que abarata y acelera bucles de agente sobre shell.
- Revisión de código asistida por imágenes: al ser image-text-to-text, puede recibir capturas de pantalla de errores, diagramas o interfaces y razonar sobre ellos junto con el código.
- Entornos de investigación sobre alineación y censura: la variante abliterated permite estudiar el comportamiento del modelo sin rechazos, útil para auditar sesgos y mecanismos de seguridad.
- Prototipado de agentes con esfuerzo de razonamiento mínimo: al fijar `reasoning_effort: none`, se obtienen respuestas rápidas y con menos tokens, adecuadas para pipelines de CI/CD donde la latencia importa.
- Despliegue en hardware de consumo con RAM como extensión: con 62 GB de RAM del sistema y 16 GB de VRAM, Strata permite servir el modelo con contexto de hasta 98.304 tokens, útil para análisis de repositorios completos en local.

## Benchmarks y rendimiento

La model card no publica cifras absolutas de benchmarks, solo comparativas relativas frente al modelo base en las tareas que ambos resuelven:

| Métrica | Mejora frente al modelo base |
|---|---|
| Precisión (accuracy) | Igual que el modelo base |
| Llamadas a herramientas en Terminal-Bench 2.1 | −27% |
| Llamadas a herramientas en SWE-bench Pro | −39% |
| Tokens generados en Terminal-Bench 2.1 | −37% |
| Tokens generados en SWE-bench Pro | −47% |

No se han publicado resultados absolutos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el archivo SQ-15 ocupa 14,35 GB; sumado al módulo de visión (0,64 GB) y al tokenizador, requiere al menos 16 GB de VRAM para caber completo, aunque Strata puede colocar expertos en RAM del sistema.
- Configuración probada: RTX 5060 Ti de 16 GB + 62 GB de RAM, con `--max-context 98304`, en Linux.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada); cualquier GPU con 16 GB o más y soporte del motor Strata. No hay datos para A100/H100.
- GPU de consumo: sí, en tarjetas de 16 GB como la RTX 5060 Ti; no se ha verificado en GPUs de 8 o 12 GB.
- Despliegue: exclusivamente mediante el motor Strata (versión 0.2.20 o superior; probado con Strata 0.2.22 e Inkling engine 0.1.69), con `strata launch --family inkling-2-mini`. No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-pi-preview-Strata (este) | no disponible | hasta 98.304 (probado) | `.strata` | Apache 2.0 | Solo motor Strata |
| Inkling-2-Mini-Uncensored-pi-Strata (hermano, effort high) | no disponible | no disponible | `.strata` | Apache 2.0 | Solo motor Strata |
| Inkling-2-Mini (Thinking Machines) | no disponible | no disponible | safetensors (presumible) | no disponible | Hugging Face |
| Inkling-2-Mini-Uncensored (OpenUncensored) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría (agentes de código de tamaño pequeño) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Formato cerrado: el archivo `.strata` no se puede cargar con vLLM, llama.cpp, Ollama ni transformers; solo funciona con el motor Strata, lo que limita la portabilidad y la integración en infraestructura estándar.
- Nivel de razonamiento fijado: el adaptador está entrenado para `reasoning_effort: none`; usar el valor por defecto de Strata (`low`) o `high` degrada el comportamiento esperado. En pi hay que poner el nivel de pensamiento en "off".
- API: solo se ha entrenado con Chat Completions; no se ha entrenado con la Responses API.
- Modelo abliterated: la eliminación de rechazos implica que el modelo puede generar contenido dañino, ofensivo o ilegal sin filtros; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Alucinaciones: no hay datos específicos, pero al ser un modelo de 24 capas y tamaño compacto, el riesgo de alucinación en tareas de razonamiento complejo es previsiblemente alto.
- Idiomas: no se especifican los idiomas soportados; no se garantiza un buen rendimiento en castellano.
- Fusión bf16: aproximadamente el 30% del cambio LoRA se pierde en las matrices BF16 por el redondeo, aunque el autor lo considera la pérdida habitual de una fusión bf16.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los componentes de terceros (Thinking Machines, OpenUncensored, Earendil Works) pueden tener condiciones adicionales no detalladas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte.
- Bug conocido: versiones de Inkling engine anteriores a Strata 0.2.20 tienen un fallo de lectura de prompt cuando los expertos residen en memoria del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-preview-Strata
- Repositorio hermano (effort high): https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-Strata
- Modelo base uncensored: https://huggingface.co/RX5950XT/Inkling-2-Mini-Uncensored-Strata
- Adaptador pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante uncensored de origen: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Motor Strata: https://github.com/Niko1221/Strata
- Agente pi: https://github.com/earendil-works/pi
