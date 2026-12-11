# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo de texto nvidia/Cosmos3-Nano, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) orientado a generacion de texto, y esta version elimina las torres de generacion, el codificador de vision, el VAE de video y el tokenizador de audio del modelo original, conservando unicamente el componente de texto.

La relevancia de esta ficha radica en que se trata de una cuantizacion de bloque en punto flotante (block floating point, BFP) disenada especificamente para el hardware de Tenstorrent, no para GPUs convencionales. Xylolabs publica dos formatos: BFP4 (bfloat4_b en atencion y MLP) y BFP8 (bfloat8_b en atencion y MLP), con el resto de pesos en bf16. El repositorio incluye variantes empaquetadas como tiles de Tensix, listas para cargarse con el runner propio de Xylolabs.

El modelo se publica bajo licencia OpenMDW-1.1 y esta pensado para desarrolladores que despliegan inferencia de texto en hardware Tenstorrent, no en GPUs NVIDIA o AMD convencionales. La model card reporta una divergencia KL media frente a BF16 de 0,03028 para BFP4 y 0,00078 para BFP8, medida sobre 16.272 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (componente de texto del modelo base Cosmos3-Nano); no se detalla en la informacion disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); variantes empaquetadas como tiles de Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (variantes empaquetadas en tiles de Tensix) |

## Arquitectura y entrenamiento

El modelo base nvidia/Cosmos3-Nano es un transformer del que esta ficha solo conserva el componente de texto; la model card indica explicitamente que se excluyen la torre de generacion, el codificador de vision, el VAE de video y el tokenizador de audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta version es la cuantizacion en bloque de punto flotante (BFP) aplicada a las matrices de atencion y MLP, con el resto de pesos en bf16. Se ofrecen dos niveles: BFP4, que reduce el peso empaquetado a 6,397 GB (6,409 GB en formato tile) con una KL media de 0,03028 frente a BF16, y BFP8, de 9,870 GB (9,881 GB empaquetado) con una KL media de 0,00078. Las variantes empaquetadas almacenan los mismos valores que las desempacadas, salvo el signo del cero (-0.0 se carga como +0.0), por lo que las cifras de precision son identicas. La evaluacion KL se realizo sobre 16.272 posiciones de WikiText-2 (test) y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generacion de texto en el componente de texto del modelo base.
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizador.
- Ejecucion en hardware Tenstorrent Tensix mediante tt-metal, ttnn y tt-forge.
- Cuantizacion BFP4 y BFP8 con verificacion tensor a tensor frente a los ficheros publicados.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano, aunque no se detalla la lista completa de idiomas.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes ni modo de razonamiento, dado que esas torres fueron eliminadas del modelo base.

## Casos de uso

- Despliegue de generacion de texto en NPUs Tenstorrent: el modelo esta empaquetado como tiles de Tensix y se carga con tensix-runner, lo que permite ejecutar inferencia de texto en hardware Tenstorrent sin GPU convencional.
- Evaluacion de precision de cuantizacion: los ficheros `quant4.json`, `pack_tensix.py` y `verify_grid.py` permiten comparar tensor a tensor los pesos empaquetados frente a los publicados, util para validar pipelines de cuantizacion BFP.
- Investigacion sobre block floating point: las dos variantes (BFP4 y BFP8) con sus cifras KL permiten estudiar el compromiso entre tamano y fidelidad en NPUs.
- Integracion con tt-transformers: la model card documenta el uso con tt-metal v0.81.1 y `--use_hf_rope`, adecuado para experimentar con el stack de Tenstorrent.
- Pruebas de compatibilidad con tt-forge: el ejemplo con `pjrt-plugin-tt` y `torch_xla` permite validar el modelo en el compilador de grafos de Tenstorrent.
- Referencia para cuantizacion de modelos de ~8B en hardware no GPU: util como caso de estudio de cuantizacion BFP aplicada a un transformer de texto de 8,2 mil millones de parametros.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento reportado es la divergencia KL media frente a BF16:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| text-bfp4 | Atencion y MLP bfloat4_b, resto bf16 | 6,397 | 0,03028 |
| text-bfp4-packed | Igual, en tiles de Tensix | 6,409 | 0,03028 |
| text-bfp8 | Atencion y MLP bfloat8_b, resto bf16 | 9,870 | 0,00078 |
| text-bfp8-packed | Igual, en tiles de Tensix | 9,881 | 0,00078 |

La KL se midio sobre 16.272 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, no GPUs convencionales.
- VRAM estimada: no aplica en el sentido habitual; el modelo esta pensado para la memoria DRAM de los dispositivos Tensix. El tamano de pesos empaquetado es de 6,409 GB (BFP4) y 9,881 GB (BFP8).
- GPU recomendadas: no disponibles; el modelo no esta orientado a GPU. La model card muestra un ejemplo con `transformers` y `device_map="auto"` que presupone un dispositivo compatible, pero el destino real es Tensix.
- Cabe en consumer GPU: no disponible; el formato esta pensado para Tensix.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers, ttnn, tt-forge con `pjrt-plugin-tt==1.4.0`, y tensix-runner (commit 1cd8d64 o posterior) para las variantes empaquetadas.
- Latencia y throughput: no disponibles. La model card referencia un test de rendimiento con `simple_text_demo.py -k "performance and batch-1"` pero no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona un fichero `BENCHMARKS.md` con "rivals", pero su contenido no se incluye en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 | 8.190.735.360 | no disponible | openmdw-1.1 | Hugging Face (Xylolabs) |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | no disponible | Hugging Face (NVIDIA) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo conserva el componente de texto; no incluye vision, video ni audio, por lo que no puede usarse para tareas multimodales del modelo base.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03028 frente a BF16, notablemente superior a la de BFP8 (0,00078); para tareas sensibles a la fidelidad conviene evaluar BFP8.
- El modelo esta disenado para hardware Tenstorrent Tensix; su uso en GPUs u otros aceleradores no esta documentado y puede no funcionar.
- Requiere versiones concretas del stack: tt-metal v0.81.1, `--use_hf_rope`, `pjrt-plugin-tt==1.4.0` y tensix-runner 1cd8d64 o posterior para las variantes empaquetadas.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; la model card enlaza al fichero LICENSE del repositorio pero no se detallan sus terminos en la informacion disponible.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni lista completa de idiomas.
- La evaluacion KL se limita a ingles y coreano; el comportamiento en otros idiomas no esta validado.
- Las variantes empaquetadas cargan -0.0 como +0.0, una diferencia menor pero relevante en comparaciones bit a bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
