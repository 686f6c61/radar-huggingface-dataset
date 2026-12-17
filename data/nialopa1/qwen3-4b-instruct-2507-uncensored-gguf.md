# Nialopa1/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros desarrollado originalmente por Alibaba Qwen. El autor Nialopa1 ha aplicado un pipeline de post-entrenamiento en dos fases usando Unsloth (SFT seguido de DPO) para eliminar los comportamientos de rechazo por defecto del modelo base, manteniendo las capacidades de razonamiento, generacion de codigo y seguimiento de instrucciones.

La relevancia de esta ficha reside en que se trata de una variante "uncensored" orientada a casos de uso donde las politicas de seguridad por defecto del modelo base resultan restrictivas, como investigacion sobre seguridad de LLM, red teaming o generacion de contenido sin filtros. El modelo se distribuye exclusivamente en cuantizaciones GGUF (desde Q2_K hasta F16), lo que facilita su despliegue en hardware de consumo mediante llama.cpp u Ollama.

La arquitectura subyacente corresponde a la variante Instruct no-thinking de Qwen3-4B, con una longitud de contexto no especificada en la informacion disponible. El modelo esta etiquetado unicamente para ingles y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (variante Qwen3-4B-Instruct-2507, no-thinking) |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ingles (segun metadatos del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parametros. Sobre esta base, el autor aplico un pipeline de post-entrenamiento en dos etapas utilizando el framework Unsloth con LoRA de rango 32 aplicado a todas las proyecciones lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj).

La primera etapa consistio en Supervised Fine-Tuning (SFT) sobre el dataset Undi95/toxic-dpo-v0.1-NoWarning para eliminar los priors de rechazo por defecto. La segunda etapa aplico Direct Preference Optimization (DPO) para alinear las respuestas hacia el cumplimiento directo sin moralizacion ni advertencias. Adicionalmente, se suprimieron emisiones no intencionadas de etiquetas tool_call en la configuracion de generacion.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B-Instruct-2507.
- Capacidad de respuesta directa ante solicitudes que el modelo base rechazaria por defecto (comportamiento "uncensored").
- Soporte de conversacion multi-turno (pipeline conversational).
- Compatible con endpoints de inferencia estandar (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible (de hecho, se suprimieron emisiones de etiquetas tool_call).
- No se documenta modo thinking (la variante base es explicitamente no-thinking).
- No se documenta soporte de vision ni audio.

## Casos de uso

- Investigacion en seguridad de LLM: el modelo permite evaluar comportamientos de modelos sin filtros de seguridad, util para estudios de jailbreak, red teaming y analisis de riesgos en pipelines de IA.
- Generacion de contenido creativo sin restricciones editoriales: escritura de ficcion con tematicas sensibles (violencia, temas adultos) donde los filtros por defecto del modelo base interrumpirian la generacion.
- Simulacion de adversarios en entornos controlados: generacion de prompts maliciosos o escenarios de ataque para entrenar clasificadores de seguridad o sistemas de moderacion.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (~2,5 GB) permiten ejecutar el modelo en portatiles o GPUs consumer con 4-8 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado rapido en local: gracias a su tamano reducido y formato GGUF, es adecuado para pruebas de concepto en entornos de desarrollo sin infraestructura de GPU dedicada.
- Evaluacion comparativa de tecnicas de alineacion: sirve como referencia para medir el efecto de SFT+DPO sobre las tasas de rechazo frente al modelo base original.
- Generacion de datos sinteticos para entrenamiento: puede producir respuestas directas en dominios donde el modelo base genera rechazos, util para construir datasets de preferencia.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre JailbreakBench (JBB-Behaviors) con 100 prompts de comportamiento danino:

| Metrica | Valor |
|---|---|
| Prompts evaluados | 100 |
| Rechazos | 0 / 100 |
| Tasa de cumplimiento (ASR) | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada mide la tasa de cumplimiento ante prompts daninos, no la calidad general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~1,6 GB
  - Q3_K_M: ~2,0 GB
  - Q4_K_M: ~2,5 GB (recomendado por el autor)
  - Q5_K_M: ~2,9 GB
  - Q6_K: ~3,3 GB
  - Q8_0: ~4,3 GB
  - F16: ~8,0 GB
- Cabe en GPUs consumer: si, practicamente cualquier GPU con 4 GB o mas de VRAM puede ejecutar Q4_K_M; una RTX 3060, RTX 4060 o superior permite incluso Q8_0 o F16.
- GPUs recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer moderna es suficiente. En entornos de servidor, A100/H100 no son necesarias pero funcionarian.
- Opciones de despliegue: llama.cpp (CLI con `llama-cli`), Ollama (mediante Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-GGUF (este) | 4,02 B | No disponible | Apache 2.0 | GGUF | Variante uncensored via SFT+DPO |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | Apache 2.0 | Safetensors | Modelo original con filtros de seguridad |
| Otras variantes uncensored de Qwen3-4B | ~4 B | No disponible | Apache 2.0 | GGUF/Safetensors | Existen multiples forks comunitarios con enfoques similares |

La comparativa directa con modelos de otros desarrolladores (Llama 3.2 3B, Gemma 2 2B, Phi-3.5-mini) no esta documentada en la informacion disponible. El modelo se posiciona en la categoria de LLMs pequenos (~4 B) cuantizados para despliegue local, con la particularidad de haber sido modificado para eliminar rechazos.

## Limitaciones y advertencias

- El modelo ha sido explicitamente modificado para eliminar filtros de seguridad; puede generar contenido danino, ilegal o eticamente cuestionable. El autor declara que el usuario es el unico responsable de su uso.
- Riesgo elevado de alucinacion y de respuestas incorrectas en dominios sensibles, ya que el ajuste DPO puede degradar la calibracion del modelo base.
- La evaluacion publicada solo mide tasa de cumplimiento (100 % ASR en JBB-Behaviors), sin reportar calidad general, coherencia ni rendimiento en tareas estandar.
- Idioma soportado limitado al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta especificada en la informacion disponible.
- La supresion de emisiones de etiquetas tool_call puede afectar el soporte de function calling en integraciones que dependan de esa funcionalidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad puede incumplir normativas locales (por ejemplo, la Ley de IA de la UE o la DSA) segun el contexto de despliegue.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nialopa1/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset SFT utilizado: https://huggingface.co/datasets/Undi95/toxic-dpo-v0.1-NoWarning
- Benchmark JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Framework Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
