# Xylolabs/phi-4-Tensix-BFP8

## Resumen

phi-4-Tensix-BFP8 es una cuantizacion del modelo microsoft/phi-4 realizada por Xylolabs para su ejecucion en aceleradores Tensix de Tenstorrent. El modelo base phi-4 es un transformer decoder-only de aproximadamente 14.660 millones de parametros desarrollado por Microsoft, especializado en razonamiento, matematicas y generacion de codigo. Esta version concreta no modifica la arquitectura ni el entrenamiento, sino que reempaqueta los pesos en formatos de coma flotante por bloques (block floating point, BFP) optimizados para el hardware de Tenstorrent.

La relevancia de esta ficha radica en que es una de las pocas distribuciones publicas de phi-4 adaptadas explicitamente al ecosistema tt-metal/ttnn de Tenstorrent, una alternativa de aceleracion NPU frente a las GPU de NVIDIA o AMD. El repositorio incluye dos variantes de cuantizacion (BFP4 y BFP8) en carpetas separadas, con utilidades de empaquetado y verificacion para el hardware Tensix.

El modelo conserva la licencia MIT del modelo base y esta pensado para despliegues de inferencia de texto en ingles sobre NPU Tensix, no para entrenamiento ni para uso general en GPU convencionales sin conversion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (phi-4 base), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base phi-4) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en attention y MLP) y BFP4 (bfloat4_b en attention y MLP gate/up, bfloat8_b en MLP down); resto en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos JSON de cuantizacion por capa: quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/phi-4, un transformer decoder-only de 14.660 millones de parametros. Xylolabs no ha reentrenado ni ajustado el modelo: la ficha describe exclusivamente un proceso de cuantizacion post-entrenamiento (PTQ) basado en block floating point, con empaquetado especifico para las unidades Tensix. Los pesos se almacenan en safetensors y se acompanan de ficheros JSON que describen, capa por capa, el formato de cuantizacion aplicado (bfloat4_b o bfloat8_b) y permiten reconstruir la matriz en ttnn mediante `ttnn.as_tensor` con layout TILE.

