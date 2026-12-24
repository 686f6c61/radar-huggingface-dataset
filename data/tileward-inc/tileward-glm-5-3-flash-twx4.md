# Tileward-Inc/Tileward-GLM-5.3-Flash-TWX4

## Resumen

Tileward-GLM-5.3-Flash-TWX4 es una cuantizacion del modelo GLM-5.3-Flash de Z.ai, desarrollada por Tileward-Inc. El modelo base es un transformer de tipo mixture-of-experts (MoE) orientado a generacion de texto, y esta version lo comprime al formato propietario TWX4, reduciendo su peso en disco de 642,65 GB (16 bits) a 205,09 GB, lo que supone un 68 % menos (3,13x de reduccion). Segun la model card, el modelo mantiene un rendimiento de prediccion de texto comparable a la version TWFP4 del mismo autor, con un 87,3 % de coincidencia en la siguiente palabra frente al original de 16 bits.

La relevancia de esta ficha radica en que el modelo no publica los pesos en Hugging Face: la model card indica explicitamente que "Weights are not published here" y remite a una reunion con un ingeniero de Tileward para hablar del build. Por tanto, se trata de una ficha de referencia sobre una cuantizacion comercial cerrada, no de un modelo descargable. El modelo base, GLM-5.3-Flash-BF16, es de Z.ai y tiene licencia MIT.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto, los idiomas soportados ni otros detalles tecnicos del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer mixture-of-experts (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TWX4 (formato propietario de Tileward, 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base; la distribucion de pesos de esta build no esta disponible) |
| Formato de pesos | no disponible (pesos no publicados) |

## Arquitectura y entrenamiento

El modelo base, GLM-5.3-Flash-BF16, es un transformer de tipo mixture-of-experts (MoE) segun la etiqueta `moe` de la model card. No se proporcionan datos sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO. Tampoco se detalla si el modelo base incorpora innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La contribucion de esta build es la compresion a TWX4, un esquema de cuantizacion a 4 bits desarrollado por Tileward. Segun la model card, la build TWX4 ocupa 205,09 GB frente a los 642,65 GB del original en 16 bits y los 328,3 GB de la release FP8 de Z.ai. La evaluacion comparativa con la build TWFP4 (204,45 GB) mide la coincidencia de la siguiente palabra con el original de 16 bits sobre 16.352 posiciones, obteniendo un 87,3 % para TWX4 y un 88,8 % para TWFP4, a partir de una ejecucion en la que cada build lee 32 pasajes.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- Razonamiento y codigo: la model card enlaza un estudio de Tileward titulado "We shrank GLM-5.3-Flash by 68%, in line with the original on DeepSWE", lo que indica evaluacion en tareas de agente de codigo (DeepSWE).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada, mas alla de la referencia a DeepSWE.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de cuantizacion en produccion: comparar la fidelidad de TWX4 frente al original BF16 usando la metrica de coincidencia de siguiente palabra (87,3 % sobre 16.352 posiciones) antes de decidir el despliegue.
- Despliegue de agentes de codigo: el estudio asociado evalua el modelo en DeepSWE, por lo que es adecuado para tareas de agente de programacion siempre que se negocie el acceso a los pesos con Tileward.
- Reduccion de huella en disco: con 205,09 GB frente a 642,65 GB del original, el formato facilita el almacenamiento y la distribucion de un modelo MoE de gran tamano en infraestructura propia.
- Comparativa de esquemas de cuantizacion: usar TWX4 y TWFP4 (204,45 GB) como referencia para decidir entre ambos formatos segun la tolerancia a perdida de fidelidad (87,3 % frente a 88,8 %).
- Investigacion sobre compresion de modelos MoE: analizar la relacion entre reduccion de tamano (3,13x) y degradacion de la prediccion de texto.
- Integracion en pipelines de generacion de texto: el pipeline declarado es text-generation, aunque el uso real depende de obtener acceso a los pesos mediante la reunion indicada en la model card.

## Benchmarks y rendimiento

| Metrica | TWX4 | TWFP4 | Original 16 bits |
|---|---|---|---|
| Tamano en disco | 205,09 GB | 204,45 GB | 642,65 GB |
| Coincidencia de siguiente palabra con el original (16.352 posiciones) | 87,3 % | 88,8 % | referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona una evaluacion en DeepSWE en el estudio enlazado, pero no se aportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El peso en disco es de 205,09 GB en TWX4, pero no se indica la VRAM necesaria ni la distribucion por GPU.
- GPU recomendadas: no disponible. Por el tamano del modelo, cabe esperar requisitos de multiplas GPU de datacenter (A100, H100), pero no se confirma en la informacion.
- Cabe en consumer GPU: no disponible; con 205,09 GB de pesos, no es viable en una GPU de consumo unica.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-BF16 (Z.ai) | 642,65 GB | 16 bits | referencia | MIT | pesos publicados en Hugging Face |
| GLM-5.3-Flash FP8 (Z.ai) | 328,3 GB | FP8 | no disponible | no disponible | release de Z.ai |
| Tileward-GLM-5.3-Flash-TWX4 | 205,09 GB | TWX4 (4 bits) | 87,3 % de coincidencia de siguiente palabra | MIT (base) | pesos no publicados; acceso via reunion con Tileward |
| Tileward-GLM-5.3-Flash (TWFP4) | 204,45 GB | TWFP4 (4 bits) | 88,8 % de coincidencia de siguiente palabra | MIT (base) | pesos no publicados; acceso via reunion con Tileward |

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face; la model card remite a una reunion de 30 minutos con un ingeniero de Tileward para obtener acceso.
- La cuantizacion a 4 bits introduce una perdida medible de fidelidad: un 12,7 % de posiciones sin coincidencia con el original de 16 bits en la metrica de siguiente palabra.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- No se especifican restricciones de uso comercial mas alla de la licencia MIT del modelo base; la licencia y condiciones de la build TWX4 no se detallan.
- La ausencia de benchmarks estandar impide validar el rendimiento en tareas concretas mas alla de la metrica de prediccion de texto y la referencia a DeepSWE.
- El formato TWX4 es propietario de Tileward, por lo que el soporte en frameworks de inferencia habituales no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-GLM-5.3-Flash-TWX4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Build TWFP4: https://huggingface.co/Tileward-Inc/Tileward-GLM-5.3-Flash
- Web de Tileward: https://tileward.com
- Estudio "We shrank GLM-5.3-Flash by 68%, in line with the original on DeepSWE": https://tileward.com/research/a-smaller-coding-agent/
- Investigacion de Tileward: https://tileward.com/research/
- Reunion con un ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
