# SourceHat-Labs/Qwen4-35B-A3B-EXL3-5.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.0bpw es una conversión cuantizada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. No se trata de un modelo nuevo: el autor aplica una calibración EXL3 (formato de cuantización de la librería exllamav3) sobre los pesos originales sin reentrenamiento ni edición de comportamiento. El resultado es un artefacto de inferencia optimizado para ejecutarse en GPUs con 32 GiB de VRAM.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 32.742.714.003 parámetros totales en safetensors y 256 expertos enrutados por capa en las 40 capas objetivo. La configuración nativa mantiene una longitud de contexto de 1.048.576 tokens, con RoPE sin modificar. La conversión cuantiza únicamente los expertos enrutados a 4,0 bpw (4,039 bpw almacenados incluyendo escalas), mientras que el resto de tensores de texto, la cabeza de salida y la atención conservan la precisión de origen.

La relevancia de esta ficha es práctica: permite desplegar un modelo MoE de gran contexto en hardware de consumo o en una única GPU de 32 GiB mediante EXL3, a costa de asumir que el autor no ha publicado benchmarks de calidad, ajuste de memoria ni longitud de contexto efectiva para esta release concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia Qwen4 |
| Parametros totales | 32.742.714.003 (32,74 B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens en la configuracion nativa; la release apunta a 262.144 tokens totales en una peticion de texto |
| Tipos de cuantizacion | EXL3 a 5,004 bpw efectivos; expertos enrutados a 4,0 bpw antes de escalas (4,039 bpw almacenados); resto de tensores de texto en precision de origen; Engram en BF16; vision y MTP en precision de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 archivos, 65.501.756.584 bytes / 65,50 GB), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados en cada una de las 40 capas objetivo de la conversión. La release mantiene la configuración nativa de 1.048.576 tokens de contexto y el RoPE original sin alteraciones. Incluye componentes adicionales identificados en la model card: una tabla Engram en BF16 con 128 tensores que un loader compatible puede leer desde NVMe bajo demanda, además de pesos de visión y de MTP (multi-token prediction) conservados en precisión de origen.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible: no se detallan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La conversión EXL3 no aplica entrenamiento adicional ni ediciones de comportamiento; solo modifica la precisión de pesos seleccionados. La innovación técnica de esta release es la cuantización calibrada de los expertos enrutados a 4,0 bpw con escalas incluidas, manteniendo atención y cabeza de salida en precisión completa, y el soporte de streaming de la tabla Engram desde disco.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Razonamiento y matemáticas: capacidad esperable del modelo base Qwen4, no verificada con benchmarks en esta release.
- Generación de código: no documentada específicamente para esta conversión.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales: pesos de visión y MTP presentes en el repo a precisión de origen; tabla Engram en BF16 con carga bajo demanda desde NVMe; contexto nativo de hasta 1.048.576 tokens.

## Casos de uso

- Despliegue en una única GPU de 32 GiB: la release está diseñada explícitamente para ese objetivo de memoria, con 262.144 tokens totales por petición de texto y caché Q8 entera, lo que permite servir un MoE de 32,7 B en hardware de gama alta de consumo o workstation.
- Procesamiento de documentos largos: con contexto nativo de 1.048.576 tokens, es adecuado para resumir o extraer información de corpus extensos en una sola pasada, siempre que el ajuste de memoria se valide en el entorno concreto.
- Inferencia local con exllamav3: integrable en pipelines que ya usan el ecosistema ExLlamaV3, aprovechando la cuantización EXL3 y la caché Q8 para reducir huella de VRAM frente al checkpoint BF16.
- Experimentación e investigación: útil para estudiar el comportamiento de un MoE de gran contexto bajo cuantización de 4 bpw en expertos, comparando contra el modelo base en precisión completa.
- Prototipado de asistentes conversacionales: el pipeline conversacional y la ventana de contexto permiten mantener diálogos largos con historial extenso sin truncamiento agresivo.
- Carga de la tabla Engram desde NVMe: escenarios donde se quiere conservar la tabla Engram en BF16 sin residente en VRAM, leyendo sus 128 tensores bajo demanda desde disco con un loader compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el ajuste de memoria, la longitud de contexto y la calidad no fueron evaluados para esta release.

## Requisitos de hardware

- VRAM estimada: la release apunta a 32 GiB de VRAM para el conjunto de pesos de texto, con caché Q8 entera y 262.144 tokens totales por petición.
- Peso en disco: 65,50 GB en 64 archivos safetensors; se recomienda almacenamiento NVMe para el streaming de la tabla Engram.
- GPU recomendadas: no disponibles de forma explícita; por el objetivo de 32 GiB encaja en GPUs de 32 GiB (por ejemplo, clase RTX 5090 o A100 de 40/80 GB con margen). No confirmado por el autor.
- GPU de consumo: sí, si se dispone de una GPU con al menos 32 GiB de VRAM; no cabe en GPUs de 24 GiB sin recurrir a offloading adicional no documentado.
- Opciones de despliegue: exllamav3 con un loader EXL3 que soporte MoE de Qwen4 y streaming en disco de la tabla Engram nativa. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.0bpw (esta release) | 32,74 B | 1.048.576 nativo; 262.144 por peticion en la release | EXL3 5,0 bpw efectivos | Apache 2.0 | Hugging Face, libreria exllamav3 |
| Qwen/Qwen4-35B-A3B (base) | 32,74 B | 1.048.576 | BF16 (precision de origen) | Apache 2.0 | Hugging Face |
| Otras conversiones EXL3 del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La model card no reporta benchmarks de calidad, ajuste de memoria ni longitud de contexto efectiva para esta release; el rendimiento real debe validarse en el entorno de destino.
- La cuantización a 4,0 bpw en los 256 expertos enrutados puede degradar la calidad frente al checkpoint BF16; no se cuantifica esa pérdida.
- El contexto nativo es de 1.048.576 tokens, pero la release apunta a 262.144 tokens totales por petición de texto; no se garantiza el comportamiento más allá de esa cifra.
- Requiere un loader EXL3 específico con soporte de MoE de Qwen4 y streaming de Engram desde NVMe; otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están soportados según la documentación.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar la model card del repositorio upstream para atribución y condiciones del modelo original.
- El repositorio tiene un volumen de descargas bajo (236) y un solo like, lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream fijado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-5.0bpw/blob/main/LICENSE
