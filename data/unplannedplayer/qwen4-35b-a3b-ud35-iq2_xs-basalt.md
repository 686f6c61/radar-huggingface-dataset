# UnplannedPlayer/Qwen4-35B-A3B-UD35-IQ2_XS-Basalt

## Resumen

Este pack de Basalt (formato propio de un runtime de inferencia) contiene una conversión comunitaria de la cuantización UD-IQ2_XS de Unsloth del modelo Qwen/Qwen4-35B-A3B, un modelo MoE (mixture of experts) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B). El autor, UnplannedPlayer, ha empaquetado los pesos cuantizados en un único archivo de 26,7 GB (24,869 GiB) que incluye el tokenizador, la proyección de visión y un drafter DFlash2 para decodificación especulativa.

El modelo está pensado para inferencia local en GPU de consumo (Blackwell, como la RTX 5070 Ti de 16 GB) con contexto extendido: la model card reporta pruebas de 256K tokens con 3 needle retrievals correctos de 3. No es una release oficial de Qwen ni de Unsloth: es una conversión y redistribución bajo licencia Apache-2.0.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con ventana de 256K en hardware de consumo mediante cuantización agresiva a 2 bits (IQ2_XS), con el trade-off de pérdida de calidad asociada a esa compresión y de requerir el runtime Basalt en lugar de llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer; no disponible el detalle de capas/experts |
| Parámetros totales | ~35.000 millones (según nomenclatura del modelo base) |
| Parámetros activos | ~3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | 256K (262.144 tokens; probado en la model card) |
| Tipos de cuantización | IQ2_XS (UD-IQ2_XS de Unsloth); KV cache int8 soportada en Basalt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (.basalt); embebe tensor data GGUF, tokenizer, visión y DFlash2 drafter |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de Qwen con ~35B parámetros totales y ~3B activos por token. Esta ficha no cubre el entrenamiento original (no disponible el número de tokens, composición del dataset ni si hubo RLHF/DPO en la información proporcionada).

La contribución de este repo es una conversión de formato y una reempaquetación: parte de los shards GGUF UD-IQ2_XS de Unsloth (revisión `b068eecc...`, Apache-2.0), usa como donor pack `jesdga/Qwen4-35B-A3B-Basalt` para reutilizar las secciones de visión/mmproj, DFlash2 drafter, vocabulario de texto y vocabulario de draft/MTP, y convierte con `jesdga95/basalt` (revisión `f3f0a0d9...`, MIT) usando `--gguf`, `--sections-from`, `--compat-bf16` y `--workers 2`. Algunos tensores F32 y Q8_0 se materializaron como BF16 por compatibilidad, por lo que no hay equivalencia bit-exacta con el modelo full-precision. No hubo fine-tuning nuevo.

Innovaciones destacables: decodificación especulativa con drafter DFlash2 (derivado de RadixArk/Qwen4-35B-A3B-Dflash2), soporte de KV cache int8 y contexto hasta 256K. La capa MTP original (hyper-connection tensors) no está presente, por lo que debe usarse DFlash2 o desactivar la especulación.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modos de "reasoning effort" configurables (la model card menciona "reasoning effort max").
- Generación de código; se demuestra con una tarea de animación SVG (pelícano) generada y renderizada sin excepciones de JavaScript.
- Capacidad de visión: la proyección de visión está embebida, pero la model card indica que "vision was not validated in this release".
- Contexto largo: recuperación de needles a 256K (3 de 3 recuperados).
- Decodificación especulativa opcional mediante DFlash2 (spec=8 en las pruebas).
- KV cache cuantizada a int8 mediante flag de Basalt.
- Tool calling / function calling y soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (la model card incluye una sección en chino dirigida a la comunidad, no especifica idiomas del modelo).

## Casos de uso

- Análisis de repositorios y documentos extensos: con 262.144 tokens de contexto, el modelo permite cargar bases de código completas o libros técnicos y hacer preguntas sobre ellos; las pruebas de needle retrieval a 256K respaldan esta aplicación.
- Asistente de redacción local en GPU de consumo: con ~170 tok/s de decodificación en una RTX 5070 Ti, es viable para generación de textos largos en estaciones de trabajo domésticas sin enviar datos a la nube.
- Generación de código front-end y visualizaciones: la tarea de animación SVG muestra capacidad de producir HTML/SVG autocontenido que se renderiza correctamente; útil para prototipos rápidos en local.
- Investigación en cuantización de modelos MoE: el repo sirve como caso reproducible de conversión GGUF→Basalt con `--compat-bf16`, útil para quien estudia el impacto de IQ2_XS en calidad frente a modelos de mayor precisión.
- Servicios locales con presupuesto de VRAM limitado: con 16 GB de VRAM y uso de memoria del sistema, se puede servir el modelo mediante `basalt serve` para equipos de desarrollo con una sola GPU Blackwell.
- Evaluación de decodificación especulativa: al incluir el drafter DFlash2, es útil para medir tasas de aceptación y throughput en distintas longitudes de prompt y contextos (la model card reporta 169,7 tok/s con spec=8 frente a 171,8 tok/s sin spec en escritura corta a 8K).
- Procesamiento de documentos regulatorios o legales de longitud masiva: la ventana de 256K permite cargar expedientes completos y consultar sobre ellos, siempre que el hardware disponible soporte el uso de memoria del sistema adicional.

## Benchmarks y rendimiento

La model card no incluye benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.). Sí reporta mediciones locales de velocidad en Basalt v0.12.0, Windows, RTX 5070 Ti 16 GB, Ryzen 9 9950X:

