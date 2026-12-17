# Tileward-Inc/Tileward-GLM-5.3

## Resumen

Tileward-GLM-5.3 es una version comprimida y cuantizada del modelo GLM-5.3 de Z.ai (753.000 millones de parametros, arquitectura MoE), desarrollada por Tileward mediante su esquema de compresion propietario TWFP4. El objetivo es reducir drasticamente el espacio en disco y la huella de memoria del modelo original sin degradar su calidad: segun el autor, ocupa 464,8 GB frente a los 755,6 GB de la version FP8 de Z.ai y los 1.506,7 GB del original en 16 bits, lo que supone un 38 % menos que la FP8 y un 69 % menos que el original.

La relevancia de esta ficha esta en que se trata de un modelo de codigo abierto solo en apariencia: la model card declara explicitamente que los pesos no se publican en Hugging Face y que el acceso es bajo peticion, mediante una reunion con un ingeniero de Tileward. Ademas, la licencia heredada del modelo base (GLM-5.3 License) no es una licencia estandar de codigo abierto, lo que condiciona cualquier uso comercial.

El modelo esta orientado a generacion de texto en ingles, con capacidades destacadas en tareas de programacion agente (DeepSWE, Terminal-Bench 2.0), llamadas a herramientas y manejo de contextos muy largos (el autor reporta pruebas con prompts de 130.063 tokens). Todos los resultados de benchmarks estan declarados por el autor y marcados como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de zai-org/GLM-5.3) |
| Parametros totales | 753.000 millones (modelo base GLM-5.3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reportan pruebas con prompts de 130.063 tokens) |
| Tipos de cuantizacion | TWFP4 (esquema propietario de Tileward, 4 bits) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | GLM-5.3 License (licencia "other" del modelo base) |
| Formato de pesos | no disponible (pesos no publicados en Hugging Face) |

## Arquitectura y entrenamiento

Tileward-GLM-5.3 no es un modelo entrenado desde cero, sino una cuantizacion del GLM-5.3 de Z.ai. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 753.000 millones de parametros totales; la model card no detalla el numero de parametros activos por token ni la composicion del dataset de entrenamiento original. El proceso de Tileward consiste en aplicar su esquema de compresion TWFP4, que reduce los pesos a 4 bits y produce un artefacto de 464,8 GB, frente a los 755,6 GB de la release FP8 de Z.ai y los 1.506,7 GB del checkpoint original en 16 bits.

El autor reporta que la cuantizacion preserva la calidad del modelo: MMLU 5-shot de 86,2 % frente a 86,1 % de la FP8 y 86,3 % del original en 16 bits, y una tasa de acuerdo de siguiente palabra con el original del 91,9 %, identica a la de la release FP8. Tambien reporta una reduccion de la tasa de hechos inventados (1,4 % frente a 2,2 % de la FP8 y 1,7 % del original) y una mejora en DeepSWE (86 de 113 tareas resueltas frente a 74 de la FP8). En Terminal-Bench 2.0, en cambio, la cuantizacion pierde algo de rendimiento (56 de 77 frente a 58 de la FP8). La model card no describe innovaciones tecnicas de decodificacion especulativa ni mecanismos de atencion lineal; el foco es exclusivamente la compresion de pesos.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Programacion y tareas de ingenieria de software agente: el autor reporta 76,1 % de tareas resueltas en DeepSWE (113 tareas) y 72,7 % en Terminal-Bench 2.0 (77 tareas).
- Llamadas a herramientas (tool calling): 1.200 de 1.200 llamadas correctas en el test propio de Tileward.
- Manejo de contextos muy largos: 10 de 10 passkeys encontradas en un prompt de 130.063 tokens.
- Reduccion de alucinacion en tareas de extraccion de hechos: 1,4 % de hechos inventados en el test propio.
- Capacidades multilingues: la model card solo declara ingles; no hay datos sobre otros idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede resolver tareas de ingenieria de software de varios pasos (76,1 % en DeepSWE) y operar en entornos de terminal (72,7 % en Terminal-Bench 2.0), lo que lo hace adecuado para pipelines de CI/CD con agentes que editan codigo y ejecutan comandos.
- Orquestacion de herramientas en produccion: con 1.200 de 1.200 llamadas correctas en el test del autor, es candidato para sistemas de function calling donde la fiabilidad del esquema de llamada es critica.
- Analisis de documentos largos: las pruebas con prompts de 130.063 tokens y 10 de 10 passkeys recuperadas indican que puede usarse para extraer informacion de contratos, informes o bases de codigo extensas.
- Generacion de documentacion tecnica con control de alucinacion: la tasa de 1,4 % de hechos inventados en el test del autor lo hace util para redactar resumenes de documentos donde la fidelidad factual es importante.
- Despliegue en infraestructura con memoria limitada: al ocupar 55,3 GiB por tarjeta en una configuracion de ocho GPU (frente a 89,4 GiB de la FP8 y 176,5 GiB del original), permite servir el modelo en nodos con menos VRAM por dispositivo.
- Cache de contexto extendida: el autor reporta que la cache al 90 % de cada tarjeta alberga 4.047.872 tokens frente a 3.267.776 de la FP8, lo que favorece escenarios de conversacion multi-turno o agentes con historial largo.
- Evaluacion comparativa de tecnicas de cuantizacion: como artefacto de investigacion, sirve para estudiar el impacto de la cuantizacion a 4 bits en modelos MoE de gran escala.

