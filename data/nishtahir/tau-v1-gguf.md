# nishtahir/tau-v1-GGUF

## Resumen

tau-v1-GGUF es la version cuantizada en formato GGUF del modelo tau-v1, un modelo de prediccion de la siguiente edicion (next-edit prediction) para codigo, desarrollado por el usuario nishtahir y afinado a partir de `google/gemma-4-E2B`. Resuelve un problema concreto en herramientas de edicion asistida: dado un fichero con un cursor y un historial de ediciones, predecir la edicion exacta que el desarrollador aplicaria a continuacion, en lugar de limitarse a completar texto token a token.

El modelo tiene 4.628.569.635 parametros totales y se distribuye en seis cuantizaciones GGUF (desde IQ4_XS de 3,1 GiB hasta BF16 de 8,6 GiB), todas calibradas con una matriz de importancia (imatrix) del dominio. Esta pensado para inferencia local con llama.cpp, lo que permite integrarlo en editores y flujos de trabajo sin depender de servicios en la nube. Su relevancia actual radica en que el paradigma de next-edit prediction esta desplazando a la autocompletacion clasica en editores como Zed o Continue, y este modelo ofrece una implementacion abierta con licencia Gemma.

La informacion disponible sobre el modelo es limitada: la model card no documenta idiomas soportados, datos de entrenamiento detallados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de google/gemma-4-E2B; detalles de capas no disponibles) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, BF16 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `google/gemma-4-E2B` orientado a next-edit prediction. La model card no detalla la arquitectura interna mas alla de la referencia al modelo base, ni el numero de tokens de entrenamiento, la composicion exacta del dataset o si se emplearon tecnicas de RLHF o DPO. Los datasets declarados en los metadatos son `JetBrains/nessie-set`, `zed-industries/zeta` y `continuedev/instinct-data`, todos ellos con licencia Apache-2.0 segun las referencias de la model card.

La innovacion tecnica principal es el formato de prompt y el esquema de salida: el modelo recibe un diff de ediciones previas (`<edits>`), el contenido del fichero con marcas de region y cursor (`<region>`, `<|cursor|>`), y produce o bien una edicion concreta (`@start,end` con las lineas de reemplazo) o bien la respuesta `none` cuando no procede editar. Las cuantizaciones GGUF se calibraron con una matriz de importancia especifica del dominio (`imatrix.gguf` incluida en el repositorio), lo que mejora la fidelidad de las cuantizaciones de baja precision respecto a una calibracion generica.

## Capacidades

- Prediccion de ediciones de codigo (next-edit prediction) a partir de contexto de fichero, cursor e historial de ediciones.
- Generacion de diffs estructurados con rangos de linea (`@start,end`) y lineas de reemplazo.
- Capacidad de abstenerse de editar devolviendo `none`, lo que reduce ediciones no solicitadas.
- Soporte de contexto entre ficheros mediante el bloque de ediciones previas (`<edits>`).
- Inferencia local con llama.cpp (servidor compatible con endpoints).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado asistido en editores de codigo: el modelo recibe el fichero abierto con la posicion del cursor y devuelve una edicion concreta sobre un rango de lineas, integrable en extensiones de editor que consuman un endpoint local de llama.cpp.
- Correccion de errores tras un cambio: cuando el desarrollador introduce un cambio en una firma de funcion, el modelo puede predecir las ediciones necesarias en lineas relacionadas del mismo fichero usando el historial de ediciones como contexto.
- Integracion en pipelines de revision de codigo: el modelo puede sugerir ediciones acotadas sobre ficheros modificados en un pull request, con la ventaja de que la salida `none` evita sugerencias innecesarias.
- Edicion asistida en entornos sin conexion: al distribuirse en GGUF y ejecutarse con llama.cpp, es adecuado para entornos de desarrollo aislados o con requisitos de privacidad donde no se permite enviar codigo a servicios externos.
- Prototipado de asistentes de refactorizacion: el formato de salida por rangos de linea permite construir herramientas que apliquen automaticamente la edicion sugerida y validen el resultado con tests.
- Evaluacion comparativa de tecnicas de next-edit prediction: el modelo sirve como referencia reproducible para investigacion, dado que se publican los datasets de entrenamiento y las cuantizaciones calibradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GiB (IQ4_XS), 3,2 GiB (Q4_K_M), 3,4 GiB (Q5_K_M), 3,6 GiB (Q6_K), 4,6 GiB (Q8_0) y 8,6 GiB (BF16), segun los tamanos de fichero de la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones de 4 a 6 bits caben en GPU de consumo con 8 GB o mas de VRAM; la BF16 requiere al menos 10-12 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para las cuantizaciones Q4 a Q8.
- Opciones de despliegue: llama.cpp (servidor `llama-server` con `--special` y `-ngl 99` segun el ejemplo de la model card). Otras opciones como vLLM, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tau-v1-GGUF | 4.628.569.635 | no disponible | Next-edit prediction | gemma | Hugging Face (GGUF) |
| google/gemma-4-E2B | no disponible | no disponible | Modelo base generalista | gemma | Hugging Face |
| Alternativas de next-edit prediction | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de tau-v1 ni de modelos comparables de next-edit prediction en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de robustez.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el esquema de salida acotado (`@start,end` o `none`) reduce el riesgo de ediciones fuera de rango, pero no lo elimina.
- Limitaciones de contexto e idioma: no documentadas; el ejemplo de uso emplea una ventana de 8192 tokens, pero la longitud de contexto maxima no se especifica.
- Restricciones de licencia: la licencia es Gemma, con las condiciones de uso que impone ese licenciamiento; debe revisarse antes de uso comercial.
- Caveat para produccion: el modelo esta especializado en next-edit prediction y no es un asistente generalista; su uso fuera del formato de prompt documentado puede degradar la calidad de las salidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nishtahir/tau-v1-GGUF
- Modelo base (fine-tune): https://huggingface.co/nishtahir/tau-v1
- Modelo original: google/gemma-4-E2B (referenciado en la model card; URL no proporcionada)
- Paper CoEdPilot (arXiv:2408.01733): https://arxiv.org/abs/2408.01733
- Paper Next Edit Prediction (arXiv:2508.10074): https://arxiv.org/abs/2508.10074
- Dataset JetBrains/nessie-set: https://huggingface.co/datasets/JetBrains/nessie-set
- Dataset zed-industries/zeta: https://huggingface.co/datasets/zed-industries/zeta
- Dataset continuedev/instinct-data: https://huggingface.co/datasets/continuedev/instinct-data
