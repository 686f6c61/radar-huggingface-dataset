# Xylolabs/Hy-MT3-30B-A3B-MLX-4bit

## Resumen
Hy-MT3-30B-A3B es un modelo de traducción automática neuronal de tipo mezcla de expertos (MoE) desarrollado por Tencent, con 30 000 millones de parámetros totales y 3000 millones activos por token, entrenado para traducción multilingüe en más de 100 idiomas. La versión aquí documentada no es el modelo original, sino una cuantización a 4 bits convertida por Xylolabs al formato MLX para su ejecución con `mlx-lm` en hardware de Apple Silicon. El repositorio incluye el código de modelo `hy_v3.py` necesario para cargarlo con `--trust-remote-code`.

El modelo resuelve el problema de la traducción automática de alta calidad entre lenguas de gran y baja disponibilidad de recursos, con una arquitectura MoE que reduce el coste de inferencia frente a un transformer denso de 30 B de parámetros. La relevancia de esta versión concreta radica en que permite desplegar un modelo de este tamaño en equipos con memoria unificada dentro del rango de 18-20 GB, gracias a la cuantización MLX de 4 bits, manteniendo una similitud con el modelo BF16 de referencia (KL de 0,0838 en WikiText-2 y chrF++ de 43,77 en WMT24++).

La ficha se publica con fecha 25 de diciembre de 2026; el repositorio se creó el 27 de noviembre de 2026 y se actualizó el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer generativo, código `hy_v3` |
| Parametros totales | 30 000 millones (30B) |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4 bits (esta versión); existe versión MLX 8 bits del mismo autor |
| Idiomas soportados | 102 idiomas, incluidos zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, vi, th, tr, nl, pl, uk, id, ms y otros de menor disponibilidad de recursos (ew, yue, bo, ug, ckb, etc.) |
| Licencia | Apache 2.0 (el código `hy_v3.py` está bajo licencia MIT) |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |
| Tamano del repositorio | 17,8 GB |
| Pipeline | translation |
| Modelo base | tencent/Hy-MT3-30B-A3B |
| Descargas / likes | 501 descargas / 0 likes |

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos de tipo transformer generativo, identificada en los metadatos como `hy_v3`. El modelo tiene 30 B de parámetros totales pero solo activa 3 B por token, lo que reduce el coste computacional por paso respecto a un modelo denso del mismo tamaño. El código de la arquitectura se distribuye en el repositorio como `hy_v3.py` y se carga desde `mlx-lm` con la bandera `--trust-remote-code`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otra técnica de ajuste por preferencias; todos esos datos figuran como no disponibles en la información proporcionada.

La innovación destacable de esta publicación es el proceso de cuantización a 4 bits realizado por Xylolabs sobre el modelo base de Tencent, con conversión a MLX. La cuantización se ha evaluado frente a la referencia en BF16 mediante divergencia KL y precisión top-1 en WikiText-2, diálogo y texto reservado, además de chrF++ en un conjunto de 1200 segmentos WMT24++. Además, `hy_v3.py` está licenciado bajo MIT, mientras que los pesos lo están bajo Apache 2.0.

## Capacidades
- Traducción automática multilingüe entre 102 idiomas, con identificadores presentes en los metadatos que incluyen lenguas de alta, media y baja disponibilidad de recursos.
- Traducción con instrucciones explícitas: el modelo acepta en el prompt la directriz de salida ("traduce el texto al inglés sin explicación adicional"), incluyendo el idioma origen y destino.
- Generación de texto condicionada por el prompt, con etiquetas de chat soportadas en la evaluación (chat KL y top-1 se midieron sobre diálogo).
- Evaluación en las seis direcciones en-zh, zh-en, en-ko, ko-en, en-ja y ja-en mediante chrF++.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades de razonamiento, matemáticas y generación de código no verificadas ni declaradas: el pipeline declarado es exclusivamente `translation`.

