# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix es una versión cuantizada del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, adaptada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (NPUs). El modelo original, desarrollado por NVIDIA, es un transformer de tipo híbrido con arquitectura MoE (Mixture of Experts) de 30B parámetros totales y 3B activos por token, lo que lo sitúa en la categoría de modelos eficientes en inferencia. La versión de Xylolabs aplica cuantización de bloque en punto flotante (block floating point, BFP) para reducir el peso de 63,16 GB en BF16 a 19,533 GB en BFP4.

El problema que resuelve esta ficha es la portabilidad del modelo a hardware no convencional: Tenstorrent Tensix es una familia de NPUs con soporte para los formatos `bfloat4_b` y `bfloat8_b` a través de la pila `tt-metal`/`ttnn`. Xylolabs proporciona los pesos ya empaquetados en el directorio `bfp4/`, junto con scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) para validar la conversión. La cuantización mantiene una divergencia KL media de 0,0328 respecto al BF16 original sobre 8.188 posiciones de texto en inglés y coreano, un valor bajo que sugiere una degradación limitada de la calidad.

El modelo es relevante ahora porque permite desplegar un LLM de 30B con 3B activos en hardware de Tenstorrent, una alternativa a las GPU convencionales, con un peso en disco de menos de 20 GB y soporte para seis idiomas (inglés, español, francés, alemán, italiano y japonés). La licencia OpenMDW-1.1 del modelo base se mantiene, y la model card indica que se excluyen los tensores MTP opcionales (`num_nextn_predict_layers` es cero).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE (NemotronH); incluye capas Mamba-2 según la model card |
| Parámetros totales | 30B (según el nombre del modelo base) |
| Parámetros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (expertos enrutados `bfloat4_b`), BFP8 (`bfloat8_b` para atención, Mamba-2 in/out y experto compartido), resto en bf16/float32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (pipeline `text-generation`); pesos empaquetados para `ttnn` en `bfp4/` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia NemotronH, que combina capas de atención con capas Mamba-2 (state space model) y un bloque MoE con 30B parámetros totales y 3B activos. La model card de esta versión cuantizada menciona explícitamente "attention, Mamba-2 in/out and shared expert" como componentes diferenciados en el esquema de cuantización, lo que confirma la naturaleza híbrida. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada; corresponden a la model card del modelo base de NVIDIA.

La innovación técnica de esta versión es la cuantización de bloque en punto flotante (BFP) orientada a Tenstorrent Tensix. Los expertos enrutados se almacenan en `bfloat4_b` (4 bits por valor), mientras que las capas de atención, las proyecciones de entrada/salida de Mamba-2 y el experto compartido se mantienen en `bfloat8_b` (8 bits) para preservar precisión en las partes más sensibles. El resto de tensores permanece en bf16/float32. El repositorio incluye `quant4.json` con el formato por capa y `model.safetensors.index.json` con el mapa de pesos, lo que permite cargar cada matriz con el `dtype` correcto de `ttnn`. La model card reporta una KL media de 0,0328 frente al BF16, calculada sobre WikiText-2 test y Wikipedia en coreano.

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, italiano y japonés.
- Razonamiento y generación de código: capacidades heredadas del modelo base Nemotron, aunque no se detallan en la model card de esta versión.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: seis idiomas declarados en los metadatos.
- Capacidad especial: ejecución en NPUs Tenstorrent Tensix mediante `ttnn`, con formatos `bfloat4_b` y `bfloat8_b`.
- Exclusión de tensores MTP opcionales: `num_nextn_predict_layers` es cero, por lo que la decodificación especulativa multi-token no está disponible en esta versión.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado para cargarse directamente en NPUs Tensix con `ttnn.as_tensor`, lo que permite ejecutar un LLM de 30B en aceleradores no GPU con 19,5 GB de pesos.
- Investigación en cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y validar el round-trip de los valores, útil para estudiar el impacto de BFP4/BFP8 en la calidad.
- Generación de texto multilingüe en producción: con soporte para español, francés, alemán, italiano y japonés, puede integrarse en pipelines de contenido para mercados europeos y japoneses.
- Evaluación comparativa de cuantizaciones: la KL media de 0,0328 frente a BF16 y la comparación con Q4_K_M (0,0346) permiten usar este modelo como referencia en estudios de compresión.
- Prototipado en entornos con restricciones de memoria: el peso de 19,5 GB en BFP4 facilita el despliegue en nodos con DRAM limitada en NPUs Tensix.
- Sustitución de GPU en inferencia de bajo consumo: al ejecutarse en Tensix, puede reducir la dependencia de GPU en centros de datos con hardware mixto.
- Fine-tuning o adaptación posterior: al conservar la estructura del modelo base y usar Transformers 5.23.0 con `NemotronHForCausalLM`, puede servir como punto de partida para ajustes, aunque la cuantización BFP4 limita la precisión para entrenamiento.

## Benchmarks y rendimiento

| Métrica | BFP4 (esta versión) | Q4_K_M (llama.cpp) | BF16 (base) |
|---|---|---|---|
| Tamaño empaquetado (GB) | 19,533 | 25,431 | 63,16 |
| KL media vs BF16 | 0,0328 | 0,0346 | 0 |

La KL se calculó sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: 19,5 GB para los pesos en BFP4; el modelo base BF16 requiere 63,16 GB.
- GPU recomendadas: no aplica directamente, ya que la versión está orientada a NPUs Tenstorrent Tensix. Para el modelo base BF16 se necesitarían GPUs con al menos 80 GB (A100/H100) o varias GPUs.
- ¿Cabe en consumer GPU? La versión BFP4 no está pensada para GPU; el modelo base BF16 no cabe en GPUs de consumo. La versión Q4_K_M (25,4 GB) podría caber en GPUs con 32 GB o más, pero no se detalla en la información proporcionada.
- Opciones de despliegue: `ttnn`/`tt-metal` para Tensix; Transformers 5.23.0 con `NemotronHForCausalLM` para carga en CPU/GPU con `dtype="bfloat16"` y `device_map="auto"`; llama.cpp para la versión Q4_K_M.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix (esta ficha) | 30B / 3B | no disponible | OpenMDW-1.1 | safetensors BFP4/BFP8 para Tensix |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B / 3B | no disponible | OpenMDW-1.1 | safetensors BF16 |
| Versión Q4_K_M (llama.cpp) del mismo base | 30B / 3B | no disponible | OpenMDW-1.1 | GGUF Q4_K_M |
| Otros modelos MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base presentes en la información. No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0328 frente a BF16; aunque es baja, puede afectar a tareas sensibles a la precisión numérica.
- Los tensores MTP están excluidos (`num_nextn_predict_layers` = 0), por lo que no hay decodificación especulativa multi-token en esta versión.
- El modelo está diseñado para hardware Tenstorrent Tensix; su uso en GPU requiere cargar los pesos con Transformers y `dtype="bfloat16"`, lo que anula la ventaja de tamaño de la cuantización BFP4.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, lo que dificulta evaluar la calidad frente a alternativas.
- Sesgos conocidos: no disponibles en la información proporcionada; dependen del modelo base de NVIDIA.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Restricciones de licencia: OpenMDW-1.1; se debe consultar el archivo `LICENSE` y `NOTICE` para los términos exactos de uso comercial.
- La model card indica que se requiere Transformers 5.23.0 con `NemotronHForCausalLM`; versiones anteriores pueden no cargar el modelo correctamente.
- El repositorio tiene 147 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
