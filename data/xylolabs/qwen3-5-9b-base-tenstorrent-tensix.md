# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix es una cuantización del modelo base Qwen3.5-9B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y el comportamiento del original, pero sus pesos se han recomprimido en formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix procesa de forma nativa, reduciendo el peso en disco de los ~18 GB en bf16 hasta 7,965 GB (BFP4) o 11,422 GB (BFP8).

El interés práctico reside en que permite ejecutar un modelo de 9B parámetros con capacidades multimodales sobre aceleradores Tenstorrent, una alternativa a las GPU convencionales para despliegue en entornos de inferencia con requisitos de eficiencia energética. La cuantización se ha calibrado midiendo la divergencia KL frente al modelo en bf16 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Al ser una versión "Base", no está ajustada por instrucciones: su uso previsto es la continuación de texto, el ajuste fino (incluido LoRA) y la experimentación en investigación. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (atención, MLP y DeltaNet) según el modelo base Qwen3.5-9B-Base |
| Parametros totales | 9B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) para Tensix; mezcla de bf16/float32 en capas no cuantizadas |
| Idiomas soportados | no disponible (la calibración KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py, verify_grid.py) |
| Tamano del repo | 33,2 GB (BFP4 empaquetado: 7,965 GB; BFP8 empaquetado: 11,422 GB) |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) vía tt-metal, ttnn, tt-forge |
| Divergencia KL media vs bf16 | BFP4: 0,02453; BFP8: 0,00064 (8.188 posiciones, inglés y coreano) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B-Base, que combina capas de atención, MLP y DeltaNet (un mecanismo de atención lineal recurrente). La model card de Xylolabs no detalla el número de capas, dimensiones ocultas ni el volumen de tokens de entrenamiento del modelo original; esa información corresponde a la model card de Qwen, que en el extracto disponible solo anuncia mejoras en aprendizaje multimodal, eficiencia arquitectónica y escalado de aprendizaje por refuerzo, sin cifras concretas.

El trabajo de Xylolabs no reentrena el modelo: aplica una cuantización de tipo GPTQ adaptada a los formatos BFP del hardware Tensix. En la variante BFP4 se cuantizan atención, MLP y DeltaNet salvo los parámetros a/b de DeltaNet, que quedan en bfloat4_b para a/b y bfloat8_b para el resto; en BFP8 se cuantizan atención, DeltaNet y MLP en bfloat8_b, dejando el resto en bf16/float32. La calibración se valida con la divergencia KL frente a bf16 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de KL media de 1,5 veces la referencia Q4_K_M. El repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) para empaquetar las matrices en el formato Tensix y verificar la ida y vuelta de los valores empaquetados.

## Capacidades

- Generación de texto y continuación de texto (modelo base, sin ajuste por instrucciones).
- Procesamiento multimodal imagen-texto, según el pipeline declarado (image-text-to-text).
- Razonamiento y matemáticas heredados del modelo base, aunque sin garantías de formato conversacional al no estar ajustado por instrucciones.
- Soporte de plantilla de chat del modelo base en el tokenizador, con tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir ajuste fino tipo LoRA sin reentrenar embeddings.
- Ejecución nativa en NPU Tensix con formatos BFP4 y BFP8 mediante ttnn.
- Compatibilidad con Hugging Face Transformers para carga en bf16 y con el ecosistema de cuantización Tensix.
- Capacidades multilingües: no disponibles de forma explícita; la calibración cubre inglés y coreano.

## Casos de uso

- Ajuste fino con LoRA sobre el modelo base: los tokens de control entrenados permiten adaptar el modelo a tareas concretas sin reentrenar la gran tabla de embeddings, lo que reduce el coste de personalización.
- Despliegue en aceleradores Tenstorrent: el formato BFP4 (7,965 GB) permite servir el modelo en NPU Wormhole o Blackhole con menor huella de memoria que la versión bf16, útil en entornos con restricciones energéticas o de espacio.
- Investigación en cuantización: la comparación BFP4 frente a BFP8 con métricas KL medidas permite estudiar el compromiso entre compresión y fidelidad en hardware no GPU.
- Generación de texto en pipelines de preprocesado: al ser un modelo base, encaja en tareas de continuación, reescritura o aumento de datos donde no se requiere formato conversacional.
- Experimentación multimodal: el pipeline image-text-to-text permite probar tareas de descripción o razonamiento sobre imágenes en el mismo hardware Tensix.
- Prototipado de asistentes con plantilla de chat: la plantilla del tokenizador permite construir prototipos conversacionales antes de un ajuste fino específico.
- Validación de herramientas de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` sirven para verificar la corrección del pipeline de cuantización antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización:

| Variante | Tamano empaquetado (GB) | KL media vs bf16 |
|---|---|---|
| Xylolabs BFP4 | 7,965 | 0,02453 |
| Xylolabs BFP8 | 11,422 | 0,00064 |

Las métricas KL se calculan sobre 8.188 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, con un límite de 1,5 veces la KL media de la referencia Q4_K_M.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para memoria DRAM de NPU Tensix. En bf16 el modelo base ronda los 18 GB; las variantes empaquetadas ocupan 7,965 GB (BFP4) y 11,422 GB (BFP8).
- GPU recomendadas: no disponibles para este formato; el destino es Tenstorrent Wormhole o Blackhole.
- Compatibilidad con GPU de consumo: la carga en Transformers en bf16 requiere aproximadamente 18 GB de VRAM, por lo que encajaría en GPUs de 24 GB (RTX 3090/4090) o superiores; no se documenta soporte de cuantización BFP en CUDA.
- Opciones de despliegue: ttnn/tt-metal y tt-forge para Tensix; Hugging Face Transformers para carga en bf16; el modelo base es compatible con vLLM y SGLang según la model card de Qwen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tenstorrent-Tensix | 9B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (174 descargas) |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | safetensors bf16, GPU | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (variante instruct) | 9B | no disponible | safetensors, GPU | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y no debe usarse directamente como asistente conversacional sin ajuste previo.
- La cuantización BFP4 introduce una divergencia KL media de 0,02453 frente a bf16, mayor que la de BFP8 (0,00064); para tareas sensibles a la precisión conviene evaluar BFP8 o bf16.
- El formato está atado al hardware Tensix; no es un GGUF ni un formato estándar de GPU, por lo que su portabilidad fuera de Tenstorrent es limitada.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del modelo base en la información disponible.
- La calibración KL cubre solo inglés y coreano; el comportamiento en castellano no está validado.
- El repositorio ocupa 33,2 GB, por lo que la descarga completa requiere espacio considerable; conviene descargar solo la carpeta de la variante deseada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE por los cambios introducidos por Xylolabs.
- No hay resultados de benchmarks de tareas publicados para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwen.ai
