# showf/hebnikud-v9

## Resumen

HebNikud v9 es un modelo de grafema a fonema (G2P) para hebreo, desarrollado por el usuario showf, que genera la vocalización completa (nikud) y el acento léxico de texto hebreo sin vocalizar. Se distribuye en formato ONNX con dos cuantizaciones (FP16 e INT8) y mantiene exactamente la misma firma de cuatro entradas que RenikudPlus (`input_ids`, `attention_mask`, `speaker`, `target_speaker`), lo que permite sustituirlo sin cambios de código en un pipeline existente.

El modelo está pensado como pieza intermedia de una cadena de síntesis de voz (TTS): convierte texto hebreo plano en una representación fonética vocalizada que después consume un motor TTS. Según la model card, entrena exclusivamente con corpus públicos (Sefaria, Wikipedia, hebreo hablado y frases propias de homógrafos e IVR), sin datos privados ni solapamiento con los conjuntos de evaluación.

Su relevancia radica en el rendimiento declarado: 73,08 % de exactitud en el scorer oficial de MILIM-Bench, por delante de RenikudPlus (70,72 %) y de varios modelos propietarios citados en la model card, con una latencia de aproximadamente 9 ms por frase en una única GPU. El repositorio ocupa 0,9 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para G2P en formato ONNX (grafo de 4 entradas: `input_ids`, `attention_mask`, `speaker`, `target_speaker`); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (weight-only) e INT8 dinámica |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`hebnikud-v9-fp16.onnx` ~619 MB; `hebnikud-v9-int8.onnx` ~312 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (número de capas, dimensión oculta, tipo de encoder o decoder). Lo que sí se especifica es la interfaz: un grafo ONNX de cuatro entradas compatible con el wrapper `renikud_onnx.py` y con el modelo base `notmax123/RenikudPlus`, del que hereda el formato. Las entradas `speaker` y `target_speaker` sugieren un condicionamiento por hablante o variante de pronunciación, aunque su semántica exacta no está documentada en la información disponible.

El entrenamiento se realizó, según el autor, únicamente con corpus públicos de hebreo: textos abiertos de Torá y Halajá de Sefaria, Wikipedia y hebreo hablado, además de frases originales de homógrafos e IVR. El autor declara deduplicación estricta y cero solapamiento con los benchmarks. No se indica el número de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La cuantización FP16 es weight-only y la INT8 es dinámica; ambas se verificaron con una paridad de 0/9 diferencias frente a PyTorch FP32 en el conjunto de pruebas crítico.

## Capacidades

- Vocalización (nikud) de texto hebreo sin puntos diacríticos, incluyendo asignación de acento léxico.
- Conversión grafema a fonema (G2P) orientada a alimentar motores TTS.
- Resolución de homógrafos y trampas auditivas ("ear traps"), con 7/7 en frases críticas según la model card.
- Manejo de registro rabínico y halájico (Halajá, Shas) además de hebreo general.
- Inferencia local en GPU (CUDAExecutionProvider) o CPU (variante INT8).
- Interfaz drop-in compatible con RenikudPlus mediante `renikud_onnx.py`.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; es un modelo especializado de una sola tarea.

## Casos de uso

- Síntesis de voz en hebreo (TTS): el modelo genera la vocalización y el acento léxico que necesita el motor TTS para producir una pronunciación correcta de texto plano; su latencia de ~9 ms por frase lo hace apto para pipelines en tiempo real.
- Lectura asistida de textos rabínicos: al estar entrenado con textos de Sefaria (Torá, Halajá, Shas), puede vocalizar pasajes con terminología y estructuras halájicas que los modelos generalistas suelen fallar.
- Sistemas de IVR y atención telefónica en hebreo: la model card menciona frases IVR en el entrenamiento, y la resolución de homógrafos reduce errores de pronunciación en nombres y cifras dictados por voz.
- Accesibilidad para personas con dificultades de lectura: añadir nikud automático a documentos hebreos para mejorar la legibilidad antes de pasarlos a un lector de pantalla o a un sintetizador.
- Preprocesado en pipelines de ASR/TTS: integrar el modelo como paso intermedio entre la normalización de texto y la síntesis, sustituyendo directamente a RenikudPlus sin reescribir el código gracias a la paridad de interfaz.
- Evaluación y benchmarking de G2P en hebreo: usar el modelo como línea base reproducible (Apache-2.0, pesos abiertos, scorer oficial MILIM-Bench) para comparar nuevas aproximaciones.
- Despliegue en entornos sin GPU: la variante INT8 de ~312 MB permite ejecutar la vocalización en CPU con un coste de memoria reducido, adecuado para servicios embebidos o contenedores pequeños.

