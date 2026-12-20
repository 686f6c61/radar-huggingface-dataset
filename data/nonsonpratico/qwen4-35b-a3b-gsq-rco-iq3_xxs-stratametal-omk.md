# nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-stratametal-OMK

## Resumen

Qwen4-35B-A3B es un modelo de la familia Qwen (desarrollada por Alibaba) con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, tal como indica su denominacion A3B. Esta ficha corresponde a un empaquetado Open Model Kit (OMK) publicado por el usuario nonsonpratico, que combina una cuantizacion GGUF IQ3_XXS generada por ISTA-DASLab con el motor de inferencia strata-metal 0.2.32-metal.1 y una receta de ejecucion probada sobre Apple Silicon.

El interes de esta publicacion no reside en un modelo nuevo, sino en la reproducibilidad: el kit incluye los pesos cuantizados (26,6 GB), un modelo draft de 222,7 MB para decodificacion especulativa, los parametros exactos de sampling y del motor, y mediciones de rendimiento sobre un Apple M4 Pro de 24 GB. Su relevancia actual es practica: permite ejecutar un MoE de 35B en un portatil con 24 GB de memoria unificada a velocidades de generacion de 59-73 tok/s.

El modelo base es Qwen4-35B-A3B, del que no se dispone de model card detallada en la informacion proporcionada; todos los datos tecnicos de esta ficha provienen de los metadatos del Hub y del README del kit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun la denominacion A3B del modelo base |
| Parametros totales | 20.480.395.008 (metadatos del Hub); el nombre del modelo indica 35B, discrepancia no resuelta en la informacion disponible |
| Parametros activos | Aproximadamente 3B (inferido de la denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | 524.288 tokens (segun la receta del kit) |
| Tipos de cuantizacion | GGUF IQ3_XXS (GSQ-RCO-IQ3_XXS de ISTA-DASLab) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo); la licencia del motor esta en los ficheros de su release |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts, con aproximadamente 3.000 millones de parametros activos por token segun la nomenclatura A3B. El checkpoint distribuido en este repositorio es una cuantizacion IQ3_XXS (metodo GSQ-RCO) realizada por ISTA-DASLab sobre una version previa del autor, y pesa 26,6 GB, acompanada de un modelo draft de 222,7 MB para decodificacion especulativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este kit es de despliegue, no de entrenamiento: la receta incluye decodificacion especulativa con 8 tokens draft y umbral de confianza 0,35, atencion con cache KV en cuantizacion k4, offload de KV a SSD con 64 tokens "hot", y chunking de prompt de 1024 tokens, todo sobre el motor strata-metal para Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento, con modos de razonamiento configurables: high, low, none y xhigh (por defecto low).
- Soporte de tool calling y function calling, segun la seccion "Capabilities" del kit (tools, reasoning).
- Capacidad de agente y razonamiento multi-paso, derivada del soporte de herramientas y de los modos de razonamiento.
- Contexto extenso de hasta 524.288 tokens, adecuado para documentos largos y conversaciones multi-turno.
- Decodificacion especulativa integrada en la receta para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo en local sobre portatil Apple Silicon: el kit esta probado en un M4 Pro de 24 GB con 17 GB de pico de memoria, lo que permite ejecutar un MoE de 35B sin GPU dedicada y con soporte de tool calling para integrarlo en editores o terminales.
- Analisis de documentos extensos: la ventana de 524.288 tokens permite cargar libros tecnicos, expedientes o bases de codigo completas y hacer preguntas sobre ellos en una sola pasada, con la cache KV parcialmente en SSD para no agotar la memoria.
- Agentes autonomos multi-paso: los modos de razonamiento (high, xhigh) y el soporte de herramientas permiten construir flujos de agente que planifican, llaman a APIs y verifican resultados, con el nivel de esfuerzo de razonamiento ajustable segun la tarea.
- Prototipado de pipelines de IA en estaciones de trabajo macOS: al incluir motor, pesos, receta y mediciones, el kit sirve para validar ideas de producto (chat, resumen, extraccion estructurada) sin montar infraestructura de servidor.
- Atencion al cliente automatizada: con contexto largo y tool calling, el modelo puede gestionar conversaciones multi-turno con historial extenso y consultar sistemas externos (pedidos, tickets) mediante funciones.
- Generacion aumentada por recuperacion (RAG) en local: la combinacion de contexto de 524K y ejecucion en 24 GB permite indexar y consultar corpus privados sin enviar datos a la nube.
- Evaluacion de cuantizaciones: investigadores pueden usar este kit como referencia reproducible para medir el impacto de IQ3_XXS frente a otras cuantizaciones del mismo modelo, gracias a las cifras de throughput publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El kit si publica mediciones de rendimiento de inferencia:

