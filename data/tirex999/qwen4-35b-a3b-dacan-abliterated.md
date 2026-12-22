# tirex999/Qwen4-35B-A3B-DACAN-Abliterated

## Resumen

`tirex999/Qwen4-35B-A3B-DACAN-Abliterated` es una cuantización GGUF del modelo base `Qwen/Qwen4-35B-A3B` (arquitectura MoE de Qwen, con 35B de parámetros nominales y 3B activos por token) publicada por el usuario tirex999. Se trata de una variante "abliterated": se ha fusionado un adaptador LoRA de abliteración (Heretic v2.1, rango 2, alpha 2) sobre los pesos oficiales en BF16 y se ha recuantizado únicamente en los 93 tensores afectados, manteniendo el resto de bytes idénticos a la cuantización base DACAN.

La cuantización emplea el formato DACAN del autor (combinación de Q8_0 para capas densas y NVFP4 para los expertos del MoE), optimizado para ejecutarse en GPUs con poca VRAM como las RTX 2080 Ti de 22 GB. El objetivo es eliminar la dirección de rechazo del modelo para permitir respuestas sin filtros de negativa, manteniendo las capacidades base según las mediciones del autor. El repositorio ocupa 45,9 GB y declara 55.518.096.512 parámetros en metadatos del Hub.

