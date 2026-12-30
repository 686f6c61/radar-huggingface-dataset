# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantización de 4 bits por peso (4 bpw) del modelo Qwen4-35B-A3B de Qwen, publicada por Xylolabs el 5 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. El paquete usa el formato STQ del motor `sushi` de beamivalice, pensado para Apple Silicon, e incluye el tronco de lenguaje, la torre de visión, un borrador MTP (multi-token prediction) para decodificación especulativa y el módulo `ngram-00010` de Qwen4. La cuantización reduce el repo a 22,6 GB, con 18,671 GiB de pesos en GPU, lo que permite ejecutar un modelo MoE de la serie Qwen4 en equipos con 32 GB o más de memoria unificada.

El modelo base, Qwen4-35B-A3B, es un MoE de la familia Qwen4 con arquitectura híbrida de atención lineal y atención dispersa, ventana de contexto nativa de 1.000.000 de tokens y embeddings de n-gramas. La variante Sushi-STQ 4bpw está orientada a despliegues locales con memoria limitada: su divergencia KL media frente a BF16 es de 0,044292, con un 90,27 % de coincidencia top-1 en WikiText-2, un 92,50 % en chat y un 88,80 % en texto reservado. Es relevante ahora porque demuestra que un MoE de 35.000 millones de parámetros puede caber en un portátil Apple Silicon con pérdida de calidad medible y controlada.

La ficha cubre la cuantización, no el modelo base: los datos de arquitectura, entrenamiento e idiomas proceden de la documentación de Qwen4 reproducida en la model card, mientras que los benchmarks disponibles son exclusivamente métricas de fidelidad de cuantización (KL y top-1).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 con híbrido de atención lineal y atención dispersa; incluye torre de visión y borrador MTP |
| Parámetros totales | 35B según el nombre del modelo base (no verificado; alcance del recuento sin verificar en Hugging Face) |
| Parámetros activos | 3B según el nombre "A3B" (no verificado) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según la documentación de Qwen4) |
| Tipos de cuantización | STQ a 4 bits por peso (4 bpw); el autor etiqueta el repo como 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato STQ de `sushi`, complementado con shards `ngram-00000..00009` del repo upstream) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4: un modelo MoE que combina atención lineal y atención dispersa, con embeddings de n-gramas para mejorar la calidad sin aumentar el coste de cómputo ni la memoria del acelerador. Según la documentación del modelo base, esta combinación reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, lo que hace viable la ventana nativa de 1.000.000 de tokens. El pipeline declarado es `image-text-to-text`, de modo que el modelo incluye torre de visión y admite entradas de imagen junto con texto.

La cuantización Sushi STQ a 4 bpw convierte todos los componentes del paquete: tronco de lenguaje, torre de visión, borrador MTP y el módulo n-grama `ngram-00010`. El borrador MTP habilita decodificación especulativa, y la model card menciona soporte STQ PAIR1/SPEC1 en `sushi`. No hay información sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF, DPO) en la información proporcionada; el autor solo indica que los pesos se convirtieron y cuantizaron desde Qwen/Qwen4-35B-A3B en la revisión `e45bb9529f`.

## Capacidades

- Generación de texto conversacional y de tipo multimodal, con pipeline `image-text-to-text` (entrada de imagen y texto).
- Razonamiento de largo horizonte y tareas agénticas, reforzado según Qwen con un diseño orientado a productividad y workflows de trabajo.
- Programación, incluida generación de código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: la documentación del modelo base señala menos rondas de interacción y razonamiento más conciso.
- Contexto largo de hasta 1.000.000 de tokens gracias a la atención lineal y dispersa.
- Decodificación especulativa mediante el borrador MTP incluido en el paquete.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed citada en la card del modelo base, aunque esta cuantización concreta está orientada a `sushi` en Apple Silicon.

## Casos de uso