| Maquina | Motor | Prompt 130 / 4K / 14K tokens (tok/s) | Generacion (tok/s) | Memoria pico | Fecha |
|---|---|---|---|---|---|
| Apple M4 Pro, 24 GB | strata-metal 0.2.32-metal.1 | 125,4 / 18,3 / 100,3 | 73,4 / 59,5 / 71,7 | 17 GB | 2026-12-16 |

Las mediciones se realizaron con `omk test`, con tres prompts, reinicio del motor entre cada uno y 512 tokens de salida.

## Requisitos de hardware

- Memoria: 17 GB de pico segun la medicion oficial; el kit indica Apple Silicon con 24 GB o mas y macOS 26 o superior.
- GPU recomendadas: Apple M4 Pro de 24 GB (probado). No hay datos para GPUs NVIDIA u otras.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada de 24 GB o superior; no hay datos para RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: el kit usa el motor strata-metal 0.2.32-metal.1 mediante el CLI `omk run`; al ser pesos GGUF, en teoria son compatibles con otros motores GGUF, aunque la receta y las mediciones solo cubren strata-metal.
- Latencia y throughput: generacion de 59,5 a 73,4 tok/s y procesamiento de prompt de 18,3 a 125,4 tok/s segun la longitud del prompt, en el M4 Pro de 24 GB.
- Almacenamiento: 40,8 GB de repositorio (26,6 GB de pesos, 222,7 MB de draft y el resto del kit); se recomienda SSD por el offload de cache KV.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de Qwen4-35B-A3B en la informacion proporcionada, por lo que no es posible comparar de forma rigurosa con alternativas MoE de tamano similar (por ejemplo, otros modelos de la familia Qwen o Mixtral). La unica comparacion disponible es interna: frente a la ejecucion sin cuantizar de un modelo de 35B, esta version IQ3_XXS ocupa 26,6 GB y cabe en 24 GB de memoria unificada, a costa de la perdida de precision inherente a 3 bits.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (IQ3_XXS, este kit) | 20,48B en metadatos / 35B en el nombre | 524.288 | Apache 2.0 | GGUF via OMK |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantizacion agresiva: IQ3_XXS (aproximadamente 3 bits por peso) degrada la calidad respecto al modelo original, especialmente en matematicas, codigo y tareas de razonamiento largo; no hay benchmarks publicados que cuantifiquen esta perdida.
- Discrepancia de parametros: los metadatos del Hub indican 20,48B de parametros mientras el nombre del modelo indica 35B; conviene verificar el modelo base antes de confiar en cualquiera de las dos cifras.
- Dependencia de plataforma: la receta y las mediciones solo cubren Apple Silicon con macOS 26 o superior y el motor strata-metal; el rendimiento en Linux, Windows o GPUs NVIDIA no esta documentado.
- Licencia del motor: el modelo es Apache 2.0, pero la licencia del motor strata-metal esta en los ficheros de su release y no se detalla aqui; revisarla antes de uso comercial.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad publicadas; como cualquier LLM, puede generar contenido incorrecto, agravado por la cuantizacion.
- Idiomas: no se especifican los idiomas soportados; no asumir un buen rendimiento en castellano sin evaluarlo.
- Contexto efectivo: aunque la receta configura 524.288 tokens, el throughput de prompt cae a 18,3 tok/s en prompts de 4K y el offload de KV a SSD puede degradar la latencia en contextos muy largos.
- Uso en produccion: el kit esta orientado a ejecucion local en un solo equipo; no se documentan caracteristicas de servidor (batching concurrente, alta disponibilidad).
- Popularidad baja: 0 likes y 1.102 descargas en el momento de la consulta; no hay comunidad que valide las mediciones de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-stratametal-OMK
- Modelo base en el Hub: https://huggingface.co/nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal
- Revision citada del modelo base: https://huggingface.co/nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal/tree/0decd566f7818f661f6b9ec62efb923268424895
- Repositorio Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release del motor strata-metal: https://github.com/RiccardoTOTI/strata-metal/releases/tag/v0.2.32-metal.1
- Modelo original: Qwen/Qwen4-35B-A3B (referenciado en la model card; no se proporciona URL directa)
