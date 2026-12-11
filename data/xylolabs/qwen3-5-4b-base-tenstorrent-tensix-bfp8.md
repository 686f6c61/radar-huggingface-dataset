# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantización del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de los pesos originales de Qwen en formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con el stack tt-metal/ttnn/tt-forge. El repositorio incluye tanto los pesos en formato de rejilla (grid) como versiones empaquetadas en tiles de Tensix, listas para cargarse con tensix-runner.

El modelo base subyacente es un transformer multimodal de Qwen con capacidades de image-text-to-text, aunque esta ficha se centra en el artefacto cuantizado. El dato real de safetensors indica 5.295.564.288 parametros totales, lo que incluye componentes de vision ademas del tronco de lenguaje de aproximadamente 4B. La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que facilita el despliegue de un modelo de ~4B en hardware de aceleracion no-GPU (las NPU Tensix de Tenstorrent), un nicho en crecimiento para inferencia de bajo consumo. La cuantizacion BFP8 mantiene una divergencia muy baja respecto a BF16 (KL media de 0.00072 sobre 8.188 posiciones), mientras que BFP4 reduce el tamano a costa de mayor perdida (KL media de 0.03398).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B-Base, multimodal image-text-to-text); pesos cuantizados en BFP4/BFP8 para Tensix |
| Parametros totales | 5.295.564.288 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4); componentes en bf16/float32; variantes packed en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (grid y packed), con scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base es un transformer de Qwen con capacidad multimodal (image-text-to-text), del cual este repositorio redistribuye los pesos. La cuantizacion aplicada por Xylolabs emplea block floating point en dos niveles: BFP8 (bfloat8_b) aplicado a atencion, DeltaNet y MLP, y BFP4 (bfloat4_b) aplicado a atencion, MLP y DeltaNet, con las proyecciones a/b de DeltaNet en bfloat8_b y el resto de componentes en bf16 o float32. La presencia de DeltaNet en la nomenclatura sugiere componentes de atencion lineal o hibrida en el modelo base, aunque la model card no detalla la arquitectura interna mas alla de las capas afectadas por la cuantizacion.

No se documentan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset) ni procesos de RLHF/DPO para el modelo base, mas alla de que se trata de un modelo pretrained sin instruction tuning. La innovacion tecnica destacable es el empaquetado de pesos en tiles de Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`), que almacena los mismos valores que las carpetas grid pero en bytes de tile, cargables directamente con tensix-runner. La verificacion tensor a tensor confirma identidad salvo el signo del cero (-0.0 carga como +0.0). Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar los pesos, con opcion `--device` para round-trip en hardware.

## Capacidades

- Generacion de texto autoregresiva: el modelo es pretrained y continua texto; no esta ajustado para instrucciones.
- Capacidad multimodal image-text-to-text heredada del modelo base (pipeline_tag).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado; al ser pretrained base, no esta optimizado para ello.
- Capacidades multilingues: no especificadas; la evaluacion de cuantizacion cubre ingles y coreano.
- Modo thinking: no disponible en la informacion; no se mencionan etiquetas think.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Compatibilidad con Hugging Face Transformers (carga en bfloat16 con device_map).

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en NPU Wormhole o Blackhole usando las carpetas packed y tensix-runner, aprovechando el formato de tiles nativo para evitar conversion en tiempo de ejecucion.
- Fine-tuning sobre modelo base: partir de los pesos BFP8 como inicializacion para tareas especificas (clasificacion, extraccion, generacion de dominio) en entornos con aceleradores Tensix.
- Experimentos de aprendizaje en contexto: usar el modelo pretrained para evaluar few-shot prompting sin ajuste, dado que conserva la plantilla de chat del base aunque no este instruido.
- Investigacion en cuantizacion: comparar la divergencia KL de BFP4 frente a BFP8 (0.03398 frente a 0.00072) para estudiar el impacto del block floating point en modelos multimodales de ~4B.
- Procesamiento de texto en ingles y coreano: la validacion KL sobre WikiText-2 y Wikipedia coreana respalda su uso en estas lenguas para tareas de continuacion de texto.
- Despliegue de bajo consumo en el borde: el tamano empaquetado de BFP4 (3.283 GB sin packed, 5.476 GB packed) permite ejecutar el modelo en dispositivos con memoria limitada frente a los 24.8 GB del repo completo.
- Validacion de pipelines de cuantizacion: emplear `verify_grid.py` y `pack_tensix.py` como referencia para auditar la fidelidad de pesos cuantizados antes de produccion.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion (KL media respecto a BF16 sobre 8.188 posiciones de texto en ingles y coreano), no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Tamano packed (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 3.283 | 0.03398 |
| Xylolabs BFP4 packed (`bfp4-packed/`) | 5.476 | 0.03398 |
| Xylolabs BFP8 (`bfp8/`) | 5.065 | 0.00072 |
| Xylolabs BFP8 packed (`bfp8-packed/`) | 7.258 | 0.00072 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: BFP4 packed ocupa 5.476 GB y BFP8 packed 7.258 GB; las versiones grid son 3.283 GB y 5.065 GB respectivamente. El repo completo pesa 24.8 GB.
- GPU recomendadas: no aplica como destino principal; el modelo esta optimizado para NPU Tensix (Wormhole, Blackhole). Para carga en Transformers se usa bfloat16 con device_map auto, lo que requiere memoria equivalente a un modelo de ~5.3B en bf16 (aproximadamente 10-11 GB).
- Compatibilidad con GPU de consumo: en bf16 podria caber en GPUs de 16 GB o mas (por ejemplo, RTX 4080/4090) para inferencia basica; no confirmado en la informacion.
- Opciones de despliegue: ttnn / tt-metal / tt-forge con tensix-runner (commit 1cd8d64 o posterior); Hugging Face Transformers para carga en CPU/GPU; vLLM y SGLang mencionados como compatibles con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Destino |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 (este) | 5.295.564.288 | no disponible | BFP4/BFP8 | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3.5-4B-Base | ~4B (tronco) | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Alternativas cuantizadas GGUF (Q4_K_M) | ~4B | no disponible | Q4_K_M | depende del base | CPU/GPU |

La model card cita Q4_K_M como referencia de limite de KL (1.5 veces su valor), pero no se ofrecen datos numericos de ese rival en la informacion disponible. No se dispone de comparativas de rendimiento en tareas con otros modelos.

## Limitaciones y advertencias

- Modelo pretrained sin instruction tuning: no responde a instrucciones de forma fiable; requiere ajuste o prompting adecuado.
- La cuantizacion BFP4 introduce una divergencia notable (KL 0.03398) frente a BFP8 (0.00072); para tareas sensibles a precision conviene usar BFP8.
- Idiomas soportados no documentados; la validacion se limita a ingles y coreano.
- Longitud de contexto no especificada en la informacion disponible.
- Dependencia de hardware y software especificos: las carpetas packed requieren tensix-runner 1cd8d64 o posterior y el stack tt-metal/ttnn.
- Riesgo de alucinacion inherente a modelos de lenguaje pretrained, no mitigado por RLHF en esta variante.
- Sesgos: no documentados; heredados del dataset de entrenamiento del modelo base, no disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de LICENSE y NOTICE con los cambios realizados.
- El modelo base tiene capacidades multimodales, pero la model card no detalla el rendimiento de la parte de vision tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Qwen Chat: https://chat.qwen.ai
