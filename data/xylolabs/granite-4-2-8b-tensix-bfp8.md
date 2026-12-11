# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

Xylolabs/granite-4.2-8b-Tensix-BFP8 es una cuantizacion del modelo ibm-granite/granite-4.2-8b de IBM, publicada por Xylolabs y orientada especificamente a las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura y el comportamiento del base, pero sustituye los pesos de atencion y MLP por representaciones de coma flotante por bloques (block floating point, BFP) en formatos bfloat8_b y bfloat4_b, con el resto de tensores en bf16. El repositorio agrupa en carpetas separadas las variantes BFP4 y BFP8, tanto en formato de rejilla como empaquetadas en tiles Tensix.

El modelo base es un transformer de 8.791.592.960 parametros (segun los safetensors publicados) con licencia Apache 2.0 y soporte declarado de doce idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino). La contribucion de esta version no es mejorar la calidad respecto al original, sino hacer viable su despliegue sobre hardware Tenstorrent con perdidas de fidelidad acotadas y medidas: la variante BFP8 presenta una KL media de 0,00487 frente a BF16, mientras que BFP4 sube a 0,13995, ambas calculadas sobre 16.216 posiciones de texto en ingles y coreano.

Es relevante ahora porque el ecosistema de NPU alternativas a GPU empieza a necesitar artefactos de pesos listos para su stack (tt-metal, ttnn, tt-forge) y porque el repositorio incluye utilidades de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) que permiten comprobar la equivalencia tensor a tensor. Con 188 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de nicho, orientado a equipos que ya trabajan con aceleradores Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-8b); pesos de atencion y MLP en block floating point para Tensix |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); variantes empaquetadas en tiles Tensix |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`); las variantes `-packed` almacenan bytes de tiles Tensix |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: cuantiza los pesos de ibm-granite/granite-4.2-8b mediante un procedimiento propio de Xylolabs (repositorio `tensix-bfp-gptq`), aplicando block floating point a las matrices de atencion y MLP y manteniendo el resto en bf16. El resultado se ofrece en dos precisiones con perdidas documentadas: BFP8 con KL media de 0,00487 y BFP4 con KL media de 0,13995 respecto a BF16, medidas sobre 16.216 posiciones de WikiText-2 (test) y Wikipedia en coreano, tanto en texto plano como aplicando la plantilla de chat.

La innovacion tecnica esta en el formato de almacenamiento y en el tooling de verificacion. Las carpetas `bfp4-packed/` y `bfp8-packed/` contienen los mismos valores que sus equivalentes en rejilla pero almacenados como tiles Tensix, y se cargan con tensix-runner (commit 1cd8d64 o posterior). El autor afirma que, comparados tensor a tensor con los ficheros publicados, los valores son identicos salvo el signo del cero (-0.0 se carga como +0.0), por lo que las cifras de precision de las carpetas en rejilla son aplicables. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar, con opcion `--device` para hacer round-trip contra la NPU. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en doce idiomas declarados, incluyendo espanol, ingles, aleman, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Inferencia sobre NPU Tenstorrent Tensix mediante ttnn, con tipos nativos bfloat8_b y bfloat4_b y layout TILE_LAYOUT.
- Carga en transformers con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"` para las carpetas en rejilla.
- Empaquetado y verificacion de matrices individuales: el ejemplo de la model card comprueba que `ttnn.to_torch(w_tt).float()` es igual al tensor original.
- Compatibilidad con la plantilla de chat del modelo base (`apply_chat_template`), lo que habilita conversaciones multi-turno.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` o `bfp8-packed/` con tensix-runner para servir generacion de texto en una NPU Tensix, aprovechando que la KL frente a BF16 es de solo 0,00487 y el tamano empaquetado baja a 10,119 GB.
- Entornos con memoria limitada en NPU: usar `bfp4-packed/` (6,135 GB empaquetados) cuando el presupuesto de DRAM del dispositivo no permite BFP8, aceptando el aumento de KL a 0,13995.
- Validacion de pipelines de cuantizacion: ejecutar `pack_tensix.py` y `verify_grid.py` con `--device` para comprobar que el empaquetado en tiles reproduce los pesos publicados antes de poner el modelo en produccion.
- Prototipado en transformers sobre GPU o CPU: cargar la carpeta `bfp8/` en bfloat16 con `device_map="auto"` para comparar salidas contra la version desplegada en Tensix y aislar regresiones.
- Asistentes multilingues en mercados europeos y asiaticos: el modelo declara soporte de espanol, aleman, frances, italiano, neerlandes, checo, japones, coreano y chino, lo que permite una unica implementacion para varios locales.
- Investigacion en formatos de coma flotante por bloques: el repositorio ofrece dos precisiones con metricas KL publicadas y utilidades de verificacion, lo que lo convierte en una referencia para estudiar el impacto de BFP4 frente a BFP8 en un transformer de 8,8B.
- Integracion en pipelines de CI: descargar solo la carpeta necesaria con `hf download --include "bfp8/*"` y ejecutar la verificacion de rejilla como paso de calidad tras cualquier cambio en el stack ttnn.

## Benchmarks y rendimiento

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | bfloat4_b en atencion y MLP; resto bf16 | 6,127 | 0,13995 |
| Xylolabs BFP4 packed (`bfp4-packed/`) | mismos valores, tiles Tensix | 6,135 | 0,13995 |
| Xylolabs BFP8 (`bfp8/`) | bfloat8_b en atencion y MLP; resto bf16 | 10,112 | 0,00487 |
| Xylolabs BFP8 packed (`bfp8-packed/`) | mismos valores, tiles Tensix | 10,119 | 0,00487 |

La KL se calcula sobre 16.216 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el autor remite a BENCHMARKS.md para la comparacion completa con alternativas, fichero no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: la carpeta `bfp8/` ocupa 10,112 GB y `bfp8-packed/` 10,119 GB; `bfp4/` ocupa 6,127 GB y `bfp4-packed/` 6,135 GB. El repo completo son 47,3 GB, por lo que conviene descargar solo la carpeta necesaria.
- Hardware objetivo: NPU Tenstorrent Tensix, con el stack ttnn/tt-metal y, para las variantes empaquetadas, tensix-runner 1cd8d64 o posterior.
- GPU consumer: no es el objetivo del artefacto; la carga en transformers en bfloat16 requiere aproximadamente 17,6 GB de memoria (2 bytes por parametro sobre 8,79B), lo que excede una RTX 4090 de 24 GB solo con margen limitado para el contexto y el cache KV. No se dispone de cifras medidas de VRAM en la informacion proporcionada.
- Opciones de despliegue: ttnn sobre Tensix (soporte nativo de bfloat8_b y bfloat4_b); transformers con `AutoModelForCausalLM` para las carpetas en rejilla. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tensix-BFP8 | 8,79B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | KL 0,00487 (BFP8) y 0,13995 (BFP4) frente a BF16 |
| ibm-granite/granite-4.2-8b | 8,79B (base) | no disponible | bf16 original | Apache 2.0 | Modelo de referencia; sin perdida de cuantizacion |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 8,79B | no disponible | 4-8 bits | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion con alternativas de la misma categoria (cuantizaciones para GPU de granite-4.2-8b) no esta disponible en la informacion proporcionada; el autor remite a BENCHMARKS.md, que no se ha incluido.

## Limitaciones y advertencias

- Perdida de fidelidad medible: BFP4 presenta una KL media de 0,13995 frente a BF16, unas 28 veces superior a la de BFP8 (0,00487). Para tareas sensibles a la precision, BFP8 es la opcion recomendada.
- La metrica KL se ha calculado solo sobre 16.216 posiciones de ingles y coreano; no hay evaluacion publicada en la informacion disponible sobre el resto de los diez idiomas declarados ni sobre tareas de codigo o matematicas.
- El artefacto esta disenado para Tensix; su uso fuera de ese hardware se limita a la carga en transformers de las carpetas en rejilla, sin las ventajas de formato del stack ttnn.
- Las variantes `-packed` requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no cargaran los tiles.
- El signo del cero no se preserva en el empaquetado (-0.0 se carga como +0.0), segun el propio autor.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los heredados del modelo base de IBM.
- Licencia Apache 2.0, que permite uso comercial; las modificaciones de Xylolabs se detallan en el fichero NOTICE del repositorio.
- El modelo tiene 188 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; conviene ejecutar la verificacion de rejilla antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos (referenciado, no incluido en la informacion): BENCHMARKS.md en el repositorio del modelo
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix/blob/main/LICENSE
