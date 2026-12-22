# TOWIN-AI/Mistral-Medium-3.5-NVFP4

## Resumen

TOWIN-AI/Mistral-Medium-3.5-NVFP4 es un checkpoint cuantizado en formato NVFP4 (empaquetado de pesos de 4 bits con escalas por bloque y escala global) distribuido en 90 shards de `safetensors`, con un total declarado de 80.317.202.336 bytes (~80,3 GB) en disco. Lo publica el usuario TOWIN-AI (Enmanuel Torras Mata, CEO de TOWINIA) bajo licencia Apache 2.0 y con etiqueta de arquitectura `mistral3`, lo que indica que deriva de la familia Mistral 3.x de Mistral AI. El pipeline declarado es `text-generation`.

El interés del repositorio es principalmente práctico: ofrece una versión comprimida a 4 bits de un modelo de gran tamaño para reducir el requisito de VRAM frente al checkpoint en precisión nativa. La model card indica que el modelo se ha probado en una NVIDIA RTX 6000 Blackwell de 96 GB y que requiere un runtime capaz de interpretar los nombres de pesos no estándar (`weight_packed`, `weight_scale`, `weight_global_scale`).

No obstante, la información pública del repositorio es muy escasa: no se detallan el número de parámetros, la longitud de contexto, los idiomas soportados, los datos de entrenamiento ni resultados de benchmarks. El recuento de parámetros figura como no verificado y no debe inferirse a partir del tamaño de los pesos ni usarse para estimar VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral 3 (`mistral3` en tags); detalles internos no disponibles |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits empaquetado, con `weight_scale` y `weight_global_scale`); tag adicional `8-bit` y `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` fragmentado en 90 shards (`model-00001.safetensors` a `model-00090.safetensors`) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La etiqueta `mistral3` y el nombre del repositorio apuntan a un transformer decoder-only de la familia Mistral 3.x, pero la model card no aporta detalles sobre número de capas, dimensiones ocultas, tipo de atención, ni si emplea mezcla de expertos. Tampoco se documenta el proceso de entrenamiento: no hay información sobre tokens de preentrenamiento, composición del dataset, ajuste fino supervisado, RLHF/DPO ni técnicas de alineación.

La innovación técnica documentada es exclusivamente la cuantización: el checkpoint almacena pesos empaquetados (`weight_packed`) junto con escalas por bloque (`weight_scale`) y una escala global (`weight_global_scale`), un esquema típico de cuantización de punto flotante de 4 bits (NVFP4) orientado a GPUs NVIDIA Blackwell. El índice `model.safetensors.index.json` mapea cada tensor a su shard correspondiente e incluye `lm_head.weight` y `model.language_model.embed_tokens.weight` en los shards finales. Al usar nombres de pesos no estándar, el modelo exige un runtime específicamente compatible con este formato de cuantización.

## Capacidades

- Generación de texto conversacional (tag `conversational` y pipeline `text-generation`).
- Razonamiento y generación de código: capacidades esperables por su origen en la familia Mistral 3, aunque no están documentadas en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, visión, audio): no documentadas. La presencia de `model.language_model.embed_tokens.weight` sugiere una estructura con submódulo de lenguaje, pero no se confirma ningún módulo multimodal.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU Blackwell de 96 GB: el checkpoint cabe íntegro en una RTX 6000 Blackwell, lo que permite servir el modelo en un único dispositivo sin sharding de inferencia, dejando margen para caché KV y contexto adicional.
- Evaluación de cuantización NVFP4: útil como referencia para medir la degradación de calidad respecto al checkpoint en precisión nativa y para validar runtimes que soporten `weight_packed`/`weight_scale`/`weight_global_scale`.
- Servicio de chat conversacional autoalojado: el tag `conversational` y la licencia Apache 2.0 permiten desplegarlo en entornos internos sin restricciones de uso comercial.
- Generación de texto en pipelines por lotes: al ser un modelo de solo texto, encaja en tareas de resumen, redacción y extracción de información ejecutadas offline.
- Base para ajuste fino con técnicas de cuantización (QLoRA sobre pesos NVFP4): requiere un runtime compatible y validar previamente la calidad del checkpoint.
- Investigación sobre eficiencia de memoria: permite comparar el consumo de VRAM y el throughput de NVFP4 frente a FP8/FP16 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente afirma que el modelo está "probado y funcional" y con "calidad de respuesta verificada", sin métricas, sin conjunto de evaluación y sin comparación con el checkpoint original.

## Requisitos de hardware

- VRAM estimada: ~80,3 GB solo para los pesos; hay que sumar el overhead del runtime, la caché KV y el contexto. La model card recomienda 96 GB de VRAM o más.
- GPU recomendadas: NVIDIA RTX 6000 Blackwell de 96 GB (probada por el autor); GPUs Blackwell de gama superior o configuraciones multi-GPU con ejecución distribuida.
- ¿Cabe en GPU de consumo? No. Ni siquiera una RTX 5090 (32 GB) o una RTX 4090 (24 GB) pueden alojar los pesos completos; solo sería viable con offload parcial a CPU/RAM, con una penalización severa de latencia.
- Opciones de despliegue: el autor indica que debe cargarse con un runtime compatible con el formato NVFP4 y los nombres de pesos no estándar. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la cuantización NVFP4 y el tag `compressed-tensors` apuntan a runtimes de NVIDIA (TensorRT-LLM) o a implementaciones que soporten ese esquema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificados de parámetros, contexto ni rendimiento de este checkpoint, por lo que no es posible establecer una comparativa cuantitativa fiable. La tabla siguiente recoge únicamente lo que se conoce del repositorio frente a lo que declara cada alternativa; los campos no documentados se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TOWIN-AI/Mistral-Medium-3.5-NVFP4 | no disponible | no disponible | Apache 2.0 | safetensors NVFP4, 90 shards, ~80,3 GB | Cuantización NVFP4, runtime específico |
| Checkpoint original Mistral 3.x (referencia) | no disponible | no disponible | no disponible | no disponible | No identificado en la información proporcionada |
| Alternativas cuantizadas de la misma familia | no disponible | no disponible | no disponible | no disponible | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- Información muy incompleta: no hay número de parámetros verificado, contexto, idiomas, datos de entrenamiento ni benchmarks. El recuento de parámetros del repositorio figura como no verificado y no debe usarse para estimar tamaño ni VRAM.
- Riesgo de alucinación: sin evaluaciones publicadas no es posible acotar la tasa de alucinación ni la degradación introducida por la cuantización NVFP4.
- Compatibilidad de runtime: los nombres de pesos no estándar (`weight_packed`, `weight_scale`, `weight_global_scale`) impiden cargar el modelo con herramientas convencionales; es necesario un runtime compatible, lo que reduce las opciones de despliegue.
- Requisito de hardware elevado: ~80,3 GB de pesos exigen GPUs de 96 GB o configuraciones multi-GPU; no es desplegable en hardware de consumo.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, y sin documentación de evaluación independiente; conviene tratar las afirmaciones de calidad de la model card como no verificadas.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano ni en otros idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial y modificación sin garantías; no obstante, el autor no ofrece soporte ni asume responsabilidad sobre el comportamiento del modelo en producción.
- Fecha de creación futura en los metadatos (2026-12-22): conviene verificar la procedencia y la integridad del repositorio antes de usarlo en entornos productivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TOWIN-AI/Mistral-Medium-3.5-NVFP4
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
