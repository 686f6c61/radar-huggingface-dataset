# processreap/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantizacion GPTQ de 4 bits en pesos y 16 bits en activaciones del modelo Qwen4-35B-A3B, publicado por el usuario processreap bajo licencia Apache 2.0. El modelo original lo desarrolla Alibaba Cloud y combina una arquitectura MoE con atencion hibrida (sparse attention y linear attention), torre de vision y una cabeza MTP para decodificacion especulativa. Esta version reduce el checkpoint en disco de 113,6 GB a 63,8 GB manteniendo en BF16 las partes mas sensibles (embeddings, router, tabla n-gram, torre de vision y cabeza MTP).

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal de gran tamano con 56.823.261.843 parametros reales en safetensors; por otro, expone un checkpoint experimental cuyo cargador esta roto en Transformers y que nunca se ha servido con vLLM. El autor incluye un script (`load_workaround.py`) para sortear el fallo del loader, pero advierte que esa ruta descomprime todo a BF16 y requiere unos 110 GB de VRAM, por lo que no constituye un runtime de bajo consumo.

Se trata, por tanto, de un artefacto util para evaluacion y verificacion, no para produccion directa. La cuantizacion cubre 30.970 capas lineales (expertos enrutados, experto compartido, proyecciones de atencion sparse y linear) con GPTQ simetrico, grupo de 128 y calibracion de solo 233.601 tokens de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (sparse attention + linear attention), torre de vision y cabeza MTP; etiqueta `qwen4_moe` |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (int4 simetrico, group size 128, GPTQ); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que combina atencion sparse y linear attention, ademas de una torre de vision (pipeline `image-text-to-text`), una tabla n-gram por capa para embeddings de tokens, hyper-connections y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El checkpoint cuantizado conserva en BF16 la tabla n-gram, los embeddings de token y el `lm_head`, el router MoE y la compuerta del experto compartido, las hyper-connections, las proyecciones `in_proj_a`/`in_proj_b`, el indexer de atencion sparse, la torre de vision y la cabeza MTP.

La cuantizacion se realizo con llm-compressor 0.15.1.dev83 sobre una NVIDIA H200 (unos 42 minutos de GPTQ, pico de 72,3 GB de VRAM), usando 256 conversaciones de `HuggingFaceH4/ultrachat_200k` (`train_sft`) de hasta 1024 tokens, con un total de 233.601 tokens y solo texto. Se aplico `GPTQModifier(targets="Linear", scheme="W4A16")` sobre 30.970 capas lineales: todos los expertos enrutados (256 por capa en 40 capas), el experto compartido, las proyecciones `q/k/v/o` de atencion sparse y las proyecciones de atencion linear. No se documento entrenamiento adicional, RLHF ni DPO en esta version; los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con torre de vision conservada en BF16.
- Procesamiento de imagenes y texto combinados, aunque el autor no verifico el comportamiento con entrada de imagen.
- Razonamiento multi-paso y decodificacion especulativa mediante la cabeza MTP incluida.
- Soporte de contexto largo en el modelo base (longitud exacta no disponible); no verificado en esta cuantizacion.
- Capacidades multilingues del modelo base no documentadas en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente: no confirmadas en la informacion proporcionada.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Evaluacion de calidad de cuantizacion: cargar el checkpoint con `load_workaround.py` y medir perplejidad o cross-entropy frente al BF16 original para validar la receta GPTQ antes de adoptarla en un pipeline propio.
- Investigacion sobre compresion de MoE: estudiar como afecta la cuantizacion W4A16 a 30.970 capas lineales, incluidos expertos enrutados y experto compartido, con la receta y el `quantization_report.json` incluidos.
- Prototipado multimodal en un solo nodo H200: aprovechar los 63,8 GB en disco y la torre de vision intacta para experimentos de image-text-to-text, asumiendo que la ruta de carga descomprime a BF16 y exige unos 110 GB de VRAM.
- Desarrollo de conversores de formato: el checkpoint almacena los expertos como capas lineales individuales (`experts.N.gate_proj`, etc.) en lugar del layout 3-D empaquetado del original, lo que lo convierte en un caso de prueba para escribir scripts de conversion hacia otros runtimes.
- Reproduccion de la receta de cuantizacion: reutilizar `recipe.yaml` y la lista de ignorados para cuantizar otras variantes del mismo modelo base con llm-compressor.
- Analisis de robustez del loader: validar el comportamiento de Transformers 5.27.0.dev0 con checkpoints compressed-tensors de esta arquitectura y contribuir al arreglo del bug de concatenacion de la tabla n-gram.
- Benchmarking de perdida en texto corto: usar las 16 conversaciones de UltraChat como sanity check reproducible de la degradacion introducida por la cuantizacion.

