# tetraturtle/LuneLight-31B-exl3

## Resumen

LuneLight-31B-exl3 es un repositorio de cuantizaciones EXL3 (exllamav3) del modelo base zerofata/G4-LuneLight-31B, un modelo de 31.000 millones de parametros de la familia Gemma 4. El repositorio lo mantiene el usuario tetraturtle, que actua unicamente como cuantizador: no entrena ni modifica el modelo original, solo genera versiones comprimidas para su uso con el motor de inferencia exllamav3. Se trata, por tanto, de un artefacto de despliegue, no de un modelo nuevo.

La relevancia de este repositorio es practica: ofrece pesos en varios niveles de cuantizacion (desde 3.0 bpw hasta 6.0 bpw) que reducen el espacio en disco y la VRAM necesaria para servir un modelo de 31B. Segun el autor, la cuantizacion de 3.0 bpw ocupa 14,29 GiB, lo que la acerca al umbral de GPUs de consumo de gama alta, aunque el propio autor reconoce que no llego a encajar en su tarjeta de 16 GB.

El repositorio se genero de forma automatica con la herramienta ezexl3 y se publica bajo licencia Apache 2.0, heredada del modelo base. La documentacion disponible es escasa en cuanto a capacidades, idiomas y entrenamiento del modelo original, por lo que esta ficha distingue en todo momento entre lo que consta en el repositorio y lo que no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags del modelo base); detalles no disponibles |
| Parametros totales | 31.000 millones (denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (exllamav3) en 3.0, 3.1, 3.5, 4.0, 4.25 y 6.0 bpw; las versiones 3.0-4.25 bpw son Self-Calibrated (SC), la de 6.0 bpw es el donante de calibracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

No hay informacion en el repositorio sobre la arquitectura interna del modelo base zerofata/G4-LuneLight-31B mas alla de su pertenencia a la familia Gemma 4 (indicada en los tags). No constan datos sobre composicion del dataset de entrenamiento, numero de tokens, fases de RLHF/DPO ni innovaciones tecnicas del modelo original.

Lo que si documenta el repositorio es el proceso de cuantizacion. Las versiones de 3.0 a 3.5 bpw se generaron como cuantizaciones Self-Calibrated con MIN_K=2, MAX_K=4, K_STEP=0.5 y ALPHA=2. Las de 4.0 y 4.25 bpw tambien son SC pero con MIN_K=3, MAX_K=6, K_STEP=1.0 y ALPHA=2, y el autor advierte que podria haber sido un error y que MIN_K=2 podria dar mejor resultado. La version de 6.0 bpw es el donante de calibracion, no una cuantizacion SC. El proceso se ejecuto en Runpod mediante ezexl3, la herramienta de automatizacion sobre exllamav3.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje de 31B, aunque no se detalla en el repositorio.
- Razonamiento, codigo y matematicas: no disponible; no hay documentacion que lo confirme.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking u otras capacidades especiales: no disponible.

El autor indica explicitamente que no ha probado manualmente las cuantizaciones y que no garantiza que no esten rotas, por lo que cualquier capacidad funcional debe validarse tras el despliegue.

## Casos de uso

- Despliegue en GPU de consumo alta gama: la variante de 3.0 bpw ocupa 14,29 GiB, lo que permite intentar servir un modelo de 31B en tarjetas de 16 GB o mas con exllamav3, siempre que se reserve VRAM para el contexto y el cache KV.
- Servicio de inferencia en servidores con una sola GPU de 24 GB: las variantes de 3.0 a 3.5 bpw dejan margen para contexto largo y batching moderado en tarjetas como la RTX 4090 o la A10G.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye graficas de divergencia KL y perplejidad frente a bits por peso, utiles para elegir el punto de equilibrio entre calidad y VRAM en un pipeline de investigacion.
- Prototipado rapido de aplicaciones de texto: al ser un modelo de 31B con licencia Apache 2.0, sirve para construir demos internas de generacion de texto sin coste de licencia.
- Fine-tuning o evaluacion sobre el modelo base: quien necesite el modelo completo puede usar estas cuantizaciones como referencia de degradacion y comparar contra el original zerofata/G4-LuneLight-31B.
- Despliegue en entornos con almacenamiento limitado: frente a los pesos completos en precision alta, las variantes de 3.0-3.5 bpw reducen drasticamente el espacio en disco necesario para alojar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye graficas de divergencia KL media y perplejidad frente a bits por peso, asi como histogramas de divergencia KL por token, pero no se proporcionan los valores numericos en el texto de la model card.

## Requisitos de hardware

- VRAM estimada: la variante de 3.0 bpw ocupa 14,29 GiB en disco; en inferencia hay que sumar el cache KV y el contexto, por lo que se recomienda al menos 16-20 GB de VRAM para uso practico.
- La variante de 3.1 bpw ocupa 14,63 GiB; las de mayor bpw escalan proporcionalmente hasta los 6.0 bpw, que no se detallan en la tabla disponible.
- GPU recomendadas: RTX 4090 (24 GB), A10G (24 GB), L40S (48 GB), A100 (40/80 GB) y H100 (80 GB) para las variantes de mayor precision y contextos largos.
- Cabe en GPU de consumo: el autor indica que no consiguio que encajara en su tarjeta de 16 GB, por lo que el limite practico esta en GPUs de 24 GB o mas.
- Opciones de despliegue: exclusivamente exllamav3 (formato EXL3). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuneLight-31B-exl3 (este repo) | 31B | no disponible | EXL3 | Apache 2.0 | Hugging Face, 76 descargas |
| zerofata/G4-LuneLight-31B (base) | 31B | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Otras cuantizaciones EXL3 de modelos 30-32B | ~30-32B | variable | EXL3 | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El autor no ha probado manualmente ninguna de las cuantizaciones y advierte que no garantiza que no esten rotas.
- La variante de 4.0/4.25 bpw se genero con una configuracion de calibracion que el propio autor considera posiblemente erronea (MIN_K=3 en lugar de 2).
- No hay informacion sobre sesgos, alucinacion, idiomas o limitaciones del modelo base en el repositorio.
- El formato EXL3 limita el despliegue a exllamav3; no sirve para stacks basados en vLLM, TGI, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del modelo original antes de produccion.
- El repositorio tiene muy poca traccion (76 descargas, 0 likes) y no cuenta con validacion de la comunidad.
- No se dispone de informacion sobre el contexto maximo soportado, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tetraturtle/LuneLight-31B-exl3
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-31B
- Motor de inferencia exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta de cuantizacion ezexl3: https://github.com/UnstableLlama/ezexl3