La innovacion tecnica principal es el uso de formatos BFP nativos de Tensix: bfloat8_b y bfloat4_b, que agrupan valores en bloques con un exponente compartido. La variante BFP8 mantiene attention y MLP en bfloat8_b con el resto en bf16, mientras que BFP4 baja attention y las proyecciones gate/up del MLP a bfloat4_b y deja down_proj en bfloat8_b. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` (Apache-2.0) para empaquetar y verificar la fidelidad de la cuantizacion en hardware real. No se detallan en la informacion disponible los datos de entrenamiento originales de phi-4 (numero de tokens, composicion del dataset, RLHF/DPO), por lo que deben consultarse en la model card de microsoft/phi-4.

## Capacidades

- Generacion de texto en ingles con calidad cercana al modelo base phi-4 en formato bf16.
- Razonamiento y matematicas: hereda las capacidades del phi-4 original, orientado a problemas de tipo STEM.
- Generacion de codigo: phi-4 esta entrenado para tareas de programacion, aunque esta ficha no documenta benchmarks especificos.
- Soporte de plantilla de chat: la model card muestra `apply_chat_template` con roles user/assistant.
- Inferencia en NPU Tensix mediante tt-metal v0.81.1 y tt-transformers, con configuraciones de precision por operacion (bfp8 en ff1_3, ff2, wqkv, wo y kv_cache).
- Compatibilidad con `transformers` en GPU/CPU convencionales cargando la carpeta bfp8 con `dtype="bfloat16"`.
- Tool calling / function calling: no documentado en la informacion disponible para esta cuantizacion.
- Capacidades de agente multi-step: no documentadas en la informacion disponible.
- Vision o audio: no soportado (modelo de texto).
- Modo thinking explicito: no documentado en la informacion disponible.

## Casos de uso

- Despliegue de inferencia de texto en aceleradores Tenstorrent: el caso principal. Se descarga la carpeta bfp8, se configura `WEIGHTS_DIR` y se ejecuta el demo `simple_text_demo.py` de tt-transformers con las optimizaciones de precision indicadas, obteniendo inferencia batch-1 en NPU Tensix.
- Evaluacion de hardware alternativo a GPU: util para equipos que quieren medir el rendimiento de phi-4 en NPU Tensix frente a A100/H100, con la ventaja de que la cuantizacion BFP8 mantiene una divergencia KL media de 0.00071 frente a BF16.
- Prototipado de asistentes conversacionales en ingles: gracias a la plantilla de chat y a la ventana de contexto heredada de phi-4, se puede construir un chatbot multi-turno cargando la carpeta bfp8 en `transformers`.
- Investigacion en cuantizacion block floating point: el repositorio expone los metadatos por capa y las herramientas de verificacion, lo que permite estudiar el impacto de BFP4 frente a BFP8 en la fidelidad numerica.
- Generacion de codigo y resolucion de problemas matematicos en entornos con restricciones de memoria: la variante BFP4 ocupa 11.559 GB empaquetados frente a 16.539 GB de BFP8, lo que facilita el ajuste en DRAM de dispositivos Tensix con capacidad limitada.
- Pipelines de evaluacion de calidad de cuantizacion: el calculo de KL sobre 16.280 posiciones de WikiText-2 y Wikipedia en coreano permite comparar la degradacion de cada formato antes de desplegar en produccion.
- Reproduccion de resultados en hardware Tenstorrent: los scripts `pack_tensix.py` y `verify_grid.py` con la opcion `--device` permiten validar el round-trip de los valores empaquetados en la NPU.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion (divergencia KL media frente a BF16), no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Attention y MLP gate/up en bfloat4_b; MLP down en bfloat8_b; resto bf16 | 11.559 | 0.02224 |
| Xylolabs BFP8 | Attention y MLP en bfloat8_b; resto bf16 | 16.539 | 0.00071 |

La KL se calcula sobre 16.280 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP8 ocupa 16.539 GB empaquetados y la BFP4 11.559 GB; el repo completo pesa 56.6 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (requiere tt-metal v0.81.1 y tt-transformers con `--use_hf_rope`).
- GPU convencionales: la carpeta bfp8 puede cargarse con `transformers` en `dtype="bfloat16"` y `device_map="auto"`, por lo que necesita al menos ~30 GB de memoria en bf16 para los pesos (14.660 M de parametros); encaja en A100 40/80 GB, H100 y, con cuantizacion adicional, en RTX 4090 24 GB solo si se reduce la precision.
- Consumer GPU: no cabe en bf16 en tarjetas de 24 GB sin conversion adicional; la variante BFP4 esta pensada para Tensix, no para CUDA.
- Opciones de despliegue: tt-transformers sobre tt-metal, `transformers` con `AutoModelForCausalLM`, y scripts propios de empaquetado/verificacion (`pack_tensix.py`, `verify_grid.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite al demo `simple_text_demo.py -k "performance and batch-1"` para medirlos en Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tensix-BFP8 | 14.660 M | no disponible | BFP8 / BFP4 para Tensix | MIT | Hugging Face |
| microsoft/phi-4 (base) | 14.660 M | no disponible | bf16 original | MIT | Hugging Face |
| Xylolabs/phi-4-Tensix-BFP4 | 14.660 M | no disponible | BFP4 para Tensix | MIT | Hugging Face (integrado en el mismo repo) |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento frente a otros modelos de tamano similar (por ejemplo, Qwen2.5-14B o Llama-3.1-8B). No disponible para una comparacion cruzada con benchmarks.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara unicamente `en`, aunque la KL se haya medido tambien sobre texto coreano.
- Divergencia de cuantizacion: BFP4 presenta una KL media de 0.02224 frente a BF16, considerablemente mayor que BFP8 (0.00071); puede degradar tareas sensibles a precision numerica.
- Dependencia de hardware: el uso previsto es Tensix con tt-metal v0.81.1; en GPU convencionales requiere conversion y no se garantiza paridad de rendimiento.
- Sin benchmarks de tareas: no hay datos publicados de MMLU, HumanEval o GSM8K para esta cuantizacion, por lo que la calidad en tareas concretas debe validarse empiricamente.
- Riesgo de alucinacion: inherente al modelo base phi-4; la cuantizacion puede amplificarlo en la variante BFP4.
- Licencia MIT: permite uso comercial, pero se recomienda revisar `NOTICE` para los cambios introducidos por Xylolabs; los scripts `pack_tensix.py` y `verify_grid.py` estan bajo Apache-2.0.
- Contexto: no se documenta en esta ficha la longitud de contexto efectiva; debe consultarse la model card de microsoft/phi-4.
- Tool calling y agentes: no documentados para esta cuantizacion; no asumir su disponibilidad en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face)
