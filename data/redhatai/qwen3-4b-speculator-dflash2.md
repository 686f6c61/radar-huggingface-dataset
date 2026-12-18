# RedHatAI/Qwen3-4B-speculator.dflash2

## Resumen

RedHatAI/Qwen3-4B-speculator.dflash2 es un modelo "speculator" (borrador o drafter) para decodificacion especulativa sobre el modelo base Qwen/Qwen3-4B. Lo desarrolla RedHatAI y se publica bajo licencia Apache 2.0 con 1.410.272.512 parametros en formato safetensors (5,4 GB de repositorio). No es un modelo generativo autonomo: su funcion es proponer secuencias de tokens candidatas que el modelo objetivo Qwen3-4B verifica, acelerando la inferencia sin cambiar la distribucion de salida del modelo verificado.

Tecnicamente implementa la variante DFlash2, que extiende DFlash con convoluciones dinamicas locales y un selector de candidatos para mejorar la prediccion de tokens. Se entrena con la libreria Speculators del proyecto vLLM sobre el dataset inference-optimization/Qwen3-8B-Regenerated-Collection, con secuencias de 8192 tokens y bloques de 9 posiciones. Su relevancia practica es directa: permite reducir la latencia de despliegues de Qwen3-4B en vLLM mediante decodificacion especulativa con hasta 8 tokens propuestos por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo drafter DFlash2 para decodificacion especulativa (convoluciones dinamicas locales y selector de candidatos); arquitectura interna detallada no disponible |
| Parametros totales | 1.410.272.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en entrenamiento; la ventana efectiva la fija el modelo objetivo Qwen3-4B |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del modelo base Qwen/Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere custom_code y la libreria speculators) |

## Arquitectura y entrenamiento

El speculator se define como un modulo borrador acoplado al modelo objetivo Qwen3-4B, con relacion de modelo base "drafter". Emplea 5 capas, un kernel de convolucion de tamano 2 con grupo de convolucion de 16, y un selector con rango 256 y top-k 16. Las capas objetivo del modelo verificado de las que extrae caracteristicas son las 1, 9, 17, 25 y 33. El tamano de bloque es 9 y el numero maximo de anclas es 512.

El entrenamiento se realiza con la libreria Speculators (repo vllm-project/speculators) y un servidor vLLM del modelo Qwen3-4B como verificador, mediante generacion sobre la marcha de datos no disponibles. Los datos provienen de inference-optimization/Qwen3-8B-Regenerated-Collection, con ficheros del tipo autoif, evol_codealpaca, lmsys_arena, magpie, metamathqa, nemotron_chat, nemotron_math, nemotron_stem, orca_math, tulu3, ultrachat, ultrafeedback, ultrainteract. La funcion de perdida combina entropia cruzada (peso 0,1) y distancia de variacion total (peso 0,9), con decaimiento por posicion exponencial fijo (gamma 4,0) y optimizador AdamW con LR 6e-4, scheduler coseno, warmup del 4 %, una epoca, semilla 42 y FSDP por sharding. La innovacion destacable es DFlash2: convoluciones dinamicas locales y un selector de candidatos que filtran las propuestas antes de la verificacion.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-4B (hasta 8 tokens por paso en la configuracion recomendada).
- Prediccion de tokens en dominios de codigo, matematicas, QA, RAG, resumen, tool calling, traduccion y escritura, con tasas de aceptacion publicadas por dataset.
- No realiza generacion de texto autonomo ni razonamiento: su salida pasa siempre por la verificacion del modelo objetivo.
- No tiene tool calling, agentes ni capacidades multilingues propias; esas capacidades residen en Qwen3-4B.
- No soporta vision ni audio.
- Integracion con vLLM mediante la configuracion speculative-config y el metodo dflash2.

## Casos de uso

- Aceleracion de servidores de chat en produccion: desplegando Qwen3-4B en vLLM con este speculator y num_speculative_tokens 8, se reduce el tiempo por token en cargas conversacionales, donde la tasa de aceptacion media ronda los 4,2 tokens por paso en los datasets qa y question.
- Generacion de codigo asistida en IDE: con HumanEval como referencia (89,3 % de aceptacion en la primera posicion y 5,14 tokens de longitud media), el borrador acelera la autocompletacion de codigo en backends que sirven Qwen3-4B.
- Razonamiento matematico en pipelines de evaluacion: en math_reasoning la aceptacion alcanza 92,5 % en la primera posicion y 5,85 de longitud media, el mejor dominio del modelo, adecuado para batch de problemas matematicos.
- Sistemas RAG con contexto largo: con ventanas de hasta 8192 tokens de entrenamiento y 4,25 de longitud media aceptada en rag, el speculator acelera la generacion anclada a documentos recuperados.
- Agentes con tool calling: en tool_call la aceptacion media es de 4,07 tokens por paso, lo que reduce la latencia de las llamadas encadenadas a herramientas.
- Traduccion automatica y tareas de escritura: aceptacion media de 4,42 y 4,24 respectivamente, util en servicios de traduccion de bajo coste con Qwen3-4B como motor.
- Resumen de documentos: aunque es el dominio con menor aceptacion (3,18 de longitud media y 74,5 % en la primera posicion), sigue aportando aceleracion moderada en tareas de resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) del speculator, ya que no es un modelo generativo. La model card publica tasas de aceptacion por posicion:

