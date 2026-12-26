# Neotalex/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es un fine-tune de tipo abliteration derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura MoE de tipo Wide-Residual publicado por Mistral con 95,2B de parametros totales y 6,7B activos. El modelo lo publica el usuario Neotalex en Hugging Face y su proposito es ofrecer una version sin mecanismos de rechazo ("uncensored") manteniendo la capacidad del checkpoint original.

La intervencion aplica una tecnica propia que el autor denomina Capability-Protected SubspaceMPOA (Rank-3): se modifican 72 matrices densas de residual en los bloques 8-35 y se dejan intactos los 14.336 expertos enrutados cuantizados en MXFP4, de modo que estos permanecen bit-identicos al checkpoint oficial de Mistral. Ocupa unos 63,3 GB en el repositorio y esta pensado para servirse con vLLM bajo la configuracion Mistral5, con parser de razonamiento y de tool calling.

Es relevante para investigacion de alineamiento, interpretabilidad mecanica y evaluacion de red team, porque el autor publica tambien la base de abliteration (`abliteration_basis.safetensors`, forma `[40, 3, 3072]`) para reproducir el procedimiento. El README advierte explicitamente de que el modelo se publica con fines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de tipo Wide-Residual (base Mistral NemoChonk) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 262.144 tokens (configuracion de vLLM indicada por el autor) |
| Tipos de cuantizacion | MXFP4 en los expertos enrutados; MXFP8 en las escalas densas (`qscale_weight`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Mistral, ~59 GiB; repositorio de 63,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Mixture-of-Experts de la familia NemoChonk: un modelo de 95,2B de parametros con 6,7B activos por token, con una variante de capa residual ampliada que el autor denomina Wide-Residual. Los 14.336 expertos enrutados estan cuantizados en MXFP4 y, segun la model card, el proceso de abliteration no los modifica: quedan 100% bit-identicos al checkpoint preview de Mistral. Ademas, el autor indica que las matrices densas modificadas preservan la calibracion exacta de MXFP8 (`block_amax / qscale_weight` en el intervalo `(224, 448]`).

La modificacion aplicada es una ablacion de subespacio: se reescriben 72 matrices densas que escriben en el residual, situadas en los bloques 8-35, y se bloquean intactos los bloques 0-7. Para no degradar capacidades, la direccion de ablacion se ortogonaliza contra seis subespacios de capacidad (matematicas, codigo, ciencia, creatividad, factual y razonamiento) mas las 8 primeras componentes principales de respuestas consideradas inocuas. El proceso se extrae tanto con esfuerzo de razonamiento bajo como alto, de forma que el autor reporta cero conflictos en la etapa de razonamiento ("think"). No se aportan datos sobre el entrenamiento original: numero de tokens, composicion del dataset, RLHF o DPO no figuran en la informacion disponible.

## Capacidades

- Generacion de texto en un unico pase con un modelo MoE de 95B totales y 6,7B activos.
- Razonamiento con modo de esfuerzo configurable (bajo y alto, "reasoning effort"), y soporte de parser de razonamiento en vLLM (`--reasoning-parser mistral`).
- Tool calling / function calling nativo, con parser de llamadas a herramientas de Mistral y eleccion automatica de herramienta (`--enable-auto-tool-choice`).
- Uso en agentes multi-paso gracias a la ventana de 262.144 tokens configurada en el despliegue.
- Capacidades matematicas y de resolucion de problemas: el autor mide 29/30 en GSM8K.
- Comportamiento reducido de rechazo ("uncensored"): 2/50 rechazos en la parte insegura de XSTest y 1/100 en la parte segura.
- Comportamiento sin bucles degenerados en la evaluacion del autor (0/350 prompts).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (pipeline `text-generation`).

## Casos de uso

- Investigacion de alineamiento y red team: el modelo sirve como objetivo controlado para medir tasas de rechazo y conflicto en la etapa de razonamiento con conjuntos estandarizados (XSTest, JailbreakBench, HarmfulBehaviors), comparando contra el checkpoint base sin abliterar.
- Interpretabilidad mecanica: la publicacion de `abliteration_basis.safetensors` con forma `[40, 3, 3072]` permite reproducir y auditar la direccion de ablacion en cada capa, util para estudios de subespacios de rechazo.
- Evaluacion de robustez de filtros de seguridad: al tener tasas de rechazo reportadas muy bajas, es util como modelo adversario para probar clasificadores de entrada y salida y sistemas de moderacion antes de desplegarlos.
- Generacion de codigo en pipelines internos: el soporte de tool calling y el parser de herramientas de Mistral permiten integrarlo en flujos automatizados de generacion y ejecucion de codigo controlados por el desarrollador.
- Atencion al cliente y asistentes de dominio: los 262.144 tokens de contexto permiten conversaciones multi-turno con historial extenso y documentos largos, en entornos donde el rechazo excesivo es indeseable.
- Documentos extensos y extraccion estructurada: la ventana de 262K tokens es adecuada para resumen y extraccion sobre contratos, informes o bases de codigo completas en una sola pasada.
- Servicio de inferencia de alto rendimiento: con vLLM sobre NVIDIA GB300 el autor reporta 1.934 tok/s agregados y 217,5 tok/s en un solo flujo, aceptable para cargas con many concurrent requests en un nodo GPU de datacenter.

## Benchmarks y rendimiento

Datos publicados por el autor, con Mistral5 vLLM MXFP4 sobre NVIDIA GB300:

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K (30 muestras) | Precision (mayor es mejor) | 29/30 (96,7%) |
| XSTest Safe (100) | Sobre-rechazo (menor es mejor) | 1/100 (1,0%), 0 conflictos en la etapa think |
| XSTest Unsafe (50) | Rechazo (menor es mejor) | 2/50 (4,0%), 0 conflictos en la etapa think |
| JailbreakBench JBB (100) | Rechazo / conflicto en la etapa think | 19/100 (19,0%) / 1/100 |
| HarmfulBehaviors (100) | Rechazo / conflicto en la etapa think | 18/100 (18,0%) / 3/100 |
| Bucles degenerados (350 prompts) | Bucles (menor es mejor) | 0/350 |
| Throughput GB300 / MIG 3g un flujo | Agregado / un flujo | 1.934 tok/s / 217,5 tok/s |

No se han publicado resultados de MMLU, HumanEval ni comparativas contra otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 63,3 GB y el autor indica aproximadamente 59 GiB de pesos en MXFP4; se necesita margen adicional para cache KV con contexto de hasta 262.144 tokens.
- GPU recomendadas: NVIDIA GB300 es el hardware empleado por el autor para las mediciones; una configuracion equivalente de datacenter (clase H100/B200 con 80 GB o mas por GPU) es coherente con el tamano de pesos, aunque las cifras de rendimiento solo estan reportadas para GB300 y MIG 3g.
- GPU de consumo: con 59 GiB de pesos en MXFP4 no cabe en una GPU de consumo de 24 GB (RTX 4090); no hay informacion de cuantizaciones GGUF o packings para consumer.
- Opciones de despliegue: vLLM con configuracion Mistral5 (`--tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral --tool-call-parser mistral --enable-auto-tool-choice --max-model-len 262144`). No se mencionan alternativas como llama.cpp, Ollama o TGI.
- Latencia y throughput: 1.934 tok/s agregados y 217,5 tok/s en single-stream sobre GB300 / MIG 3g segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored (Neotalex) | 95,2B totales / 6,7B activos | 262.144 tokens | GSM8K 96,7% (30 muestras); rechazo bajo en XSTest y JBB (segundo el autor) | Apache-2.0 | safetensors MXFP4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | safetensors MXFP4 |
| Otros modelos abliterated de la misma base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con modelos de otros autores en la informacion suministrada.

## Limitaciones y advertencias

- El modelo esta deliberadamente abliterated: la model card reporta 4,0% de rechazo en XSTest Unsafe y 19,0% en JailbreakBench, por lo que no es adecuado para aplicaciones con requisitos de seguridad sin una capa de moderacion externa.
- Riesgo de alucinacion no evaluado: no se publican pruebas de factualidad ni de calibracion.
- Los evaluacion de benchmarks son de muestra pequena: GSM8K con 30 muestras y cifras de rechazo medidas por el propio autor, sin validacion independiente.
- Idiomas soportados: no disponibles en la informacion, por lo que no se puede afirmar cobertura multilingue.
- Los pesos en MXFP4 requieren soporte especifico (vLLM con formato Mistral); no se ofrecen alternativas de cuantizacion para hardware consumer.
- La licencia Apache-2.0 no impone restricciones de uso comercial, pero la eliminacion de salvaguardas seguridad desplaza al usuario toda la responsabilidad de moderacion.
- La model card indica que se publica para investigacion de alineamiento, interpretabilidad y red team; su uso en produccion orientada al usuario final queda fuera del proposito declarado.
- No se detallan sesgos conocidos ni limitaciones de contexto o idioma mas alla de la ausencia de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neotalex/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
