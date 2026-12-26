# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, derivado a su vez de mistralai/NemoChonk-Flash-422B-A24B-Preview y modificado mediante "abliteration" para eliminar los mecanismos de rechazo. Lo publica Xylolabs y está pensado para ejecutarse en Apple Silicon mediante el framework MLX.

El modelo subyacente es un transformer de arquitectura mixture-of-experts con 422,1B parámetros totales y 24,1B activos por token, ventana de contexto de 1M tokens y entrada multimodal (texto e imagen). Su relevancia radica en que permite ejecutar un modelo de escala frontera en hardware de consumo Apple con cuantización agresiva (4,48 bits por parámetro) manteniendo una divergencia KL media de 0,01869 respecto al modelo original sin cuantizar.

La ficha cubre esta variante cuantizada concreta, cuyo repositorio ocupa 236,6 GB y requiere un cargador Metal específico (`mlx_mistral_large5.py`) incluido en el propio repositorio, dado que `mlx-lm` todavía no soporta `mistral_large5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (Mistral Large 5, codigo `mistral_large5`) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 4-bit: expertos enrutados en MXFP4 nativo (group_size=32), proyecciones de texto no enrutadas en 8-bit afín calibrado (group_size=64), pesos de visión en BF16. Ratio global 4,48 bpw |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Safetensors MLX, tokenizador `tekken.json` (n4-v6, ~262k tokens de vocabulario) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Mistral con 422,1B parámetros totales y 24,1B activos por token, preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition. Emplea el tokenizador n4-v6 con vocabulario de ~262k tokens y acepta entrada multimodal de texto e imagen (pipeline `image-text-to-text`). El número de tokens de entrenamiento, la composición del dataset y si hubo RLHF/DPO no se documentan en la información disponible.

Sobre el modelo de Mistral se aplicó abliteration para eliminar el comportamiento de rechazo (variante Uncensored), y posteriormente Xylolabs generó esta cuantización MLX. La cuantización es mixta: los expertos enrutados permanecen bit-exactos en OCP MXFP4 nativo con `group_size=32`, las proyecciones de texto no enrutadas usan 8 bits afín calibrado con `group_size=64` y los pesos de visión se mantienen en BF16. Incluye soporte de múltiples niveles de esfuerzo de razonamiento (low, high, max; por defecto high) mediante `reasoning_effort` en la petición de chat.

## Capacidades

- Generación de texto y respuestas multimodales de tipo imagen-a-texto.
- Razonamiento con niveles configurables de esfuerzo (`reasoning_effort`: low, high, max).
- Fuerte en cargas agénticas y de programación, incluyendo uso de herramientas en varios pasos y tareas de largo horizonte.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Soporte de tool calling y function calling (según la model card de la familia Mistral 5 Flash Preview).
- Capacidades multilingües: no disponibles (sin datos de idiomas).
- Modo "uncensored": comportamiento de rechazo atenuado mediante abliteration.

## Casos de uso

- Copiloto de programación en terminal sobre Apple Silicon: el modelo puede ejecutarse localmente en un Mac de gama alta con MLX y dar asistencia de código con la salida del pipeline `mlx` y el tokenizador Tekken incluidos en el repositorio.
- Agentes de múltiples pasos con contexto muy largo: la ventana de 1M tokens permite mantener sesiones agénticas extensas sin truncar historial de herramientas ni documentos de referencia.
- Análisis de documentos extensos con imágenes: al aceptar texto e imagen y disponer de contexto de 1M tokens, encaja en revisión de contratos, informes técnicos o papers con figuras.
- Prototipado de flujos de razonamiento sensible al coste: los niveles `reasoning_effort` (low/high/max) permiten comprometer latencia frente a precisión por petición.
- Investigación sobre abliteration y seguridad: es un artefacto útil para estudiar el efecto de la eliminación del rechazo junto con la cuantización sobre la divergencia respecto al modelo original (KL media de 0,01869).
- Evaluación de cuantización en producción: el repositorio documenta métricas de cuantización con comparativa frente al modelo nativo en WikiText-2, chat de Mistral v15 y texto retenido, útil para validar técnicas similares.
- Despliegue experimental en Mac Studio o Mac con chip M: alternativa local al servicio en 8xH100 que requiere el modelo sin cuantizar.

## Benchmarks y rendimiento

La información disponible incluye una tabla de calidad de cuantización medida frente al modelo nativo íntegro `mistralai/NemoChonk-Flash-422B-A24B-Preview` (160×512 tokens por corpus):

| Variante | Tamaño | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,53 GB | 4,48 | 0,01869 | 0,01922 | 0,01551 | 0,02132 | 95,09% | 7/7 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El modelo sin cuantizar requiere 8×H100, 4×H200 o 2×B200/B300 según la model card del modelo base.
- Esta variante cuantizada MLX-4bit ocupa 236,53 GB en el repositorio (tamaño del repo: 236,6 GB), lo que implica una memoria unificada comparable en Apple Silicon.
- Diseñado para Apple Silicon mediante MLX con Metal; no se documentan requisitos mínimos de GPU consumer NVIDIA.
- Opciones de despliegue: MLX nativo en Apple Silicon, con el cargador `mlx_mistral_large5.py` incluido en el repositorio, `mlx` y `mistral-common` como dependencias. `mlx-lm` aún no soporta `mistral_large5` según la model card, por lo que no hay integración estándar con Ollama, llama.cpp, vLLM o TGI documentada para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Comentarios |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit (esta ficha) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX) | Cuantización 4-bit, abliterated, requiere cargador Metal propio |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Modelo base sin cuantizar del que parte esta variante |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Referencia original de Mistral; cumple como referencia de calidad en la tabla de cuantización |
| Otros modelos frontera open-weight similares | No disponible | No disponible | No disponible | No disponible | No hay otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina las salvaguardas de rechazo; se debe asumir riesgo de contenido no filtrado en producción.
- Riesgo de alucinación inherente a modelos de lenguaje con parámetros activos de 24,1B; no hay benchmarks estándar publicados en la información disponible.
- La cuantización de 4 bits introduce una divergencia media de 0,01869 en KL y un 95,09% de acuerdo Top-1 respecto al modelo nativo, con degradación esperable frente al modelo completo.
- No se documentan idiomas soportados; no hay evidencia de cobertura multilingüe en la ficha.
- La licencia es `mistral-5-ecosystem-open-weight-license` (`license: other`), con condiciones propias que deben revisarse antes de uso comercial.
- Requiere `mlx` y un cargador propio (`mlx_mistral_large5.py`), ya que `mlx-lm` no soporta aún `mistral_large5`; no hay integración oficial documentada con vLLM, llama.cpp, Ollama ni TGI.
- Tamaño de 236,53 GB: solo cabe en máquinas Apple Silicon con memoria unificada de gran capacidad; no es viable en GPUs de consumo convencionales.
- La model card del modelo base advierte de que no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- El recuento de parámetros indicado proviene de la model card y no está verificado por la plataforma.

## Enlaces

- [Hugging Face: Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit](https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit)
- [Modelo base sin cuantizar: Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored](https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored)
- [Guía del Model Zoo de Xylolabs para esta variante](https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-4bit/)
- [Repositorio ml-explore/mlx](https://github.com/ml-explore/mlx)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md)
- [Gráfica de KL media por tamaño de cuantización](https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png)
- [Gráfica de acuerdo Top-1 por tamaño de cuantización](https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png)
- [Perfil de Mistral en Hugging Face](https://huggingface.co/mistralai)
