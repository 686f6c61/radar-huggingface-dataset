# Xylolabs/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research GGUF es la conversión a formato GGUF y cuantización del modelo base thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs el 21 de noviembre de 2026. El modelo base es un transformer de tipo MoE (mixture of experts) con capacidades de imagen-texto-a-texto, orientado a investigación, y en esta versión se distribuye listo para su uso con llama.cpp. Los pesos completos declarados en los metadatos del Hub suman 26.070.390.272 parámetros (aproximadamente 26.000 millones), en un repositorio de 41,5 GB.

La relevancia de esta publicación radica en que ofrece variantes cuantizadas en NVFP4 con precisión cercana al BF16 original (KL de 0,0026 en WikiText-2 para la variante NVFP4 completa y 0,0034 para la variante Lite), lo que permite ejecutar un modelo de este tamaño en GPUs de consumo de 24-32 GB con contextos de 32K-64K. Incluye además un proyector de visión separado para el pipeline image-text-to-text y una etiqueta propia de arquitectura ("inkling") con un parámetro configurable de número de bucles (loop count) en tiempo de carga.

Se distribuye bajo licencia Apache 2.0, con sujeción a la Política de Uso Aceptable de Modelos de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag "moe", etiqueta de arquitectura "inkling2") |
| Parametros totales | 26.070.390.272 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (con variante NVFP4-Lite en 24 GB) / 64K (con variante NVFP4 en 32 GB) |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite (con escalas NVFP4 por experto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp); proyector de visión en Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con función de bucle parametrizable, identificado en las etiquetas de la model card como "inkling2". La peculiaridad operativa destacable es que el bucle de inferencia se repite un número configurable de veces: el valor por defecto es tres, y puede sobrescribirse en carga mediante `--override-kv inkling2_loop.loop.count=int:N`. El modelo incorpora además un proyector de visión independiente (sidecar mmproj en Q8_0 de 345,91 MB o BF16 de 641,81 MB) que habilita el pipeline image-text-to-text en formato GGUF.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el detalle de las fases de alineación (RLHF, DPO u otras). La cuantización fue realizada por Xylolabs con su pipeline tensix-bfp-gptq, preservando escalas NVFP4 por experto; la model card advierte que builds de llama.cpp anteriores a `b12611` omiten esas escalas y producen salidas incorrectas. Una actualización del 27 de diciembre de 2026 corrigió la plantilla de chat (los nombres de herramientas en llamadas guardadas estaban mal colocados), sin cambios en los pesos.

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Razonamiento en múltiples pasos con número de bucles configurable (por defecto 3).
- Procesamiento de imagen y texto de entrada, con salida textual (pipeline image-text-to-text).
- Soporte de llamadas a herramientas (tool calling) mediante la plantilla de chat corregida el 27/12/2026; requiere builds recientes de llama.cpp.
- Compatible con endpoints (tag "endpoints_compatible").
- Ejecución en llama.cpp con `--jinja` para plantillas de chat.
- Capacidades multilingües: no disponible.
- Modos especiales (thinking, audio, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta texto e imagen y mantiene contextos de 32K-64K, lo que permite gestionar conversaciones multi-turno con historial extenso e incluso capturas o documentos escaneados enviados por el usuario.
- Análisis de documentos escaneados en local: con la variante NVFP4 (22,9 GB) se pueden procesar facturas, formularios o informes en un servidor con 32 GB de VRAM, extrayendo texto y respondiendo preguntas sobre el contenido sin salida a la nube.
- Asistente de código con tool calling: la plantilla de chat compatible con herramientas permite integrar el modelo en agentes que invocan funciones (búsqueda, ejecución, edición) mediante `llama-server --jinja`.
- Prototipado de agentes de investigación: el parámetro de loop count ajustable permite experimentar con razonamiento iterativo (más o menos pasadas) según el presupuesto de cómputo.
- Despliegue en estaciones de trabajo con 24 GB: la variante NVFP4-Lite (17,6 GB) cabe en una RTX 4090 o similar, habilitando inferencia de un modelo de ~26.000 millones de parámetros en contextos de 32K para entornos locales de desarrollo.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 frente a BF16 publicadas en la model card permiten a investigadores medir el impacto de la cuantización en pipelines propios antes de adoptar la variante Lite o completa.
- Servicio de chat compatible con OpenAI: al declarar "endpoints_compatible", puede exponerse como endpoint de chat si el cliente soporta servidores compatibles; útil para sustituir APIs cerradas en pruebas internas.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a BF16 (no benchmarks académicos como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0026 | 97,8 % | 0,0142 | 96,9 % | 0,0025 | 97,8 % |
| Xylolabs NVFP4-Lite | 17,63 GB | 0,0034 | 97,6 % | 0,0194 | 96,4 % | 0,0030 | 97,4 % |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 24 GB para la variante NVFP4-Lite (archivo de 17,6 GB, contexto 32K); 32 GB para la variante NVFP4 (archivo de 22,9 GB, contexto 64K), según la tabla de hardware de la model card.
- GPU recomendadas: RTX 4090 / L40S (24 GB) para la variante Lite; A6000, RTX 5090 o H100/A100 de 32 GB o más para la variante completa con 64K de contexto.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con la variante NVFP4-Lite.
- Despliegue: llama.cpp (build `b12611` o posterior obligatorio para escalas NVFP4 por experto), mediante `llama-server -m <gguf> --mmproj <mmproj> --jinja`. Otras herramientas (vLLM, Ollama, TGI) no están documentadas en la información disponible.
- Proyector de visión: sidecar opcional de 345,91 MB (Q8_0) o 641,81 MB (BF16); omitir `--mmproj` para uso solo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs TML-d24-varloop-research GGUF (objeto de esta ficha) | ~26.000 M (MoE) | 32K / 64K | Apache 2.0 | GGUF NVFP4 |
| thinkingmachines/TML-d24-varloop-research (modelo base) | ~26.000 M | no disponible | Apache 2.0 | pesos originales (no GGUF) |
| Otras cuantizaciones GGUF de terceros del modelo base | no disponible | no disponible | Apache 2.0 | GGUF (no verificadas en la información) |

No se dispone de información sobre modelos alternativos de la misma categoría (MoE multimodal de ~26.000 millones) en la información proporcionada; la única comparativa directa es con el modelo base y sus variantes cuantizadas de Xylolabs (NVFP4 frente a NVFP4-Lite), cuyas métricas de KL y top-1 se incluyen en la sección de benchmarks.

## Limitaciones y advertencias

- La etiqueta del modelo base indica "research": su orientación y estabilidad para producción no están garantizadas en la información disponible.
- Riesgo de alucinación: no se han publicado tasas de alucinación; se recomienda validación en aplicaciones sensibles.
- Idiomas soportados: no declarados; no se puede asumir soporte multilingüe robusto.
- Requisito de versión: builds de llama.cpp anteriores a `b12611` omiten las escalas NVFP4 por experto y producen salidas incorrectas.
- Si se usan herramientas, es necesario redescargar los archivos posteriores al 27/12/2026, que corrigen la posición del nombre de la herramienta en llamadas guardadas.
- Licencia: Apache 2.0, pero el uso está sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede restringir usos comerciales concretos; revisar antes de desplegar.
- El parámetro de loop count (por defecto 3) afecta al comportamiento y al coste; cambiarlo puede alterar la calidad de las salidas.
- El número de parámetros activos del MoE no está declarado, lo que dificulta estimar el coste real por token.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Guía de ejecución de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pipeline de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia local en el repo: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/BENCHMARKS.md
