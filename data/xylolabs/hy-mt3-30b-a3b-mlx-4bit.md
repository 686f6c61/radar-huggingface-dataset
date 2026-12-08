# Xylolabs/Hy-MT3-30B-A3B-MLX-4bit

## Resumen

Hy-MT3-30B-A3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo de traducción Hy-MT3-30B-A3B desarrollado por Tencent. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 30.064 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, diseñado específicamente para traducción automática multilingüe en 102 idiomas. Esta versión, publicada por Xylolabs, convierte los pesos a MLX para su ejecución con `mlx-lm` en hardware Apple Silicon, reduciendo el tamaño del repositorio a 17,8 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traducción de 30B en equipos de consumo con memoria unificada, algo impensable con los pesos en BF16. La cuantización a 4 bits mantiene una calidad de traducción muy cercana a la del modelo de 8 bits: la diferencia en chrF++ (media de seis direcciones sobre 1.200 segmentos de WMT24++) es de solo 0,14 puntos (43,77 frente a 43,91).

El modelo está pensado para traducción de texto entre pares de idiomas que incluyen chino, inglés, español, francés, alemán, japonés, coreano, árabe, hindi y un largo etcétera de lenguas de bajos recursos. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), código `hy_v3` para `mlx-lm` |
| Parámetros totales | 30.064.719.872 (30B) |
| Parámetros activos | ~3B (A3B) |
| Longitud de contexto | Hasta 256K tokens (según memoria disponible; 71K con 36 GB, 161K con 48 GB) |
| Tipos de cuantización | 4 bits (esta versión); existe versión 8 bits del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, ja, ko, ar, hi, ru, pt, it, nl, pl, tr, vi, th, id, ms, y muchos más) |
| Licencia | Apache 2.0 (el código `hy_v3.py` bajo MIT) |
| Formato de pesos | safetensors en formato MLX (cuantizado a 4 bits) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30B parámetros totales y 3B activos, lo que permite un coste computacional por token similar al de un modelo denso de 3B mientras se mantiene la capacidad de representación de un modelo de 30B. Esta versión MLX conserva la arquitectura original y aplica cuantización de pesos a 4 bits, con el código de modelo incluido en el repositorio (`hy_v3.py`) para su carga mediante `--trust-remote-code`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del autor de la cuantización se centra en los aspectos de conversión y evaluación de precisión, no en los detalles de entrenamiento del modelo original de Tencent.

## Capacidades

- Traducción automática entre 102 idiomas, con especial énfasis en pares que incluyen chino, inglés, coreano y japonés.
- Generación de texto monolingüe en los idiomas soportados.
- Traducción bidireccional: la evaluación incluye direcciones como en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Soporte de instrucciones en el prompt: el ejemplo de la model card muestra que se puede indicar el idioma de destino y pedir que solo se devuelva la traducción sin explicaciones adicionales.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking) en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre inglés y chino, japonés o coreano con una ventana de contexto de hasta 256K tokens, lo que permite procesar documentos completos sin truncar.
- Localización de productos: para equipos que necesitan traducir cadenas de interfaz y textos de marketing a decenas de idiomas, el modelo cubre 102 lenguas con una sola instancia, simplificando el pipeline de localización.
- Atención al cliente multilingüe: se puede integrar como capa de traducción en sistemas de chat que reciben consultas en idiomas de bajos recursos (khmer, birmano, guyaratí, etc.) y las traducen al inglés o español para que las atienda un agente humano o un modelo monolingüe.
- Traducción de actas y documentos legales en Mac: al ejecutarse en Apple Silicon con MLX, despachos pequeños pueden traducir documentos confidenciales sin enviar datos a la nube, usando un Mac Studio con 36 GB o más de memoria unificada.
- Investigación en traducción automática: el modelo sirve como referencia para evaluar técnicas de cuantización (4 bits frente a 8 bits) y para experimentar con decodificación y prompts en un entorno local.
- Subtitulado y traducción de contenido audiovisual: con contexto largo, se pueden traducir guiones o transcripciones completas manteniendo coherencia terminológica a lo largo de un episodio o una película.
- Procesamiento de corpus multilingües: investigadores que necesitan traducir grandes volúmenes de texto entre pares poco habituales (por ejemplo, euskera-catalán o suajili-tamil) pueden desplegar el modelo en local y procesar lotes sin depender de APIs externas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización respecto a BF16 y calidad de traducción (chrF++):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,76 GB | 0,083759 | 91,824% | 0,045647 | 93,941% | 0,115990 | 91,588% | 43,77 |
| MLX 8-bit | 31,96 GB | 0,035655 | 95,794% | 0,022650 | 96,863% | 0,066562 | 95,235% | 43,91 |

chrF++ por dirección (4 bits frente a 8 bits):

| Cuantización | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |
| MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo está orientado a traducción y no a tareas de razonamiento general.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,8 GB para los pesos en 4 bits, más overhead de contexto y activaciones. Con 36 GB de memoria unificada se puede usar un contexto de 71K tokens; con 48 GB, de 161K; con 96 GB o más, de hasta 256K.
- GPU recomendadas: Apple Silicon exclusivamente (MLX no soporta CUDA). La model card menciona Mac Studio M5 Max (32 o 40 núcleos GPU) y Mac Studio M5 Ultra (80 núcleos GPU).
- Cabe en equipos de consumo Apple: sí, en un Mac Studio con 36 GB o más de memoria unificada. No es ejecutable en GPUs NVIDIA ni AMD mediante MLX.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 o superior, con `--trust-remote-code` para cargar `hy_v3.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-4bit | 30B totales, 3B activos | Hasta 256K | 102 | Apache 2.0 | MLX 4 bits |
| Hy-MT3-30B-A3B-MLX-8bit | 30B totales, 3B activos | Hasta 256K | 102 | Apache 2.0 | MLX 8 bits |
| tencent/Hy-MT3-30B-A3B (original) | 30B totales, 3B activos | No disponible | 102 | Apache 2.0 | Safetensors BF16 |

No se dispone de información sobre otros modelos de traducción comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: la KL respecto a BF16 es de 0,084 en WikiText-2 y la coincidencia top-1 baja al 91,8%, frente al 95,8% de la versión de 8 bits.
- El modelo está especializado en traducción; su rendimiento en tareas de razonamiento general, código o matemáticas no está documentado y probablemente sea limitado.
- Solo se puede ejecutar en hardware Apple Silicon mediante MLX; no hay soporte para CUDA ni para formatos GGUF en esta versión.
- La licencia Apache 2.0 permite uso comercial, pero el código `hy_v3.py` está bajo MIT, lo que conviene revisar si se redistribuye.
- No se documentan sesgos específicos ni tasas de alucinación; como todo modelo de traducción, puede producir traducciones fluentes pero incorrectas en dominios muy técnicos o con terminología especializada.
- La cobertura de 102 idiomas no implica la misma calidad en todos los pares; los benchmarks solo cubren seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en), por lo que el rendimiento en el resto es desconocido.
- El contexto máximo práctico depende de la memoria disponible; con 36 GB se limita a 71K tokens, muy por debajo de los 256K teóricos.

## Enlaces

- [Xylolabs/Hy-MT3-30B-A3B-MLX-4bit en Hugging Face](https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit)
- [tencent/Hy-MT3-30B-A3B (modelo base)](https://huggingface.co/tencent/Hy-MT3-30B-A3B)
- [Xylolabs/Hy-MT3-30B-A3B-MLX-8bit (versión de 8 bits)](https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit)
- [MLX en GitHub](https://github.com/ml-explore/mlx)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit/blob/main/BENCHMARKS.md)
