# Xylolabs/Hy-MT3-30B-A3B-MLX-8bit

## Resumen

Hy-MT3-30B-A3B-MLX-8bit es una conversión a formato MLX (8 bits) del modelo de traducción tencent/Hy-MT3-30B-A3B, publicada por Xylolabs. Se trata de un modelo de traducción automática de arquitectura Mixture of Experts (MoE) con 30.064 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para traducir entre 102 idiomas. La conversión está pensada para ejecutarse con `mlx-lm` sobre hardware Apple Silicon, aprovechando la memoria unificada de los chips de la familia M.

El modelo base lo desarrolla Tencent y esta versión lo adapta al ecosistema MLX mediante cuantización de 8 bits, con un tamaño de repositorio de 32,0 GB. El objetivo es ofrecer traducción multilingüe de alta calidad en equipos de sobremesa y portátiles Mac, sin necesidad de GPUs dedicadas. La relevancia actual radica en la combinación de un modelo MoE grande con una cuantización que preserva la fidelidad respecto a BF16 (KL de 0,035655 en WikiText-2 y top-1 del 95,794 %) y un rendimiento de traducción medido con chrF++ de 43,91 de media en seis direcciones sobre WMT24++.

La ficha se centra en esta variante cuantizada; los datos de entrenamiento y arquitectura del modelo original no se detallan en la información disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Hy-MT3 (código `hy_v3.py`) |
| Parametros totales | 30.064.719.872 (30,06 B) |
| Parametros activos | aproximadamente 3 B (A3B) |
| Longitud de contexto | hasta 256K tokens (según memoria disponible; 71K–256K en la tabla de hardware del autor) |
| Tipos de cuantizacion | 8 bits (esta variante); existe variante 4 bits del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, entre otros) |
| Licencia | Apache 2.0 (código `hy_v3.py` bajo MIT) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: 30,06 mil millones de parámetros totales con unos 3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. El pipeline declarado es `translation`, y el modelo está orientado específicamente a la traducción multilingüe entre 102 idiomas.

