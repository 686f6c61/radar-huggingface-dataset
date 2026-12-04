# Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Este repositorio contiene una conversión de los pesos de `google/gemma-4-E4B-it-qat-q4_0-unquantized` optimizada para las NPU Tensix de Tenstorrent, publicada por Xylolabs. El modelo base es Gemma 4 E4B en su variante instruct, un modelo multimodal (any-to-any) de Google que procesa texto, imagen y audio. La conversión aplica GPTQ con una retícula de coma flotante por bloques (block floating point, BFP) de tipo `bfloat8_b` sobre las proyecciones de atención y MLP del decodificador, manteniendo en BF16 las torres de visión y audio, las cabezas, los embeddings y las normas.

El objetivo es doble: reducir el peso de los pesos del decodificador de 15,04 GB (BF16) a 11,279 GB empaquetados, y ofrecer tensores directamente empaquetables en el formato nativo de las NPU Tensix mediante `ttnn`, con una pérdida de calidad medida muy baja (KL media de 0,0014 frente a BF16 y 98,41 % de coincidencia top-1). Frente a una cuantización Q4_0 convencional de llama.cpp (5,155 GB, KL 0,0279, top-1 91,58 %), la conversión BFP8 es notablemente más fiel a costa de un mayor tamaño.

Es relevante porque demuestra una ruta de despliegue de un modelo multimodal de Google en hardware de inferencia alternativo (Tenstorrent), manteniendo la licencia Apache 2.0 del modelo base y publicando las herramientas de empaquetado y verificación. El contexto, el número de parámetros y la arquitectura interna del modelo base no se detallan en la información disponible de esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any): decodificador con atención y MLP, más torres de visión y audio; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) por GPTQ en proyecciones de atención y MLP; BF16 en cabezas, embeddings y normas; torres de visión y audio en BF16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`), empaquetables a `ttnn` para Tensix |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B-it, un modelo multimodal de la familia Gemma 4 de Google, descrito en el informe técnico arXiv:2607.02770. La variante E4B apunta a un tamaño compacto (el sufijo E4B sugiere un modelo de escala reducida, aunque el número exacto de parámetros no se especifica en la información disponible). El pipeline declarado es `any-to-any`, con torres dedicadas de visión y audio además del decodificador de lenguaje; el código de ejemplo usa `AutoModelForImageTextToText`, lo que confirma la entrada de imagen junto a texto.

El proceso de conversión de Xylolabs aplica GPTQ sobre las proyecciones lineales del decodificador (atención y MLP) para llevarlas a una retícula `bfloat8_b` de coma flotante por bloques, el formato que las NPU Tensix manejan de forma nativa. El resto de tensores (cabezas, embeddings, normas y torres de visión/audio) permanece en BF16. La model card reporta una verificación de precisión: la KL media frente a BF16 es de 0,0014 y la coincidencia top-1 del 98,41 %, con un criterio de aceptación de 0,05× KL que se supera. El repositorio incluye `pack_tensix.py` y `verify_grid.py` (de tensix-bfp-gptq v0.1.0) para empaquetar y verificar los tensores en el dispositivo, con opción `--device` para validar el round-trip por DRAM.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y coreano.
- Procesamiento de imagen (pipeline any-to-any, torre de visión en BF16).
- Procesamiento de audio (torre de audio en BF16).
- Razonamiento y respuesta a instrucciones en modo instruct (`-it`).
- Empaquetado y ejecución en NPU Tensix mediante `ttnn` con dtype `bfloat8_b`.
- Ejecución en PyTorch/Transformers con `device_map="auto"` y `dtype=torch.bfloat16`.
- No se documentan en la información disponible soporte de tool calling, agentes, modo thinking ni decodificación especulativa.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta `bfp8/` y empaquetar los tensores con `ttnn.as_tensor` en `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG` para ejecutar el decodificador en silicio Tensix, aprovechando que el formato `bfloat8_b` es nativo del hardware.
- Inferencia multimodal en servidores con Transformers: usar `AutoModelForImageTextToText` con `dtype=torch.bfloat16` para tareas de imagen-texto y audio-texto, manteniendo las torres en BF16 para preservar calidad.
- Validación de cuantización en pipelines de CI: ejecutar `verify_grid.py` y comparar la KL y el top-1 frente a BF16 para asegurar que una nueva conversión no degrada la calidad más allá del umbral de 0,05× KL.
- Asistentes conversacionales en inglés y coreano: el modelo está etiquetado para esos dos idiomas, por lo que encaja en productos de atención al cliente o asistentes internos en esos mercados.
- Investigación en hardware alternativo: comparar el rendimiento de BFP8-GPTQ frente a Q4_0 de llama.cpp (5,155 GB, top-1 91,58 %) en el mismo modelo base para estudiar el compromiso tamaño/fidelidad.
- Prototipado de aplicaciones any-to-any: usar la carpeta `bfp8/` como sustituto casi equivalente del BF16 (98,41 % top-1) en entornos con restricciones de memoria, reduciendo el peso del decodificador de 15,04 GB a 11,279 GB.

## Benchmarks y rendimiento

Datos de la model card (calidad de la cuantización frente a BF16):

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Top-1 (%) | Comprobacion |
|---|---:|---:|---:|---|
| `bfp8/` (BFP8 GPTQ) | 11,279 | 0,0014 | 98,41 | superada (0,05× KL) |
| BF16 (base) | 15,04 | 0 | 100 | referencia |
| Q4_0 (llama.cpp) | 5,155 | 0,0279 | 91,58 | referencia |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 11,279 GB para la carpeta `bfp8/` empaquetada; 15,04 GB para BF16; 5,155 GB para la alternativa Q4_0 de llama.cpp.
- GPU recomendadas: no especificadas en la información disponible; el ejemplo de Transformers usa `device_map="auto"` y `dtype=torch.bfloat16`, por lo que requiere GPU con soporte BF16.
- Hardware objetivo principal: NPU Tenstorrent Tensix con `ttnn` (apertura de dispositivo con `ttnn.open_device`, memoria en `DRAM_MEMORY_CONFIG`, layout `TILE_LAYOUT`).
- ¿Cabe en GPU de consumo? No disponible; con 11,279 GB de pesos más estados de activación y torres BF16, probablemente requiere GPU de 16 GB o más, pero no se confirma en la información proporcionada.
- Opciones de despliegue: Transformers (PyTorch), `ttnn` sobre Tensix, y herramientas `pack_tensix.py` / `verify_grid.py` del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Gemma 4 E4B BFP8 Tensix) | no disponible | no disponible | safetensors BFP8 + ttnn | apache-2.0 | 11,279 GB, KL 0,0014, top-1 98,41 % |
| google/gemma-4-E4B-it-qat-q4_0-unquantized (BF16) | no disponible | no disponible | safetensors BF16 | apache-2.0 | 15,04 GB, referencia |
| Q4_0 (llama.cpp) del mismo base | no disponible | no disponible | GGUF Q4_0 | apache-2.0 | 5,155 GB, KL 0,0279, top-1 91,58 % |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP8 introduce una degradación medible: KL media de 0,0014 y 1,59 puntos de caída en top-1 frente a BF16; no es una copia exacta del modelo base.
- El repositorio está orientado a Tensix; el uso en GPU/CPU requiere cargar la carpeta `bfp8/` con Transformers, no es un GGUF listo para llama.cpp u Ollama.
- Idiomas soportados limitados a inglés y coreano según las etiquetas; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en esta ficha.
- Solo hay dos versiones publicadas (2026-11-17 y 2026-11-29); el modelo tiene 0 descargas y 0 likes, por lo que la validación comunitaria es nula.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el `NOTICE` del repo para los cambios introducidos por la conversión.
- No se documentan límites de contexto, tool calling ni modo thinking; no asumir su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Código de conversión (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/e889353de041209696cf4932339613b5ebe5daa6
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/e889353de041209696cf4932339613b5ebe5daa6/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
