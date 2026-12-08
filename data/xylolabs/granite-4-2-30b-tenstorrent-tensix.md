# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix

## Resumen

Xylolabs/granite-4.2-30b-Tenstorrent-Tensix es una cuantizacion del modelo ibm-granite/granite-4.2-30b de IBM, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de los pesos del modelo base de 30.000 millones de parametros en formato BFP4 (block floating point de 4 bits) para su ejecucion eficiente sobre hardware de Tenstorrent mediante las pilas tt-metal, ttnn y tt-forge.

El interes de esta ficha radica en que permite desplegar un modelo de 30B en aceleradores de inferencia especializados con un consumo de memoria reducido: el paquete cuantizado ocupa 17,651 GB frente a los aproximadamente 58,6 GB del repositorio completo. La cuantizacion aplica bfloat4_b a las capas de atencion y MLP, manteniendo el resto de tensores en bf16, con una divergencia media de KL de 0,09391 respecto a BF16 sobre 16.216 posiciones de texto en ingles y coreano.

El modelo hereda las capacidades, licencia Apache 2.0 e idiomas del modelo base de IBM: doce idiomas declarados (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino). La ficha se centra en los datos verificables del repositorio y de la model card, y marca explicitamente como no disponibles aquellos parametros que no se documentan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-30b); cuantizacion BFP4 para Tensix |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; formato bfloat4_b de ttnn |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json`, `model.safetensors.index.json`, `pack_tensix.py` y `verify_grid.py` |
| Tamano del paquete cuantizado | 17,651 GB (packed) |
| Tamano del repositorio | 58,6 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Divergencia KL media a BF16 | 0,09391 (16.216 posiciones, ingles y coreano) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo ibm-granite/granite-4.2-30b de IBM, un transformer de 30.000 millones de parametros. Esta publicacion no entrena el modelo: aplica una cuantizacion post-entrenamiento (GPTQ sobre bloques, segun el nombre del repositorio de codigo `tensix-bfp-gptq`) que convierte las matrices de atencion y MLP a bfloat4_b, un formato de coma flotante por bloques nativo de las NPU Tensix. El resto de tensores (embeddings, normalizaciones, cabezas) se mantiene en bf16 para preservar la estabilidad numerica.

El proceso de cuantizacion se valida con una metrica de divergencia KL frente a la referencia BF16 sobre 16.216 posiciones de WikiText-2 (ingles) y Wikipedia en coreano, tanto en texto plano como aplicando la plantilla de chat. El limite aceptado es 1,5 veces la KL del formato Q4_K_M de referencia. Los scripts `pack_tensix.py` y `verify_grid.py`, incluidos en el repositorio, permiten empaquetar las matrices en el formato de memoria de Tensix y verificar la ida y vuelta de los valores empaquetados. No se detallan en la informacion proporcionada los datos de entrenamiento originales del modelo base (numero de tokens, composicion del corpus ni si hubo RLHF o DPO).

## Capacidades

- Generacion de texto en doce idiomas: en, de, es, fr, ja, pt, ar, cs, it, ko, nl y zh.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`), tal como muestra el ejemplo de la model card.
- Inferencia sobre NPU Tensix mediante ttnn, con conversion directa de tensores a `ttnn.bfloat4_b` y `TILE_LAYOUT`.
- Verificacion numerica de los pesos empaquetados: el script de ejemplo comprueba igualdad exacta entre el tensor empaquetado en Tensix y el tensor original en float.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, agentes): no documentadas en esta model card; deben consultarse en la ficha de ibm-granite/granite-4.2-30b.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar un modelo de 30B en NPU Wormhole o Blackhole con solo 17,651 GB de pesos empaquetados, lo que permite integrar el modelo en servidores con aceleradores Tensix en lugar de GPU convencionales.
- Prototipado en hardware especializado: el script de empaquetado y verificacion permite validar rapidamente la conversion de matrices a bfloat4_b antes de montar un pipeline de inferencia completo sobre ttnn.
- Investigacion en cuantizacion de bajo bit: la metrica de KL publicada (0,09391) y los scripts de verificacion sirven como referencia reproducible para comparar tecnicas BFP4 con otros formatos como Q4_K_M.
- Inferencia multilingue en produccion: al heredar los doce idiomas del modelo base, puede emplearse en servicios de generacion de texto para mercados europeos y asiaticos, siempre que el resto de la pila (tokenizador, plantilla de chat) se valide sobre Tensix.
- Evaluacion comparativa de hardware: util para equipos que comparan el rendimiento de NPU Tensix frente a GPU en cargas de generacion de texto con modelos de 30B.
- Sustitucion de pesos en pipelines existentes: al mantener la estructura de safetensors con indice de pesos, puede integrarse en flujos de transformers con `device_map="auto"` para pruebas en CPU o GPU antes de portar a Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia coreana |
| Limite de referencia | 1,5 veces la KL de Q4_K_M |
| Tamano empaquetado | 17,651 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa con formatos rivales, pero no se incluyen sus cifras en el material proporcionado.

## Requisitos de hardware

- VRAM o memoria de acelerador: el paquete BFP4 ocupa 17,651 GB empaquetado, por lo que se necesita al menos esa cantidad de memoria en el dispositivo Tensix para los pesos, mas el espacio de activaciones y KV cache.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole, mediante ttnn y tt-metal.
- GPU consumer: no se documenta soporte especifico; el formato bfloat4_b es nativo de ttnn, aunque los pesos safetensors pueden cargarse en transformers con `dtype="bfloat16"` y `device_map="auto"` para pruebas en GPU, a costa de perder la ventaja de compresion.
- Opciones de despliegue: ttnn (recomendado), transformers para validacion, y scripts propios `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | 30B | no disponible | BFP4 safetensors | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| ibm-granite/granite-4.2-30b (base) | 30B | no disponible | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Q4_K_M (referencia de cuantizacion) | 30B | no disponible | GGUF | segun modelo base | CPU/GPU |

La comparacion se limita a los datos disponibles. No se proporcionan cifras de rendimiento de tareas para el modelo base ni para Q4_K_M en la informacion suministrada, por lo que la unica comparacion cuantitativa posible es la divergencia KL frente a BF16 y el tamano empaquetado.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL media de 0,09391); no es una copia exacta del modelo base.
- El formato bfloat4_b es especifico de ttnn y del hardware Tensix; fuera de esa pila, los pesos deben cargarse en bf16, perdiendo la ventaja de tamano.
- No se documentan en esta ficha las capacidades del modelo base (tool calling, agentes, modo thinking); deben verificarse en la ficha de ibm-granite/granite-4.2-30b antes de usarlo en produccion.
- La evaluacion de KL se limita a ingles y coreano; el comportamiento en el resto de idiomas declarados no esta cuantificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base de IBM.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse junto con los cambios realizados por Xylolabs.
- El repositorio tiene 167 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion temprana y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/LICENSE
