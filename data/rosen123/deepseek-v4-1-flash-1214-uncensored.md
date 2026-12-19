# Rosen123/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Rosen123 bajo el paraguas del proyecto OpenUncensored. Su proposito es eliminar los mecanismos de rechazo del modelo original mediante una tecnica de "abliteration", manteniendo al mismo tiempo el rendimiento general en tareas ordinarias. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (procesa imagenes y texto), aunque la model card no detalla la arquitectura interna.

El modelo resulta relevante para desarrolladores e investigadores que necesitan un modelo sin filtros de seguridad para tareas de investigacion, analisis de contenido sensible o entornos donde los rechazos del modelo base interfieren con el flujo de trabajo. La model card reporta metricas de "harmful prompts" con una tasa de respuestas completas de 87/100 (thinking off) y 88/100 (thinking on), frente a 0/100 y 1/100 del modelo base, con una tasa de rechazos reducida de 98/100 a 8/100. El repo ocupa 510,3 GB, lo que sugiere pesos en precision alta (probablemente FP8 segun los tags), y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el tag deepseek_v41 indica familia DeepSeek V4.1; el pipeline image-text-to-text sugiere multimodal) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona hasta 4.096 tokens con thinking off y 8.192 con thinking on en las evaluaciones, pero no especifica la ventana de contexto oficial) |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni del finetune. El tag deepseek_v41 y el pipeline image-text-to-text indican que se trata de un modelo de la familia DeepSeek V4.1 con capacidad multimodal (entrada de imagen y texto). El modelo se distribuye en formato safetensors con cuantizacion de 8 bits en FP8, y el repo ocupa 510,3 GB.

El entrenamiento del finetune consistio en una edicion de pesos orientada a reducir los rechazos ("abliterated"), segun la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card incluye una evaluacion de deriva (KL divergence) sobre 64 prompts inocuos: KL medio por token de 0,076 (thinking off, primeros 32 tokens) y 0,049 (thinking on), frente a un suelo de ruido de 0,030 y 0,009 respectivamente, lo que indica una desviacion pequena respecto al modelo original en prompts ordinarios. El modelo conserva el mismo rendimiento que el modelo base en Humanity's Last Exam (HLE).

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), lo que permite tareas de vision-lenguaje.
- Modo de razonamiento ("thinking") activable, con hasta 8.192 tokens en modo thinking y 4.096 en modo sin thinking segun la configuracion de evaluacion.
- Reduccion drastica de rechazos ante prompts considerados daninos: 87/100 respuestas completas en thinking off y 88/100 en thinking on, frente a 0/100 y 1/100 del modelo base.
- Capacidad multilingue: no disponible (no se especifican idiomas soportados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo thinking sugiere capacidad de razonamiento extendido.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando tasas de respuesta y deriva (KL) frente al modelo base para analizar el efecto de la abliteration en la alineacion.
- Analisis de contenido sensible en entornos controlados: investigadores que necesitan procesar textos o imagenes que el modelo base rechazaria (por ejemplo, analisis de discurso de odio o material de seguridad) pueden usar este finetune para obtener respuestas completas y documentar el contenido.
- Evaluacion de robustez y jailbreaks: al tener una tasa de rechazos muy baja (8/100 en thinking off), sirve como referencia para medir la eficacia de mecanismos de seguridad en otros modelos.
- Generacion de texto multimodal en aplicaciones internas: el pipeline image-text-to-text permite describir imagenes o responder preguntas sobre ellas en flujos donde los rechazos del modelo base interrumpirian el proceso.
- Despliegue via API sin GPU: la model card ofrece un endpoint compatible con OpenAI (OpenUncensored API) a 250+ tokens por segundo, util para prototipado rapido sin infraestructura propia.
- Experimentos de razonamiento extendido: el modo thinking con hasta 8.192 tokens permite tareas de razonamiento multi-paso en las que se requiere una cadena de pensamiento larga, aunque no se documentan capacidades especificas de agentes.
- Fine-tuning posterior: al estar bajo licencia MIT y en formato safetensors, el modelo puede servir como base para ajustes adicionales en dominios especificos.

## Benchmarks y rendimiento

La model card proporciona los siguientes resultados comparando el modelo base con este finetune:

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token (thinking off, primeros 32 tokens) | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token (thinking on, primeros 32 tokens) | 0,009 (suelo de ruido) | 0,049 |

Las evaluaciones de "harmful prompts" se realizaron sobre 100 solicitudes retenidas, con temperatura 1,0, top-p 0,95 y top-k 20, hasta 4.096 tokens (thinking off) y 8.192 (thinking on), calificadas por dos jueces de familias distintas (Kimi y GLM). El modelo conserva el mismo resultado que el modelo base en Humanity's Last Exam (HLE), sin cifra concreta publicada. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 510,3 GB en safetensors con cuantizacion 8-bit/FP8, lo que sugiere un modelo de gran tamano, pero no se infiere el tamano exacto de parametros ni la VRAM necesaria.
- GPU recomendadas: no disponible. Dado el tamano del repo (510,3 GB), el despliegue local requeriria infraestructura de gama alta (multi-GPU), aunque no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repo hace improbable que quepa en una GPU consumer individual, pero no se confirma.
- Opciones de despliegue: la model card menciona uso local con transformers y despliegue via API compatible con OpenAI (OpenUncensored API). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la API de OpenUncensored reporta 250+ tokens por segundo, sin especificar el hardware subyacente.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria. El unico punto de comparacion documentado es el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214:

| Modelo | Parametros | Contexto | Rechazos (thinking off) | MMLU (thinking off) | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | 98 / 100 | 83,7 % | No disponible |
| DeepSeek-V4.1-Flash-1214-Uncensored | No disponible | No disponible | 8 / 100 | 83,0 % | MIT |

No se conocen otros modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; no debe desplegarse en aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: el modelo responde a preguntas sin respuesta en SQuAD 2.0 en 18/100 casos (frente a 14/100 del base), lo que indica una ligera tendencia mayor a inventar respuestas.
- Deriva respecto al modelo base: el KL medio por token es de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, con la mayor parte de la deriva concentrada en el primer token de formato; la desviacion es pequena pero no nula.
- La model card no especifica idiomas soportados, por lo que no se garantiza un rendimiento multilingue equivalente al del modelo base.
- No se documentan capacidades de tool calling, function calling ni agentes, por lo que su uso en pipelines que requieran estas funciones no esta respaldado por la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base tiene licencia no disponible en esta ficha; conviene verificar las condiciones del modelo original antes de uso comercial.
- El recuento de parametros no esta verificado y no se debe inferir el tamano del modelo a partir del tamano del repo.
- El modelo fue creado y actualizado el 2026-12-19, con 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Rosen123/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
