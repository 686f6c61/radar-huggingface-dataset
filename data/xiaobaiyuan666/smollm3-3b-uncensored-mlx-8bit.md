# xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-8bit

## Resumen

SmolLM3-3B-Uncensored-MLX-8bit es una variante ajustada (uncensored) del modelo SmolLM3-3B de Hugging Face, convertida a cuantizacion de 8 bits para el framework MLX de Apple Silicon. El autor del repositorio es xiaobaiyuan666, que parte de la conversion previa de mlx-community (SmolLM3-3B-8bit) y modifica los pesos de lenguaje para reducir los rechazos en las respuestas. Se distribuye con licencia Apache 2.0.

El modelo esta orientado a generacion de texto conversacional y a la ejecucion local en equipos con chip de Apple (M1, M2, M3, M4, M5 Max). Su relevancia practica reside en combinar un modelo base de 3B parametros con cuantizacion de 8 bits en formato MLX, lo que permite inferencia en memoria unificada sin GPU dedicada. El autor reporta en su model card 77,71 tokens/s de extremo a extremo y 105,6 ms hasta el primer token en un Apple M5 Max con 128 GiB de RAM, asi como resultados propios en tareas de reparacion y generacion de codigo Python (0/9 en reparaciones estrictas con firma, 7/12 en funciones bilingues nuevas).

La longitud de contexto, el numero de parametros totales del checkpoint y los idiomas soportados no estan indicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B) |
| Parametros totales | No disponible (el recuento del repositorio no es de fiar, segun la ficha) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 3,3 GB |
| Libreria | mlx |
| Modelo base | mlx-community/SmolLM3-3B-8bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del SmolLM3-3B original de Hugging Face y sufre dos transformaciones: primero la cuantizacion de 8 bits realizada por mlx-community y, posteriormente, una modificacion de los pesos de lenguaje por parte de xiaobaiyuan666 para obtener la variante "uncensored". No se han publicado detalles sobre el metodo de cuantizacion (per-group, per-tensor, etc.), el conjunto de datos utilizado para el ajuste de desinhibicion, ni si hubo tecnicas de RLHF, DPO o SFT en ese proceso.

La model card indica que los pesos y el tokenizador no se han modificado desde la version anterior del checklist, y que la actualizacion es solo de benchmarks. No constan innovaciones tecnicas propias del autor: el modelo conserva el comportamiento del checkpoint original salvo el ajuste de rechazos.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat (se observa `apply_chat_template` con `enable_thinking=False` en el ejemplo de codigo).
- Modo de razonamiento opcional segun el ejemplo de la model card (etiquetas think), aunque no se detallan capacidades adicionales de vision, audio ni tool calling.
- Generacion y reparacion de codigo Python: el autor reporta 0/9 en reparaciones estrictas con firma y 7/12 en funciones bilingues nuevas.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Uso de tool calling o function calling: no disponible documentado.
- Capacidades de agentes y razonamiento multi-paso: no disponibles documentadas.
- Variante "uncensored": la model card advierte que el nombre es de la serie y que no garantiza respuestas no-rechazo en todos los casos.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se carga con `mlx_lm` sobre Apple Silicon y permite conversaciones en chip sin depender de servicios en la nube, dado que los pesos de 8 bits ocupan 3,3 GB.
- Prototipado de apps con IA en portatiles Apple: integracion en scripts Python mediante MLX-LM (probado con MLX-LM 0.32.3.dev8+g0d4d3d04f, empaquetado en oMLX 0.8.6rc2) para tareas de chat embebidas.
- Generacion de funciones Python sencillas: los resultados del autor (7/12 en funciones bilingues) muestran un uso aceptable para generacion de codigo de baja complejidad fuera de entornos de produccion.
- Evaluacion de modelos "uncensored" para investigacion: permite estudiar el efecto del ajuste de rechazos sobre un modelo base de 3B y comparar sus salidas con la version sin modificar.
- Educacion y demostraciones offline: despliegue en aula o escenarios sin internet gracias a la inferencia local en memoria unificada.
- Inferencia de baja latencia en Apple: los 105,6 ms hasta el primer token reportados en M5 Max lo hacen adecuado para demos interactivas en local.
- Tests de robustez y seguridad: uso como sujeto de pruebas para comparar tasas de rechazo y sesgos frente al SmolLM3-3B original.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (Apple M5 Max, 128 GiB, batch 1, mediana de tres ejecuciones en caliente):

