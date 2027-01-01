# Xylolabs/Qwen3-4B-Uncensored-EXL3-7.0bpw

## Resumen

Xylolabs/Qwen3-4B-Uncensored-EXL3-7.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) de 7,0 bits por peso (bpw) del modelo Qwen3-4B de Alibaba, publicada por Xylolabs. Se trata de un modelo de generacion de texto y conversacion derivado del Qwen3-4B base, con una variante "uncensored" cuyo proceso de ajuste o ablacion no esta documentado en la ficha del Hub. El repositorio pesa 4,4 GB y declara 2.175.424.896 parametros en los metadatos del Hub.

La relevancia practica de esta publicacion reside en el formato: EXL3 es el esquema de cuantizacion de ExLlamaV3, la libreria de inferencia optimizada para GPUs NVIDIA orientada a maximo throughput en tareas de generacion. Una cuantizacion a 7,0 bpw de un modelo de 4B de parametros permite ejecutarlo en GPUs de consumo con VRAM limitada, manteniendo una calidad mas cercana al modelo original que cuantizaciones de 4 bits.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, heredada del modelo base Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B); decodificacion/optimizacion de atención no detallada en la ficha |
| Parametros totales | 2.175.424.896 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha del Hub (heredada del Qwen3-4B base) |
| Tipos de cuantizacion | EXL3, 7,0 bits por peso (7-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizacion EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3-4B mediante EXL3, el formato de cuantizacion de ExLlamaV3. EXL3 combina cuantizacion por grupos con codificacion de pesos y, en el ecosistema ExLlamaV3, la ejecucion de kernels especializados en GPU para alcanzar throughput alto en decodificacion autoregresiva. La tasa de 7,0 bpw supone un compromiso intermedio entre calidad y tamano: 4,4 GB de repositorio frente a los aproximadamente 8 GB en bf16 de un modelo de 4B.

No se detalla en la informacion disponible el procedimiento de entrenamiento ni de ajuste del modelo base Qwen3-4B, ni la tecnica concreta empleada para la variante "uncensored" (abliteracion, fine-tuning con datos sin filtros o eliminacion selectiva de direcciones de rechazo). Tampoco se especifica el numero de tokens de entrenamiento ni si Qwen3-4B empleo RLHF o DPO, mas alla de lo que se pueda consultar en la ficha original del modelo base. No hay informacion sobre calibracion, dataset de calibracion para la cuantizacion ni evaluacion del impacto de la cuantizacion en la perplexidad.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado: text-generation, tag conversational).
- Razonamiento y resolucion de problemas generales, heredados de Qwen3-4B.
- Generacion de codigo y tareas de matematicas basicas, propias de la familia Qwen3.
- Soporte de tool calling / function calling: no verificable en esta ficha, aunque el modelo base Qwen3-4B lo incluye.
- Modo de razonamiento explicito con etiquetas think: presente en la familia Qwen3; no confirmado en esta variante cuantizada.
- Soporte de agentes y multi-step reasoning: no documentado en la ficha.
- Capacidades multilingues: el Hub no declara idiomas; el base Qwen3-4B soporta multiples idiomas, pero no hay verificacion en esta cuantizacion.
- Variante "uncensored": se espera una tasa de rechazos menor en prompts sensibles, sin especificacion de como se logro ni de las garantias.

## Casos de uso

