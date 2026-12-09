# suzu89/Nex-N2.5-mini-oQ5

## Resumen

Nex-N2.5-mini-oQ5 es una cuantizacion no oficial en formato MLX del modelo multimodal nex-agi/Nex-N2.5-mini, publicada por el usuario suzu89 (la model card atribuye la conversion a TokenAI-zer). El modelo base es un transformer de mezcla de expertos (MoE) con torre de vision, construido sobre la arquitectura Qwen3_5MoeForConditionalGeneration, y esta pensado para ejecutarse en Apple Silicon mediante el runtime oMLX. Esta version reduce los pesos a 5 bits en su mayoria, con modulos seleccionados en 6 y 8 bits, para que un modelo de 35.107 millones de parametros totales quepa en memoria unificada de un Mac.

El interes practico de esta ficha esta en que permite ejecutar localmente un modelo MoE multimodal con 40 capas, 256 expertos y 8 expertos activos por token, manteniendo la torre de vision en BF16. El repositorio ocupa 25,3 GB repartidos en 5 shards de safetensors, con 2.010 tensores indexados. La longitud de contexto declarada en la configuracion es de 262.144 tokens, aunque el propio autor advierte que el contexto usable depende de la memoria disponible.

Es importante subrayar que esta publicacion es una conversion de pesos, no un modelo nuevo: no se han publicado evaluaciones de estos pesos cuantizados y las cifras del modelo original no son extrapolables. La licencia declarada es Apache 2.0, heredada del modelo base, y el autor indica explicitamente que no tiene afiliacion con Nex AGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE multimodal con torre de vision) |
| Parametros totales | 35.107.181.936 (aproximadamente 35,1 mil millones) |
| Parametros activos | 8 expertos seleccionados por token de un total de 256 (numero de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens en configuracion (limite de arquitectura; el contexto usable depende de la memoria) |
| Tipos de cuantizacion | Afina con tamano de grupo 64; 5 bits por defecto con overrides de 6 y 8 bits por modulo; tensores de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (5 shards, 2.010 tensores indexados); no incluye GGUF ni pesos PyTorch |
| Tamano del repositorio | 25,3 GB (23,57 GiB) |
| Capas del modelo de texto | 40 |
| Expertos | 256 en total, 8 activos por token |
| MTP (multi-token prediction) | No presente (mtp_num_hidden_layers: 0) |
| Libreria | mlx (runtime oMLX) |
| Descargas / likes | 38 / 1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos condicional para generacion multimodal (image-text-to-text), identificado en la configuracion como Qwen3_5MoeForConditionalGeneration. El modelo de texto consta de 40 capas con 256 expertos y enrutamiento de 8 expertos por token, lo que mantiene un coste de computo por token muy inferior al de un modelo denso de 35 mil millones de parametros. Incluye una torre de vision que en esta conversion se conserva en BF16 para no degradar la calidad de la entrada visual. No hay capas de prediccion multi-token (MTP) en esta configuracion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo original en la informacion proporcionada. La innovacion tecnica relevante de esta publicacion es la receta de cuantizacion: cuantizacion afina con grupo de 64, precision base de 5 bits y overrides por modulo a 6 y 8 bits, registrada en config.json para que un cargador MLX compatible pueda reconstruir la precision de cada modulo. Esta conversion no ha sido evaluada frente al modelo BF16 original.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado image-text-to-text.
- Comprension de imagenes mediante la torre de vision conservada en BF16.
- Razonamiento y respuesta a partir de contexto largo, hasta 262.144 tokens a nivel de arquitectura.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, decodificacion especulativa): no disponibles; la configuracion indica ausencia de MTP.

## Casos de uso

