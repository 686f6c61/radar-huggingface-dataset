# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, adaptada especificamente para las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de 14.770.033.664 parametros con una ventana de contexto de hasta 1 millon de tokens, disenado para generacion de texto, razonamiento y tareas de instrucciones. Xylolabs aplica una cuantizacion de punto flotante por bloques (block floating point, BFP) en formatos bfloat8_b y bfloat4_b para que los pesos puedan ejecutarse de forma nativa en el hardware Tensix mediante las librerias tt-metal y ttnn.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: permite ejecutar un modelo de 14B con contexto de 1M en aceleradores Tenstorrent, un ecosistema alternativo a las GPU de NVIDIA. El repositorio incluye dos variantes de cuantizacion (BFP4 y BFP8) con tamanos empaquetados de 13,756 GB y 17,154 GB respectivamente, junto con scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py).

La licencia es Apache 2.0, heredada del modelo base, y el autor reporta una divergencia KL media frente a BF16 de 0,00197 para BFP8 y 0,07850 para BFP4 sobre 16.184 posiciones de texto en ingles y coreano. El modelo esta etiquetado unicamente para ingles, aunque la evaluacion KL incluye coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1.000.000 tokens (segun modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en capas seleccionadas; resto en bf16 |
| Idiomas soportados | en (etiqueta oficial); evaluacion KL incluye ingles y coreano |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e index.json) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct-1M, un transformer denso decoder-only de la familia Qwen2.5, entrenado por el equipo Qwen de Alibaba y extendido a una ventana de contexto de 1M tokens. La model card cita el informe tecnico arXiv:2501.15383 (Qwen2.5-1M Technical Report) y el blog de Qwen2.5-1M. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion de esta version es la cuantizacion BFP para Tensix. En la variante BFP8 se cuantizan atencion y MLP en bfloat8_b, dejando el resto en bf16; en BFP4 se cuantizan gate y up del MLP en bfloat4_b, atencion y down del MLP en bfloat8_b, y el resto en bf16. Los pesos se empaquetan en formato tile (TILE_LAYOUT) para ttnn y se verifican con scripts que hacen round-trip de los valores empaquetados. El repositorio incluye utilidades para abrir el dispositivo Tensix, cargar tensores en DRAM y comprobar igualdad numerica tras el empaquetado.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas de Qwen2.5-14B-Instruct-1M.
- Razonamiento y matematicas propias de la familia Qwen2.5.
- Generacion de codigo (capacidad del modelo base Qwen2.5-14B-Instruct).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos.
- Ejecucion nativa en NPU Tenstorrent Tensix mediante tt-metal/ttnn.
- Dos niveles de cuantizacion (BFP4 y BFP8) para equilibrar memoria y fidelidad.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades multilingues: la etiqueta oficial es solo ingles; la evaluacion KL incluye coreano, pero no se documenta soporte multilingue amplio.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de 14B en NPU Tensix usando los pesos BFP8 empaquetados con ttnn, evitando depender de GPU NVIDIA.
- Procesamiento de documentos largos: aprovechar la ventana de 1M tokens del modelo base para resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Evaluacion de cuantizacion BFP: comparar la fidelidad de BFP8 (KL 0,00197) frente a BFP4 (KL 0,07850) para decidir que variante usar en produccion.
- Investigacion en aceleradores alternativos: usar el repositorio como referencia para portar otros modelos Qwen a Tensix mediante los scripts pack_tensix.py y verify_grid.py.
- Generacion de codigo asistida: emplear el modelo base para autocompletado y explicacion de codigo en entornos con NPU Tenstorrent.
- Prototipado de asistentes conversacionales: desplegar un chatbot de instrucciones en ingles sobre hardware Tensix con contexto largo para conversaciones multi-turno.
- Verificacion numerica de pesos: usar verify_grid.py para validar que el empaquetado BFP preserva los valores antes de desplegar en produccion.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 13,756 | 17,154 |
| KL media frente a BF16 | 0,07850 | 0,00197 |
| Posiciones evaluadas | 16.184 (WikiText-2 test, Wikipedia coreana) | 16.184 (WikiText-2 test, Wikipedia coreana) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa, pero no se incluyen esos datos en el material proporcionado.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge).
- VRAM/RAM: los pesos empaquetados ocupan 17,154 GB (BFP8) y 13,756 GB (BFP4); se cargan en DRAM del dispositivo Tensix.
- GPU consumer: no aplica de forma nativa; el modelo esta pensado para Tensix, aunque los pesos safetensors pueden cargarse en transformers con dtype bfloat16 en GPU convencionales (requiere aproximadamente 30 GB en bf16 para los tensores no cuantizados).
- Despliegue: transformers (AutoModelForCausalLM), ttnn para ejecucion en Tensix, scripts pack_tensix.py y verify_grid.py.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8 | 14,77B | 1M | BFP8/BFP4 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | bf16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 | bf16, GPTQ, AWQ | Apache 2.0 | GPU/CPU |

La comparativa se limita al modelo base y a la variante estandar de Qwen2.5-14B-Instruct; no se dispone de datos de rendimiento de tareas para esta cuantizacion que permitan comparaciones numericas con otros modelos.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,07850, notablemente mayor que la de BFP8 (0,00197); puede degradar la calidad en tareas sensibles.
- El modelo esta etiquetado solo para ingles; el soporte multilingue no esta garantizado aunque la evaluacion KL incluya coreano.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct-1M; no se documentan mitigaciones especificas.
- Dependencia del ecosistema Tenstorrent: requiere tt-metal y ttnn; no es un artefacto plug-and-play para GPU convencionales sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el NOTICE del repositorio.
- El repositorio tiene pocas descargas (165) y cero likes, lo que limita la validacion comunitaria.
- No se documentan sesgos especificos de esta cuantizacion.
- El contexto de 1M tokens puede implicar un coste de memoria elevado en el dispositivo Tensix; no se detallan requisitos de memoria para esa ventana completa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Benchmarks: ./BENCHMARKS.md (en el repositorio de Hugging Face)