## Benchmarks y rendimiento

Datos declarados en la model card (scorer oficial de MILIM-Bench, sin fuga de datos según el autor):

| Modelo | MILIM-Bench Exact (1.653) ↑ | gt.tsv PER ↓ | gt.tsv WER ↓ | Halakha/Shas/IVR (200) WER ↓ | Ear Traps & Homographs (48) WER ↓ | Critical Phrases ↑ |
|---|---:|---:|---:|---:|---:|---:|
| phonikud (abierto) | 43,3 % | — | — | — | — | — |
| thewh1teagle/renikud (abierto) | 54,5 % | 2,93 % | 13,67 % | 22,49 % | 17,70 % | — |
| notmax123/RenikudPlus (abierto) | 70,72 % | 2,21 % | 10,44 % | 18,24 % | 13,10 % | 2/7 |
| showf/hebnikud-v8 (abierto) | 72,41 % | 2,14 % | 10,05 % | 15,44 % | 8,85 % | 6/7 |
| showf/hebnikud-v9 (abierto) | 73,08 % | 2,12 % | 10,09 % | 12,68 % | 7,43 % | 7/7 |

La model card cita además comparaciones con modelos propietarios: Gemini 3.1 Pro (72,1 %), GPT-6 Astra (71,2 %) y Claude Fable 5 (68,2 %) en el mismo scorer. Estos datos proceden exclusivamente del autor y no se han verificado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan ~619 MB en FP16 y ~312 MB en INT8, por lo que el consumo de memoria es bajo en relación con modelos de lenguaje.
- GPU recomendadas: cualquier GPU con soporte CUDA (CUDAExecutionProvider de ONNX Runtime); el autor no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de los pesos; también es viable en CPU con la variante INT8.
- Opciones de despliegue: ONNX Runtime (GPU o CPU) mediante el wrapper `renikud_onnx.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: ~9 ms por frase en una única GPU según el autor. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Formato | MILIM-Bench Exact ↑ | Tamaño de pesos | Notas |
|---|---|---|---:|---|---|
| showf/hebnikud-v9 | Apache-2.0 | ONNX (FP16/INT8) | 73,08 % | ~619 MB / ~312 MB | Drop-in con RenikudPlus |
| notmax123/RenikudPlus | abierta (no detallada) | ONNX | 70,72 % | no disponible | Modelo base de HebNikud v9 |
| showf/hebnikud-v8 | abierta (no detallada) | ONNX | 72,41 % | no disponible | Versión anterior del mismo autor |
| thewh1teagle/renikud | abierta (no detallada) | no disponible | 54,5 % | no disponible | Alternativa abierta previa |
| phonikud | abierta (no detallada) | no disponible | 43,3 % | no disponible | Alternativa abierta previa |

## Limitaciones y advertencias

- Es un modelo de una sola tarea (G2P/nikud en hebreo); no sirve para generación de texto, código, razonamiento ni otras lenguas.
- Los benchmarks son autoinformados por el autor y no se ha encontrado validación independiente en la información disponible; conviene reproducirlos antes de tomar decisiones de producción.
- El WER en `gt.tsv` es ligeramente superior al de la versión v8 (10,09 % frente a 10,05 %), aunque la exactitud global y el WER en dominios difíciles mejoran.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de dominio; al tratarse de un modelo determinista de transcripción fonética, el riesgo principal es la vocalización incorrecta de palabras ambiguas o poco frecuentes.
- La arquitectura interna y el número de parámetros no están disponibles, lo que dificulta estimar costes de entrenamiento o ajuste fino.
- La licencia Apache-2.0 permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base `notmax123/RenikudPlus` si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay evidencia pública de uso en producción.
- La fecha de creación indicada (2026-12-18) es posterior a la fecha habitual de consulta; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/showf/hebnikud-v9
- Modelo base: https://huggingface.co/notmax123/RenikudPlus
- Portal del autor (HebNikud + HebVoice TTS + HebSTT): https://showf68.github.io/
- Repositorio de referencia del wrapper: no disponible como enlace directo en la información proporcionada (`renikud_onnx.py` se distribuye dentro del repositorio del modelo).
