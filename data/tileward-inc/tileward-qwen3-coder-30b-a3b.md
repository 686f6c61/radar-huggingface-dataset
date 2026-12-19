# Tileward-Inc/Tileward-Qwen3-Coder-30B-A3B

## Resumen

Tileward-Qwen3-Coder-30B-A3B es una version comprimida del modelo Qwen3-Coder-30B-A3B-Instruct, desarrollado por el equipo Qwen y publicado bajo licencia Apache-2.0. Tileward, una empresa especializada en compresion de modelos, ha reducido el modelo original de 61,1 GB a 18,5 GB, lo que supone una compresion de 3,3 veces respecto al original.

El modelo mantiene la arquitectura Mixture-of-Experts (MoE) del original y esta orientado a generacion de codigo y texto. Segun la model card, la compresion preserva un 99,7% de acuerdo en la siguiente prediccion de token (la opcion principal del modelo original aparece dentro del top 5 del modelo comprimido), lo que sugiere una degradacion minima en la distribucion de salida.

Es relevante porque permite ejecutar un modelo de codigo de 30B parametros en hardware significativamente menor, reduciendo los requisitos de VRAM y almacenamiento. Sin embargo, los pesos no estan publicados en Hugging Face: el acceso se realiza previa solicitud mediante una reunion con un ingeniero de Tileward.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), heredada de Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compresion propietaria de Tileward (3,3x respecto al original); no se detallan formatos adicionales |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (pesos no publicados en Hugging Face) |

## Arquitectura y entrenamiento

El modelo es una version comprimida del Qwen3-Coder-30B-A3B-Instruct, que emplea una arquitectura Mixture-of-Experts con 30B parametros totales y aproximadamente 3B parametros activos por token. Tileward aplica una tecnica de compresion propietaria que reduce el tamano en disco de 61,1 GB a 18,5 GB (factor de 3,3x).

La model card no detalla el metodo exacto de compresion ni si hubo reentrenamiento posterior. El unico dato de fidelidad publicado es que el top 1 del modelo original cae dentro del top 5 del modelo comprimido en el 99,7% de los casos. No se informa sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y codigo, heredadas de Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento y resolucion de problemas de programacion.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen3-Coder, no verificada especificamente en la version comprimida).
- Capacidades de agente y razonamiento multi-paso (heredadas del base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo comprimido ocupa 18,5 GB, lo que permite desplegarlo en estaciones de trabajo con una unica GPU de gama alta y ofrecer autocompletado y generacion de codigo sin depender de APIs externas.
- Generacion de codigo en pipelines de CI/CD: al heredar las capacidades de tool calling del modelo base, puede integrarse en flujos automatizados de revision de codigo o generacion de tests.
- Prototipado de agentes de codigo: con 30B parametros y 3B activos, el coste de inferencia por token es reducido, lo que facilita iterar sobre agentes multi-paso en entornos de desarrollo.
- Despliegue en entornos con restricciones de almacenamiento: la reduccion de 61,1 GB a 18,5 GB simplifica la distribucion del modelo en infraestructura con cuotas de disco limitadas.
- Evaluacion comparativa de tecnicas de compresion: el modelo sirve como caso de estudio para medir el impacto de la compresion 3,3x en tareas de generacion de codigo, dado el 99,7% de acuerdo en next-token.
- Inferencia en servidores con VRAM limitada: al reducir el tamano de pesos, es posible servir el modelo en GPUs que no admitirian la version original en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el acuerdo de siguiente token con el modelo original: 99,7% de casos en los que la opcion principal del original aparece en el top 5 del modelo comprimido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 18,5 GB de pesos en disco, la inferencia en precision de almacenamiento requeriria al menos ~19-20 GB de VRAM, mas overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor; por tamano, encajaria en GPUs con 24 GB o mas (RTX 4090, A10, L4) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) si el overhead de contexto es moderado; no confirmado por el autor.
- Opciones de despliegue: no disponibles; el formato de pesos no esta publicado, por lo que no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tileward-Qwen3-Coder-30B-A3B | 30B totales / 3B activos | No disponible | Apache-2.0 | Bajo solicitud |
| Qwen3-Coder-30B-A3B-Instruct | 30B totales / 3B activos | No disponible en esta ficha | Apache-2.0 | Publico en Hugging Face |
| Alternativas de codigo de tamano similar | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo identificado es el modelo base Qwen3-Coder-30B-A3B-Instruct, del que esta version es una compresion 3,3x menor.

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face; el acceso requiere solicitud previa mediante reunion con un ingeniero, lo que limita la reproducibilidad y la evaluacion independiente.
- La compresion introduce una perdida de fidelidad: aunque el 99,7% de acuerdo en top-5 es alto, no se han publicado evaluaciones en tareas completas de codigo (HumanEval, SWE-bench, etc.).
- No se detalla el metodo de compresion, lo que impide auditar posibles sesgos introducidos.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la documentacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que la compresion propietaria de Tileward no anada restricciones adicionales en el acuerdo de acceso.
- Al ser un modelo derivado de Qwen3-Coder, hereda las limitaciones del base, que no estan documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3-Coder-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Web de Tileward: https://tileward.com
- Investigacion de Tileward: https://tileward.com/research/
- Solicitud de acceso (calendario): https://calendar.app.google/hg2DzFTxKJgwFWm19