## Benchmarks y rendimiento

El autor solo publica una comprobacion de calidad con cross-entropy y perplejidad sobre 16 conversaciones de UltraChat (hasta 512 tokens), no un benchmark de tareas:

| Modelo | Loss (nats/token) | Perplejidad |
|---|---|---|
| BF16 original | 2,4729 | 11,86 |
| W4A16 (este repo, medido tras cuantizar) | 2,4856 | 12,01 |
| W4A16 recargado desde estos ficheros | 2,4892 | 12,05 |

La diferencia entre las dos filas W4A16 (0,004) no esta explicada: la primera se midio en CPU y la segunda en GPU tras descompresion. Frente al original supone un aumento de perdida de entre el 0,5 % y el 0,7 %. No se han ejecutado evaluaciones de tareas ni comparacion con la release oficial FP8. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para la ruta verificada (Transformers con `load_workaround.py`): aproximadamente 110 GB, porque los pesos se descomprimen a BF16 denso.
- VRAM para inferencia a 4 bits: no medida; el autor no ha probado ningun runtime que mantenga los pesos en 4 bits.
- GPU usadas en la construccion: una NVIDIA H200 con pico de 72,3 GB durante el GPTQ.
- GPU recomendadas: H200 o A100 80 GB para la ruta BF16; no hay datos para consumer GPU.
- Cabe en consumer GPU: no confirmado; el tamano del checkpoint (63,8 GB) y la falta de runtime de 4 bits verificado lo hacen inviable en RTX 4090 de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: Transformers con el helper incluido; vLLM no probado (el soporte de la arquitectura era un PR abierto en el momento del build); llama.cpp, Ollama y TGI no documentados.
- Latencia y throughput: no disponibles.
- Nota de memoria: unos 41 GB del checkpoint corresponden a la tabla n-gram en BF16, que es una tabla de consulta; un runtime capaz de leerla desde disco necesitaria bastante menos memoria que el tamano del fichero, pero no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16 (este) | 56.823.261.843 | no disponible | W4A16 GPTQ, 63,8 GB | Apache 2.0 | Experimental, loader roto sin helper |
| Qwen/Qwen4-35B-A3B (original) | no disponible (nombre A3B) | no disponible | BF16, 113,6 GB | Apache 2.0 | Release oficial de Alibaba Cloud |
| Release oficial FP8 de Qwen4-35B-A3B | no disponible | no disponible | FP8 | Apache 2.0 | Mencionada por el autor, sin comparacion ejecutada |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Checkpoint experimental: `from_pretrained` falla en Transformers 5.27.0.dev0 por un bug de concatenacion de la tabla n-gram; solo carga con `load_workaround.py`.
- No se ha servido con vLLM en ninguna GPU; el soporte de la arquitectura era un PR abierto en el momento del build.
- El layout de expertos cambia respecto al original: se almacenan como capas lineales individuales, y un loader que espere el layout 3-D empaquetado necesitara conversion.
- La ruta de carga verificada descomprime a BF16 y exige unos 110 GB de VRAM; no es un runtime de bajo consumo.
- Calibracion solo de texto y corta (233.601 tokens, hasta 1024 tokens); el comportamiento con imagen y contexto largo no se ha comprobado.
- La validacion de calidad se limita a 16 conversaciones de UltraChat; no hay evaluacion de tareas.
- No se ha comparado con la release oficial FP8.
- La tokenizacion de calibracion uso el tokenizer de `tokenizer-compat/`; el tokenizer de referencia del original requiere `trust_remote_code` y puede diferir en IDs de tokens de control.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de verificacion en produccion desaconsejan su despliegue directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/processreap/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
