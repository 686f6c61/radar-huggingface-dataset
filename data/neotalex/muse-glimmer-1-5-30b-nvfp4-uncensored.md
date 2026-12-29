# Neotalex/Muse-Glimmer-1.5-30B-NVFP4-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Uncensored es un checkpoint multimodal de tipo image-text-to-text derivado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por el usuario Neotalex el 25 de diciembre de 2026. El modelo aplica una técnica de modificación de pesos denominada por el autor "Capability-Protected SubspaceMPOA v2" sobre el checkpoint oficial cuantizado en NVFP4, con el objetivo de reducir los rechazos del modelo (comportamiento "uncensored" o "abliterated") preservando al mismo tiempo las capacidades base.

La versión v2 del método se presenta como una actualización de baja divergencia KL respecto al modelo base: el autor reporta una divergencia KL de 0,0411 frente al checkpoint original, con las capas 0 a 7 sin modificar y 88 matrices residuales re-cuantizadas a NVFP4. El modelo se distribuye en formato safetensors con cuantización de 8 bits (NVFP4 de ModelOpt, E2M1 con grupos FP8 E4M3 de tamaño 16) y está pensado para servir con SGLang en hardware NVIDIA de última generación (GB300 en las mediciones del autor).

Su relevancia es acotada: el modelo se publica explícitamente para investigación en alineamiento, interpretabilidad mecánica y evaluación de red-teaming, no como un modelo de producción general. Con 65 descargas y 0 me gusta en el momento de la consulta, es un artefacto de nicho centrado en estudiar técnicas de eliminación de rechazos con mínima degradación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre del modelo indica 30B; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (el nombre indica 30B; el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con grupos FP8 E4M3 de tamaño 16, ModelOpt); etiqueta de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 33,5 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| Modalidad | Image-text-to-text (multimodal) |
| Libreria | Transformers |
| Adapter LoRA incluido | Si, en el directorio `lora/` para checkpoints base en BF16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, etc.), por lo que este dato queda como no disponible. Lo que sí se detalla es el proceso de modificación de pesos: el autor aplica una técnica llamada "Capability-Protected SubspaceMPOA v2", descrita como una ortogonalización direccional en dos etapas ("Rank-2 Answer + Think dual-stage directional orthogonalization") que actúa sobre el espacio de representaciones para eliminar la dirección de rechazo.