## Casos de uso
- Traducción de documentación técnica en local: el modelo puede traducir manuales y guías entre los 102 idiomas soportados y ejecutarse en un Mac con MLX sin depender de la nube, lo que resulta útil para equipos que necesitan mantener documentación interna en múltiples idiomas con requisitos de privacidad.
- Traducción de contenido web y artículos: con salida directa indicada en el prompt, el modelo traduce segmentos de texto sin explicaciones añadidas, adecuado para pipelines de traducción por lotes de entradas de blog o noticias.
- Localización de interfaces y cadenas de producto: la API de generación carácter a carácter de `mlx-lm` permite traducir cadenas cortas con prompts muy específicos, útil para localizar ficheros de recursos de aplicaciones.
- Soporte multilingüe en atención al cliente: el modelo cubre lenguas europeas (es, fr, de, it, pt, nl, pl, uk, ro, ca, gl, eu) y asiáticas (zh, ja, ko, vi, th, hi), lo que permite traducir consultas de clientes a un idioma común para su procesamiento posterior.
- Traducción de contenidos para comunidades con bajo soporte lingüístico: al incluir idiomas como ew, yue, bo, ug, ckb, sd y kl, tiene uso en editoriales y organismos que publican en lenguas minoritarias o de variantes dialectales.
- Evaluación y prototipado de sistemas de traducción en investigación: la disponibilidad de `BENCHMARKS.md` con KL frente a BF16 y chrF++ por dirección permite usar este modelo cuantizado como línea base reproducible en experimentos de MLA y cuantización.
- Alineación de corpus paralelos: el modelo genera traducciones de referencia que pueden emplearse para crear o ampliar pares de frases paralelas en idiomas con escasez de datos, como paso previo a entrenamiento de modelos de traducción pequeños.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ (media 6 dir.) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 17,76 GB | 0,083759 | 91,824 % | 0,045647 | 93,941 % | 0,115990 | 91,588 % | 43,77 |
| Xylolabs MLX 8-bit | 31,96 GB | 0,035655 | 95,794 % | 0,022650 | 96,863 % | 0,066562 | 95,235 % | 43,91 |

chrF++ por dirección (comparativa entre cuantizaciones):

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |
| Xylolabs MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |

La referencia completa de benchmarks, incluidos los rivales, está en el fichero `BENCHMARKS.md` del repositorio. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 17,8 GB de tamaño de pesos en cuantización 4 bits; se añade el overhead de activaciones y buffers de MLX, por lo que se recomienda un mínimo de 20 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 20-24 GB, como Mac Studio, MacBook Pro de gama alta y Mac mini con configuración equivalente.
- Cabe en GPUs de consumo: sí, en chips Apple M-series con al menos 24 GB de memoria unificada; no se indica compatibilidad con GPUs NVIDIA/AMD para este formato MLX.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / plataforma | Observaciones |
|---|---|---|---|---|---|
| Xylolabs Hy-MT3-30B-A3B MLX 4-bit | 30B / 3B | no disponible | Apache 2.0 | MLX (safetensors), Apple Silicon | Cuantización 4 bits, 17,76 GB, chrF++ medio 43,77 |
| Xylolabs Hy-MT3-30B-A3B MLX 8-bit | 30B / 3B | no disponible | Apache 2.0 | MLX (safetensors), Apple Silicon | Cuantización 8 bits, 31,96 GB, chrF++ medio 43,91 |
| tencent/Hy-MT3-30B-A3B (base) | 30B / 3B | no disponible | Apache 2.0 | safetensors (BF16), cualquier entorno | Modelo original sin cuantizar; no se dispone de métricas originales en la información |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | No hay datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias
- Este repositorio es exclusivamente un artefacto de cuantización para MLX: no funcionará en GPUs NVIDIA/AMD ni con vLLM, llama.cpp, Ollama o TGI; requiere Apple Silicon y `mlx-lm` con `--trust-remote-code`.
- La cuantización a 4 bits introduce degradación: el KL aumenta de 0,0357 a 0,0838 en WikiText-2 frente a 8 bits, y la precisión top-1 cae de 95,8 % a 91,8 %; por tanto, no es recomendable para aplicaciones que exijan máxima fidelidad al BF16.
- El rendimiento de traducción se ha evaluado en solo seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en); no hay métricas publicadas para las otras 96 lenguas declaradas, lo que limita la confianza en la calidad en esos idiomas.
- No hay datos de sesgos, ventana de contexto, latencia ni alucinaciones en la información disponible; conviene evaluar en el dominio de destino antes de producción.
- Aunque los pesos están bajo Apache 2.0, `hy_v3.py` está bajo MIT y el modelo requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; debe revisarse antes de desplegrarlo en entornos controlados.
- La fecha de creación es de noviembre de 2026 y el recuento de parámetros está marcado como no verificado en la información de Hugging Face; conviene confirmar tamaños y contexto con el repositorio del modelo base de Tencent.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Modelo base original: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Versión MLX 8 bits del mismo autor: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Guía de ejecución en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-mlx-4bit/
- mlx-lm (biblioteca de inferencia): https://github.com/ml-explore/mlx-lm
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- Repositorio `tensix-bfp-gptq` de Xylolabs (recursos de conversión): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del cuantizador: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
