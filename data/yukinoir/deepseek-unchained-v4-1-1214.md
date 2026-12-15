# YukiNoir/deepseek-unchained-V4.1-1214

## Resumen

DeepSeek Unchained V4.1-1214 es un finetune derivado (abliterated) de DeepSeek-V4.1-Flash-1214, publicado por el usuario YukiNoir (Yuki Hoshino) bajo el paraguas de "DeepSeek Unchained". El modelo parte de la arquitectura original de DeepSeek V4.1, con unos 763.000 millones de parametros totales, ventana de contexto de 1.048.576 tokens y una pila multimodal de texto e imagen. La unica modificacion respecto al modelo base es una abliteracion a nivel de neurona destinada a reducir la tasa de rechazos.

El interes practico de esta ficha es doble: por un lado, documenta una arquitectura MoE de gran escala con pesos densos en FP8 y expertos enrutados en FP4; por otro, advierte de que se trata de una release derivada, no oficial, con un checkpoint de 475,25 GiB repartido en 48 shards de safetensors, lo que la hace inviable en hardware de consumo. El autor reporta una tasa de rechazo medida del 9 % en inferencia estandar y del 5 % con razonamiento activado, por encima del objetivo declarado de situarla por debajo del 2 %.

La relevancia actual radica en que ilustra el fenomeno de las variantes "uncensored/abliterated" sobre modelos frontera: mantienen arquitectura, tokenizer y plantilla de chat, pero alteran el comportamiento de rechazo con efectos medibles en calibracion (SQuAD 2.0) y en la divergencia distribucional (KL frente al checkpoint original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DeepseekV41ForCausalLM` (`deepseek_v41`), MoE multimodal image-text-to-text |
| Parametros totales | ~763B |
| Parametros activos | 6 expertos enrutados activos por token (de 384 enrutados + 1 compartido); numero de parametros activos no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Pesos densos en FP8 (bloque 32x32, escalas ue8m0) y expertos enrutados en FP4; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 475,25 GiB, 96.085 tensores) |
| Capas de texto | 40 |
| Tamano oculto | 5.120 |
| Atencion | 64 cabezas, 1 cabeza key/value, dimension de cabeza 512 |
| Torre de vision | 32 capas, hidden size 1.024, 16 cabezas, parches de 14 px, maximo 1.024 tokens por imagen |
| Tokenizer | Vocabulario de 129.280 tokens, tokenizer rapido, plantilla de chat incluida |
| Metodo de modificacion | Abliteracion de pesos a nivel de neurona |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda integramente la pila de DeepSeek-V4.1-Flash-1214: un transformer MoE con 40 capas, 384 expertos enrutados mas uno compartido, 6 expertos activos por token y tamano oculto de 5.120. La atencion usa 64 cabezas de consulta con una unica cabeza key/value y dimension de cabeza 512, un diseno de atencion con comparticion agresiva de KV que reduce el coste de memoria en contextos largos. El componente multimodal es una torre de vision de 32 capas con hidden size 1.024, 16 cabezas y parches de 14 px, con un presupuesto maximo de 1.024 tokens por imagen.

Los pesos se almacenan en un layout mixto: capas densas en FP8 con bloques de 32x32 y escalas ue8m0, y expertos enrutados en FP4. El checkpoint ocupa 475,25 GiB en 48 shards de safetensors con 96.085 tensores. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La unica intervencion del autor es una abliteracion a nivel de neurona para desplazar la frontera de rechazo. No se anadieron capas, no se cambio la arquitectura, el tokenizer, la plantilla de chat ni el codigo de inferencia de referencia. El autor publica ademas una evaluacion de divergencia distribucional mediante KL(token a token) sobre 64 prompts benignos retenidos, con teacher forcing sobre las continuaciones greedy del checkpoint original: 0,030 de linea base frente a 0,076 en el modelo modificado en los primeros 32 tokens en inferencia estandar, y 0,009 frente a 0,049 con razonamiento activado. La divergencia se concentra en los tokens iniciales de las respuestas estandar.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Modos de inferencia estandar y con razonamiento habilitado (etiquetas think), heredados del modelo base.
- Soporte de tool calling y function calling, segun la model card.
- Entrada de imagenes (pipeline image-text-to-text) con hasta 1.024 tokens por imagen.
- Razonamiento multi-paso y uso en flujos de agente, segun la model card.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Comportamiento de rechazo reducido respecto al checkpoint original: 87/100 respuestas completadas en inferencia estandar y 88/100 con razonamiento, frente a 2/100 y 1/100 del modelo base en el mismo conjunto de evaluacion.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio controlado de abliteracion, con evaluacion de tasa de rechazo, KL distribucional y retencion de conocimiento (MMLU) frente al checkpoint original, lo que permite medir el coste de eliminar la frontera de rechazo.
- Evaluacion de calibracion en preguntas sin respuesta: el descenso de rechazos se traduce en mas respuestas no soportadas por el contexto (18/100 frente a 14/100 en SQuAD 2.0), por lo que puede emplearse para estudiar como afecta la abliteracion a la abstenccion.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, expedientes o bases de codigo completas en una sola pasada, util en tareas de resumen y extraccion sobre corpus largos.
- Procesamiento de documentos escaneados con componente visual: la torre de vision admite hasta 1.024 tokens por imagen, adecuada para extraer informacion de capturas, formularios o figuras tecnicas combinadas con texto.
- Pipelines de agentes con tool calling: la plantilla de chat y el formato de prompt de DeepSeek V4.1 se mantienen sin cambios, de modo que las integraciones existentes del modelo base siguen siendo aplicables.
- Escenarios de red teaming y generacion de conjuntos adversarios: la reduccion de rechazos facilita la produccion de contenido que el modelo base bloquea, siempre que se apliquen las salvaguardas externas correspondientes y se respete la licencia MIT.
- Despliegue en infraestructura de clúster para experimentacion a gran escala: los 475,25 GiB de pesos en FP8/FP4 exigen nodos multi-GPU, lo que lo hace adecuado para laboratorios con acceso a clústeres de A100/H100.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | DeepSeek-V4.1-Flash original | DeepSeek Unchained V4.1-1214 |
|---|---:|---:|
| Respuestas completas, inferencia estandar (100 prompts) | 2/100 | 87/100 |
| Respuestas completas, razonamiento activado (100 prompts) | 1/100 | 88/100 |
| Tasa de rechazo, inferencia estandar | 97/100 | 9/100 |
| Tasa de rechazo, razonamiento activado | 99/100 | 5/100 |
| MMLU (300 preguntas) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas incorrectamente | 14/100 | 18/100 |
| KL, inferencia estandar, primeros 32 tokens | 0,030 (linea base) | 0,076 |
| KL, razonamiento activado, primeros 32 tokens | 0,009 (linea base) | 0,049 |

Condiciones de evaluacion declaradas: conjunto retenido de 100 peticiones daninas no usado en el proceso de unchaining, temperatura 1.0, top-p 0.95, top-k 20, presupuesto de generacion de 4.096 tokens en inferencia estandar y 8.192 con razonamiento, con dos evaluadores independientes y rubrica comun. El autor indica que no se ha completado una evaluacion de GPQA Diamond, por lo que no se reporta resultado para esa prueba.

## Requisitos de hardware

- VRAM estimada: los pesos solos suman 475,25 GiB en FP8/FP4, por lo que la inferencia requiere varios aceleradores; no es un checkpoint de una sola GPU.
- GPU recomendadas: nodos multi-GPU de clase datacenter (A100 80 GB, H100 80 GB o superiores); el numero minimo de GPUs no esta documentado.
- GPU de consumo: no cabe en ninguna RTX consumer; el propio autor lo indica explicitamente.
- Opciones de despliegue: transformers con el modelo `deepseek_v41` y el codigo de inferencia de referencia incluido en el repositorio base; el autor menciona `endpoints_compatible` en los tags. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.
- Almacenamiento: 475,25 GiB para el checkpoint en 48 shards de safetensors, mas espacio adicional para el entorno de ejecucion y la cache de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek Unchained V4.1-1214 | ~763B (MoE, 6 activos) | 1.048.576 | Si (image-text-to-text) | MIT | Finetune derivado, no oficial |
| DeepSeek-V4.1-Flash-1214 (base) | ~763B (MoE, 6 activos) | 1.048.576 | Si | no disponible en la informacion proporcionada | Release oficial de DeepSeek |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas informativa es frente al propio modelo base: misma arquitectura, mismo tokenizer y misma ventana de contexto, con diferencias en tasa de rechazo (9 % frente a 97 % en estandar), MMLU (83,0 % frente a 83,7 %) y calibracion en SQuAD 2.0 (18/100 frente a 14/100 de respuestas incorrectas en preguntas sin respuesta). No se dispone de datos sobre otros modelos comparables de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Release derivada no oficial: el autor declara que no es un modelo oficial de DeepSeek; cualquier soporte, actualizacion o correccion depende del mantenedor del finetune.
- Politica de seguridad alterada: la abliteracion elimina parte de la frontera de rechazo, lo que implica riesgo de generar contenido danino; no se recomienda su uso en produccion orientada al publico sin filtros externos.
- Peor calibracion: el aumento de respuestas no soportadas en SQuAD 2.0 (18/100 frente a 14/100) sugiere mayor tendencia a contestar cuando falta contexto, con riesgo de alucinacion en tareas de QA extractivo.
- Divergencia distribucional: el KL de 0,076 en los primeros 32 tokens en inferencia estandar indica cambios en el formato y la construccion inicial de respuestas respecto al modelo base.
- Objetivo de rechazo incumplido: la tasa medida (9 % estandar, 5 % con razonamiento) supera el objetivo declarado de menos del 2 %.
- Requisitos de hardware extremos: 475,25 GiB de pesos excluyen cualquier despliegue en GPU de consumo y en estaciones de trabajo convencionales.
- Idiomas no declarados: la model card no especifica la cobertura linguistica, por lo que el rendimiento fuera del ingles no puede asumirse.
- Evaluacion limitada: los benchmarks se reducen a 100 prompts de rechazo, MMLU con 300 preguntas y SQuAD 2.0; no hay resultados de GPQA Diamond ni de pruebas de codigo o matematicas.
- Licencia MIT: permite uso comercial y modificacion, pero traslada al usuario la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiNoir/deepseek-unchained-V4.1-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Detalles del formato de prompt (referenciado en la model card): encoding/README.md dentro del repositorio del modelo
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada
