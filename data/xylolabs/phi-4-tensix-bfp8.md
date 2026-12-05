# Xylolabs/phi-4-Tensix-BFP8

## Resumen

phi-4-Tensix-BFP8 es una cuantización de microsoft/phi-4 realizada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones), entrenado originalmente por Microsoft, y esta versión redistribuye los pesos en formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: bfloat8_b y bfloat4_b. El repositorio aloja dos variantes en carpetas separadas, `bfp8/` y `bfp4/`, cada una con su propio esquema de cuantización y ficheros de configuración asociados.

La propuesta de valor no es un nuevo modelo de lenguaje, sino un artefacto de despliegue: pesos ya empaquetados y verificados para tt-metal y tt-transformers, con scripts auxiliares (`pack_tensix.py` y `verify_grid.py`) que permiten validar el round-trip entre los tensores de PyTorch y las representaciones nativas de ttnn. Esto reduce la fricción para equipos que quieran servir phi-4 en aceleradores Tenstorrent en lugar de GPU convencionales.

La relevancia actual es doble: por un lado, phi-4 sigue siendo un modelo denso de 14B competitivo en razonamiento y matemáticas para su tamaño; por otro, la cuantización BFP8 conserva una fidelidad muy alta respecto a BF16 (KL media de 0,00071 sobre 16.280 posiciones), lo que la hace atractiva cuando se necesita precisión cercana al original con menor huella de memoria. La licencia MIT del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4), cuantizado para NPU Tensix |
| Parámetros totales | 14.659.507.200 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de phi-4) |
| Tipos de cuantización | bfloat8_b (BFP8) y bfloat4_b (BFP4); el resto de tensores en bf16 |
| Idiomas soportados | inglés (según metadatos del repo) |
| Licencia | MIT |
| Formato de pesos | safetensors, con metadatos de cuantización en JSON (`quant4.json`, `model.safetensors.index.json`) |

Detalle de las carpetas publicadas:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| `bfp4/` | Attention y MLP gate/up en bfloat4_b; MLP down en bfloat8_b; resto bf16 | 11,559 | 0,02224 |
| `bfp8/` | Attention y MLP en bfloat8_b; resto bf16 | 16,539 | 0,00071 |
| BF16 (referencia microsoft/phi-4) | sin cuantizar | 29,32 | 0 |
| Q4_K_M (llama.cpp) | cuantización de 4 bits | 9,059 | 0,0180 |

La métrica KL se calculó sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat.

## Arquitectura y entrenamiento

El modelo subyacente es phi-4 de Microsoft, un transformer denso de 14,7B parámetros. Esta ficha no aporta detalles adicionales sobre la composición del dataset de entrenamiento, el número de tokens o las etapas de alineación (RLHF/DPO) del modelo original; esa información corresponde a la model card de microsoft/phi-4 y no se incluye en la información proporcionada.

La innovación técnica de esta publicación es el pipeline de cuantización block floating point para Tensix. Cada matriz se transpone y se empaqueta en `ttnn.TILE_LAYOUT` con dtype `ttnn.bfloat8_b` o `ttnn.bfloat4_b`, y el repositorio incluye un mapa de pesos (`model.safetensors.index.json`) más un fichero `quant4.json` que declara el formato por capa. El script `verify_grid.py` permite comprobar que los valores empaquetados coinciden con los tensores originales, incluyendo un modo `--device` para round-trip contra la NPU. Para la ejecución con tt-transformers se requiere tt-metal v0.81.1 y el flag `--use_hf_rope`, con un conjunto de optimizaciones de precisión (`ff1_3`, `ff2`, `wqkv`, `wo`, `kv_cache` en bfp8; activaciones mixtas) y ajustes de fidelidad por capa (`hifi2`, `lofi`, `hifi4` según el punto del grafo).

## Capacidades

- Generación de texto en inglés, con la plantilla de chat de phi-4 soportada explícitamente en los ejemplos de uso.
- Razonamiento y matemáticas heredados de phi-4 (no se documentan métricas concretas en esta ficha).
- Capacidad de ejecución en dos backends: PyTorch/transformers (cargando los safetensors en bf16) y tt-metal/ttnn sobre NPU Tensix.
- Soporte de cuantización selectiva por capa: atención y MLP en BFP8 o BFP4, con el resto en bf16.
- Verificación de integridad de pesos mediante scripts incluidos (`pack_tensix.py`, `verify_grid.py`).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking) para esta variante.

## Casos de uso

