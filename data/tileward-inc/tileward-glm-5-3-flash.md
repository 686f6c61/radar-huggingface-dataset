# Tileward-Inc/Tileward-GLM-5.3-Flash

## Resumen

Tileward-GLM-5.3-Flash es una versión comprimida y cuantizada del modelo MoE zai-org/GLM-5.3-Flash, publicada por Tileward-Inc. No es un entrenamiento nuevo: Tileward aplica su propio esquema de compresión sobre los pesos del modelo base de Z.ai y reduce el tamaño en disco de 642,65 GB (original en 16 bits) a 204,45 GB, lo que supone un 68 % menos (3,1x) y un 38 % menos (1,6x) que la propia versión FP8 de Z.ai (328,3 GB).

El interés de esta ficha está en dos factores: el ahorro de huella en disco y VRAM (204,45 GB frente a 642,65 GB) y la afirmación de que el rendimiento en tareas de agente de código se mantiene, con un 64,6 % de tareas resueltas en DeepSWE v1.1 (113 tareas) frente al 63,4 % que Z.ai reporta para el original. Según Tileward, el modelo cabe con todos los pesos en dos tarjetas.

El punto crítico para evaluarlo es la disponibilidad: los pesos **no se publican** en el repositorio de Hugging Face. El acceso es bajo petición, mediante reserva de reunión con un ingeniero de Tileward. La licencia declarada es MIT, heredada del modelo base, pero la distribución real es restringida por el canal de acceso. Las métricas del model-index aparecen como no verificadas (verified: false).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags de la model card; detalles de capas y configuración no disponibles) |
| Parametros totales | No disponible (tampoco se indica el número de parámetros activos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compresión y cuantización propietaria de Tileward (esquema no especificado); comparativa frente al original en 16 bits y al FP8 de Z.ai |
| Idiomas soportados | Inglés (único idioma declarado en la model card) |
| Licencia | MIT (licencia del modelo base zai-org/GLM-5.3-Flash) |
| Formato de pesos | No disponible; los pesos no están publicados en el repositorio |

## Arquitectura y entrenamiento

El modelo base, GLM-5.3-Flash de Z.ai, es un modelo de mezcla de expertos (MoE) que ocupa 642,65 GB en pesos de 16 bits. Z.ai publicó además una edición propia en FP8 de 328,3 GB. Tileward aplica sobre ese checkpoint un proceso de compresión propio que deja el tamaño en 204,45 GB: un 68 % por debajo del original y un 38 % por debajo de la versión FP8 de Z.ai.

La model card no documenta el método de compresión: no indica si combina poda estructural de expertos, cuantización de baja precisión, códigos de cuantización con calibración propia u otras técnicas. Tampoco se detalla el dataset de calibración, los tokens de entrenamiento ni si hubo etapas de post-entrenamiento (RLHF/DPO) sobre el checkpoint comprimido; todo apunta a una compresión pura sobre pesos ya entrenados. Tileward respalda el resultado con su nota de investigación R-012 ("We shrank GLM-5.3-Flash by 68%, in line with the original on DeepSWE") y con rebajas de huella que permiten cargar el modelo completo en dos tarjetas.

## Capacidades

- Generación de texto en inglés, con tareas de razonamiento y programación (el benchmark principal reportado es un benchmark de agente de código, DeepSWE v1.1).
- Resolución de tareas de agente en entornos de software: edición de repositorios y ejecución de tareas tipo SWE, según la métrica de tareas resueltas reportada por el autor.
- Capacidad heredada del modelo base MoE de Z.ai; la model card no desglosa capacidades adicionales (tool calling, function calling, visión, audio, modo de razonamiento ni etiquetas think).
- No se declaran capacidades multilingües distintas del inglés.
- El filtro de compresión reduce el tamaño en disco y memoria, no añade capacidades: el comportamiento esperado es equivalente al original con una deriva medida del 88,8 % de coincidencia en el siguiente token frente al original en 16 bits.

## Casos de uso

- Agente de código en infraestructura propia: el punto de partida es el escenario para el que Tileward evalúa el modelo (resolución de tareas de software en DeepSWE v1.1 con un 64,6 % de tareas resueltas). Se usaría como el motor de un agente que edita repositorios y ejecuta microtareas de refactorización, ejecutado en dos GPU con todos los pesos cargados.
- Despliegue en un par de tarjetas de 80 GB en lugar de ocho: la reducción de 642,65 GB a 204,45 GB permite cargar el checkpoint completo en dos tarjetas, lo que abarata el entorno de inferencia on-premise frente al original en 16 bits o al FP8 de 328,3 GB.
- Servidor de generación de texto con requisitos de disco acotados: el checkpoint de 204,45 GB ocupa menos de un tercio del espacio del original, lo que simplifica almacenamiento, versionado y despliegue en nubes con cuotas de disco.
- Generación de código y asistencia de desarrollo con requisitos de licencia permisiva: el modelo declara licencia MIT sobre el base de Z.ai, lo que encaja en organizaciones que exigen licencias permisivas, siempre que se resuelva el acceso a los pesos.
- Prototipado de evaluación de agentes: el model-index publica un fallo de DeepSWE y una métrica de acuerdo con el original; el modelo sirve como referencia para comparar deriva de cuantización en pipelines propios de evaluación de agentes.
- Investigación en compresión de MoE: sirve como punto de comparación frente a FP8 de Z.ai (328,3 GB) y al 16 bits (642,65 GB) para reproducir la curva tamaño/calidad en tareas de agentes de código.

## Benchmarks y rendimiento

Datos declarados por el autor (marcados como no verificados en el model-index).

| Benchmark | Tileward-GLM-5.3-Flash | GLM-5.3-Flash (original) | Tamaño |
|---|---|---|---|
| DeepSWE v1.1 (113 tareas), % de tareas resueltas | 64,6 % | 63,4 % (reporte de Z.ai, ejecución propia; no comparación side by side) | 204,45 GB frente a 642,65 GB |
| GLM-5.3-Flash FP8 (Z.ai) | Sin dato de benchmark | — | 328,3 GB |
| Acuerdo del siguiente token con el original en 16 bits | 88,8 % | Referencia | — |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 204,45 GB. Según Tileward, el modelo cabe con todos los pesos en dos tarjetas ("cards it runs on, with every weight on the cards: 2"), sin especificar modelo ni VRAM por tarjeta.
- VRAM estimada: al menos 204,45 GB solo para pesos; hay que añadir KV cache y activaciones, cuyo tamaño no está documentado. No se indica cuantización GGUF, int8 ni de menor precisión alternativa.
- GPU recomendadas: no disponibles en la model card. El requisito derivado del tamaño lleva a un mínimo de dos GPU con más de 100 GB de memoria cada una (por ejemplo, clases H200/B200 de 141 GB); un par de A100 80 GB (160 GB) o H100 80 GB (160 GB) no cubre los 204,45 GB de pesos. No se confirma ninguna de estas asignaciones en la documentación.
- GPU de consumo: no cabe, con mucho, en tarjetas RTX 4090 (24 GB) ni en configuraciones de escritorio de 48–96 GB. No hay versión GGUF de menor tamaño publicada.
- Opciones de despliegue: no disponibles. La model card no menciona vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Datos | DeepSWE v1.1 | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-GLM-5.3-Flash | MoE comprimido de GLM-5.3-Flash | 64,6 % (autor, no verificado) | 204,45 GB | MIT | Bajo petición (pesos no publicados) |
| GLM-5.3-Flash (original, Z.ai) | MoE 16 bits | 63,4 % (reporte de Z.ai) | 642,65 GB | MIT | No indicado en el repo de Tileward |
| GLM-5.3-Flash FP8 (Z.ai) | MoE en FP8 | No disponible | 328,3 GB | MIT (heredada) | No indicado en el repo de Tileward |

Las tres versiones del mismo base se sitúan en proporciones 642,65 : 328,3 : 204,45 GB. La comparación directa de calidad no está hecha side by side: el 64,6 % de Tileward y el 63,4 % de Z.ai corresponden a ejecuciones distintas de arneses distintos, por lo que no deben leerse como una mejora de un punto. No hay otros pesos comprimidos de este modelo base con datos públicos que permitan una comparación adicional.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio de Hugging Face no contiene el checkpoint; la disponibilidad es bajo petición (reserva de reunión con ingeniero) y no se documentan condiciones, plazos ni costes. No se puede desplegar tras clonar el repo.
- Métricas no verificadas: el model-index marca como `verified: false` tanto el 64,6 % de DeepSWE como el 88,8 % de acuerdo del siguiente token; ambos proceden de informes propios de Tileward.
- Comparación no equivalente: Z.ai reporta 63,4 % en su propia ejecución y la model card advierte explícitamente de que no es una comparación side by side.
- Deriva de cuantización: el 88,8 % de coincidencia de siguiente token implica que en aproximadamente 11 % de las continuaciones el modelo comprimido diverge del original en 16 bits; el impacto acumulado en tareas largas no está cuantificado.
- Método de compresión opaco: no se detalla técnica, calibración, ni si la compresión es reversible o soportada por herramientas estándar de inferencia.
- Idioma: solo se declara inglés.
- Sin datos de contexto, tool calling, agentes ni requisitos de inferencia; cualquier planificación de despliegue debe validarse antes con Tileward.
- Licencia: se declara MIT sobre el base de Z.ai, pero el acceso restringido y la cuantización de terceros añaden incertidumbre sobre el uso comercial y la redistribución; conviene confirmar los términos de compresión con Tileward antes de usarlo en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la ficha, sin comunidad ni issues públicos de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-GLM-5.3-Flash
- Modelo base (Z.ai): https://huggingface.co/zai-org/GLM-5.3-Flash
- Nota de investigación de Tileward: https://tileward.com/research/a-smaller-coding-agent/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-glm53flash
- Listado de investigaciones de Tileward: https://tileward.com/research/
- Reserva de reunión para acceso a pesos: https://calendar.app.google/hg2DzFTxKJgwFWm19
