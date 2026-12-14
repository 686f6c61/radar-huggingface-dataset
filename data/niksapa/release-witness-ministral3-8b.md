# niksapa/release-witness-ministral3-8b

## Resumen

Release Witness: Ministral 3 8B es un ajuste fino de tipo LoRA fusionado sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario niksapa (whitecircle) para la competicion White Circle Halo Competition, en la pista `ft-mistral` y con mencion especial a "Best use of Modal". El modelo no es un asistente general: esta especializado en una tarea muy concreta de ingenieria de software, la generacion de entradas de regresion para cambios de comportamiento entre dos versiones fijadas de un paquete Python.

El problema que aborda es el de la verificacion de cambios de API entre releases. Dado un cambio de comportamiento descrito, un pequeno arnes de pruebas y una entrada neutra, el modelo devuelve una unica entrada literal que, ejecutada contra ambas releases, produce el resultado antiguo y el nuevo especificados. Se trata, por tanto, de un modelo de 8.918.026.240 parametros (8,9 B) orientado a la sintesis de casos de prueba verificables, no a la conversacion abierta.

Su relevancia es acotada y experimental: procede de una competicion, tiene cero descargas y cero likes en el momento de la consulta, y su model card reconoce explicitamente que no supero la regla de promocion preinscrita sobre el conjunto de casos escritos a mano. Es util como referencia de metodologia (self-training verificado con ejecucion en sandbox) mas que como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3), ajuste fino LoRA fusionado sobre el modelo base |
| Parametros totales | 8.918.026.240 (8,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors en BF16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 17,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos completos fusionados de `mistralai/Ministral-3-8B-Instruct-2512-BF16` (revision `fb3313d27dd71163eb24636a1845883489b542f2`) y anade dos etapas de LoRA de Halo, fusionadas en orden. La primera etapa, `witness-pilot-v3`, es un SFT con LoRA de Halo sobre 12 ejemplos historicos verificados contra ambas releases. La segunda etapa es un self-training verificado (RFT, rejection fine-tuning): una factoria de casos comparo la API publica de releases consecutivas de PyPI de 65 paquetes y conservo 379 casos cuyos controles pasan en ambas wheels; el modelo de la etapa 1 genero 16 respuestas por caso y el backend de sandbox de Modal de Halo ejecuto las 6.064 respuestas contra ambas releases, tras lo cual un SFT con LoRA de Halo entreno sobre las 59 respuestas distintas verificadas (54 casos).

La innovacion tecnica destacable no esta en la arquitectura, que hereda intacta del modelo base, sino en el bucle de entrenamiento: la supervision no proviene de anotacion humana sino de la ejecucion real del codigo generado contra dos versiones del paquete, de modo que solo se conservan como positivos las entradas que efectivamente reproducen el cambio de comportamiento. El conjunto de datos final es muy pequeno (59 respuestas), lo que explica el caracter acotado del ajuste.

## Capacidades

- Generacion de entradas literales de regresion para cambios de comportamiento entre dos releases de un paquete Python.
- Razonamiento sobre descripciones de cambios de API y sobre arneses de prueba pequenos.
- Produccion de una unica entrada neutra que debe disparar resultados distintos en la version antigua y en la nueva.
- Ajuste especifico a la tarea de verificacion diferencial (ejecucion contra ambas wheels y recuento de aciertos por un grader externo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo es de un solo paso (entrada -> una entrada literal).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Capacidad general de asistente conversacional: no declarada; el ajuste esta orientado a la tarea descrita.

## Casos de uso

- Pruebas de regresion entre versiones de dependencias: dado un cambio documentado en el changelog de un paquete, el modelo propone una entrada que reproduce el comportamiento antiguo y el nuevo, que luego se valida ejecutando ambas releases en CI.
- Actualizacion de suites de pruebas tras un upgrade: al subir la version fijada de una dependencia en un proyecto, el modelo genera candidatos de caso que el pipeline ejecuta contra la version anterior y la nueva para confirmar que el cambio es real.
- Deteccion de cambios de comportamiento no documentados: comparando la API publica de dos releases, el modelo ayuda a construir casos que exponen diferencias que el changelog no menciona.
- Auditoria de compatibilidad en librerias mantenidas: el mantenedor de un paquete puede generar casos de regresion para documentar roturas de compatibilidad entre versiones menores.
- Generacion de fixtures para pruebas diferenciales: el modelo produce entradas neutras que sirven como fixtures en un arnes de ejecucion doble (version antigua frente a nueva).
- Investigacion sobre self-training verificado: sirve como referencia reproducible de un bucle RFT donde la recompensa es la ejecucion real del codigo, aplicable a otros dominios con verificador automatico.

## Benchmarks y rendimiento

Resultados publicados en la model card (holdouts frescos, puntuados una sola vez, decodificacion greedy, vLLM 0.32.0, semilla 42):

| Modelo | v10: 20 casos escritos a mano, 11 paquetes | m-holdout2: 156 casos minados, 45 paquetes |
|---|---:|---:|
| Ministral 3 8B BF16 sin ajustar | 9 | 11 |
| witness-pilot-v3 | 10 | 12 |
| Este modelo | 10 | 22 |

Ninguno de los dos holdouts comparte paquete con el entrenamiento ni con divisiones anteriores. La mejora se concentra en los casos de cambio de API minados; en los casos escritos a mano el modelo empata con `witness-pilot-v3`. La regla de promocion preinscrita exigia una mejora de al menos tres casos en v10, que este modelo no alcanzo; se eligio para la submission por el resultado en m-holdout2, y la model card lo declara explicitamente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 24 GB o superiores.
- Cuantizacion: no se documentan variantes GGUF ni AWQ/GPTQ en el repositorio; no disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; en consumer GPU de 24 GB cabe con margen ajustado.
- Despliegue: los resultados se obtuvieron con vLLM 0.32.0; el modelo base es compatible con el ecosistema Mistral (vLLM, TGI, llama.cpp si se generan cuantizaciones propias).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Release Witness: Ministral 3 8B | 8,9 B | no disponible | 10/20 en v10; 22/156 en m-holdout2 | apache-2.0 | Hugging Face, 0 descargas |
| witness-pilot-v3 (etapa intermedia del mismo autor) | 8,9 B | no disponible | 10/20 en v10; 12/156 en m-holdout2 | no disponible | no disponible publicamente |
| Ministral 3 8B Instruct (modelo base) | 8,9 B | no disponible | 9/20 en v10; 11/156 en m-holdout2 | apache-2.0 | Hugging Face (mistralai) |

No se conocen otros modelos publicos especializados en generacion de entradas de regresion diferencial para paquetes Python; la comparativa se limita al modelo base y a la etapa intermedia del mismo autor.

## Limitaciones y advertencias

- El ajuste se entreno sobre un conjunto muy pequeno (59 respuestas verificadas de 54 casos), lo que limita la generalizacion a paquetes y patrones de cambio no vistos.
- No supero la regla de promocion preinscrita en el conjunto de casos escritos a mano (v10); la mejora se concentra en casos minados automaticamente.
- Modelo experimental de competicion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente por terceros.
- Riesgo de alucinacion alto en la tarea: el modelo puede generar entradas que no reproducen el cambio especificado; por diseno, toda salida debe validarse ejecutandola contra ambas releases antes de aceptarse.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- Licencia apache-2.0, que permite uso comercial, pero hereda las condiciones del modelo base Mistral; conviene revisar los terminos de `mistralai/Ministral-3-8B-Instruct-2512-BF16`.
- No apto como asistente general ni para conversacion multi-turno; su uso previsto es la generacion de casos de prueba verificables.
- El rendimiento se midio con vLLM 0.32.0 y decodificacion greedy; otros entornos de inferencia pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/niksapa/release-witness-ministral3-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Halo (framework de entrenamiento): https://github.com/whitecircle/halo
