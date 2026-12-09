# Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Heretic-Basalt es una variante afinada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Tyne-kor. Se trata de un modelo de lenguaje y vision con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, al que se le ha aplicado la tecnica Heretic ARA (Arbitrary-Rank Ablation) para reducir drásticamente las negaciones o rechazos ante peticiones consideradas dañinas. Segun la model card, los rechazos sobre el conjunto de 100 prompts dañinos de Heretic bajan de 88 a 5, con una divergencia KL de 0,0619 sobre prompts inofensivos.

El modelo se distribuye empaquetado para el motor de inferencia Basalt, con los expertos enrutados cuantizados en NVFP4 y las proyecciones densas en Q6_K/Q8_0. Incluye la torre de vision y el drafter MTP (Multi-Token Prediction), lo que permite decodificacion especulativa. El objetivo declarado por el autor es poder ejecutarlo en un unico PC de escritorio con una GPU de 16 GB, manteniendo en RAM los expertos que no caben en la tarjeta.

La relevancia actual del modelo reside en dos factores: por un lado, demuestra que un MoE de 35B puede servirse en hardware de consumo con contexto muy largo (hasta 524.288 tokens segun la configuracion de ejemplo); por otro, ejemplifica la corriente de modelos "abliterated" o "uncensored" que eliminan las capas de rechazo del modelo base, con las implicaciones eticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida, vision tower y drafter MTP; base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun el nombre del modelo base) |
| Longitud de contexto | 524.288 tokens en la configuracion de ejemplo de Basalt; contexto nativo del base no disponible |
| Tipos de cuantizacion | Expertos enrutados en NVFP4; proyecciones densas en Q6_K y Q8_0; tabla n-gram en Q8_0; KV cache en int8 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `.basalt` (un unico archivo de 42,3 GiB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados y al menos un experto compartido, segun los detalles de la ablacion aplicada. La intervencion Heretic 2.1.0 con modificador ARA (LoRA de rango 50) se ejecuto sobre los pesos originales en BF16, distribuida en dos maquinas NVIDIA GB10 con paralelismo de expertos. Se realizaron 100 ensayos Optuna (30 de arranque) con semilla 20261205, y se selecciono el ensayo 78 del frente de Pareto entre rechazos y divergencia KL. Los parametros del ensayo incluyen `start_layer_index` 17, `end_layer_index` 40, `preserve_good_behavior_weight` 0,1930, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 0,2563 y `neighbor_count` 11.

La modificacion afecta unicamente a la proyeccion de salida de atencion (`self_attn.o_proj` / `linear_attn.out_proj`) y a la `down_proj` del experto compartido en las capas 17 a 40. Los 256 expertos enrutados permanecen sin cambios. Tras fusionar el LoRA en los pesos BF16, se convirtio con el conversor propio de Basalt (soporte Qwen4-35B-A3B desde el PR #1263, commit `4dbca9c`), aplicando redondeo de Model Optimizer para NVFP4 en los expertos enrutados. No se documenta el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset original, ya que la model card solo describe el proceso de ablacion.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto muy extendida (hasta 524.288 tokens en la configuracion de Basalt).
- Comprension de imagen y texto (`image-text-to-text`), con torre de vision incluida y modo de vision dinamica.
- Razonamiento multi-paso mediante modo thinking, con etiquetas think gestionadas por el motor de inferencia.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI de Basalt; la model card confirma que las llamadas a herramientas devuelven el formato correcto.
- Capacidad de agente: probado con el cliente de agentes Mixdog contra el servidor Basalt.
- Decodificacion especulativa mediante drafter MTP incluido en el paquete.
- Multilingue limitado a ingles y coreano segun los metadatos declarados.
- Reduccion drastica de rechazos (de 88/100 a 5/100 en el conjunto de evaluacion de Heretic).

## Casos de uso

- Asistencia tecnica en ingles y coreano con contexto largo: el modelo puede mantener conversaciones de decenas de miles de tokens, lo que permite adjuntar manuales, historiales de incidencias o transcripciones completas sin truncar. La ventana de 524.288 tokens configurada en Basalt lo hace viable en un solo servidor.
- Analisis de documentos con imagenes: al incluir torre de vision, puede procesar capturas, diagramas o formularios escaneados junto con texto, util para extraccion de datos en flujos de digitalizacion.
- Agente autonomo con tool calling: integrado en clientes como Mixdog o en pipelines propios mediante la API OpenAI-compatible de Basalt, puede encadenar llamadas a herramientas, consultas a APIs y razonamiento multi-paso para tareas de automatizacion.
- Generacion de codigo y explicaciones tecnicas: el modelo base Qwen4 esta orientado a tareas de codigo y matematicas; esta variante conserva esas capacidades y anade la posibilidad de ejecutarse en hardware de consumo.
- Prototipado e investigacion en alineacion: la reduccion controlada de rechazos con una divergencia KL medida (0,0619) lo convierte en un caso de estudio para investigar el equilibrio entre utilidad y seguridad en modelos abliterated.
- Despliegue en estacion de trabajo unica: con 13,7 GB en GPU y 7,4 GB de expertos en RAM sobre una RTX 5060 Ti de 16 GB, sirve para entornos de desarrollo, demos internas o pruebas de concepto sin infraestructura de centro de datos.
- Evaluacion de robustez y red teaming: al ser un modelo con rechazos reducidos, puede emplearse en laboratorios de seguridad para estudiar respuestas ante prompts adversarios, siempre con las salvaguardas y el marco legal adecuados.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B (base) | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 5 / 100 |
| Divergencia KL respecto al original en 100 prompts inofensivos | 0 (por definicion) | 0,0619 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que no se ejecutaron otras evaluaciones y que las pruebas se limitaron al uso real con el cliente Mixdog.

## Requisitos de hardware

- VRAM estimada: 13,7 GB en la GPU con la configuracion de ejemplo (expertos en NVFP4, proyecciones densas Q6_K/Q8_0, KV cache int8, contexto de 524.288 tokens). Los 7,4 GB de expertos que no caben en la tarjeta se mantienen en RAM del sistema.
- Memoria del sistema: el autor emplea 128 GB de DDR4; el archivo completo ocupa 42,3 GiB, por lo que se recomienda al menos 64 GB de RAM y preferiblemente 128 GB para margen.
- GPU recomendadas: NVIDIA RTX 5060 Ti de 16 GB (probada por el autor, arquitectura Blackwell, `CMAKE_CUDA_ARCHITECTURES=120`). Cualquier GPU con 16 GB o mas y soporte CUDA 13 puede servir; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5060 Ti, con parte de los expertos en RAM.
- Opciones de despliegue: exclusivamente el motor Basalt (version 0.7.1 o superior; 0.7.0 requiere `"prefill": "512"` por el bug basalt#1540; 0.6.2 no soporta Qwen4). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato `.basalt`.
- Latencia y throughput: aproximadamente 87 tokens/s en respuesta corta, medido con contexto de 262.144 tokens sobre la configuracion de referencia (i9-14900K, 128 GB DDR4, RTX 5060 Ti 16 GB, Windows).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt | 35B totales / 3B activos | 524.288 tokens (config. Basalt) | Apache 2.0 | `.basalt` | Rechazos reducidos, vision y MTP incluidos |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la informacion | Apache 2.0 | Safetensors (BF16) | Modelo original sin ablacion; rechazos 88/100 |
| Otras variantes Heretic de Qwen4 | No disponible | No disponible | Apache 2.0 (presumible) | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion facilitada. La comparacion con el modelo base es la unica sustentada por datos de la model card.

## Limitaciones y advertencias

- La reduccion de rechazos es deliberada y muy agresiva (94% menos en el conjunto de evaluacion). El modelo puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en produccion sin filtros externos y revision humana.
- La evaluacion de rechazos se basa en una comprobacion de frases sobre prompts en ingles; no cubre otros idiomas ni mide calidad de las respuestas mas alla de la divergencia KL.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la ablacion puede aumentar la confianza en respuestas incorrectas al eliminar mecanismos de cautela.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta evaluado y puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado.
- Dependencia exclusiva del motor Basalt: no hay pesos en safetensors ni GGUF, lo que limita la portabilidad y obliga a compilar Basalt desde el PR #1263 o usar la release 0.7.1 o posterior.
- El rendimiento medido (87 tokens/s) corresponde a una configuracion concreta y a un contexto de 262.144 tokens; con contextos mayores o hardware inferior la latencia puede aumentar significativamente.
- El modelo incluye la torre de vision y el drafter MTP, pero no se documentan evaluaciones especificas de calidad en tareas multimodales.
- La model card menciona el fallecimiento del creador de Heretic, Philipp Emanuel Weidmann, en noviembre de 2026; el mantenimiento futuro de la herramienta Heretic no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Basalt (motor de inferencia): https://github.com/jesdga95/basalt
- PR de soporte Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/pull/1263
- Commit de referencia de Basalt: https://github.com/jesdga95/basalt/commit/4dbca9c
- Issue basalt#1540 (perdida de cola de prompts largos en 0.7.0): https://github.com/jesdga95/basalt/issues/1540
- Cliente de agentes Mixdog: https://github.com/tribgames/mixdog