- Despliegue en hardware Tenstorrent: servir phi-4 sobre NPU Tensix usando tt-metal v0.81.1 y tt-transformers, aprovechando los pesos ya empaquetados en BFP8 para evitar trabajo de conversión manual.
- Evaluación de fidelidad de cuantización: comparar la variante `bfp8/` (KL 0,00071) frente a `bfp4/` (KL 0,02224) y frente a Q4_K_M de llama.cpp (KL 0,0180) para decidir el compromiso entre tamaño y calidad en un pipeline concreto.
- Investigación en formatos block floating point: usar el par de carpetas y los scripts de verificación como banco de pruebas para estudiar el impacto de bfloat8_b y bfloat4_b en capas específicas (atención, gate/up, down).
- Generación de texto en inglés con contexto de chat: el ejemplo de la model card aplica `apply_chat_template` y `generate`, por lo que encaja en asistentes conversacionales simples sobre transformers.
- Integración en pipelines de CI para validación de pesos: ejecutar `pack_tensix.py` y `verify_grid.py` como pasos automatizados que garanticen que los tensores empaquetados coinciden con el original antes de promover un artefacto.
- Reproducibilidad de artefactos cuantizados: al estar los formatos declarados por capa en `quant4.json` y el mapa de shards en `model.safetensors.index.json`, el repo sirve para auditar exactamente qué se cuantizó y con qué dtype.
- Benchmarking de latencia en NPU: el comando de demo (`simple_text_demo.py -k "performance and batch-1"`) permite medir rendimiento batch-1 con las optimizaciones de precisión documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son las métricas de fidelidad de cuantización:

| Variante | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` | 11,559 | 0,02224 |
| `bfp8/` | 16,539 | 0,00071 |
| BF16 (referencia) | 29,32 | 0 |
| Q4_K_M (llama.cpp) | 9,059 | 0,0180 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en transformers: el repo completo ocupa 56,6 GB; la carpeta `bfp8/` son 16,539 GB empaquetados y `bfp4/` 11,559 GB. La carga en PyTorch se hace con `dtype="bfloat16"` y `device_map="auto"`, por lo que se necesita memoria suficiente para los pesos en bf16 más el estado de activaciones.
- GPU recomendadas para el camino transformers: no especificadas en la información disponible; por tamaño, un modelo de 14,7B en bf16 requiere del orden de 30 GB solo para pesos, lo que descarta GPUs de consumo con menos de 24 GB sin cuantización adicional.
- NPU objetivo: Tenstorrent Tensix, con tt-metal v0.81.1 y tt-transformers; el repositorio incluye comandos específicos para `simple_text_demo.py`.
- Despliegue: transformers (con `AutoModelForCausalLM`), tt-metal/ttnn y tt-transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante (la referencia a Q4_K_M es solo comparativa de calidad).
- Latencia y throughput: no disponibles; el repo menciona un demo de rendimiento batch-1 pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi-4-Tensix-BFP8 (esta ficha) | 14,66B | no disponible | BFP8 / BFP4 | MIT | Hugging Face, pesos safetensors |
| microsoft/phi-4 (BF16) | 14,66B | no disponible en esta ficha | BF16 | MIT | Hugging Face |
| phi-4 en Q4_K_M (llama.cpp) | 14,66B | no disponible | 4 bits (Q4_K_M) | MIT | Hugging Face / llama.cpp |
| Otras variantes de phi-4 para hardware específico | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante aquí es de fidelidad y tamaño: `bfp8/` ofrece una KL de 0,00071 con 16,539 GB, mientras que Q4_K_M ofrece 0,0180 con 9,059 GB y `bfp4/` 0,02224 con 11,559 GB. No se dispone de comparativas con otros modelos de 14B en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; el cálculo de KL incluye coreano, pero eso no implica soporte multilingüe declarado.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad específicas para esta variante; hereda los del modelo base phi-4, cuya model card no se incluye aquí.
- La licencia es MIT, igual que el modelo base, lo que permite uso comercial; no obstante, `pack_tensix.py` y `verify_grid.py` están bajo Apache-2.0 según el aviso del autor, y los cambios respecto al original se listan en `NOTICE`.
- El camino de ejecución principal está atado a tt-metal v0.81.1 y al flag `--use_hf_rope`; versiones distintas pueden romper la compatibilidad.
- Los formatos bfloat8_b y bfloat4_b son específicos de Tensix; fuera de ese hardware, la carga en transformers se hace en bf16 y se pierde la ventaja de tamaño.
- El repo es grande (56,6 GB) y contiene ambas variantes; descargar solo la carpeta necesaria con `--include` para no arrastrar todo.
- No hay métricas de benchmarks de tareas publicadas en esta ficha, por lo que no debe asumirse un rendimiento concreto en MMLU, HumanEval o GSM8K a partir de estos datos.
- El modelo tiene pocas descargas (183) y cero likes en el momento de la consulta; conviene validar los pesos con `verify_grid.py` antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix/blob/main/LICENSE
- Pesos BF16 de referencia: https://huggingface.co/microsoft/phi-4/tree/2db69c1c3e91a05d2c64a3185acfbaf36f744e25
