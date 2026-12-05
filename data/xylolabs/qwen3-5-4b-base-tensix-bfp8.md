# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tensix-BFP8 es una cuantización de los pesos de Qwen/Qwen3.5-4B-Base realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo no introduce cambios en la arquitectura ni en el entrenamiento: se limita a recomprimir las matrices del transformer original en formatos de bloque en coma flotante (block floating point, BFP) compatibles con las unidades de cómputo de los NPU Tensix, mediante un pipeline de cuantización tipo GPTQ propio del autor.

El modelo base, de la familia Qwen3.5 del equipo Qwen, es un transformer multimodal de aproximadamente 5.300 millones de parámetros totales (5.295.564.288 según los safetensors) con pipeline image-text-to-text y una arquitectura híbrida que combina atención y capas DeltaNet. Es un modelo *base*: no está ajustado por instrucciones, por lo que su función es la continuación de texto, aunque su tokenizador conserva la plantilla de chat del modelo original.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de ~5B con contexto multimodal sobre hardware Tenstorrent sin GPU, con dos variantes de cuantización (bfp8 y bfp4) que reducen el peso empaquetado a 5,065 GB y 3,283 GB respectivamente, frente a los 8,41 GB en BF16. Por otro, el autor publica métricas de divergencia KL frente a BF16, lo que facilita evaluar la pérdida de calidad de cada formato antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (atención + DeltaNet) del modelo base Qwen3.5-4B-Base; cuantización block floating point para Tensix |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (bfloat4_b / bfloat8_b mixto), bfp8 (bfloat8_b); referencia BF16 y Q4_K_M de llama.cpp |
| Idiomas soportados | no disponible (la evaluación KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`), más scripts `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura del base Qwen3.5-4B-Base: un transformer con capas de atención y capas DeltaNet (mecanismo de estado recurrente lineal), lo que explica que la model card distinga entre pesos de atención, MLP y DeltaNet a la hora de asignar formatos de cuantización. No se ha reentrenado ni ajustado el modelo; el trabajo de Xylolabs consiste en una cuantización post-entrenamiento con asignación de formato por módulo.

La cuantización usa block floating point con GPTQ y se materializa en dos configuraciones. En `bfp8/`, atención, DeltaNet y MLP se almacenan en bfloat8_b y el resto en bf16/float32, con un tamaño empaquetado de 5,065 GB y una KL media de 0,00072 frente a BF16. En `bfp4/`, atención, MLP y DeltaNet (excepto las matrices a/b) usan bfloat4_b, las a/b de DeltaNet usan bfloat8_b y el resto queda en bf16/float32, con 3,283 GB y una KL media de 0,03398. La evaluación KL cubre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano) y fija como referencia Q4_K_M de llama.cpp (2,783 GB, KL 0,02929), con un límite de KL media de 1,5 veces esa referencia. No se detallan los datos de entrenamiento originales del modelo base ni si hubo RLHF/DPO, ya que esta ficha describe únicamente la versión cuantizada.

## Capacidades

- Generación de texto y continuación de texto: es un modelo base, no instruction-tuned, por lo que su uso natural es completar secuencias, no seguir instrucciones.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, heredado del base Qwen3.5-4B-Base.
- Razonamiento y código: capacidades heredadas del modelo base, sin datos específicos publicados en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base no está alineado para uso agéntico.
- Capacidades multilingües: no disponibles como lista oficial; la evaluación de cuantización incluye inglés y coreano.
- Capacidad especial: ejecución nativa en NPU Tenstorrent Tensix mediante ttnn, con round-trip verificable entre pesos safetensors y tensores Tensix (`pack_tensix.py`, `verify_grid.py`).
- Compatibilidad con transformers: se puede cargar con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"`, aunque el formato BFP está pensado para Tensix.

## Casos de uso

