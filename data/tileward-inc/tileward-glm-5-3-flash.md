# Tileward-Inc/Tileward-GLM-5.3-Flash

## Resumen

Tileward-GLM-5.3-Flash es una version comprimida y cuantizada del modelo base zai-org/GLM-5.3-Flash de Z.ai, desarrollada por Tileward-Inc. Se trata de un modelo de generacion de texto con arquitectura MoE (Mixture of Experts) que parte del checkpoint original en 16 bits y lo reduce a 204,45 GB, lo que supone un 68 % menos de peso (3,1x) respecto al original y un 38 % menos (1,6x) que la release FP8 de Z.ai (328,3 GB).

La propuesta de valor es mantener el rendimiento del modelo original en tareas de codigo agente mientras se reduce drasticamente el espacio en disco y los requisitos de memoria: segun los datos declarados por el autor, el modelo obtiene un 64,6 % de tareas resueltas en DeepSWE v1.1 (113 tareas), frente al 63,4 % que Z.ai reporta para el original con su propia ejecucion (no comparativa lado a lado). Ademas, el autor indica que el modelo cabe en 2 tarjetas GPU con todos los pesos en memoria.

Es relevante ahora porque demuestra que la compresion agresiva de modelos MoE de gran tamano puede hacerse sin degradar el rendimiento en benchmarks de codigo, y porque el modelo se distribuye bajo licencia MIT. No obstante, los pesos no estan publicados en Hugging Face: el acceso es bajo peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo comprimido/cuantizado; el autor indica 204,45 GB en disco frente a 642,65 GB del original en 16 bits y 328,3 GB del FP8 de Z.ai) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos no publicados en Hugging Face; acceso bajo peticion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del checkpoint base zai-org/GLM-5.3-Flash de Z.ai. Tileward aplica un proceso de compresion y cuantizacion sobre los pesos del original en 16 bits, reduciendo el tamano en disco de 642,65 GB a 204,45 GB. La model card no detalla el esquema de cuantizacion empleado (numero de bits, granularidad, tratamiento de expertos) ni el proceso de calibracion.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO: al ser un modelo derivado por cuantizacion, no hay entrenamiento adicional documentado en la informacion disponible. El autor publica una metrica propia de fidelidad, la "next-word agreement with the 16-bit original", que situa en un 88,8 % la coincidencia de la siguiente palabra con el original de 16 bits. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento orientado a tareas de codigo agente: el benchmark declarado es DeepSWE v1.1 (113 tareas), un conjunto de tareas de ingenieria de software.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: inferido por el uso de DeepSWE como benchmark de referencia, pero no documentado explicitamente.
- Capacidades multilingues: limitadas al ingles segun el tag `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo esta evaluado en DeepSWE v1.1, un benchmark de tareas de ingenieria de software, con un 64,6 % de tareas resueltas, por lo que es adecuado para pipelines de resolucion automatica de issues y tareas de desarrollo.
- Despliegue en infraestructura limitada: al ocupar 204,45 GB en disco y caber en 2 tarjetas GPU con todos los pesos cargados, permite servir un modelo de la familia GLM-5.3-Flash en nodos con menos memoria que los necesarios para el original de 642,65 GB.
- Reduccion de costes de almacenamiento y transferencia: el modelo es un 68 % mas pequeno que el original en 16 bits y un 38 % mas pequeno que el FP8 de Z.ai, lo que abarata el almacenamiento de checkpoints y la distribucion interna entre nodos.
- Evaluacion de tecnicas de compresion: la metrica de next-word agreement (88,8 %) permite usar el modelo como caso de estudio de fidelidad de cuantizacion frente al original.
- Sustitucion de la release FP8 de Z.ai: para equipos que ya usan GLM-5.3-Flash FP8, este checkpoint reduce el espacio en disco un 38 % manteniendo, segun el autor, el rendimiento en DeepSWE.
- Prototipado de asistentes de programacion en ingles: el modelo esta orientado a generacion de texto en ingles y tareas de codigo, adecuado para entornos de desarrollo internos.
- Uso comercial: la licencia MIT permite integracion en productos comerciales, siempre que se obtenga acceso a los pesos bajo peticion.

## Benchmarks y rendimiento

| Benchmark | Tileward-GLM-5.3-Flash | GLM-5.3-Flash (original, reporte de Z.ai) | Notas |
|---|---|---|---|
| DeepSWE v1.1 (113 tareas), tareas resueltas % | 64,6 | 63,4 | Ejecuciones independientes, no lado a lado; metrica no verificada |
| Next-word agreement con el original en 16 bits | 88,8 % | no aplica | Test propio de Tileward; metrica no verificada |

| Modelo | Tamano en disco | DeepSWE v1.1 |
|---|---|---|
| GLM-5.3-Flash (original, 16 bits) | 642,65 GB | 63,4 % (reporte de Z.ai) |
| GLM-5.3-Flash FP8 (release de Z.ai) | 328,3 GB | no disponible |
| Tileward-GLM-5.3-Flash | 204,45 GB | 64,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el modelo cabe en 2 tarjetas GPU con todos los pesos en memoria, lo que implica al menos 204,45 GB de VRAM agregada para carga completa de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos, el despliegue requiere GPUs de centro de datos con memoria agregada superior a 204 GB.
- Cabe en consumer GPU: no. El tamano de pesos (204,45 GB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE v1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-GLM-5.3-Flash | no disponible (MoE) | no disponible | 64,6 % (no verificado) | MIT | Bajo peticion |
| GLM-5.3-Flash (original, 16 bits) | no disponible (MoE) | no disponible | 63,4 % (reporte de Z.ai) | MIT | Publicado en Hugging Face |
| GLM-5.3-Flash FP8 (Z.ai) | no disponible (MoE) | no disponible | no disponible | MIT | Publicado en Hugging Face |

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: el acceso es bajo peticion mediante reserva de reunion con un ingeniero, lo que limita la reproducibilidad y la evaluacion independiente.
- Las metricas declaradas (64,6 % en DeepSWE y 88,8 % de next-word agreement) estan marcadas como no verificadas y provienen de ejecuciones propias del autor; la comparacion con el 63,4 % de Z.ai no es lado a lado.
- La fidelidad al original es del 88,8 % en coincidencia de siguiente palabra, lo que implica que aproximadamente 1 de cada 9 predicciones difiere del modelo de 16 bits; el impacto en tareas largas de agente no esta cuantificado.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- No se documenta el esquema de cuantizacion ni el proceso de calibracion, lo que dificulta evaluar riesgos de degradacion en dominios distintos al de codigo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en contextos largos mas alla del benchmark declarado.
- La licencia MIT del modelo derivado es permisiva, pero el acceso esta condicionado a la aprobacion del proveedor, lo que puede afectar a despliegues comerciales que requieran distribucion automatica.
- No se dispone de datos de latencia, throughput ni requisitos de despliegue (vLLM, TGI, llama.cpp).

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-GLM-5.3-Flash
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Web de Tileward: https://tileward.com
- Research R-012 (compresion de GLM-5.3-Flash): https://tileward.com/research/a-smaller-coding-agent/
- Metodologia de evaluacion: https://tileward.com/evals/#compressed-model-glm
- Evaluaciones de Tileward: https://tileward.com/evals/
- Investigacion de Tileward: https://tileward.com/research/
- Reserva de reunion para acceso: https://calendar.app.google/hg2DzFTxKJgwFWm19