- Asistente conversacional local en GPU de consumo: el modelo cuantizado a 7,0 bpw ocupa aproximadamente 2,5-3 GB, por lo que puede ejecutarse en una RTX 3060 de 12 GB o similar con ExLlamaV3, usando la ventana de contexto heredada del Qwen3-4B base.
- Generacion de codigo en entornos con privacidad de datos: al ser un modelo pequeno y cuantizado, puede desplegarse on-premise sin dependencia de API externa, integrandose en editores o pipelines locales de revision de codigo.
- Investigacion sobre seguridad y red-teaming: la variante "uncensored" sirve para estudiar el comportamiento de modelos sin filtros de rechazo, siempre que se respeten las politicas de uso aplicables y las condiciones de acceso gated.
- Prototipado rapido de aplicaciones conversacionales: con 4,4 GB de pesos y soporte EXL3 en ExLlamaV3, permite iterar sobre prompts y evaluaciones en una sola GPU consumer sin infraestructura de servidor dedicada.
- Inferencia de baja latencia en entornos embebidos o edge: el tamano reducido y los kernels de ExLlamaV3 permiten servir respuestas en tiempo real en escenarios donde un modelo de 7B o 14B no cabria con contexto amplio.
- Evaluacion comparativa de cuantizaciones: este checkpoint puede usarse junto a otras cuantizaciones (GGUF Q4_K_M, AWQ, EXL2) del mismo Qwen3-4B para medir la degradacion de calidad en funcion del bitwidth.
- Clasificacion y extraccion de informacion estructurada en lotes: modelos de 4B densos son adecuados para tareas de resumen, extraccion de campos y etiquetado masivo con coste de inferencia bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: los pesos EXL3 a 7,0 bpw ocupan aproximadamente 2,5-3 GB; sumando la cache KV, el uso tipico ronda 4-6 GB segun la longitud de contexto efectiva.
- GPUs recomendadas: NVIDIA RTX 3060 12 GB, RTX 3090, RTX 4070 Ti, RTX 4090 para uso en consumo; A10G, L4, A100 o H100 para entornos de servidor.
- Compatibilidad con GPU consumer: si, cabe practicamente en cualquier GPU NVIDIA con 8 GB o mas de VRAM.
- Opciones de despliegue: ExLlamaV3 (exllamav3) como libreria nativa para este formato; tambien es posible usar vLLM o TGI solo si existe soporte para EXL3 (no confirmado en la informacion disponible); llama.cpp y Ollama no ofrecen soporte nativo de EXL3, por lo que no son aplicables directamente a este checkpoint.
- Latencia y throughput: no disponibles; dependen de la GPU, la longitud de contexto y los parametros de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-EXL3-7.0bpw | ~2,18 M segun Hub (Qwen3-4B base) | EXL3 7,0 bpw | No disponible | Apache 2.0 | Gated |
| Qwen/Qwen3-4B (base) | 4B | Safetensors bf16/fp16 | Segun ficha oficial de Qwen3 | Apache 2.0 | Abierto |
| Cuantizaciones GGUF de Qwen3-4B (p. ej. Q4_K_M) | 4B | GGUF | Segun ficha | Apache 2.0 | Abierto |
| Cuantizaciones EXL2/EXL3 de Qwen3-4B de otros autores | 4B | EXL2/EXL3 | Segun ficha | Apache 2.0 | Variable |

Nota: no se dispone de benchmarks comparativos publicados para esta cuantizacion concreta, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion a 7,0 bpw introduce degradacion respecto al modelo en bf16; el impacto exacto en perplexidad y en tareas especificas no esta documentado.
- La etiqueta "uncensored" implica que el modelo reduce los rechazos en contenidos sensibles; en produccion esto supone un riesgo de generar contenido inapropiado, sesgado o legalmente problematico sin moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos de 4B de parametros, especialmente en tareas de conocimiento factual y razonamiento largo.
- Idiomas soportados no declarados por el autor; no se garantiza calidad multilingue fuera de los idiomas cubiertos por Qwen3-4B.
- Licencia Apache 2.0 heredada del modelo base, pero el acceso esta restringido (gated): es necesario aceptar condiciones adicionales en Hugging Face, que pueden imponer restricciones de uso no reflejadas solo en la licencia.
- Formato EXL3 requiere ExLlamaV3 y GPUs NVIDIA; no es portable a otros backends sin conversion, lo que limita el despliegue en entornos con hardware no NVIDIA o con frameworks alternativos.
- No hay informacion sobre el procedimiento de "uncensored" ni sobre si se conservan capacidades de tool calling o modo think del Qwen3-4B base.
- La ficha del Hub no documenta datos de calibracion ni evaluciones; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-EXL3-7.0bpw
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
