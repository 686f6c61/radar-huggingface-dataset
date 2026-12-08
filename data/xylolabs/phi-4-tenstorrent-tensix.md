# Xylolabs/phi-4-Tenstorrent-Tensix

## Resumen

phi-4-Tenstorrent-Tensix es una versión cuantizada de microsoft/phi-4, un modelo de lenguaje de 14.700 millones de parámetros desarrollado originalmente por Microsoft Research. Esta variante, publicada por Xylolabs, adapta los pesos del modelo base al formato de coma flotante por bloques (block floating point, BFP) que utilizan las NPU Tensix de Tenstorrent, con el objetivo de permitir la inferencia eficiente del modelo sobre hardware de aceleración no convencional.

El repositorio empaqueta dos configuraciones de cuantización en carpetas separadas: BFP4 (11,559 GB) y BFP8 (16,539 GB), ambas derivadas del modelo original en bf16. La cuantización se aplica de forma selectiva sobre las proyecciones de atención y MLP, manteniendo el resto de tensores en bf16. La degradación medida en divergencia KL respecto a la referencia bf16 es de 0,02224 para BFP4 y 0,00071 para BFP8, calculada sobre 16.280 posiciones de texto en inglés y coreano.

La relevancia de esta ficha radica en que demuestra un flujo de trabajo de cuantización orientado a hardware específico (tt-metal, ttNN, tt-forge) sobre un modelo denso de tamaño medio, con herramientas de empaquetado y verificación incluidas. No obstante, la información publicada sobre capacidades, benchmarks y requisitos de despliegue es limitada: la model card se centra en el proceso de cuantización y ejecución sobre Tensix, no en las prestaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/phi-4) |
| Parametros totales | 14.700 millones (modelo base phi-4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP gate/up, bfloat8_b en MLP down, resto bf16); BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | en (ingles; el modelo base soporta mas idiomas, pero la card declara solo ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e indice model.safetensors.index.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/phi-4, un transformer denso de aproximadamente 14.700 millones de parámetros. Esta variante no reentrena el modelo: parte de los pesos del modelo base y aplica una cuantización de tipo block floating point (BFP) mediante un pipeline propio de Xylolabs (tensix-bfp-gptq). La cuantización afecta selectivamente a las proyecciones de atención y a las capas MLP (gate, up y down), dejando el resto de tensores en bf16.

El proceso produce dos variantes con distinto compromiso entre tamaño y fidelidad. La variante BFP4 usa bfloat4_b en atención y en las proyecciones gate/up de MLP, y bfloat8_b en down_proj, con el resto en bf16. La variante BFP8 usa bfloat8_b en toda la atención y MLP. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` (licencia Apache-2.0) para empaquetar las matrices en el formato que espera ttNN y verificar la ida y vuelta de los valores empaquetados. No se documentan detalles sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificación, ya que no se ha reentrenado el modelo.

## Capacidades

- Generación de texto en inglés, heredada del modelo base phi-4.
- Razonamiento y matemáticas: capacidades propias de phi-4, aunque no se documentan benchmarks en esta ficha.
- Generación de código: el modelo base phi-4 incluye capacidades de programación, no verificadas en esta variante.
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno, tal como se muestra en el ejemplo de la model card.
- Ejecución sobre NPU Tensix mediante tt-metal, ttNN y tt-forge, con formatos BFP4 y BFP8.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar phi-4 sobre NPU Tensix usando los pesos ya empaquetados en BFP4 o BFP8, evitando la cuantización manual en el destino y aprovechando las herramientas de verificación incluidas.
- Investigación en cuantización BFP: sirve como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en la fidelidad del modelo, con métricas KL publicadas frente a bf16.
- Evaluación de precisión en producción: la variante BFP8 (KL 0,00071) es adecuada para escenarios donde se requiere mínima degradación respecto a bf16, mientras que BFP4 reduce el tamaño a 11,559 GB a costa de mayor divergencia.
- Generación de texto en inglés con plantilla de chat: puede usarse para asistentes conversacionales simples sobre hardware Tensix, cargando los pesos con `transformers` o con tt-transformers.
- Benchmarking de infraestructura: útil para medir throughput y latencia de un modelo denso de ~14,7B en NPU Tensix con distintas configuraciones de precisión (precision_cfg y fidelity_cfg documentadas).
- Reproducibilidad de pipelines de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten replicar el empaquetado y validar la integridad de los pesos en un entorno tt-metal v0.81.1.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL media respecto a bf16), no benchmarks de tareas:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 | 11,559 | 0,02224 |
| Xylolabs BFP8 | 16,539 | 0,00071 |

La KL se calcula sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño empaquetado es de 11,559 GB (BFP4) y 16,539 GB (BFP8); a esto hay que sumar los tensores en bf16 no cuantizados y el espacio de activaciones y caché KV.
- GPU recomendadas: no aplica directamente, ya que el destino principal es NPU Tensix de Tenstorrent. Para ejecución con `transformers` en GPU se requeriría suficiente memoria para el modelo en bf16 (aproximadamente 29 GB solo en pesos), lo que apunta a A100 40/80 GB, H100 o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No se documenta; por tamaño, un modelo de ~14,7B en bf16 no cabe en GPUs de 24 GB sin cuantización adicional.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers y `--use_hf_rope`; también carga con `transformers` (`AutoModelForCausalLM` con `dtype="bfloat16"` y `device_map="auto"`) según el ejemplo de la card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| phi-4-Tenstorrent-Tensix (BFP4/BFP8) | ~14,7B | no disponible | MIT | Hugging Face, orientado a Tensix |
| microsoft/phi-4 (base, bf16) | ~14,7B | no disponible en esta ficha | MIT | Hugging Face |
| Otras cuantizaciones de phi-4 (GPTQ, AWQ, GGUF) | ~14,7B | depende del modelo base | MIT (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única comparación publicada es la KL frente a bf16 dentro de este mismo repositorio.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma, aunque el modelo base phi-4 soporta más idiomas; el soporte multilingüe no está garantizado en esta variante.
- La cuantización BFP4 introduce una divergencia KL media de 0,02224 frente a bf16, lo que puede degradar la calidad en tareas sensibles; BFP8 reduce esta divergencia a 0,00071.
- No se documentan sesgos, riesgo de alucinación ni evaluaciones de seguridad específicas para esta variante; deben asumirse los del modelo base phi-4.
- El despliegue sobre Tensix requiere tt-metal v0.81.1 y el flag `--use_hf_rope`; versiones distintas pueden no ser compatibles.
- La licencia es MIT, igual que el modelo base, pero los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0; conviene revisar `NOTICE` para los cambios aplicados.
- El repositorio ocupa 56,6 GB, por lo que la descarga selectiva por carpeta (`--include "bfp8/*"`) es recomendable.
- No hay información publicada sobre latencia, throughput ni benchmarks de tareas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, dentro del propio repositorio de Hugging Face)
