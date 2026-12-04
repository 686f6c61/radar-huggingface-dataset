# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una versión cuantizada en formato ternario del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por TernaryNet. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 26.072.434.176 parámetros totales, y esta build lo comprime a un único archivo GGUF de 7,78 GB (frente a los aproximadamente 20 GB del checkpoint NVFP4 original), lo que reduce el peso en disco en torno a un 60 %. La cuantización es agresiva: los expertos enrutados se almacenan con códigos ternarios {-1, 0, 1} a 1,75 bits por peso (tipo T3_1) o con códigos de cinco niveles {-2..2} a 2,50 bits por peso (tipo P5_1), mientras que atención, cabeza de salida y embeddings se mantienen en Q5_0.

El interés de esta ficha es doble. Por un lado, demuestra que es posible llevar un MoE de 26B a menos de 8 GB con formatos empaquetados exactos y kernels fusionados, manteniendo resultados de benchmarks notables (por ejemplo, 90,4 en AIME 2025 o 91,5 en HumanEval+ con LoopCD desactivado). Por otro lado, el modelo no funciona con llama.cpp estándar: requiere un fork específico de TernaryNet (rama `inkling`, release `inkling-v1-809179d`) que añade los tipos de peso T3_1 y P5_1, lo que condiciona por completo su despliegue en producción.

La licencia es Apache 2.0, heredada del modelo base, y el uso queda sujeto además a la Model Acceptable Use Policy de Thinking Machines Lab. El modelo está pensado para razonamiento de largo alcance con modo thinking activado, y el autor advierte que las respuestas en tareas difíciles son largas: recomienda permitir al menos 64k tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados; pesos cuantizados en formato ternario y de cinco niveles |
| Parametros totales | 26.072.434.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor recomienda permitir al menos 64k tokens de salida en tareas de razonamiento) |
| Tipos de cuantizacion | Expertos enrutados: T3_1 (ternario {-1,0,1}, 1,75 bits/peso, escala fp16 por cada 128 pesos) y P5_1 (cinco niveles {-2..2}, 2,50 bits/peso, escala fp16 por cada 128 pesos); atención, cabeza de salida y embeddings en Q5_0 (5,5 bits/peso); normas, router, pesos de loop y de posición relativa sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta además a la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | GGUF (archivo único `T-Inkling2-Mini.gguf`, 7,78 GB; sha256 `1f933abc966868a8599554066e30ff24f8b371991364d69a1eee7f8b6a25dcfa`) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer MoE de 26B parámetros totales. La model card de esta build cuantizada no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información corresponde a la model card del modelo original de Thinking Machines Lab y no se incluye en la información disponible. Lo que sí se documenta es la estructura de la cuantización: aproximadamente la mitad de los expertos enrutados usa códigos ternarios con una escala fp16 compartida por cada 128 pesos, y la otra mitad usa códigos de cinco niveles con la misma granularidad de escala. Las capas de atención, la cabeza de salida y los embeddings se mantienen en Q5_0, y las normas, el router y los pesos de loop y de posición relativa conservan el formato original.

La innovación técnica más relevante de esta build es el soporte de LoopCD (Loop Contrastive Decoding), un mecanismo opcional que contrasta la pasada final del loop con la primera y acorta el razonamiento del modelo entre un 10 % y un 25 %, a cambio de un coste aproximado del 13 % en velocidad de decodificación y un 12,5 % más de caché de atención. Se activa mediante la línea `--override-kv inkling2_loop.loopcd.mode=str:logits,inkling2_loop.loopcd.w=float:0.3`. Además, el modelo incorpora una cabeza de borrador DSpark (`inkling2mini_dspark_q8_0.gguf`, 452.934.304 bytes) que permite decodificación especulativa: se borradoran 3 o 4 tokens por paso y el modelo principal los verifica, con un umbral de aceptación por defecto de 0,3 en CUDA y 0,6 en Metal. El autor advierte que la salida con cabeza de borrador no siempre es idéntica token a token a la salida sin ella, porque la verificación cambia la forma del batch.

## Capacidades

