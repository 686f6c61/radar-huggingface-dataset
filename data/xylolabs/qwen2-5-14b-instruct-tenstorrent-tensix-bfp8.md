# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 es una version cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer densa del original (14.770.033.664 parametros) pero sustituye parte de los pesos por formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix procesa de forma nativa a traves de la pila tt-metal y ttnn.

El objetivo no es otro que permitir ejecutar un modelo de 14B en aceleradores Tensix (como las tarjetas Grayskull o Wormhole) con un coste de memoria sensiblemente inferior al BF16: el paquete BFP8 ocupa 17,154 GB frente a los 29,54 GB del original, y el paquete BFP4 baja a 13,756 GB. La ficha incluye metricas de divergencia (KL medio respecto a BF16) medidas sobre 16.104 posiciones de texto en ingles y coreano, lo que permite al usuario elegir el compromiso precision/memoria adecuado.

La relevancia actual radica en que abre la puerta a servir Qwen2.5-14B en hardware no-GPU con licencia Apache 2.0, algo poco frecuente en el ecosistema. No es un modelo nuevo: es un artefacto de despliegue. Su utilidad depende de disponer de una NPU Tensix y de la version correcta de tt-metal (v0.81.1 segun la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos en block floating point (BFP4/BFP8) para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block floating point); mezcla con bf16 en capas no cuantizadas |
| Idiomas soportados | Ingles (declarado); el modelo base Qwen2.5 es multilingue pero la model card solo declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y ficheros auxiliares quant4.json, pack_tensix.py, verify_grid.py) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only denso de 14.770 millones de parametros, entrenado por el equipo Qwen de Alibaba con un corpus multilingue de varios billones de tokens y posteriormente alineado mediante instrucciones (SFT y preferencias). Esta version de Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento basada en block floating point, donde cada bloque de valores comparte un exponente y los elementos se almacenan con mantisa reducida (4 u 8 bits). El resultado se empaqueta en tensores que ttnn puede cargar directamente en DRAM de la NPU con `ttnn.as_tensor` y layout `TILE_LAYOUT`.

La model card documenta dos variantes: en `bfp8/` se cuantizan atencion y MLP a bfloat8_b, dejando el resto en bf16 (KL medio 0,00248 frente a BF16); en `bfp4/` se cuantizan gate y up del MLP a bfloat4_b, atencion y down del MLP a bfloat8_b, y el resto queda en bf16 (KL medio 0,10044). Como referencia, el autor incluye Q4_K_M de llama.cpp con KL 0,0923, lo que sitúa a BFP4 en un rango de divergencia comparable al de una cuantizacion de 4 bits convencional. No se documentan innovaciones de decodificacion especulativa ni atencion lineal: la innovacion es puramente de formato y de integracion con el runtime de Tenstorrent.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-14B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media, con soporte del formato de chat Qwen (`apply_chat_template`).
- Generacion de codigo y matematicas (capacidades del base, no verificadas de forma independiente en esta cuantizacion).
- Soporte de tool calling / function calling heredado del modelo base (no se documenta en la model card de esta version).
- Capacidades multilingues del base Qwen2.5, aunque la model card solo declara ingles.
- No incluye vision, audio ni modo thinking explicito en esta version.
- Ejecucion en NPU Tensix via ttnn/tt-metal v0.81.1 y tt-transformers con `--use_hf_rope`.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: servir Qwen2.5-14B en tarjetas Grayskull o Wormhole usando el paquete BFP8, reduciendo el footprint de 29,54 GB a 17,154 GB por instancia y liberando DRAM de la NPU para cache KV.
- Prototipado de pipelines de inferencia en hardware no-GPU: util para equipos que evaluan aceleradores Tensix frente a GPU y necesitan un modelo de referencia de 14B con licencia permisiva.
- Asistente conversacional interno: el formato de chat Qwen y la ventana de contexto del base permiten gestionar dialogos multi-turno en aplicaciones de soporte o documentacion tecnica.
- Generacion de codigo en entornos con requisitos de eficiencia energetica: el modelo base rinde bien en tareas de programacion y el empaquetado BFP8 mantiene una divergencia muy baja (KL 0,00248) respecto a BF16.
- Investigacion en cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y medir el round-trip de valores, util para estudiar el impacto de BFP4/BFP8 en calidad.
- Fine-tuning ligero o evaluacion comparativa: al estar en safetensors y cargarse con transformers en bf16, sirve como punto de partida para experimentos que luego se reempaquetan para Tensix.
- Educacion y demos: el paquete BFP4 (13,756 GB) permite montar demos de un 14B en hardware de menor capacidad, aceptando el incremento de KL (0,10044).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo reporta divergencia respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| bfp4 | 13,756 | 0,10044 |
| bfp8 | 17,154 | 0,00248 |
| BF16 (base) | 29,54 | 0 |
| Q4_K_M (llama.cpp) | 8,988 | 0,0923 |

La KL se midio sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Grayskull, Wormhole) con tt-metal v0.81.1.
- Memoria: 17,154 GB para el paquete BFP8 y 13,756 GB para BFP4 (pesos empaquetados); a esto hay que sumar cache KV y activaciones en DRAM de la NPU.
- Carga en GPU/CPU: el paquete se puede cargar con transformers en bfloat16 (necesita aproximadamente 30 GB de VRAM/RAM para el modelo completo), pero el rendimiento optimizado solo se obtiene en Tensix.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en bf16; el paquete BFP4 empaquetado (13,756 GB) si cabria en memoria, pero no esta pensado para ejecutarse en GPU.
- Despliegue: tt-transformers sobre tt-metal v0.81.1 con `--use_hf_rope`; tambien carga estandar con transformers para validacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite al demo `simple_text_demo.py` con configuracion de precision para medir rendimiento batch-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 | 14,77B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (base) | 14,77B | No disponible en esta ficha | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct GGUF Q4_K_M (llama.cpp) | 14,77B | No disponible | GGUF 4 bits | Apache 2.0 | Hugging Face / llama.cpp |
| Otras cuantizaciones AWQ/GPTQ de Qwen2.5-14B | 14,77B | No disponible | AWQ/GPTQ | Apache 2.0 | Hugging Face |

La comparativa relevante es de formato y plataforma, no de calidad bruta: BFP8 ofrece KL 0,00248 con 17,154 GB, mientras que Q4_K_M ofrece KL 0,0923 con 8,988 GB. BFP4 queda en un punto intermedio de tamano (13,756 GB) con KL 0,10044, ligeramente peor que Q4_K_M en divergencia pero sin salir del ecosistema Tensix.

## Limitaciones y advertencias

- Solo se declara soporte de ingles en la model card, aunque el base Qwen2.5 es multilingue; el comportamiento en otros idiomas no esta verificado en esta cuantizacion.
- La cuantizacion BFP4 introduce una divergencia notable (KL 0,10044) que puede degradar tareas sensibles a precision, como matematicas o codigo.
- El modelo hereda los sesgos y el riesgo de alucinacion de Qwen2.5-14B-Instruct; no se han publicado evaluaciones de seguridad especificas para esta version.
- Requiere tt-metal v0.81.1 y `--use_hf_rope`; versiones distintas pueden no cargar los pesos correctamente.
- El rendimiento optimizado solo se obtiene en hardware Tensix; en GPU el modelo se ejecuta en bf16 sin las ventajas de memoria del empaquetado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE con los cambios respecto al base.
- No se documentan capacidades de tool calling, agentes ni modo thinking en esta model card; conviene validarlas contra el modelo base antes de usarlas en produccion.
- El repositorio ocupa 56 GB porque incluye varias carpetas de formatos; descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