| Dataset | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Longitud media |
|---|---|---|---|---|---|---|---|---|
| HumanEval | 89,3 % | 77,9 % | 67,0 % | 56,9 % | 48,2 % | 40,6 % | 33,9 % | 5,14 |
| math_reasoning | 92,5 % | 84,4 % | 76,2 % | 68,4 % | 61,0 % | 54,3 % | 47,8 % | 5,85 |
| qa | 80,1 % | 63,7 % | 50,7 % | 41,4 % | 33,9 % | 28,1 % | 23,5 % | 4,21 |
| question | 81,7 % | 64,8 % | 51,7 % | 41,8 % | 34,0 % | 27,9 % | 23,3 % | 4,25 |
| rag | 82,3 % | 65,8 % | 52,6 % | 42,0 % | 33,6 % | 27,1 % | 22,1 % | 4,25 |
| summarization | 74,5 % | 52,2 % | 35,5 % | 23,3 % | 15,7 % | 10,3 % | 6,6 % | 3,18 |
| tool_call | 81,0 % | 63,6 % | 49,9 % | 38,7 % | 30,5 % | 24,1 % | 19,5 % | 4,07 |
| translation | 84,6 % | 69,6 % | 56,5 % | 44,9 % | 35,4 % | 28,3 % | 22,6 % | 4,42 |
| writing | 81,6 % | 64,8 % | 51,6 % | 41,6 % | 33,9 % | 27,8 % | 23,2 % | 4,24 |

## Requisitos de hardware

- VRAM estimada: el speculator pesa 1,41 mil millones de parametros, aproximadamente 2,8 GB en BF16/FP16, mas el modelo objetivo Qwen3-4B (unos 8 GB en BF16). El despliegue conjunto requiere del orden de 11-12 GB en BF16 sin cuantizar; no se publican cifras de cuantizacion.
- GPU recomendadas: el modelo se valido en Nvidia H100; el entrenamiento de referencia usa 4 GPU en paralelo con FSDP, mas una GPU adicional para el servidor vLLM.
- GPU de consumo: cabe en tarjetas con 16 GB o mas (por ejemplo RTX 4090 o RTX 4080) si se sirve el modelo objetivo en BF16; con cuantizaciones de Qwen3-4B podria entrar en tarjetas de 12 GB, aunque no se han publicado pruebas.
- Opciones de despliegue: vLLM con la configuracion speculative-config y method dflash2 (requiere una version de vLLM desde el PR 52816). No se menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican numeros de latencia ni de tokens por segundo; el beneficio se infiere de las tasas de aceptacion (longitud media aceptada entre 3,18 y 5,85 tokens por paso segun dominio).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-4B-speculator.dflash2 | Drafter especulativo DFlash2 | 1,41 mil millones | 8192 (entrenamiento) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-4B | Modelo generativo base | 4 mil millones (aprox.) | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otros speculators de la familia Speculators para Qwen3-4B | Drafter especulativo (variantes DFlash) | no disponible | no disponible | Apache 2.0 | Hugging Face / vllm-project/speculators |

No se dispone de datos publicados de otros drafter comparables (EAGLE, Medusa o variantes DFlash) en la informacion proporcionada, por lo que la comparativa de rendimiento entre speculators queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen3-4B y vLLM con soporte de dflash2 no puede usarse; la salida siempre depende de la verificacion del modelo base.
- Requiere una version concreta de vLLM (PR 52816) y la libreria speculators con custom_code; la compatibilidad con versiones estables no esta garantizada.
- La aceleracion depende del dominio: en resumen la longitud media aceptada cae a 3,18 tokens, frente a 5,85 en matematicas, por lo que el beneficio es menor en tareas de resumen.
- La ventana de entrenamiento es de 8192 tokens; no hay datos sobre el comportamiento con contextos mayores del modelo objetivo.
- No se publican datos de sesgos, alucinacion ni evaluaciones de seguridad del speculator; al no generar texto libre, estos riesgos recaen en Qwen3-4B.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento.
- El repo ocupa 5,4 GB para 1,41 mil millones de parametros, lo que sugiere pesos en precision alta o ficheros adicionales; no se detalla la composicion.
- El modelo tiene pocas descargas (320) y cero likes en el momento de la consulta, lo que indica una validacion limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3-4B-speculator.dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria Speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/inference-optimization/Qwen3-8B-Regenerated-Collection
- PR de vLLM con soporte dflash2: https://github.com/vllm-project/vllm/pull/52816
