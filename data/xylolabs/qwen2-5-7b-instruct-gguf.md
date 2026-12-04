# Xylolabs/Qwen2.5-7B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-7B-Instruct, publicada por Xylolabs. El modelo base lo desarrolla el equipo Qwen de Alibaba y es un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) entrenado originalmente en BF16. Esta versión concreta distribuye un único archivo cuantizado, `Qwen2.5-7B-Instruct-Q4_K_M.gguf`, de 4,683 GB, pensado para su ejecución con llama.cpp.

El interés de esta ficha reside en que empaqueta un modelo instructivo de propósito general en un formato ligero y ejecutable en hardware de consumo, con una ventana de contexto declarada de 32K tokens en la tabla de recomendaciones de hardware del autor. El repositorio incluye además métricas de degradación por cuantización (divergencia KL y top-1 frente a los pesos BF16 de referencia), lo que permite evaluar el coste de precisión de cada nivel de compresión.

La licencia es Apache 2.0, heredada del modelo base, y los idiomas declarados en las etiquetas son inglés y coreano. El modelo está etiquetado como compatible con endpoints y orientado a generación de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), segun el modelo base Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de recomendaciones de hardware del autor) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); la model card compara Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M |
| Idiomas soportados | Ingles y coreano (etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. Esta publicación no entrena el modelo: parte de los pesos BF16 de referencia de Qwen y los convierte a GGUF, aplicando cuantización Q4_K_M. La model card indica explícitamente que los pesos de referencia eran BF16 y que el trabajo del autor consistió en la conversión y cuantización.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la model card original de Qwen y no se reproducen aquí. La innovación técnica documentada en este repositorio es la medición de la degradación por cuantización: se reportan divergencia KL sobre WikiText-2 y sobre un conjunto held-out, junto con la precisión top-1, comparando cada nivel de cuantización con los pesos BF16.

## Capacidades

- Generación de texto conversacional e instructiva, con formato de chat.
- Razonamiento general y respuesta a instrucciones, heredado de Qwen2.5-7B-Instruct.
- Generación de código y resolución de problemas matemáticos, capacidades propias del modelo base.
- Soporte de conversaciones multi-turno con contexto largo (hasta 32K tokens según la tabla del autor).
- Ejecución local mediante llama.cpp con la opción `--jinja` para plantillas de chat.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües limitadas a inglés y coreano según las etiquetas del repositorio.
- No se documentan en esta publicación capacidades de visión, audio, tool calling ni modo de razonamiento explícito; deben consultarse en la model card del modelo base.

## Casos de uso

- Asistente conversacional local: el archivo Q4_K_M de 4,7 GB permite desplegar un chatbot instructivo en una estación de trabajo con GPU de 24 GB, manteniendo 32K de contexto según el autor.
- Generación de código en entornos sin conexión: al ejecutarse con llama.cpp, el modelo puede integrarse en editores o scripts locales para autocompletado y explicación de código sin enviar datos a la nube.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer información de contratos, informes o transcripciones de varias decenas de páginas en una sola pasada.
- Prototipado rápido de aplicaciones de IA: el formato GGUF y la compatibilidad con endpoints facilitan montar un servicio de inferencia de bajo coste para validar productos antes de escalar a modelos mayores.
- Atención al cliente en inglés o coreano: el modelo puede gestionar conversaciones multi-turno en esos idiomas, adecuado para bases de usuarios en esos mercados.
- Educación y experimentación: investigadores y estudiantes pueden ejecutar el modelo en hardware de consumo (por ejemplo, una RTX 4090) para estudiar comportamiento de modelos instructivos sin infraestructura dedicada.
- Traducción y redacción asistida entre inglés y coreano: dentro de los idiomas declarados, puede emplearse para borradores y adaptación de textos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de la cuantización frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 8,099 GB | 0,001288 | 98,098% | 0,001302 | 98,020% |
| llama.cpp Q6_K | 6,254 GB | 0,004518 | 96,446% | 0,004115 | 96,863% |
| llama.cpp Q5_K_M | 5,445 GB | 0,010590 | 94,990% | 0,008788 | 95,471% |
| Q4_K_M | 4,683 GB | 0,034830 | 91,402% | 0,027718 | 92,353% |
| llama.cpp Q3_K_M | 3,808 GB | 0,111754 | 85,029% | 0,089577 | 86,775% |

El archivo publicado (Q4_K_M) presenta una divergencia KL de 0,034830 en WikiText-2 y una precisión top-1 del 91,402%, con 0,027718 y 92,353% en el conjunto held-out. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB solo para los pesos en Q4_K_M; hay que sumar la memoria de la caché KV, que crece con el contexto y puede requerir varios GB adicionales para 32K tokens.
- GPU recomendadas por el autor: RTX 4090 o RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o dos GPU de 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 y 512 GB unificadas) y B300 (288 GB).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más con contexto de 32K; en tarjetas de 8-12 GB probablemente sea necesario reducir el contexto o usar cuantizaciones menores (Q3_K_M, 3,8 GB), no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (build indicado en la model card o posterior), `llama-cli` con `--jinja`; también es compatible con endpoints según las etiquetas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-GGUF (Q4_K_M) | 7,6B | 32K | GGUF | Apache 2.0 | Un solo archivo Q4_K_M, con métricas de KL y top-1 |
| Qwen/Qwen2.5-7B-Instruct (original) | 7,6B | No disponible en esta ficha | Safetensors BF16 | Apache 2.0 | Pesos de referencia sin cuantizar |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct | 7,6B | Depende del build | GGUF | Apache 2.0 | La model card compara Q8_0, Q6_K, Q5_K_M y Q3_K_M de llama.cpp |

La comparación se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce degradación medible: top-1 del 91,402% frente al 98,098% de Q8_0, con divergencia KL de 0,034830 en WikiText-2.
- Solo se publica un archivo Q4_K_M; no hay variantes de mayor o menor precisión en este repositorio.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está documentado y debe validarse antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos de 7B; no hay datos específicos de evaluación en esta publicación.
- Sesgos: no se documentan en la información disponible; deben asumirse los del modelo base Qwen2.5-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos y avisos del modelo base y del build de llama.cpp utilizado.
- La tabla de hardware del autor repite el mismo archivo y contexto para todas las GPU, por lo que no aporta estimaciones diferenciadas de latencia o throughput.
- La fecha de creación del repositorio (2026-11-14) y la de actualización (2026-11-29) figuran en los metadatos; verificar su coherencia con el estado real del proyecto antes de depender de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/LICENSE
- Grafico de KL media: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de precision top-1: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/resolve/main/accuracy-top1-dark.png