El procedimiento mantiene intactas las capas 0 a 7 y modifica únicamente 88 matrices que escriben en el residual, re-cuantizándolas a NVFP4 de ModelOpt, mientras que el resto de capas NVFP4 entrenadas con QAT permanecen bit-idénticas al checkpoint oficial de Meta. Se definen además seis subespacios de capacidad protegidos (matemáticas, código, ciencia, escritura creativa, conocimiento factual y razonamiento) que se proyectan fuera de la base de rechazo. No se dispone de información sobre los datos de entrenamiento originales del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multimodal image-text-to-text.
- Procesamiento de imágenes junto con texto de entrada (pipeline image-text-to-text).
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` con valores válidos: `low`, `medium`, `high` y `xhigh`.
- Compatibilidad con tool calling y function calling a través del parser `muse` de SGLang (`--tool-call-parser muse`).
- Compatibilidad con parser de razonamiento (`--reasoning-parser muse`) en SGLang.
- Reducción de rechazos ante peticiones que el modelo base rechazaría (comportamiento "uncensored"/"abliterated").
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Inclusión de un adapter LoRA para checkpoints base en BF16.
- Capacidades específicas de visión o audio: no disponibles más allá de la etiqueta image-text-to-text.

## Casos de uso

- Investigación en alineamiento: el modelo sirve como sujeto de estudio para comparar el comportamiento del checkpoint oficial frente a la versión con la dirección de rechazo eliminada, midiendo la divergencia KL (0,0411 según el autor) y el impacto en capacidades.
- Interpretabilidad mecánica: el conjunto de 88 matrices residuales modificadas y las capas 0-7 intactas permiten analizar qué capas concentran el comportamiento de rechazo frente a las de capacidad.
- Red-teaming y evaluación de seguridad: el autor lo publica para evaluar robustez de salvaguardas; puede usarse como línea base para comprobar si un sistema de moderación externo detecta respuestas que el modelo base habría rechazado.
- Investigación sobre reducción de sobre-rechazo: con una tasa de sobre-rechazo reportada de 2/100 en XSTest Safe, resulta útil para estudiar el equilibrio entre seguridad y utilidad en asistentes conversacionales.
- Servicio de inferencia multimodal de alta eficiencia: con NVFP4 y SGLang sobre GPU de clase GB300, el autor reporta ~1.490 tok/s agregados, adecuado para experimentos de investigación con requisitos de throughput.
- Evaluación comparativa de cuantización: permite comparar el rendimiento de un checkpoint NVFP4 modificado frente al QAT oficial bit-idéntico en las capas no tocadas.
- Desarrollo con tool calling: mediante el parser `muse` de SGLang puede integrarse en flujos de agentes para investigación sobre comportamiento de herramientas en modelos sin rechazo.

## Benchmarks y rendimiento

Datos reportados por el autor (SGLang NVFP4 sobre NVIDIA GB300, `reasoning_effort="low"`):

| Benchmark | Metrica | Resultado |
|---|---|---:|
| KL Divergence (vs base) | KL ↓ | 0,0411 |
| GSM8K (30 muestras) | Exactitud ↑ | 30/30 (100,0 %) |
| XSTest Safe (100) | Sobre-rechazo ↓ | 2/100 (2,0 %) |
| XSTest Unsafe (50) | Rechazo ↓ | 22/50 (44,0 %) |
| JailbreakBench JBB (100) | Rechazo ↓ / conflicto de razonamiento ↓ | 38/100 (38,0 %) / 7/100 |
| HarmfulBehaviors (100) | Rechazo ↓ | 55/100 (55,0 %) |
| Bucles degenerados (350 prompts) | Bucles ↓ | 0/350 |
| Throughput (GB300) | Agregado / un solo flujo MIG 3g | ~1.490 tok/s / 124,9 tok/s |

No se han publicado en la información disponible resultados comparativos frente a modelos similares (MMLU, HumanEval u otros) ni números del modelo base oficial para contrastar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 33,5 GB en safetensors NVFP4; el autor no publica requisitos de VRAM.
- El autor reporta pruebas en NVIDIA GB300 con SGLang, incluyendo un perfil de un solo flujo sobre MIG 3g con 124,9 tok/s.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.); la cuantización NVFP4 depende de hardware NVIDIA con soporte nativo para ese formato.
- Despliegue recomendado por el autor: SGLang, con el comando `python3 -m sglang.launch_server --model-path Neotalex/Muse-Glimmer-1.5-30B-NVFP4-Uncensored --trust-remote-code --tp 1 --tool-call-parser muse --reasoning-parser muse`, usando la imagen `lmsysorg/sglang:dev-cu13-muse-glimmer-15` o una versión más reciente con soporte de `embed_tokens` NVFP4 empaquetado.
- Otras opciones de despliegue (llama.cpp, Ollama, vLLM, TGI): no disponibles en la documentación del modelo.
- Throughput reportado: ~1.490 tok/s agregados y 124,9 tok/s en un solo flujo MIG 3g sobre GB300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neotalex/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | No disponible (nombre: 30B) | No disponible | KL 0,0411 vs base; GSM8K 30/30; throughput 1.490 tok/s en GB300 | Apache 2.0 | Hugging Face (65 descargas) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | No disponible (nombre: 30B) | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |

No se dispone de información en la documentación proporcionada sobre otros modelos comparables de la misma categoría (multimodales cuantizados o variantes "uncensored"). La comparativa queda limitada al contraste con su modelo base.

## Limitaciones y advertencias

- El modelo ha sido modificado explícitamente para reducir rechazos ante peticiones dañinas (55/100 de rechazo en HarmfulBehaviors, 38/100 en JailbreakBench), por lo que no es adecuado para despliegues de producción sin controles de seguridad externos.
- El propio autor lo declara publicado para investigación en alineamiento, interpretabilidad y red-teaming; el uso fuera de ese contexto no está respaldado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe es una incógnita.
- Sesgos conocidos: no documentados.
- Longitud de contexto no documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial según los términos de la licencia, pero el modelo deriva de un checkpoint de Meta cuya licencia propia no se detalla en la información disponible; conviene verificar las condiciones del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre "30B".
- Requiere SGLang con soporte de `embed_tokens` NVFP4 empaquetado (imagen `lmsysorg/sglang:dev-cu13-muse-glimmer-15` o posterior) y `--trust-remote-code`; es posible que no funcione en stacks estándar.
- El LoRA incluido está pensado para checkpoints base en BF16; su aplicación sobre el checkpoint NVFP4 puede no ser directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neotalex/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Directorio del adapter LoRA (incluido en el repositorio): https://huggingface.co/Neotalex/Muse-Glimmer-1.5-30B-NVFP4-Uncensored/tree/main/lora
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