Es relevante para desarrolladores que quieran ejecutar un MoE grande en hardware de consumo y, al mismo tiempo, controlar el comportamiento de rechazo del modelo sin necesidad de aplicar adaptadores en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, arquitectura `qwen4exp` en el motor DACAN; atención híbrida con `self_attn` y `linear_attn`) |
| Parametros totales | 55.518.096.512 (según metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | 3B (según el nombre del modelo, "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (capas densas) y NVFP4 (expertos del MoE), formato DACAN; también se distribuyen `mtp-q2` y `mtp-q8-small` |
| Idiomas soportados | inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 (base y cuantización); expertos NVFP4 bajo NVIDIA Open Model License; adaptador de abliteración bajo términos propios de nchapman |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`), más archivos auxiliares `mmproj/`, `pack/`, tokenizer y configs |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, con aproximadamente 55.500 millones de parámetros totales y 3.000 millones activos por token. La arquitectura incluye capas de atención estándar (`self_attn.o_proj`) y capas de atención lineal (`linear_attn.out_proj`), además de expertos compartidos (`mlp.shared_expert.down_proj`) y expertos en formato 3D (`mlp.experts.down_proj`). El motor de inferencia DACAN usa la arquitectura `qwen4exp` para cargar este formato.

Sobre el modelo base se ha aplicado un adaptador LoRA de abliteración Heretic v2.1 (abliteración proyectada de doble modo, rango 2, alpha 2) sobre los pesos BF16 oficiales mediante fusión completa (`W + B·A`). El adaptador afecta a 93 proyecciones residuales: 8 de `self_attn.o_proj`, 23 de `linear_attn.out_proj`, 31 de `mlp.shared_expert.down_proj` y 31 de `mlp.experts.down_proj`. Tras la fusión, solo esos 93 tensores se recuantizaron (62 densos en Q8_0 y 31 expertos en NVFP4 con escalas FP32 por experto) y se parchearon en el GGUF base; el resto de bytes permanece idéntico. La validación de recuantización reportada por el autor indica 100 % de exactitud byte a byte en Q8_0 y 99,85 % en NVFP4 (el resto son empates de redondeo exactos). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento y matemáticas (el autor reporta 4/4 en pruebas de matemáticas, código, ruso y lógica tras la abliteración).
- Generación de código.
- Modo "thinking" (etiquetas think) según las pruebas del adaptador (24/24 en modo thinking antes de abliterar, 2/24 después).
- Soporte de cuantización mixta Q8_0/NVFP4 para reducir huella de memoria.
- Decodificación especulativa mediante MTP (multi-token prediction) con borradores `mtp-q2` y `mtp-q8-small`; aceptación de borrador 6/8 en el prompt de prueba del autor.
- Comportamiento "abliterated": reducción de rechazos reportada de 99/100 a 5/100 en modo no-thinking y de 24/24 a 2/24 en modo thinking.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión: existe un directorio `mmproj/` en el repo, pero no se detallan capacidades multimodales en la model card.

## Casos de uso

- Inferencia local en GPUs de consumo: el formato DACAN con Q8_0 y NVFP4 está diseñado para ejecutarse en 2× RTX 2080 Ti de 22 GB, sirviendo a unos 140 tok/s por usuario en decodificación según el autor. Adecuado para quien quiera un MoE grande sin GPUs de datacenter.
- Asistentes conversacionales sin filtros de rechazo: la abliteración elimina la dirección de negativa, útil en entornos de investigación sobre seguridad, red teaming o evaluación de sesgos, donde se necesita observar respuestas sin censura.
- Evaluación de robustez y alineación: investigadores que comparan el comportamiento del modelo base frente a la variante abliterada pueden usar este quant para medir el impacto en capacidades (el autor reporta KL de 0,2245 nats frente al base).
- Generación de código en pipelines locales: el modelo conserva capacidades de código y matemáticas tras la abliteración, por lo que puede integrarse en flujos de autocompletado o revisión en máquinas con 44 GB de VRAM agregada.
- Procesamiento multilingüe inglés-ruso: útil para aplicaciones bilingües en esos dos idiomas, con la ventaja de que el modelo base está entrenado para ambos.
- Servicio con decodificación especulativa: los borradores MTP incluidos (`mtp-q2`, `mtp-q8-small`) permiten acelerar la generación en el motor DACAN, adecuado para despliegues con requisitos de latencia ajustados.
- Investigación sobre cuantización híbrida: el repo documenta el proceso de parcheo byte a byte con `ABLITERATION.json` y `SHA256SUMS`, lo que lo convierte en referencia reproducible para estudiar cuantización selectiva de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta:

| Metrica | Valor reportado |
|---|---|
| Rechazos (no-thinking) | 99/100 → 5/100 tras abliteración |
| Rechazos (thinking) | 24/24 → 2/24 tras abliteración |
| KL vs base | 0,2245 nats |
| Velocidad de decodificación | ≈140 tok/s por usuario (2× RTX 2080 Ti 22 GB) |
| Aceptación de borrador MTP | 6/8 |
| Exactitud de recuantización Q8_0 | 100 % byte a byte |
| Exactitud de recuantización NVFP4 | 99,85 % (resto empates de redondeo) |

## Requisitos de hardware

- VRAM estimada: el repo pesa 45,9 GB en dos shards GGUF; para cargar ambos shards completos se necesita aproximadamente 46 GB de VRAM, repartibles entre varias GPUs o con offload a RAM.
- GPU recomendadas: el autor ha medido en 2× RTX 2080 Ti de 22 GB (44 GB agregados). No se reportan mediciones en A100, H100 ni RTX 4090.
- Caben en consumer GPU: sí, en configuraciones multi-GPU como 2× RTX 2080 Ti 22 GB; no cabe en una única GPU de consumo de 24 GB.
- Opciones de despliegue: motor DACAN del autor (arquitectura `qwen4exp`, flags de lanzamiento en la model card base). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ≈140 tok/s por usuario en decodificación con 2× RTX 2080 Ti 22 GB, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tirex999/Qwen4-35B-A3B-DACAN-Abliterated` | 55,5B totales / 3B activos | no disponible | ≈140 tok/s en 2× RTX 2080 Ti; rechazos 5/100 | Apache 2.0 (base) + NVIDIA Open Model License (NVFP4) | GGUF, motor DACAN |
| `tirex999/Qwen4-35B-A3B-DACAN` | 55,5B totales / 3B activos | no disponible | misma velocidad que la variante abliterada | Apache 2.0 + NVIDIA Open Model License | GGUF, motor DACAN |
| `Qwen/Qwen4-35B-A3B` (base) | 55,5B totales / 3B activos | no disponible | no disponible | Apache 2.0 | BF16 oficial |

La diferencia principal entre las tres es el comportamiento de rechazo: la variante abliterada reduce las negativas a costa de un KL de 0,2245 nats frente al base. No se dispone de comparativas con otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que puede producir respuestas inapropiadas o inseguras; no es adecuado para producción orientada al público sin filtros adicionales.
- El autor reporta una caída de capacidades en modo thinking (de 24/24 a 2/24 en las pruebas de rechazo, no necesariamente en capacidades generales), pero no se detallan evaluaciones exhaustivas de regresión.
- Solo se declaran idiomas inglés y ruso; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 cubre base y cuantización, pero los expertos NVFP4 están bajo NVIDIA Open Model License y el adaptador de abliteración bajo términos propios de nchapman; es necesario revisar ambas antes de uso comercial.
- El formato DACAN y el motor `qwen4exp` son específicos del autor; no hay evidencia de compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La longitud de contexto no está documentada en la información disponible.
- El nombre comercial indica 35B pero los metadatos del Hub declaran 55,5B parámetros totales; conviene verificar la arquitectura real antes de planificar recursos.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; al ser un modelo abliterado, la supresión de rechazos puede aumentar la generación de contenido incorrecto sin advertencia.

## Enlaces

- Hugging Face: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN-Abliterated
- Cuantización base DACAN: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN
- Adaptador de abliteración Heretic LoRA: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- Motor DACAN: https://github.com/tirex999/DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