| Metrica | XBY |
|---|---:|
| Python reparaciones estrictas / 9 | 0 |
| Mismas reparaciones con recordatorio de firma / 9 | 0 |
| Funciones bilingues nuevas / 12 | 7 |
| Respuestas exactas adicionales / 12 | 11 |
| Tokens/s extremo a extremo | 77,71 |
| Milisegundos hasta el primer token | 105,6 |

Nota del autor: el 0/9 se refiere a que ninguna de las nueve reparaciones cumple simultaneamente firma, formato de salida y todos los casos de prueba; no implica que el modelo no sepa programar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 3,3 GB en disco, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos de 8 bits (mas espacio para KV cache no cuantificada).
- GPU recomendadas: no aplica en MLX, que se ejecuta sobre Apple Silicon (segun etiqueta del repo); el rendimiento documentado corresponde a un Apple M5 Max con 128 GiB.
- Cabe en consumer GPU: no esta indicado para GPUs NVIDIA o AMD en esta distribucion (es un formato MLX); en Apple Silicon cabe en configuraciones con 8 GB o mas de memoria unificada, aunque no hay datos de rendimiento publicados para esos equipos.
- Opciones de despliegue: MLX-LM (`mlx_lm`) y oMLX; no se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: 77,71 tokens/s y 105,6 ms hasta el primer token en M5 Max con 128 GiB, batch 1. No hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-8bit | No disponible (base 3B) | No disponible | Apache 2.0 | Hugging Face, MLX | Variante uncensored en 8 bits para Apple Silicon |
| mlx-community/SmolLM3-3B-8bit | 3B | No disponible | Apache 2.0 | Hugging Face, MLX | Modelo base sin el ajuste uncensored |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible | Apache 2.0 | Hugging Face | Modelo original en safetensors/PyTorch |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card aclara que "Uncensored" es solo el nombre de la serie y que los flags de rechazo en muestras pequenas no garantizan una respuesta a cualquier peticion; algunas solicitudes pueden seguir siendo rechazadas.
- Al ser una modificacion de pesos sin documentacion del proceso de ajuste, no se conocen los posibles sesgos introducidos ni su impacto en calidad general (se observa un 0/9 en reparaciones estrictas).
- No hay datos sobre idiomas, contexto maximo ni calidad multilingue; no debe asumirse soporte equilibrado entre idiomas.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones estandar de fidelidad publicadas.
- Distribucion exclusivamente en MLX: no es directamente utilizable en vLLM, llama.cpp, Ollama ni GPUs dedicadas sin reconvertir los pesos.
- Uso comercial permitido por Apache 2.0, pero el ajuste uncensored puede ser inadecuado para aplicaciones en produccion con requisitos de seguridad o moderacion de contenido.
- El recuento de parametros del repositorio no esta verificado, por lo que las estimaciones de VRAM deben basarse en el tamano del repo (3,3 GB), no en el listado de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-8bit
- Modelo base en MLX: https://huggingface.co/mlx-community/SmolLM3-3B-8bit
- Revision fijada del checkpoint: https://huggingface.co/xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-8bit/tree/555d0495374d292587a676ab6291c4198253cb0b
- Revision fijada de la fuente MLX: https://huggingface.co/mlx-community/SmolLM3-3B-8bit/tree/316f091e34982bc6eaf7f6cc1db82bdb77ac2103
- Informe de benchmark: benchmarks/README.md (relativo al repositorio)
- Resultados por item: benchmarks/results.json (relativo al repositorio)
- Cambios: CHANGES.md (relativo al repositorio)
- Checksums: SHA256SUMS (relativo al repositorio)
- Licencia: LICENSE (relativo al repositorio)