- Generación de texto y razonamiento de largo alcance con modo thinking activado (el autor recomienda muestreo con temperature 1.0 y top-p 1.0).
- Razonamiento matemático de competición: AIME 2024, AIME 2025 y OlympiadBench en inglés.
- Razonamiento científico y de conocimiento experto: GPQA-Diamond y MMLU-Pro.
- Generación de código: HumanEval+, MBPP+ y BigCodeBench (instruct).
- Razonamiento abstracto y resolución de puzles: ARC-AGI-1.
- Seguimiento de instrucciones: IFBench.
- Comprensión de contexto largo: LongBench v2.
- Decodificación especulativa mediante cabeza DSpark propia del modelo.
- Ajuste fino del razonamiento mediante LoopCD (contraste entre la pasada final y la primera del loop).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo thinking y los benchmarks de razonamiento sugieren capacidad para cadenas largas, pero no se documenta integración de agentes.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo obtiene 90,4 en AIME 2025 y 85,8 en OlympiadBench, por lo que encaja en herramientas de resolución de problemas de competición o verificación de demostraciones, siempre permitiendo salidas de 64k tokens o más.
- Generación de código en pipelines de revisión: con 91,5 en HumanEval+ y 74,9 en MBPP+, puede usarse para completar funciones, generar tests unitarios o revisar parches en un flujo de CI/CD que consuma la API de llama-server.
- Evaluación de conocimiento experto: los 79,6-83,1 en GPQA-Diamond lo hacen útil para asistentes de investigación en dominios científicos donde se requiere razonamiento de nivel doctorado, con revisión humana obligatoria.
- Razonamiento abstracto y puzles: los 67,2-72,2 en ARC-AGI-1 permiten emplearlo en entornos de investigación sobre generalización fuera de distribución y resolución de tareas novedosas.
- Despliegue en hardware de gama alta con VRAM limitada: al ocupar 7,78 GB en disco, cabe en GPUs consumer con 12-16 GB de VRAM (por ejemplo, RTX 4090 o RTX 4080) usando el fork de TernaryNet, lo que facilita prototipado local sin clúster.
- Servicio de inferencia con decodificación especulativa: la cabeza DSpark permite servir el modelo con llama-server en configuraciones de 16 slots paralelos, reduciendo la latencia percibida en cargas conversacionales.
- Procesamiento de documentos largos: aunque el contexto exacto no está documentado, el soporte de LongBench v2 (63,8-61,4) y la recomendación de 64k tokens de salida sugieren uso en análisis de informes extensos y resumen de documentación técnica.
- Investigación sobre cuantización extrema: sirve como caso de estudio reproducible para medir la degradación de un MoE de 26B al pasar a 1,75-2,50 bits por peso en los expertos.

## Benchmarks y rendimiento

Resultados preliminares medidos por el autor sobre este mismo archivo con llama-server (16 slots paralelos, sin cabeza de borrador) en GPUs RTX PRO 6000 y H100, con hasta 64k tokens de salida y promediados sobre las muestras indicadas. La build usada era pre-release del fork y difiere de la release solo en el orden de operaciones en coma flotante.

| Benchmark | Muestras | LoopCD off | LoopCD on |
|---|---|---|---|
| GPQA-Diamond | 4 | 79,6 | 83,1 |
| LiveCodeBench v6 | 1 | 66,3 | 76,0 |
| ARC-AGI-1 (media tarea / pass@2) | 2 | 67,2 / 74,0 | 72,2 / 79,5 |
| AIME 2024 | 16 | 94,8 | pendiente |
| AIME 2025 | 16 | 90,4 | pendiente |
| OlympiadBench (matemáticas en inglés) | 2 | 85,8 | 87,9 |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 81,3 | 82,3 |
| MMLU-Redux | 1 | 90,1 | 90,5 |
| IFBench | 2 | 69,8 | 70,3 |
| HumanEval+ | 4 | 91,5 | 90,9 |
| MBPP+ | 4 | 74,9 | 73,1 |
| BigCodeBench (instruct) | 1 | 44,7 | 45,7 |
| LongBench v2 | 1 | 63,8 | 61,4 |