- Asistente local en macOS con entrada de imagenes: el modelo puede recibir capturas de pantalla o fotografias junto con texto y responder en el mismo dispositivo, aprovechando la torre de vision en BF16 y el runtime oMLX sobre Apple Silicon.
- Analisis de documentos extensos: con un limite de arquitectura de 262.144 tokens, es adecuado para resumir o extraer informacion de contratos, informes o transcripciones largas, siempre que la memoria unificada del equipo permita cargar el contexto completo.
- Prototipado de aplicaciones multimodales sin conexion: al ejecutarse localmente, sirve para desarrollar demos de image-text-to-text sin enviar datos a servicios externos, util en entornos con requisitos de privacidad.
- Procesamiento por lotes de imagenes y texto en un Mac de sobremesa: la cuantizacion a 5 bits reduce el peso a 25,3 GB, lo que permite dejar el modelo cargado y procesar lotes de capturas o PDFs escaneados con OCR asistido por el modelo.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de calidad entre los pesos BF16 del modelo original y esta version de 5 bits con overrides, en tareas de vision y lenguaje.
- Base para ajuste fino ligero o experimentacion en Apple Silicon: al estar en formato MLX safetensors, se integra en flujos de trabajo de MLX para investigacion de tecnicas de cuantizacion mixta y enrutamiento de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta conversion no ha sido evaluada frente al modelo BF16 original y que las cifras publicadas por Nex AGI corresponden al modelo sin cuantizar, no a estos pesos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 25,3 GB, por lo que se necesita al menos esa cantidad solo para los pesos; con cache KV y contexto largo el consumo crece de forma proporcional a la longitud de contexto.
- Plataforma objetivo: Apple Silicon con runtime MLX que soporte Qwen3.5 MoE multimodal; el autor indica que se use un runtime con soporte de torre de vision.
- Cabe en equipos con 32 GB de memoria unificada en contextos cortos; para contextos largos o cercanos a los 262.144 tokens se recomienda 64 GB o mas.
- GPU NVIDIA (A100, H100, RTX 4090): no es la via soportada por esta publicacion, ya que los pesos estan en formato MLX y no en GGUF ni PyTorch.
- Opciones de despliegue: oMLX (`omlx serve --model-dir ... --port 8000`) con el identificador Nex-N2.5-mini-oQ5; vLLM, llama.cpp, Ollama y TGI no son compatibles con estos pesos tal como se distribuyen.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-oQ5 (esta ficha) | 35,1 mil millones totales, MoE con 8 de 256 expertos activos | 262.144 tokens (limite de arquitectura) | Safetensors MLX, 5 bits mixtos, Apple Silicon | Apache 2.0 | Hugging Face, 38 descargas |
| nex-agi/Nex-N2.5-mini (original) | 35,1 mil millones totales, misma arquitectura | 262.144 tokens | Pesos originales del autor (formato no detallado en la informacion disponible) | Apache 2.0 | Hugging Face, repositorio oficial |
| Otras cuantizaciones MLX de modelos MoE multimodales de tamano similar | no disponible | no disponible | Safetensors MLX | variable | no disponible |

No se dispone de datos de rendimiento comparado entre esta cuantizacion y el modelo original, ni de alternativas equivalentes verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: el autor no esta afiliado a Nex AGI y no se han publicado evaluaciones que cuantifiquen la perdida de calidad respecto a los pesos BF16.
- La cuantizacion a 5 bits con overrides de 6 y 8 bits puede alterar la calidad de salida, especialmente en tareas de razonamiento o vision; no hay mediciones que lo confirmen o descarten.
- El limite de 262.144 tokens es de arquitectura, no una garantia de que quepa en memoria; el consumo crece con la longitud de contexto y la configuracion de cache.
- Solo es utilizable en Apple Silicon con un runtime MLX que soporte Qwen3.5 MoE multimodal; no hay pesos GGUF ni PyTorch en este repositorio.
- Idiomas soportados no documentados; no se puede asumir un rendimiento uniforme en castellano ni en otras lenguas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni datos de alineacion del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 se hereda del modelo original; conviene revisar el aviso NOTICE y el texto de licencia del repositorio antes de un uso comercial.
- El comando de descarga de la model card apunta a TokenAI-zer/Nex-N2.5-mini-oQ5, mientras que el identificador del repositorio es suzu89/Nex-N2.5-mini-oQ5; verificar la ruta antes de automatizar el despliegue.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/suzu89/Nex-N2.5-mini-oQ5
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Repositorio citado en la model card: https://huggingface.co/TokenAI-zer/Nex-N2.5-mini-oQ5
- Texto de licencia: https://huggingface.co/TokenAI-zer/Nex-N2.5-mini-oQ5/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/TokenAI-zer/Nex-N2.5-mini-oQ5/blob/main/NOTICE
- Proyecto del autor de la conversion: https://huggingface.co/spaces/TokenAI-zer/movemouse-macos
- Codigo fuente del proyecto del autor: https://github.com/TokenAI-zer/movemouse-macos
