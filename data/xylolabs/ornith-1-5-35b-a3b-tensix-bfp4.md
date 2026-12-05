# Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tensix-BFP4 es una cuantización del modelo Ornith 1.5 35B A3B (desarrollado por ornith-ai) realizada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y ttnn. No se trata de un modelo nuevo, sino de una conversión de pesos que preserva la arquitectura del modelo base (un transformer MoE con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, según el sufijo A3B) y reduce el tamaño del checkpoint empaquetado a 21,218 GB.

La relevancia de esta publicación radica en que demuestra un flujo de cuantización block-floating-point (BFP) aplicado a expertos enrutados de un MoE, con métricas de fidelidad publicadas: una divergencia KL media de 0,058006 frente al BF16 de referencia, inferior a la de un Q4_K_M emparejado (0,079161), medida sobre 8.188 posiciones de texto en inglés y coreano. Es, por tanto, una pieza útil para quienes despliegan inferencia en hardware Tenstorrent y necesitan una alternativa de pesos de menor huella que el BF16 original.

El paquete es solo texto: se omiten los pesos de visión y de MTP (multi-token prediction) y se desactiva el drafting. El repositorio tiene 196 descargas y 0 likes en el momento de la consulta, con licencia MIT heredada del modelo base y componentes Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda componentes Qwen3.5 según la model card); decodificador de texto |
| Parametros totales | 34.660.610.688 (34,66 mil millones, dato de safetensors) |
| Parametros activos | A3B según nomenclatura del modelo base (aproximadamente 3 mil millones activos; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: expertos enrutados en bfloat4_b; atención, expertos compartidos y LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | en, ko (según etiquetas de la model card) |
| Licencia | MIT (modelo base); componentes Qwen3.5 heredados bajo Apache 2.0 |
| Formato de pesos | safetensors, con packing específico para Tensix (carpeta `text-bfp4/`) |
| Tamano empaquetado | 21,218 GB |
| Tamano del repo | 69,3 GB |
| Libreria | transformers (probado con Transformers 5.23.0 y PyTorch) |
| Hardware objetivo | Tenstorrent Tensix (tt-metal, ttnn) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 34,66 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que sitúa su coste de inferencia en el orden de un modelo denso de 3B. La model card indica que hereda componentes de Qwen3.5, lo que sugiere atención estándar con posibles mejoras de Qwen en las capas de atención y normalización, aunque el detalle exacto de la arquitectura no se documenta en esta ficha. El modelo base incluye pesos de visión y de predicción multi-token (MTP), que esta cuantización descarta explícitamente.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La intervención de Xylolabs es exclusivamente de cuantización: aplica block-floating-point sobre los expertos enrutados (bfloat4_b), mantiene atención, expertos compartidos y LM head en bfloat8_b, y deja el resto en bf16. El proceso se implementa con las herramientas `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0, que permiten empaquetar matrices de expertos y verificar el round-trip de los valores empaquetados contra la representación en punto flotante. La fidelidad se mide con KL sobre 8.188 posiciones de textos crudos en inglés y coreano.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano.
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (`apply_chat_template`), con soporte de modo thinking desactivable (`enable_thinking=False`).
- Generación determinista disponible (`do_sample=False`) para tareas de extracción y respuesta corta.
- Ejecución en dos backends: PyTorch/Transformers sobre GPU convencional y ttnn sobre Tensix.
- Capacidades de visión: no disponibles en este paquete (pesos omitidos).
- Predicción multi-token (MTP) y decodificación especulativa: desactivadas en este paquete.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base podría soportarlo, pero esta ficha no aporta evidencia.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. El paquete está pensado para cargarse con ttnn en NPUs Tensix, empaquetando matrices de expertos con `pack_tensix.py` y verificando con `verify_grid.py` antes de servir tráfico.
- Servicio de generación de texto en inglés y coreano: con 34,66B totales y ~3B activos, el coste por token es bajo para un modelo de esta familia, adecuado para APIs de chat o completado en producción.
- Respuestas cortas y deterministas: el ejemplo de la model card (responder solo con el nombre de la capital) ilustra el uso para extracción de entidades, clasificación y normalización de campos con `do_sample=False`.
- Evaluación de fidelidad de cuantización: el KL de 0,058006 frente a BF16 permite usar este checkpoint como referencia para comparar pipelines de cuantización BFP frente a Q4_K_M (0,079161) en tareas sensibles a la distribución de salida.
- Investigación en cuantización block-floating-point: útil para estudiar el impacto de bfloat4_b en expertos enrutados manteniendo atención y LM head en mayor precisión.
- Prototipado en GPU con Transformers: aunque el objetivo sea Tensix, el checkpoint se puede cargar con `AutoModelForCausalLM` y `device_map="auto"` en bf16 para validar comportamiento antes de portar a ttnn.
- Pipelines de solo texto donde la visión no es necesaria: al omitir pesos de visión y MTP, el paquete reduce la huella y simplifica el despliegue en entornos sin requisitos multimodales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media a BF16 (text-bfp4) | 0,058006 |
| KL media a BF16 (Q4_K_M emparejado) | 0,079161 |
| Posiciones evaluadas | 8.188 (textos crudos en inglés y coreano) |
| Tamano empaquetado | 21,218 GB |
| Tamano del repo | 69,3 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: el checkpoint empaquetado ocupa 21,218 GB; en bf16 con Transformers el peso completo ronda los 69 GB, por lo que se necesita al menos una GPU de 80 GB o sharding multi-GPU con `device_map="auto"`.
- GPU recomendadas para la ruta Transformers: A100 80 GB, H100 80 GB, o varias RTX 4090 (24 GB) con reparto de capas.
- GPU de consumo: no cabe en una RTX 4090 en bf16; en la ruta Tensix el objetivo no es GPU sino NPU.
- Despliegue en Tensix: tt-metal y ttnn, con empaquetado previo mediante `pack_tensix.py` y verificación con `verify_grid.py` (añadir `--device` para round-trip en dispositivo).
- Despliegue en GPU: Transformers 5.23.0 con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tensix-BFP4 | 34,66B | ~3B (A3B) | no disponible | BFP4/BFP8/bf16 | MIT | Tenstorrent Tensix |
| Ornith-1.5-35B-A3B (BF16) | 34,66B | ~3B (A3B) | no disponible | bf16 | MIT | GPU |
| Q4_K_M emparejado (referencia de la model card) | 34,66B | ~3B (A3B) | no disponible | Q4_K_M | MIT | GPU/CPU |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes; la única comparación publicada es la KL frente a BF16.

## Limitaciones y advertencias

- Solo texto: los pesos de visión y de MTP están omitidos y el drafting está desactivado; no es un modelo multimodal ni admite decodificación especulativa en este paquete.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- Fidelidad no nula: la KL de 0,058006 implica desviaciones respecto a BF16, relevantes en tareas de alta precisión o generación larga.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: MIT para el modelo, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y copyright de Alibaba Cloud; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Dependencia de hardware: la ruta principal requiere NPUs Tenstorrent y el stack tt-metal/ttnn; el soporte en vLLM, llama.cpp u Ollama no está documentado.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas sin verificación previa.
- Repositorio con muy poca tracción (196 descargas, 0 likes) y cambios recientes en nombres de carpetas y pesos; conviene fijar una revisión concreta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
