# SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 es una cuantización comunitaria del modelo Qwen4-35B-A3B en su variante Heretic V2 Abliterated, publicada por el usuario SPK1337. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, derivado del modelo base synthetic0x/Qwen4-35B-A3B-Heretic. La particularidad principal es que los pesos se distribuyen en formato propietario `.ninfer`, no en safetensors ni GGUF, y requieren el runtime NInfer para su ejecución.

El modelo está orientado a inferencia local en GPUs de consumo, concretamente la RTX 4090 (arquitectura Ada Lovelace, SM89), con soporte para decodificación especulativa nativa (MTP y DFlash2), visión y contexto largo de hasta 204.800 posiciones configuradas. Se ofrecen dos cuantizaciones (UD-IQ3_S de 19,73 GB y UD-IQ4_XS de 21,96 GB), más una tabla Engram compartida de 11,52 GB que actúa como componente auxiliar de decodificación especulativa.

La relevancia actual del modelo radica en su propuesta de servir un MoE de 35B en una única GPU de 24 GB mediante offloading de expertos a memoria del sistema, con un endpoint compatible con la API de OpenAI y soporte para Windows y Linux. Ahora bien, se trata de un artefacto de terceros sin benchmarks oficiales publicados, con licencia mixta y sin idiomas declarados, lo que exige cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B), segun nomenclatura A3B |
| Longitud de contexto | 204.800 posiciones configuradas; validado hasta 200.000 tokens de entrada reales en pruebas locales |
| Tipos de cuantizacion | UD-IQ3_S (19,73 GB) y UD-IQ4_XS (21,96 GB); tabla Engram IQ4_NL (11,52 GB) |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-component-licensing |
| Formato de pesos | `.ninfer` (propietario, requiere runtime NInfer); no es GGUF ni safetensors |
| Modelo base | synthetic0x/Qwen4-35B-A3B-Heretic (relacion: quantized) |
| Tamano del repositorio | 94,9 GB |
| Libreria | ninfer |
| Pipeline | text-generation |
| Hardware objetivo | RTX 4090 24 GB (SM89), 64 GB RAM de sistema, almacenamiento SSD |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional por token muy inferior al de un modelo denso del mismo tamaño. Sobre esta base, el autor del modelo base (synthetic0x) aplicó una modificación de tipo "abliterated" (eliminación de direcciones de rechazo) en su variante Heretic V2, y esta cuantización incorpora además la actualización DenseOnly de Heretic V2 fusionada antes de la cuantización, sin necesidad de LoRA separada.