En la columna LoopCD on, GPQA-Diamond, LiveCodeBench, ARC-AGI-1, MMLU-Redux, IFBench, BigCodeBench y LongBench v2 se ejecutaron además con `top_k: 8` en cada petición; las filas de AIME, OlympiadBench, MMLU-Pro, HumanEval+ y MBPP+ no usaron top-k. El autor indica que la comparación con el modelo original sobre el mismo motor y ajustes está en curso. No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 7,78 GB; con caché KV, buffers de atención y overhead de llama-server, se necesita margen adicional. El autor no publica una cifra exacta de VRAM, por lo que no está disponible.
- GPU recomendadas por el autor para las mediciones: RTX PRO 6000 y H100.
- GPU consumer: por tamaño del archivo, cabe en GPUs con 12-16 GB de VRAM (RTX 4090, RTX 4080, RTX 3090), aunque el rendimiento real no está documentado en la información disponible.
- Opciones de despliegue: exclusivamente el fork de TernaryNet de llama.cpp (rama `inkling`, release `inkling-v1-809179d`), compilado como el llama.cpp upstream. llama.cpp estándar no puede cargar el archivo porque los tipos T3_1 y P5_1 no forman parte del upstream. No se documenta soporte para vLLM, TGI, Ollama ni otros motores.
- Comando de referencia: `llama-server -m T-Inkling2-Mini.gguf -ngl 99 -fa on -ub 512 --override-kv inkling2_loop.loopcd.mode=str:logits,inkling2_loop.loopcd.w=float:0.3`.
- Con cabeza de borrador: `llama-server -m T-Inkling2-Mini.gguf -md inkling2mini_dspark_q8_0.gguf --spec-type draft-dspark --spec-draft-n-max 4 --spec-draft-n-ubatch 64 -ngl 99 -ngld 99 -fa on -ub 512`.
- Latencia y throughput: no se publican cifras absolutas. El autor solo cuantifica el coste relativo de LoopCD (aproximadamente 13 % menos velocidad de decodificación y 12,5 % más de caché de atención) y el borrador de 3-4 tokens por paso con la cabeza DSpark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF (esta ficha) | 26,07B totales | no disponible | Apache 2.0 | GGUF ternario, requiere fork de llama.cpp | GPQA-D 79,6-83,1; AIME 2025 90,4; HumanEval+ 91,5 |
| Inkling 2 Mini (modelo base, Thinking Machines Lab) | 26,07B totales | no disponible | Apache 2.0 | Checkpoint NVFP4 (~20 GB) | Comparación en curso según el autor; no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de otros modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa queda limitada a la fila de esta build.

## Limitaciones y advertencias

- Dependencia de un fork no estándar de llama.cpp: el archivo no carga en llama.cpp upstream, lo que complica el mantenimiento, la actualización y el soporte a largo plazo.
- Cuantización extrema: los expertos enrutados operan a 1,75-2,50 bits por peso, con una única escala fp16 por cada 128 pesos; es esperable cierta degradación frente al checkpoint NVFP4 original, aunque la comparación oficial aún no se ha publicado.
- Razonamiento muy largo: con un límite de salida de 32k tokens, se truncan el 15 % de las respuestas de GPQA (LoopCD off) y el 9 % (LoopCD on). El autor recomienda al menos 64k tokens de salida en tareas difíciles, lo que encarece la inferencia.
- Resultados no deterministas: dos peticiones decodificadas en el mismo batch producen logits ligeramente distintos de las mismas peticiones por separado, igual que en llama.cpp estándar, por lo que las ejecuciones repetidas varían.
- La cabeza de borrador DSpark altera la salida: la verificación cambia la forma del batch y la salida no siempre es idéntica token a token a la del modelo sin borrador.
- LoopCD es opcional y tiene coste: reduce el razonamiento un 10-25 % pero penaliza la velocidad de decodificación (~13 %) y aumenta la caché de atención (~12,5 %).
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos en dominios especializados.
- Idiomas soportados: no disponible; los benchmarks publicados son en inglés (OlympiadBench se especifica como matemáticas en inglés).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso está sujeto además a la Model Acceptable Use Policy de Thinking Machines Lab, que puede imponer condiciones adicionales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-03 y actualizado el mismo día; los benchmarks son preliminares y la comparación con el modelo base está pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp de TernaryNet: https://github.com/TernaryNet/llama.cpp (rama `inkling`)
- Release del fork: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1-809179d
- Documentación del fork: `docs/inkling2.md` dentro del repositorio de GitHub
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