- Asistente de larga duración para conocimiento profesional: el modelo puede mantener hilos de trabajo extensos y persistentes gracias a la ventana de 1.000.000 de tokens y a un MoE de 3B parámetros activos, lo que reduce el coste por token frente a modelos densos equivalentes.
- Análisis de documentos extensos y codebases completas: la atención lineal y dispersa minimiza la huella de caché, permitiendo procesar repositorios enteros o contratos largos en equipos de 32 GB de memoria unificada.
- Programación asistida en frontend, 3D y videojuegos: Qwen4 se entrena explícitamente para entregables visuales y creativos, y el paquete conserva la torre de visión para razonar sobre capturas o referencias visuales.
- Despliegue local en Mac: la cuantización 4 bpw (18,671 GiB de pesos) está diseñada para Apple Silicon con 32 GB o más, lo que permite uso en portátiles sin GPU dedicada.
- Agentes multimodales con herramientas: el paquete incluye el borrador MTP para decodificación especulativa y la arquitectura soporta flujos de varios pasos con imágenes y texto; es adecuado para pipelines de automatización de tareas que requieren leer pantallas o documentos.
- Atención al cliente y chat multi-turno: el pipeline conversacional con contexto de un millón de tokens permite mantener historial extenso de conversaciones sin ventanas de truncado agresivas, en despliegue self-hosted.
- Investigación con memoria limitada: las variantes hermanas de 3 bpw y 2,25 bpw, referenciadas en la card, permiten comparar curvas de calidad frente a tamaño en estudios de cuantización.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización; sí publica fidelidad frente a BF16:

| Paquete | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Reservado KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

El autor señala que estas variantes por debajo de 4,5 bpw están destinadas a configuraciones con memoria limitada. Las métricas detalladas por clase de tensor están en el archivo BENCHMARKS.md del repo.

## Requisitos de hardware

- Memoria: el paquete ocupa 22,6 GB en disco; los pesos en GPU suman 18,671 GiB y los shards enrutados 16,263 GB. El objetivo declarado es Apple Silicon con 32 GB o más de memoria unificada.
- No hay datos publicados sobre VRAM en GPU dedicadas (A100, H100, RTX 4090); la orientación del autor es memoria unificada de Apple Silicon.
- Formato de despliegue: motor `sushi` (beamivalice/sushi, soporte Qwen4 STQ PAIR1/SPEC1). La card describe instrucciones para `sushi serve "$PWD"`. No se confirma compatibilidad de esta cuantización con vLLM, llama.cpp u Ollama; la card del modelo base menciona Transformers, vLLM, SGLang y TokenSpeed para los pesos originales.
- Proceso de instalación: descarga del paquete y de los shards upstream `model-00001..00010-of-00033.safetensors` de Qwen/Qwen4-35B-A3B (revisión `e45bb9529f`), renombrado a `ngram-00000..00009.safetensors` y verificación con `shasum -a 256 -c ngram-upstream.sha256`.
- Latencia y throughput: no disponibles. Se menciona la decodificación especulativa con el borrador MTP incluido, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B MoE (3B activos, no verificado) | 1.000.000 | KL media 0,044292; top-1 90,27 % WikiText-2 | Apache 2.0 | Hugging Face, 378 descargas |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B MoE (3B activos, no verificado) | 1.000.000 | KL media 0,072025; top-1 87,72 % WikiText-2 | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-2,25bpw | 35B MoE (3B activos, no verificado) | 1.000.000 | KL media 0,130726; top-1 83,91 % WikiText-2 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B MoE (3B activos, no verificado) | 1.000.000 | Referencia | Apache 2.0 | Hugging Face; servido en Qwen Cloud como `qwen4-35b-a3b` |

No se dispone de comparaciones con cuantizaciones GGUF o AWQ del mismo modelo en la información proporcionada.

## Limitaciones y advertencias

- No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización; solo métricas de fidelidad KL y top-1 frente a BF16. El rendimiento real en tareas puede diferir más de lo que sugiere la KL media.
- La cuantización a 4 bpw introduce degradación medible: KL media de 0,044292 y aproximadamente un 10 % de no coincidencia top-1 en WikiText-2. Para tareas sensibles a precisión (razonamiento matemático, código crítico) conviene validar frente al modelo BF16.
- El paquete requiere un proceso manual de descarga y renombrado de diez shards n-grama del repositorio upstream; sin ellos el paquete está incompleto.
- Depende del motor `sushi`, orientado a Apple Silicon; no se declara soporte para ecosistemas estándar de cuantización como GGUF o vLLM en esta variante.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe para la versión cuantizada.
- Los parámetros totales y activos (35B / 3B) proceden del nombre del modelo y la etiqueta de Hugging Face indica explícitamente que el recuento no está verificado.
- Sesgos conocidos, riesgo de alucinación y restricciones específicas de producción no están documentados en la información proporcionada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 2,25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-4bpw/
- Repositorio sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com/models/qwen4-35b-a3b
- Ficha de accuracy y BENCHMARKS.md: incluida en el repositorio de Hugging Face del paquete