La innovación técnica más destacable es la integración nativa de decodificación especulativa mediante MTP (Multi-Token Prediction) y DFlash2 en Q8_0, junto con una tabla Engram compartida que actúa como componente auxiliar reutilizable entre ambas cuantizaciones. El runtime NInfer permite offloading de los pesos de expertos a memoria del host (`--expert-residency host`), caché de expertos configurable, KV cache en INT8 y perfiles de residencia para visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (`--default-reasoning-effort xhigh` en el perfil IQ4_XS).
- Generación de código y codificación agéntica (etiquetas del repositorio: coding, agentic-coding, qwen-code).
- Capacidades de visión: el perfil IQ4_XS incluye visión residente con `--vision-max-merged 1024`.
- Decodificación especulativa nativa mediante MTP y DFlash2, con parámetros ajustables (`--spec dflash2`, `--draft-tokens 6`, `--draft-min-p 0.6`).
- Servido de API compatible con OpenAI (`--structured-output`, endpoint local en `127.0.0.1:8080`).
- Soporte de contexto largo, con validación local hasta 200.000 tokens de entrada.
- Salida estructurada (structured output) para integración en pipelines.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Codificación asistida en local: el modelo puede ejecutarse en una RTX 4090 con el runtime NInfer y servir un endpoint compatible con OpenAI para integrarse en editores o agentes de código, aprovechando sus etiquetas de agentic-coding y qwen-code.
- Razonamiento de contexto largo: con hasta 204.800 posiciones configuradas y validación de 200.000 tokens de entrada, es adecuado para analizar repositorios completos, documentación extensa o transcripciones largas en una sola pasada.
- Inferencia multimodal local: el perfil IQ4_XS con visión residente permite procesar imágenes junto con texto sin depender de servicios en la nube, útil para tareas de descripción, extracción o análisis de capturas.
- Despliegue en estaciones de trabajo con una sola GPU: gracias al offloading de expertos a RAM del host y a la caché de expertos configurable, permite servir un MoE de 35B en hardware de consumo de 24 GB de VRAM.
- Prototipado de agentes con salida estructurada: la opción `--structured-output` facilita la generación de JSON u otros formatos parseables para pipelines automatizados.
- Experimentación con decodificación especulativa: los parámetros DFlash2 y MTP permiten medir el impacto de la decodificación especulativa en throughput (hasta 288,8 tok/s híbrido y 339,1 tok/s de dispositivo reportados en el mix local de ocho peticiones).
- Evaluación de modelos "abliterated" en investigación: útil para estudiar el comportamiento de modelos sin direcciones de rechazo, siempre con las cautelas éticas y legales correspondientes.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| HumanEval (subset) | 87,5% | Puntuación upstream de Heretic V2, reportada por el autor |
| Throughput híbrido (IQ4_XS V2) | 288,8 tok/s | Mix local de ocho peticiones, RTX 4090 |
| Throughput de dispositivo (IQ4_XS V2) | 339,1 tok/s | Mismo mix, RTX 4090 |
| Contexto validado | 200.000 tokens de entrada | Smoke test local IQ4_XS V2 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible. Los datos de throughput proceden del archivo BENCHMARKS-V2.md del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 24 GB en RTX 4090 para el perfil IQ4_XS con visión residente; el perfil IQ3_S reduce requisitos de memoria a costa de calidad.
- RAM de sistema: 64 GB recomendados; los pesos de expertos se descargan a memoria del host (`--expert-residency host`).
- Almacenamiento: SSD, con un tamaño de descarga de 19,73 GB (IQ3_S) o 21,96 GB (IQ4_XS) más 11,52 GB de la tabla Engram compartida.
- GPU recomendadas: RTX 4090 (SM89, Ada Lovelace) es el objetivo declarado. Otras GPU pueden requerir ajustes de caché distintos; no se garantiza compatibilidad.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con offloading de expertos a RAM.
- Opciones de despliegue: exclusivamente el runtime NInfer (`ninfer-rtx4090` vía npm o PyPI, o releases portables). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: 288,8 tok/s híbrido y 339,1 tok/s de dispositivo en el mix de referencia del autor; el rendimiento real depende de la configuración de caché y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 | 35B totales / 3B activos | 204.800 | other (mixta) | `.ninfer` (propietario) | Hugging Face, requiere NInfer |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors (habitual) | Hugging Face |
| synthetic0x/Qwen4-35B-A3B-Heretic (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada. La comparativa se limita a parámetros, contexto declarado y formato de distribución.

## Limitaciones y advertencias

- Modelo "abliterated" / uncensored: la eliminación de direcciones de rechazo puede aumentar el riesgo de generar contenido inapropiado, sesgado o dañino. No apto para aplicaciones orientadas al público sin filtros adicionales.
- Licencia mixta (`mixed-component-licensing`): es necesario revisar los términos de cada componente (modelo base, cuantización, tabla Engram) antes de cualquier uso comercial; la información disponible no detalla las restricciones concretas.
- Formato propietario `.ninfer`: no es portable a otros runtimes; crea dependencia del proyecto NInfer y de su mantenimiento.
- Sin benchmarks oficiales verificados: los únicos datos de rendimiento proceden del autor y no han sido replicados de forma independiente.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Contexto largo: aunque se configura hasta 204.800 posiciones, solo se ha validado localmente hasta 200.000 tokens de entrada; el rendimiento en el extremo del contexto puede degradarse.
- Hardware restringido: el objetivo declarado es RTX 4090; otras GPU pueden no funcionar sin ajustes y no hay garantías de soporte.
- Modelo de terceros: publicado por un usuario individual (SPK1337), sin el respaldo del equipo oficial de Qwen; conviene auditar los pesos y checksums (SHA256SUMS disponibles) antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio NInfer: https://github.com/spk-c/ninfer-all-rtx4090
- Sitio del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Guía de configuración Qwen4: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Release estable v0.1.15: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.15
- Paquete npm: https://www.npmjs.com/package/ninfer-rtx4090
- Paquete PyPI: https://pypi.org/project/ninfer-rtx4090/
- Checksums SHA256: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3/blob/main/SHA256SUMS
- Evidencia de benchmarks V2: BENCHMARKS-V2.md (referenciado en la model card, sin URL directa en la información disponible)
