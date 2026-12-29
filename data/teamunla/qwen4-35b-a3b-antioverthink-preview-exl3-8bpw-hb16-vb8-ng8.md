# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8 es una cuantizacion en formato ExLlamaV3 (EXL3) a 8 bits por peso (bpw) del modelo TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, un fine-tune de la familia Qwen4 con arquitectura MoE orientado a reducir el exceso de razonamiento (overthinking) del modelo original. Lo publica TeamUNLa (Comunidad de Sistemas de la UNLa), orientado a ejecucion en PC domesticos.

El modelo base declara 35.000 millones de parametros totales, unos 3.000 millones activos por token, 20.000 millones de parametros de embeddings n-gram y 2.000 millones adicionales correspondientes a cabezas MTP (multi-token prediction). El ajuste busca acortar los bloques de pensamiento delimitados por etiquetas think, de modo que el modelo dedique menos computo a deliberar y entregue respuestas equivalentes o mejores en menos tiempo.

Es relevante ahora porque combina dos palancas habituales en el ecosistema local: un fine-tune de comportamiento (anti-overthinking sobre un motivo razonador) y una cuantizacion no uniforme que conserva en 16 bpw la cabeza de salida y en 8 bpw los expertos enrutados y el codificador de vision, reduciendo la huella a unos 54,4 GB descargables frente al BF16 de referencia. Se trata de una version preliminar (Preview): el propio autor anuncia una v1.0 con mejoras de ajuste, plantilla de chat, cabezas MTP y un modelo borrador DFlash dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con embeddings n-gram y cabezas MTP; arquitectura interna concreta no disponible en la informacion proporcionada |
| Parametros totales | 35.000 millones (base), segun model card; metadatos del Hub: 18.795.285.632 pesos almacenados en este repo cuantizado |
| Parametros activos | ~3.000 millones por token (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 no uniforme a 8 bpw: `lm_head` a 16 bpw, vision a 8 bpw, expertos enrutados y capas criticas a 8 bpw |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato ExLlamaV3 (EXL3), libreria `exllamav3` |

Notas de la variante: tamano de descarga 54,4 GB; VRAM minima recomendada 8 GB repartiendo capas y expertos entre VRAM y RAM; memoria total recomendada (VRAM + RAM) en torno a 64 GB. Tamano del repo en el Hub: 58,5 GB.

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La model card anade 20.000 millones de parametros de embeddings n-gram y 2.000 millones de cabezas MTP. El enrutado esparcido es lo que hace viable la inferencia local: aunque el peso almacenado es grande, el coste computacional por token corresponde a un modelo de escala ~3B.

Sobre datos de entrenamiento no hay informacion detallada: no se indica numero de tokens, composicion del dataset ni el uso de RLHF o DPO. Lo que si documenta el autor es que se trata de un fine-tune destinado a reducir la tendencia del modelo original a extender innecesariamente los bloques de razonamiento delimitados por etiquetas think, y que el punto de partida del ajuste fue el modelo de terceros `harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview`. Un detalle relevante del linaje: el base original parece incluir un codificador de vision, dado que la receta de cuantizacion asigna explicitamente 8 bpw a los tensores de vision.

La cuantizacion se realizo con ExLlamaV3 (repositorio `turboderp-org/exllamav3`) aplicando asignacion de bits no uniforme por tensor: 16 bpw para la cabeza de salida, 8 bpw para vision y 8 bpw para expertos enrutados y capas criticas. El objetivo declarado es mantener calidad practicamente indistinguible del BF16 a la mitad del tamano. No se documenta el dataset de calibracion usado.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Razonamiento con modo de pensamiento acotado (anti-overthinking): reduce la longitud de los bloques delimitados por etiquetas think, manteniendo la calidad declarada por el autor.
- Codigo y tareas de programacion: la model card cita explicitamente el uso como agente dentro de VS Code y otros IDE, y la base del fine-tune procede de una adaptacion orientada a opencode.
- Soporte multimodal: existe un codificador de vision en la receta de cuantizacion (8 bpw); el alcance exacto de las capacidades visuales no esta detallado.
- Integracion con API compatible con OpenAI mediante TabbyAPI, lo que habilita function calling y uso como backend de agentes.
- Capacidades multilingues limitadas a espanol e ingles declarados.
- Cabezas MTP (multi-token prediction) presentes en el base; la model card indica que la v1.0 las mejorara, pero no detalla su activacion en esta preview.

## Casos de uso

- Atencion al cliente automatizada: modelo servido tras TabbyAPI con API compatible con OpenAI; la reduccion de overthinking disminuye la latencia y el gasto de tokens en razonamiento en conversaciones multi-turno, aunque la longitud de contexto no esta publicada.
- Asistente de programacion en IDE: la model card propone explicitamente su uso como agente en VS Code y otros IDE mediante TabbyAPI; el fine-tune parte de un modelo adaptado a opencode.
- Agentes locales con function calling: el formato de servidor compatible con la API de OpenAI permite conectar herramientas y flujos de varios pasos sin salir del equipo.
- Inferencia en PC domestico con presupuesto reducido de VRAM: la configuracion permite arrancar con 8 GB de VRAM descargando capas y expertos a RAM del sistema (64 GB totales recomendados), lo que habilita ejecucion en tarjetas de gama media.
- Razonamiento en entorno aislado o sin conexion: con licencia Apache 2.0 y pesos descargables por CLI, es adecuado para entornos con requisitos de soberania del dato.
- Generacion de respuestas en espanol en aplicaciones propias: el modelo declara espanol entre sus idiomas, lo cual es poco habitual en la familia Qwen y util para productos orientados a LATAM o Espana.
- Procesamiento de documentos con componente visual: la presencia de codificador de vision sugiere tareas de imagen-texto, aunque las capacidades exactas no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma cualitativamente que el resultado es "igual o mejor" que el de otros LLMs en menos tiempo, sin cifras verificables de MMLU, HumanEval, GSM8K ni comparativas tabuladas.

## Requisitos de hardware

- Descarga: 54,4 GB (repo en el Hub: 58,5 GB).
- VRAM minima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): aproximadamente 64 GB.
- GPUs: TabbyAPI solo soporta CUDA y ROCm. Para CUDA, el autor indica que cualquier GeForce GTX 10 o posterior con suficiente VRAM deberia funcionar. Para ROCm, serie RX 7000 o posterior; RX 6800 y superiores de la serie RX 6000 deberian funcionar pero no estan probados. GPUs Intel no estan soportadas.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI, que expone API compatible con OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Parametros de muestreo recomendados: temperature 0.75, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.6.
- Latencia y throughput: no disponibles. La model card describe una mejora de velocidad frente al BF16, pero no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Valoracion |
|---|---|---|---|---|---|
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8 | 35B totales, ~3B activos | no disponible | Apache 2.0 | EXL3 a 8 bpw, 54,4 GB | El objeto de esta ficha |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | 35B totales, ~3B activos | no disponible | Apache 2.0 | BF16 | Version sin cuantizar; misma capacidad, aproximadamente el doble de tamano |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Antecesor del fine-tune, orientado a opencode |
| Modelos Qwen4-35B-A3B de la familia original | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Sin ajuste anti-overthinking; tendrian bloques de pensamiento mas largos |