| Prueba | Resultado |
|---|---|
| 8K contexto, sin especulación, escritura corta | 171,8 tok/s de decodificación |
| 8K contexto, DFlash2 spec=8, misma tarea | 169,7 tok/s de decodificación |
| 256K contexto, 260.010 tokens de entrada, 3 needles | 3/3 recuperados; 7.776 tok/s de prefill; 130 tok/s de decodificación; pico 14.921 MiB |
| 32K contexto, DFlash2 spec=8, reasoning effort max, animación SVG de pelícano | 17.955 tokens generados (12.016 de razonamiento); 270,8 tok/s de decodificación; 66,327 s end-to-end; pico 14.440 MiB |

Nota: son ejecuciones individuales medidas, no benchmarks de precisión exhaustivos. El autor advierte que la primera ejecución de la tarea del pelícano agotó presupuesto a 14.000 tokens y quedó incompleta; la segunda, con presupuesto ampliado a 24.576 tokens, terminó normalmente.

## Requisitos de hardware

- VRAM estimada: pico de ~14,9 GiB medido en la prueba de 256K; pico de ~14,4 GiB en la de 32K. El modelo completo (24,869 GiB) no cabe en 16 GB de VRAM y usa memoria del sistema.
- GPU recomendadas: placas NVIDIA Blackwell (la model card cita una RTX 5070 Ti de 16 GB). Otras GPUs (A100, H100, RTX 4090) no están confirmadas en la información: Basalt "currently targets supported NVIDIA Blackwell platforms".
- Cabe en consumer GPU: sí, en Blackwell de 16 GB (RTX 5070 Ti), con apoyo en RAM del sistema.
- Opciones de despliegue: exclusivamente Basalt v0.12.0 (`basalt serve`). El archivo no es GGUF ni es directamente usable con llama.cpp; no se mencionan vLLM, Ollama ni TGI.
- Comando de referencia: `basalt serve UnplannedPlayer-Qwen4-35B-A3B-UD35-IQ2_XS-Basalt.basalt --host 127.0.0.1 --port 9088 --kv int8 --max-context 32768 --drafter dflash2 --spec 8`. Para 256K, usar `--max-context 262144` si el hardware y la memoria libre lo permiten. Para desactivar especulación: `--spec 0`.
- Latencia/throughput medidos: 171,8 tok/s decode a 8K sin spec; 270,8 tok/s decode en la tarea de 32K con spec=8; 7.776 tok/s de prefill en el test de 256K. El autor indica que varían con prompt, tasa de aceptación, contexto, RAM y almacenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnplannedPlayer/Qwen4-35B-A3B-UD35-IQ2_XS-Basalt (este) | ~35B totales, ~3B activos | 256K | Basalt (.basalt), sole Blackwell | Apache-2.0 | Repo HF comunitario |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | safetensors / pesos completos | Apache-2.0 | Repo HF oficial |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ2_XS) | ~35B totales, ~3B activos | no disponible | GGUF (llama.cpp y afines) | Apache-2.0 | Repo HF Unsloth |
| jesdga/Qwen4-35B-A3B-Basalt (donor pack) | ~35B totales, ~3B activos | no disponible | Basalt, incluye visión y DFlash2 | Apache-2.0 (según donor) | Repo HF comunitario |

No se dispone de comparativa de rendimiento de precisión entre estas variantes en la información proporcionada; la única diferencia cuantificada es el formato, el runtime y la cuantización (IQ2_XS frente a pesos completos).

## Limitaciones y advertencias

- Pérdida de calidad por cuantización: IQ2_XS es una cuantización muy agresiva a 2 bits; el autor advierte explícitamente que no es evidencia de "zero quantization loss".
- No es bit-exacto respecto al modelo original: algunos tensores F32 y Q8_0 se materializaron como BF16 por compatibilidad.
- Visión no validada en esta release, aunque la proyección esté embebida.
- La capa MTP original no está presente: hay que usar DFlash2 o `--spec 0`.
- Requiere Basalt v0.12.0 y plataformas NVIDIA Blackwell compatibles; no es GGUF, no funciona en llama.cpp, Ollama ni similares.
- El modelo completo no reside en 16 GB de VRAM; fuera de las pruebas de 8K/32K/256K puede necesitar RAM del sistema significativa y el rendimiento depende de almacenamiento y memoria.
- Licencia Apache-2.0 permisiva, pero hay que conservar los textos de licencia upstream (`LICENSE` y `licenses/`) y créditos de Qwen, Unsloth, RadixArk y jesdga.
- Idiomas soportados no declarados: no hay garantía de cobertura multilingüe más allá de lo que ofrezca el modelo base.
- No es una release oficial de Qwen, Unsloth, RadixArk ni Basalt; el soporte y las garantías recaen en el autor del repo.
- Riesgo de alucinación propio de modelos de este tamaño y cuantización; no se han publicado evaluaciones de fidelidad factual en la información disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/UnplannedPlayer/Qwen4-35B-A3B-UD35-IQ2_XS-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth (UD-IQ2_XS): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/b068eeccbecff93347583944ec4d42bca763b8ce/UD-IQ2_XS
- Donor pack Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt/tree/6c7102b35b5ab96076652f771ad25fb6df8d5062
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt (release v0.12.0): https://github.com/jesdga95/basalt/releases/tag/v0.12.0
- Repositorio Basalt (conversión): https://github.com/jesdga95/basalt/tree/f3f0a0d9d9c66c4a6e4624ee295224ef11b15c42
