# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo de lenguaje Ornith-1.5-35B-A3B, desarrollada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs con arquitectura tt-metal/ttnn). Se trata de una conversión de pesos de tipo block floating point que emplea el formato bfloat4_b para las matrices de expertos enrutados y bfloat8_b para atención, expertos compartidos y cabeza LM, manteniendo el resto en bf16. El resultado ocupa 21,2 GB empaquetados frente a los 69,3 GB del repositorio completo, con una divergencia media de KL de 0,058 respecto al modelo BF16 original sobre 8.188 posiciones en inglés y coreano.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), heredero de componentes Qwen3.5 según declara la propia model card. Esta versión es exclusivamente de texto: se han omitido los pesos de visión y de decodificación especulativa (MTP), y el drafting está deshabilitado, por lo que no debe esperarse capacidad multimodal ni decodificación especulativa en esta variante.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de cuantizaciones específicas para hardware no-GPU (NPUs Tenstorrent), un nicho en crecimiento para despliegue de inferencia con bajo consumo energético. La licencia MIT del modelo base, con componentes Qwen3.5 bajo Apache 2.0, facilita su uso comercial, aunque la model card no proporciona información sobre benchmarks de calidad más allá de la métrica de KL ni sobre la longitud de contexto soportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Ornith-1.5-35B-A3B con componentes Qwen3.5 |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (expertos enrutados), bfloat8_b (atención, expertos compartidos, LM head), bf16 (resto) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | MIT (modelo base); componentes Qwen3.5 bajo Apache 2.0; herramientas Xylolabs bajo Apache 2.0 |
| Formato de pesos | safetensors (carpeta `text-bfp4/`), empaquetado para ttnn |
| Tamano empaquetado | 21,218 GB |
| Divergencia KL media vs BF16 | 0,058006 (sobre 8.188 posiciones en inglés/coreano) |
| Libreria requerida | Transformers 5.23.0, PyTorch |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer de mezcla de expertos con 34.660 millones de parámetros totales y en torno a 3.000 millones activos por token, lo que permite un coste de inferencia por token comparable a un modelo denso de ~3B pese a la capacidad total. La model card indica herencia de componentes Qwen3.5 (atención y bloques asociados) bajo Apache 2.0, mientras que el resto de la arquitectura y el entrenamiento corresponden a ornith-ai. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución técnica de esta variante es la cuantización block floating point para Tensix: las matrices de los expertos enrutados se almacenan en bfloat4_b (4 bits por bloque con escala compartida) y las capas de atención, expertos compartidos y cabeza LM en bfloat8_b, manteniendo el resto en bf16. El empaquetado se realiza mediante las herramientas `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0, que permiten la conversión a tensores ttnn con layout TILE y verificación de round-trip. Se han eliminado los pesos de visión y de MTP, y la decodificación especulativa (drafting) está deshabilitada, por lo que la aceleración por speculative decoding no está disponible en esta variante.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano, con plantilla de chat estilo Qwen (`apply_chat_template`) y control mediante el flag `enable_thinking`.
- Razonamiento y generación de código heredados del modelo base Ornith-1.5-35B-A3B (no verificados de forma independiente en esta ficha).
- Soporte de modo "thinking" (etiquetas think) activable o desactivable en la plantilla de chat, según el ejemplo de la model card.
- Capacidad MoE con ~3B parámetros activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Inferencia sobre NPUs Tenstorrent Tensix mediante ttnn, además de ejecución estándar en PyTorch/Transformers con `device_map="auto"`.
- No incluye visión ni audio (pesos omitidos en esta variante).
- No incluye decodificación especulativa (MTP omitido y drafting deshabilitado).
- Soporte de tool calling y agentes: no confirmado en la información disponible para esta variante cuantizada.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: despliegue del modelo empaquetado en bfloat4_b/bfloat8_b sobre aceleradores Tensix para entornos con restricciones energéticas o de coste por vatio, aprovechando la reducción de 69,3 GB a 21,2 GB de pesos.
- Servicio de chat multilingüe inglés-coreano: uso de la plantilla de chat con `enable_thinking=False` para respuestas directas en atención al cliente o asistentes internos, limitado a los dos idiomas declarados.
- Generación de código en pipelines de desarrollo: integración vía Transformers 5.23.0 en herramientas de autocompletado o revisión, con la cautela de que el rendimiento en código no está validado en esta variante.
- Prototipado de investigación en cuantización: uso del par de scripts `pack_tensix.py` y `verify_grid.py` para estudiar el impacto de bfloat4_b/bfloat8_b en calidad (KL 0,058) y comparar con otras estrategias de cuantización.
- Evaluación de MoE de ~3B activos en hardware alternativo: banco de pruebas para medir throughput y latencia en Tensix frente a GPU, dado el tamaño manejable de 21,2 GB empaquetados.
- Razonamiento con modo thinking controlable: tareas de análisis o resolución de problemas donde se active el modo thinking mediante la plantilla, desactivándolo para consultas simples y reducir latencia.
- Despliegue en entornos con licencia permisiva: uso comercial interno gracias a la licencia MIT del modelo base y Apache 2.0 de los componentes heredados.

## Benchmarks y rendimiento

La model card solo publica la métrica de divergencia KL frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,058006 |
| Posiciones evaluadas | 8.188 |
| Idiomas de evaluacion | Inglés, coreano |
| Tamano empaquetado | 21,218 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: los pesos empaquetados suman 21,2 GB; en bf16 con `device_map="auto"` se requiere espacio adicional para activaciones y caché KV, por lo que se recomienda al menos 24-32 GB de memoria.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090, RTX 4090) con cuantización y offloading; no confirmado para GPUs de 16 GB.
- NPUs objetivo: Tenstorrent Tensix (tt-metal/ttnn), con soporte nativo de bfloat4_b y bfloat8_b en layout TILE.
- Cabe en GPU consumer: sí, en RTX 3090/4090 de 24 GB con gestión de memoria adecuada; en 16 GB requeriría offloading o cuantización adicional.
- Opciones de despliegue: Transformers 5.23.0 + PyTorch; ttnn para Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 (este) | 34,66B | ~3B | no disponible | MIT | Tensix / GPU | Cuantización BFP4/BFP8, solo texto, KL 0,058 |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 34,66B | ~3B | no disponible | MIT | GPU | Pesos BF16 completos, incluye visión y MTP |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | no disponible | Apache 2.0 | GPU | Origen de atención y bloques según la model card |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: los pesos de visión y de MTP se han omitido, por lo que no hay capacidades multimodales ni decodificación especulativa.
- Idiomas limitados a inglés y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantización bfloat4_b en expertos enrutados introduce una divergencia media de KL de 0,058 frente a BF16, lo que puede degradar tareas sensibles a precisión (matemáticas, código, razonamiento largo).
- No se han publicado benchmarks de tareas, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.
- Longitud de contexto no documentada en esta variante; no asumir la del modelo base sin verificación.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Requiere Transformers 5.23.0 y, para Tensix, las herramientas ttnn y tensix-bfp-gptq v0.1.0; la compatibilidad con otras versiones no está garantizada.
- La licencia MIT del modelo base convive con componentes Qwen3.5 bajo Apache 2.0; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- El repositorio tiene 196 descargas y 0 likes en el momento de la consulta, lo que sugiere validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks comparativos: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