- Despliegue en hardware Tenstorrent sin GPU: cargar la carpeta `bfp8/` en un Wormhole o Blackhole permite servir un modelo de ~5B con pérdida de calidad mínima (KL 0,00072), útil en entornos donde no hay GPUs NVIDIA o AMD disponibles.
- Prototipado de pipelines multimodales en NPU: al ser image-text-to-text, sirve para validar flujos de imagen y texto sobre tt-metal/ttnn antes de escalar a modelos mayores de la familia Qwen3.5.
- Evaluación de cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad de los pesos, lo que convierte el repo en una referencia para medir el impacto de bfloat4_b y bfloat8_b en la calidad.
- Generación de texto en lote sobre aceleradores de bajo consumo: con 3,283 GB en bfp4 y 5,065 GB en bfp8, el modelo cabe en la memoria DRAM de un NPU Tensix y puede usarse para tareas de continuación de texto a gran escala.
- Investigación en eficiencia de hardware: comparar la KL de bfp4 (0,03398) y bfp8 (0,00072) frente a Q4_K_M (0,02929) permite estudiar el compromiso entre tamaño y fidelidad en formatos de bloque.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio, siempre que el pipeline de entrenamiento soporte los formatos BFP o se parta de los pesos BF16 originales.
- Integración en CI/CD de validación de modelos: los scripts de verificación permiten automatizar comprobaciones de integridad de pesos en cada release del repo.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Referencia |
|---|---|---|---|
| bfp8 | 5,065 | 0,00072 | KL sobre 8.188 posiciones (WikiText-2 test, Wikipedia coreano) |
| bfp4 | 3,283 | 0,03398 | KL sobre 8.188 posiciones (WikiText-2 test, Wikipedia coreano) |
| BF16 (base) | 8,41 | 0 | Referencia |
| Q4_K_M (llama.cpp) | 2,783 | 0,02929 | Referencia de límite (1,5x) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica GPU; el modelo está diseñado para la DRAM de NPU Tensix. Como referencia, en BF16 ocupa 8,41 GB, en bfp8 5,065 GB y en bfp4 3,283 GB empaquetados.
- GPU recomendadas: no disponibles para esta variante; el repo está orientado a Tenstorrent Wormhole y Blackhole. La carga con transformers en bfloat16 requeriría una GPU con al menos ~10-11 GB de VRAM (no confirmado en la información).
- ¿Cabe en consumer GPU? En bfloat16 probablemente sí en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090), pero no es el objetivo del repo y no se documenta.
- Opciones de despliegue: ttnn / tt-metal (nativo), tt-forge; carga estándar con transformers (AutoModelForCausalLM) en bfloat16; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 (bfp8) | 5,30B | no disponible | safetensors BFP8, 5,065 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-Base-Tensix-BFP4 (bfp4) | 5,30B | no disponible | safetensors BFP4, 3,283 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (BF16) | 5,30B | no disponible | safetensors BF16, 8,41 GB | Apache 2.0 | Hugging Face |
| Q4_K_M (llama.cpp) | 5,30B | no disponible | GGUF, 2,783 GB | Apache 2.0 (heredada) | Hugging Face / llama.cpp |

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no sigue instrucciones ni mantiene diálogos de forma fiable; la plantilla de chat del tokenizador no implica alineación.
- La cuantización introduce pérdida de calidad medible: bfp4 tiene una KL media de 0,03398, superior a la referencia Q4_K_M (0,02929), aunque dentro del límite de 1,5x fijado por el autor.
- La evaluación KL se limita a inglés y coreano y a 8.188 posiciones; no cubre código, matemáticas ni otros idiomas, por lo que la calidad en esos dominios no está verificada.
- Riesgo de alucinación: inherente a un modelo base de ~5B sin alineación; no hay datos específicos de esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios y la atribución a Xylolabs y al equipo Qwen.
- Dependencia de hardware: el formato BFP está pensado para Tensix; fuera de tt-metal/ttnn la utilidad práctica es limitada y la carga en transformers se hace en bfloat16, no en BFP nativo.
- Idiomas soportados no documentados oficialmente; la lista de idiomas del modelo base no se incluye en esta ficha.
- Longitud de contexto no disponible en la información proporcionada.
- No se han publicado benchmarks de tareas, latencias ni throughput; no se debe asumir rendimiento sin medirlo en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