La innovación de esta publicación concreta es la conversión a MLX con cuantización de 8 bits, manteniendo el código del modelo en `hy_v3.py` para su carga con `mlx-lm` mediante `--trust-remote-code`. El autor documenta la fidelidad de la cuantización mediante divergencia KL frente a BF16 en WikiText-2, en datos de chat y en texto reservado, además de una evaluación de traducción con chrF++ sobre 1.200 segmentos de WMT24++. No se documentan innovaciones adicionales de arquitectura (atención lineal, decodificación especulativa, etc.) en la información disponible.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas, con evaluación específica en las direcciones en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Generación de texto orientada a traducción: el prompt recomendado pide únicamente el resultado traducido sin explicaciones adicionales.
- Cobertura de idiomas de bajos recursos y variedades regionales (por ejemplo, yue, ceb, war, ckb, ug, bo, sa, entre otras).
- Ejecución local en Apple Silicon mediante `mlx-lm` y memoria unificada.
- Cuantización de 8 bits con degradación mínima respecto a BF16 (top-1 del 95,794 % en WikiText-2 y del 96,863 % en chat).
- Soporte de contexto largo de hasta 256K tokens en configuraciones con memoria suficiente.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre los 102 idiomas soportados, con contexto largo que permite procesar secciones completas y mantener coherencia terminológica.
- Localización de productos de software: integrado en pipelines de CI/CD, traduce cadenas de interfaz y ficheros de recursos; la variante 8 bits ofrece fidelidad cercana a BF16 para textos cortos y repetitivos.
- Traducción de atención al cliente: permite procesar conversaciones multi-turno en varios idiomas gracias a la ventana de contexto de hasta 256K tokens, útil para centros de soporte multilingües.
- Subtitulado y traducción de contenido audiovisual: la evaluación en direcciones en-ko, ko-en, en-ja y ja-en con chrF++ de 34–54 respalda su uso en localización de subtítulos entre inglés y lenguas asiáticas.
- Traducción jurídica o administrativa sensible a matices: la baja divergencia KL en texto reservado (0,066562) indica que la cuantización 8 bits preserva la distribución del modelo original, adecuada para dominios con vocabulario especializado.
- Procesamiento por lotes en estaciones de trabajo Mac: con 32 GB de memoria unificada y el fichero de 8 bits, un Mac Studio puede traducir grandes volúmenes de texto sin GPU dedicada, reduciendo costes de infraestructura.
- Investigación en traducción automática: sirve como referencia MoE multilingüe ejecutable localmente para experimentos de evaluación y comparación de cuantizaciones (4 bits frente a 8 bits).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (KL frente a BF16 y chrF++ medio de seis direcciones sobre 1.200 segmentos de WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 31,96 GB | 0,035655 | 95,794 % | 0,022650 | 96,863 % | 0,066562 | 95,235 % | 43,91 |
| MLX 4-bit | 17,76 GB | 0,083759 | 91,824 % | 0,045647 | 93,941 % | 0,115990 | 91,588 % | 43,77 |

chrF++ por dirección:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |
| MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada: 32,0 GB para la variante 8 bits; 17,8 GB para la variante 4 bits del mismo autor.
- Hardware objetivo: Apple Silicon con memoria unificada. La tabla del autor recomienda:
  - Mac Studio M5 Max (32-core GPU, 36 GB): usar 4 bits, contexto de 71K.
  - Mac Studio M5 Max (40-core GPU, 48 GB): usar 4 bits, contexto de 161K.
  - Mac Studio M5 Max (40-core GPU, 64 GB): usar 8 bits, contexto de 139K.
  - Mac Studio M5 Ultra (96 GB): usar 8 bits, contexto de 256K.
  - Mac Studio M5 Max (128 GB), M5 Ultra (256 GB) y M5 Ultra 80-core (512 GB): 8 bits con contexto de 256K.
- GPU dedicadas: no se documenta soporte para CUDA en esta variante; el formato MLX está orientado a Apple Silicon.
- Despliegue: `mlx-lm` versión 0.32.2 o superior, con `--trust-remote-code` para cargar `hy_v3.py`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-8bit (esta ficha) | 30,06 B totales / ~3 B activos | hasta 256K | Traducción MoE, 102 idiomas, MLX 8 bits | Apache 2.0 | Hugging Face, Apple Silicon |
| Xylolabs/Hy-MT3-30B-A3B-MLX-4bit | 30,06 B totales / ~3 B activos | hasta 161K según memoria | Traducción MoE, 102 idiomas, MLX 4 bits | Apache 2.0 | Hugging Face, Apple Silicon |
| tencent/Hy-MT3-30B-A3B (base) | 30,06 B totales / ~3 B activos | no disponible en esta información | Traducción MoE, 102 idiomas, pesos originales | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros modelos de traducción de la misma categoría (por ejemplo, NLLB o modelos especializados de traducción); se indica como no disponible.

## Limitaciones y advertencias

- La evaluación de traducción se limita a seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en); el rendimiento en el resto de los 102 idiomas no está documentado.
- El modelo está orientado exclusivamente a traducción; no se documentan capacidades de razonamiento general, código o matemáticas.
- Riesgo de alucinación y de omisiones en textos largos: la ventana de contexto de hasta 256K no garantiza fidelidad en documentos muy extensos.
- La cuantización 8 bits introduce una divergencia medible frente a BF16 (KL de 0,035655 en WikiText-2); en dominios muy sensibles conviene validar con datos propios.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene revisar `hy_v3.py` antes de desplegarlo en producción.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni aceleradores dedicados.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` y la licencia MIT de `hy_v3.py`.
- No se documentan sesgos específicos del modelo ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo lingüístico o cultural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Variante 4 bits: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