No hay datos de benchmarks para realizar una comparativa de rendimiento cuantitativa; la tabla se limita a datos estructurales y de disponibilidad.

## Limitaciones y advertencias

- Version Preview: el autor anuncia cambios en ajuste, plantilla de chat, cabezas MTP y borrador DFlash en la v1.0; el comportamiento puede cambiar y no se recomienda fijar produccion critica sobre esta preview sin validacion.
- No hay longitud de contexto publicada ni datos de calidad tras cuantizacion; la afirmacion de calidad "indistinguible del original" es declarativa, no medida.
- Idiomas limitados a espanol e ingles segun la model card.
- Riesgo de alucinacion propio de modelos MoE de escala 35B no cuantificado en la informacion disponible; la compresion a 8 bpw puede degradar tareas sensibles de codigo o matematicas.
- El fine-tune sobre un antecesor adaptado a opencode puede arrastrar sesgos hacia tareas de programacion y formato de tool calling especificos.
- Restricciones de hardware: sin soporte para GPU Intel; en ROCm solo RX 7000 y potencialmente RX 6800+, y estas ultimas sin probar.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base Qwen subyacente, no detallada en esta ficha.
- Repositorio recien publicado (0 descargas, 0 likes): sin validacion por parte de usuarios ni issues publicas, con una actualizacion posterior a la creacion en el mismo dia.
- Etiqueta `region:us` en el Hub; no implica restricciones adicionales, pero el autor es de la UNLa (Argentina) y la documentacion es bilingue es/en.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8
- Modelo base BF16: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Antecesor del fine-tune: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Indice de modelos del autor: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
