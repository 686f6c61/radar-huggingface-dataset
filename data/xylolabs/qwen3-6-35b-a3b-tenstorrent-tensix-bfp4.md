# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.6-35B-A3B realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen, con 35.951.822.704 parametros totales almacenados en safetensors y una designacion "A3B" que indica aproximadamente 3.000 millones de parametros activos por token. La cuantizacion emplea formato block-floating-point bfloat4_b (BFP4) para las capas de atencion, DeltaNet y los expertos enrutados y compartidos, manteniendo el resto en bf16.

El paquete resultante ocupa 20,991 GB empaquetado, frente a los 71,9 GB del repositorio completo, lo que lo hace desplegable en hardware Tensix con memoria DRAM limitada. La fidelidad de la cuantizacion se mide con una divergencia KL media de 0,05013 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M.

La relevancia actual del modelo radica en que demuestra un pipeline de cuantizacion especifico para aceleradores no-GPU (NPU Tensix), con verificacion de round-trip numerico mediante `ttnn.to_torch` y scripts de empaquetado (`pack_tensix.py`, `verify_grid.py`) liberados bajo Apache 2.0. El modelo base se presenta en el blog de Qwen como orientado a "agentic coding", y esta variante permite ejecutarlo fuera del ecosistema CUDA tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal DeltaNet y atencion estandar; pesos cuantizados para NPU Tensix |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el demo menciona variantes "traced_128" y "traced_128k", lo que sugiere ventanas de hasta 128k tokens en el entorno Tensix, sin confirmacion oficial) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y expertos enrutados/compartidos; bf16 en el resto; referencia Q4_K_M para control de calidad |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE con capas de atencion lineal DeltaNet combinadas con atencion estandar, segun se deduce de los nombres de pesos presentes en la cuantizacion (`linear_attn.in_proj_a`, entre otros). La designacion A3B implica que de los casi 36.000 millones de parametros totales solo se activan alrededor de 3.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. El pipeline declarado en Hugging Face es `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen-texto.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card facilitada: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica documentada en esta ficha corresponde al proceso de cuantizacion de Xylolabs: un esquema block-floating-point con formato bfloat4_b aplicado selectivamente a las capas mas sensibles (atencion, DeltaNet y expertos), verificacion de round-trip exacto entre tensores empaquetados en `ttnn` y su version en PyTorch, y una validacion de calidad mediante divergencia KL frente a BF16 con umbral relativo a Q4_K_M. El repositorio incluye los scripts `pack_tensix.py` y `verify_grid.py` para reproducir el empaquetado.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.6-35B-A3B.
- Procesamiento image-text-to-text segun el pipeline declarado, lo que implica capacidad de entrada de imagenes junto a texto.
- Capacidades de codificacion y "agentic coding", segun la denominacion del blog oficial del modelo base.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: inferido de la orientacion "agentic" del modelo base, sin detalle tecnico disponible.
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano, pero no se declara la lista completa de idiomas.
- Modo thinking: no confirmado en la informacion disponible.
- Inferencia en NPU Tensix (Wormhole, Blackhole) mediante `ttnn` y el stack `tt-metal` / `tt-forge`.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado especificamente para NPU Tensix, por lo que su uso principal es ejecutar Qwen3.6-35B-A3B en Wormhole o Blackhole sin depender de GPUs NVIDIA. El formato BFP4 y los 20,991 GB empaquetados permiten cargar los pesos en la DRAM del acelerador.
- Investigacion en cuantizacion de bajo bit: el par de scripts `pack_tensix.py` y `verify_grid.py`, junto con el round-trip exacto documentado, sirven como referencia reproducible para estudiar el impacto de BFP4 en un MoE de 36.000 millones de parametros.
- Evaluacion de fidelidad numerica: la metrica de KL media (0,05013) sobre 8.188 posiciones permite comparar variantes de cuantizacion y validar que una BFP4 se mantiene dentro de 1,5 veces la referencia Q4_K_M antes de desplegar en produccion.
- Prototipado de asistentes multimodales en entornos edge/acelerados: al declarar pipeline image-text-to-text, el modelo puede usarse para tareas de descripcion de imagenes o respuesta a preguntas visuales en infraestructura Tensix.
- Tareas de generacion de codigo asistida: dado el enfoque "agentic coding" del modelo base, puede integrarse en flujos de autocompletado o generacion de parches ejecutados sobre aceleradores Tensix en lugar de GPUs.
- Benchmarking de stacks alternativos: el modelo permite medir latencia y throughput de `tt-metal` v0.81.1 frente a implementaciones CUDA del mismo modelo base, usando el demo `text_demo.py` con las variantes `traced_128` y `traced_128k`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad publicado es la divergencia KL de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,05013 |
| Posiciones evaluadas | 8.188 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano |
| Limite de aceptacion | 1,5 veces la KL media de la referencia Q4_K_M |
| Tamano empaquetado | 20,991 GB |

## Requisitos de hardware

- VRAM/DRAM estimada: 20,991 GB de pesos empaquetados en BFP4; el modelo completo en BF16 requiere aproximadamente 71,9 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No es un modelo pensado para GPU, aunque la model card muestra un ejemplo de carga con `transformers` y `device_map="auto"` en `dtype="bfloat16"`.
- GPU consumer: no se documenta soporte ni rendimiento en GPUs consumer (RTX 4090, etc.); la carga en `transformers` requeriria de todos modos el equivalente a los 71,9 GB en BF16.
- Despliegue: `ttnn` sobre `tt-metal` (probado con v0.81.1), `tt-forge`, y el demo `models/demos/blackhole/qwen36/demo/text_demo.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 | 35.951.822.704 | ~3.000 millones | no disponible | Apache 2.0 | safetensors BFP4 para Tensix |
| Qwen/Qwen3.6-35B-A3B (base) | 35.951.822.704 | ~3.000 millones | no disponible | Apache 2.0 | safetensors BF16 |
| Referencia Q4_K_M (mencionada en la model card) | mismo modelo base | ~3.000 millones | no disponible | Apache 2.0 | cuantizacion GGUF Q4_K_M |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada por el autor; no se dispone de datos de rendimiento de tareas para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL media de 0,05013); no es una copia exacta del modelo original y puede degradar tareas sensibles a precision numerica.
- El umbral de calidad se define de forma relativa a Q4_K_M (1,5 veces su KL media), no como un limite absoluto de rendimiento en tareas.
- El modelo esta empaquetado para NPU Tensix; su uso fuera de ese hardware no esta documentado ni optimizado.
- No se detalla la lista de idiomas soportados; la evaluacion de cuantizacion solo cubre ingles y coreano.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que no es posible verificar el rendimiento real tras la cuantizacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero inherentes a cualquier modelo de lenguaje; deben evaluarse de forma independiente antes de produccion.
- El demo de Tensix requiere compilar `tt-metal` v0.81.1 y depende de la variante de contexto (`traced_128` frente a `traced_128k`); el soporte de contexto largo en Tensix no esta confirmado oficialmente.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero `NOTICE` con los cambios realizados por Xylolabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
