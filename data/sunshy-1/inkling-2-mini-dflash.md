# sunshy-1/Inkling-2-Mini-DFlash

## Resumen

Inkling-2-Mini-DFlash es un modelo borrador (*draft model*) entrenado para decodificación especulativa sobre el modelo objetivo `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura de tipo *looped* (reutilización iterativa de capas). Lo publica el usuario `sunshy-1` como parte de la colección LoopedSpec-Bench y del trabajo titulado "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers", cuyo objetivo es acelerar la inferencia de transformers con bucles sin perder la distribución de salida del modelo objetivo.

DFlash es un método de borrador paralelo: en lugar de proponer tokens de forma autoregresiva y barata, genera un árbol de candidatos en un único paso, que se verifica con DDTree contra el modelo objetivo. El repositorio contiene únicamente el borrador (config.json y model.safetensors, ~253 millones de parámetros, ~0,5 GB en disco), pensado para ejecutarse junto a Inkling-2-Mini en tareas como GSM8K y con verificación mediante decodificación especulativa con árbol.

Su relevancia es específica: los transformers con bucle presentan particularidades (el mismo bloque se ejecuta varias veces) que rompen las suposiciones de los métodos clásicos de decodificación especulativa; este borrador demuestra que un modelo pequeño acoplado al objetivo puede ofrecer *speedups* medidos en términos de velocidad y longitud media de aceptación, tanto en peticiones individuales como en *continuous batching*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador paralelo para decodificacion especulativa (DFlash) sobre un modelo objetivo de tipo looped transformer |
| Parametros totales | 253.058.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (acompanado de config.json) |

## Arquitectura y entrenamiento

El modelo es un borrador paralelo (*parallel draft model*) para DFlash, un esquema de decodificación especulativa en el que el borrador propone varios tokens candidatos simultáneamente y el modelo objetivo los verifica en bloque; DDTree utiliza los mismos pesos para la verificación en árbol. Está diseñado específicamente como pareja del modelo objetivo `thinkingmachines/Inkling-2-Mini`, identificado en el repo base con el commit `ed40e7da625f594fc9c4990f5f66be24873c22d7`. La arquitectura interna (número de capas, heads, dimensión oculta) no se detalla en la información disponible; los pesos suman 253 millones de parámetros.

No se publican detalles sobre el conjunto de datos de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO. El proyecto LoopedSpec-Bench se centra en reevaluar decodificación especulativa para transformers con bucles, y el borrador debe alinearse con la distribución del objetivo para maximizar la tasa de aceptación. El único dato experimental solicitado es el propio protocolo de evaluación con GSM8K y el método DFlash (`bash code/run.sh --models inkling --tasks GSM8K --methods DFlash`), que mide dos métricas: *speedup* y longitud media de aceptación, en peticiones individuales y con *continuous batching*.

## Capacidades

- No genera texto por sí mismo de forma útil: es un modelo borrador que propone tokens candidatos para verificación por Inkling-2-Mini.
- Propone borradores paralelos en un solo paso (DFlash) en lugar de una generación autoregresiva token a token.
- Compatible con verificación en árbol mediante DDTree, usando los mismos pesos del borrador.
- Diseñado para el modo de decodificación especulativa sobre un modelo objetivo con arquitectura de tipo looped transformer.
- Evaluado en la tarea GSM8K, orientada al razonamiento matemático de varios pasos.
- Soporta ejecución con *continuous batching* además de peticiones individuales, según el protocolo de evaluación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Aceleración de inferencia de Inkling-2-Mini en producción: desplegando el borrador junto al modelo objetivo en un motor que soporte decodificación especulativa con verificación en árbol, se reduce el coste de generación en tareas de razonamiento.
- Servicio de preguntas matemáticas con GSM8K: la tarea usada en la evaluación sirve como referencia para medir *speedup* y tasa de aceptación antes de un despliegue mayor.
- Evaluación y *benchmarking* de métodos de decodificación especulativa: el repositorio LoopedSpec-Bench permite reproducir las pruebas (`bash code/run.sh --models inkling --tasks GSM8K --methods DFlash`) y comparar DFlash con otros métodos.
- Inferencia con *continuous batching* en servidores multiusuario: la evaluación cubre explícitamente este modo, útil para endpoints con tráfico concurrente donde el borrador debe mantener la tasa de aceptación.
- Investigación sobre transformers con bucles: permite estudiar cómo un borrador paralelo convive con la reutilización iterativa de capas del modelo objetivo.
- Prototipado de pipelines de decodificación especulativa personalizados: como el borrador solo requiere `config.json` y `model.safetensors`, se puede integrar en servidores propios que implementen DFlash y DDTree.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (GSM8K con el metodo DFlash, midiendo *speedup* y longitud media de aceptacion en peticiones individuales y con *continuous batching*), pero no incluye cifras.

## Requisitos de hardware

- El borrador pesa ~0,5 GB en safetensors y suma 253 millones de parámetros; en inferencia en bf16/fp16 ocupa estimadamente algo más de 0,5 GB de VRAM, y en fp32 unos 1 GB, aunque no se publican cifras oficiales.
- La VRAM real del sistema incluye también el modelo objetivo Inkling-2-Mini, cuyos requisitos no se detallan en la información disponible.
- Cabe junto al objetivo en GPUs de gama consumer (p. ej. RTX 4090) si el objetivo también cabe, aunque no se especifican modelos recomendados (A100, H100, etc.) en el repositorio.
- Opciones de despliegue: no se listan motores compatibles (vLLM, llama.cpp, Ollama, TGI) en la información disponible; la única ruta documentada es el script de LoopedSpec-Bench.
- Latencia y throughput: no hay valores publicados; las métricas reportadas por la evaluación son *speedup* y longitud media de aceptación, sin cifras en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash (este) | Borrador especulativo paralelo (DFlash) | 253.058.560 | no disponible | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo, looped transformer | no disponible | no disponible | no disponible | Hugging Face (como base del repo) |
| Otros borradores de la coleccion LoopedSpec-Bench | Borradores especulativos para el mismo objetivo | no disponible | no disponible | no disponible | Coleccion sunshy-1/loopedspec-bench |

No se dispone de datos numéricos de rendimiento ni de otros borradores con cifras para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo es un borrador, no un generador autónomo: su salida solo tiene sentido verificada por Inkling-2-Mini.
- La licencia no está indicada en la información disponible; cualquier uso comercial debe comprobarse en la ficha del repositorio y en la del modelo base antes de desplegarlo.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas; al heredar el comportamiento del objetivo, conviene revisar la model card de Inkling-2-Mini.
- El repositorio se creó el 25 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no hay validación comunitaria publicada.
- La arquitectura looped del objetivo puede requerir versiones específicas de los motores de inferencia; la documentación no especifica condiciones de compatibilidad fuera de LoopedSpec-Bench.
- No se publican cotas de VRAM ni latencias oficiales; los cálculos de hardware son estimaciones.
- Existe la etiqueta `base_model:drafter:thinkingmachines/Inkling-2-Mini`, que vincula el borrador explícitamente al objetivo; usar otra versión del modelo obliga a revalidar la tasa de aceptación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sunshy-1/Inkling-2-Mini-DFlash
- Colección LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Código del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench
- Modelo objetivo (commit específico): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/ed40e7da625f594fc9c4990f5f66be24873c22d7
- Instrucciones de evaluación: https://github.com/sunshy-1/LoopedSpec-Bench#evaluation
- Power requirements: https://github.com/sunshy-1/LoopedSpec-Bench#requirement
