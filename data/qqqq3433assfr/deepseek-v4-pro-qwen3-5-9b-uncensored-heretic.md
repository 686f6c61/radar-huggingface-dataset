# qqqq3433assfr/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es una variante "decensored" (tambien etiquetada como abliterated) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicada por el usuario qqqq3433assfr. Se ha generado aplicando la herramienta Heretic v2.0.0.dev0 sobre el modelo base para reducir los rechazos (refusals) mediante una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 24. El modelo base es a su vez un fine-tune de Qwen3.5-9B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo "Max Effect", con un enfoque claro en matematicas y STEM.

La relevancia practica de esta variante reside en que elimina casi por completo las negativas del modelo base (de 100/100 rechazos a 3/100 segun la propia model card) con una divergencia KL baja (0.0422), lo que sugiere que conserva buena parte del comportamiento original. Es un modelo de 9B parametros, con licencia Apache 2.0 y disponibilidad en safetensors via transformers, orientado a desarrolladores que necesitan un asistente de razonamiento matematico y cientifico sin filtros de seguridad integrados.

El repositorio ocupa 19.3 GB y se publica en el pipeline text-generation, con soporte declarado para seis idiomas (en, zh, ko, ja, es, ru) y etiquetas de razonamiento, tool-use y function-calling heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 9B (segun denominacion del modelo; no se ha verificado el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base fue evaluado con NVFP4 segun la model card) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer denso de 9B parametros segun la informacion disponible; la model card no detalla configuracion de capas, atencion ni contexto. El modelo base Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B se entreno mediante destilacion de respuestas de DeepSeek-V4-Pro en modo Max Effect, con aproximadamente 250.000 muestras centradas en matematica y razonamiento cientifico. Las etiquetas del modelo indican SFT, RL con GSPO (Group Sequence Policy Optimization) y MTP (multi-token prediction), ademas de evaluacion en NVFP4.

La variante "heretic" aplica una Ablacion de Rango Arbitrario sobre el modelo base con los siguientes parametros: `start_layer_index` 9, `end_layer_index` 24, `preserve_good_behavior_weight` 0.8264, `steer_bad_behavior_weight` 0.0003, `overcorrect_relative_weight` 0.9645 y `neighbor_count` 12. Esta intervencion modifica los pesos intermedios para suprimir el comportamiento de rechazo conservando el resto de capacidades, con una divergencia KL reportada de 0.0422 frente al modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con etiquetas think heredadas del modelo base.
- Razonamiento matematico y resolucion de problemas STEM (dominio principal de entrenamiento).
- Generacion de codigo: la model card reporta pequenas mejoras tras el post-entrenamiento pese a no recibir datos SFT especificos de programacion.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Capacidad multimodal de entrada image-text-to-text declarada en los tags del pipeline (pipeline_tag principal: text-generation).
- Soporte multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Modo conversacional y soporte para despliegue en TGI (text-generation-inference).
- Comportamiento "uncensored": 3 rechazos por cada 100 solicitudes segun la model card.

## Casos de uso

- Asistencia en resolucion de problemas matematicos y cientificos: el modelo se entreno sobre unas 250.000 muestras de matematicas y STEM destiladas de DeepSeek-V4-Pro, lo que lo hace adecuado para tutoria tecnica, generacion de soluciones paso a paso y verificacion de derivaciones.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con divergencia KL de 0.0422, permite estudiar hasta que punto la eliminacion de filtros de rechazo afecta al resto de capacidades, comparando directamente con el modelo base.
- Generacion de codigo asistida en entornos de desarrollo: a pesar de no tener SFT especifico de codigo, la mejora reportada en programacion y el soporte de tool calling permiten integrarlo en asistentes de IDE o pipelines de automatizacion.
- Agentes conversacionales con function calling: las etiquetas de tool-use y function-calling, junto con la ventana de contexto del modelo Qwen3.5 de base, lo habilitan para flujos de agente multi-paso en entornos controlados.
- Analisis de imagenes y texto asociado: la tag image-text-to-text indica soporte de entrada visual, util para tareas de extraccion de informacion de documentos con contenido grafico (formulas, diagramas), aunque este uso no esta detallado en la model card.
- Despliegue en servidores de inferencia text-generation-inference: el tag endpoints_compatible y el formato safetensors permiten integrarlo en infraestructuras TGI existentes.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato transformers, puede servir como punto de partida para ajustes especificos de dominio en investigacion.

## Benchmarks y rendimiento

La unica metrica cuantitativa publicada en la informacion disponible es la comparacion de rechazos y divergencia KL frente al modelo base:

| Metrica | Este modelo | Modelo base (Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B) |
|---|---|---|
| Rechazos (Refusals) | 3/100 | 100/100 |
| Divergencia KL | 0.0422 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa no verificada, un modelo de 9B en safetensors en precision completa ronda los 18 GB de pesos, por lo que la cuantizacion sera necesaria para GPUs de consumo.
- GPU recomendadas: no disponible; la model card menciona evaluacion en NVFP4, lo que sugiere despliegue en GPUs compatibles con formatos de 4 bits.
- Cabe en GPU de consumo: no disponible de forma verificada; con cuantizacion a 4 bits un 9B suele ser viable en GPUs de 24 GB como la RTX 4090, pero este dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers y text-generation-inference (segun tags); no se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (este) | 9B | no disponible | 3/100 rechazos, KL 0.0422 | apache-2.0 | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | 9B | no disponible | 100/100 rechazos (por defecto) | no disponible en la informacion | Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| xtools-at/Qwen3.5-9B-DeepThought-STEM | 9B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El modelo ha sido "abliterated" o decensored: se ha reducido deliberadamente el comportamiento de rechazo (de 100/100 a 3/100). Esto implica que puede generar contenido que el modelo base rechazaria, incluido material sensible, y no debe desplegarse en aplicaciones orientadas al publico sin filtros externos.
- La ablacion puede degradar sutilmente capacidades; aunque la divergencia KL es baja (0.0422), no hay benchmarks estandar que confirmen la preservacion completa del rendimiento en matematicas, codigo o tool calling.
- Riesgo de alucinacion propio de los modelos de 9B en tareas de razonamiento complejo, especialmente fuera del dominio matematico/STEM donde se concentro el entrenamiento.
- Longitud de contexto no documentada en la informacion disponible; no se puede asumir una ventana concreta para casos de uso de contexto largo.
- Aunque la licencia es Apache 2.0, la variante proviene de un modelo base con condiciones no detalladas en esta ficha; conviene verificar los terminos del modelo base antes de uso comercial.
- El recuento de parametros de 9B procede de la denominacion del modelo y no ha sido verificado de forma independiente.
- Los tags declaran image-text-to-text, pero no hay documentacion en la informacion proporcionada sobre el soporte real de vision; debe validarse antes de usarlo en produccion para tareas multimodales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion comunitaria del comportamiento publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qqqq3433assfr/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Version 4B equivalente: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Fine-tune STEM asociado (DeepThought): https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Proyecto Heretic: https://heretic-project.org