## Benchmarks y rendimiento

Todos los resultados estan declarados por el autor (Tileward) y marcados como no verificados en el model-index.

| Benchmark | Tileward-GLM-5.3 (TWFP4) | GLM-5.3 FP8 (Z.ai) | GLM-5.3 16-bit (original) |
|---|---|---|---|
| MMLU (5-shot, 14.042 preguntas), accuracy % | 86,2 | 86,1 | 86,3 |
| DeepSWE (113 tareas), tareas resueltas % | 76,1 | 65,5 | no disponible |
| Terminal-Bench 2.0 (77 tareas), tareas resueltas % | 72,7 | 75,3 | no disponible |
| Tool calls (test Tileward, 1.200 llamadas), % correctas | 100 | 100 | 100 |
| Hechos inventados (test Tileward), % (menor es mejor) | 1,4 | 2,2 | 1,7 |
| Acuerdo de siguiente palabra con el original, % | 91,9 | 91,9 | referencia |
| Passkeys en prompt de 130.063 tokens, % encontradas | 100 (10 de 10) | 100 (10 de 10) | 100 (10 de 10) |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 55,3 GiB cargados por tarjeta en una configuracion de ocho GPU, frente a 89,4 GiB de la release FP8 y 176,5 GiB del original en 16 bits. El tamano total de pesos en disco es de 464,8 GB.
- GPU recomendadas: el autor menciona pruebas en una sesion con ocho tarjetas, sin especificar modelo; por la memoria por tarjeta (55,3 GiB) son necesarias GPU de 80 GB o superiores (A100 80GB, H100 80GB) en configuracion multi-GPU. No hay datos sobre RTX 4090 ni GPU de consumo.
- Cabe en consumer GPU: no, con los datos disponibles (55,3 GiB por tarjeta en ocho GPU).
- Opciones de despliegue: no disponible; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y los pesos no se publican.
- Latencia y throughput: no disponibles. El autor solo reporta capacidad de cache: 4.047.872 tokens al 90 % de cada tarjeta, frente a 3.267.776 de la FP8 y 1.307.648 del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-GLM-5.3 (TWFP4) | 753.000 M (MoE) | no disponible | 86,2 | GLM-5.3 License | Bajo peticion |
| GLM-5.3 FP8 (Z.ai) | 753.000 M (MoE) | no disponible | 86,1 | GLM-5.3 License | Publicado en Hugging Face |
| GLM-5.3 16-bit (Z.ai) | 753.000 M (MoE) | no disponible | 86,3 | GLM-5.3 License | Publicado en Hugging Face |

La comparativa natural es con las dos variantes del modelo base de Z.ai, ya que la model card no ofrece comparacion con modelos de otros fabricantes. Frente a la FP8, Tileward-GLM-5.3 reduce el tamano un 38 % con MMLU practicamente identico y mejor DeepSWE, pero pierde 2,6 puntos en Terminal-Bench 2.0. Frente al original en 16 bits, reduce el tamano un 69 % con MMLU a 0,1 puntos. No se dispone de datos de modelos comparables de otros proveedores.

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: la model card indica que el acceso es bajo peticion mediante una reunion con un ingeniero de Tileward. No es un modelo descargable ni reproducible sin contacto comercial.
- Licencia GLM-5.3 License (categoria "other"): no es una licencia de codigo abierto estandar; es necesario revisar el texto completo antes de cualquier uso comercial.
- Todos los benchmarks son declarados por el autor y estan marcados como no verificados; no hay evaluacion independiente.
- La model card solo declara soporte de ingles; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- El esquema TWFP4 es propietario y no se documenta en la model card; no se conocen detalles de implementacion ni compatibilidad con herramientas de inferencia estandar.
- En Terminal-Bench 2.0 el modelo rinde por debajo de la release FP8 de Z.ai (72,7 % frente a 75,3 %), lo que indica que la cuantizacion no es uniformemente neutra.
- No se dispone de datos de longitud de contexto oficial, parametros activos, formato de pesos ni requisitos de despliegue.
- Riesgo de alucinacion: aunque el autor reporta una tasa baja (1,4 %) en su test propio, se trata de una evaluacion interna no verificada y no sustituye a una validacion en el dominio de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-GLM-5.3
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE
- Web de Tileward: https://tileward.com
- Evaluaciones: https://tileward.com/evals/
- Metodologia de evaluacion del modelo comprimido: https://tileward.com/evals/#compressed-model-glm53
- Investigacion "We made GLM-5.3 38% smaller than Z.ai's FP8 release, at the same quality": https://tileward.com/research/a-smaller-glm-5-3/
- Investigacion de Tileward: https://tileward.com/research/
- Reserva de reunion con un ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
