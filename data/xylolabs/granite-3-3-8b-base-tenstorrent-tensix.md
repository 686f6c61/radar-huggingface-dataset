# Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix

## Resumen

Granite 3.3 8B Base para Tenstorrent Tensix es una cuantizacion del modelo base ibm-granite/granite-3.3-8b-base de IBM, publicada por Xylolabs. El modelo original es un transformer decoder-only de 8.000 millones de parametros entrenado por IBM para generacion de texto y tareas de lenguaje en ingles. Esta variante no modifica la arquitectura: reempaqueta los pesos en formatos de bloque de coma flotante (block floating point, BFP) compatibles con el hardware Tensix de Tenstorrent, concretamente con las arquitecturas Wormhole y Blackhole.

La relevancia de esta publicacion es de infraestructura: permite ejecutar un modelo de 8B en aceleradores Tenstorrent en lugar de GPU convencionales, con dos niveles de cuantizacion (BFP4 y BFP8) que reducen el peso empaquetado a 4,886 GB y 8,871 GB respectivamente. El autor reporta divergencia KL frente al modelo en BF16 de 0,05429 para BFP4 y 0,00103 para BFP8, medida sobre 8.184 posiciones de texto en ingles y coreano.

El modelo es una base preentrenada sin plantilla de chat: continua texto, no conversa. Se distribuye bajo licencia Apache 2.0, la misma del modelo original de IBM, y el repositorio incluye scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) para validar el round-trip de los pesos en hardware Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base IBM Granite 3.3 8B), pesos reempaquetados en formatos block floating point para Tensix |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en (ingles declarado); la evaluacion KL incluye texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (`quant4.json`, `model.safetensors.index.json`); tambien existe variante GGUF Q4_K_M en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo ibm-granite/granite-3.3-8b-base de IBM: un transformer decoder-only de 8.000 millones de parametros. Esta publicacion no entrena ni afina el modelo; su aportacion es la conversion de los pesos a formatos de bloque de coma flotante (BFP4 y BFP8) que el hardware Tensix de Tenstorrent procesa de forma nativa mediante la libreria `ttnn` (tt-metal). En ambos formatos, las capas de atencion y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de tensores permanece en bf16.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF o DPO) no se recogen en la informacion proporcionada. La model card si documenta el proceso de evaluacion de la cuantizacion: divergencia KL media frente a BF16 calculada sobre 8.184 posiciones de texto en ingles y coreano, con 0,05429 para BFP4 y 0,00103 para BFP8. El repositorio incluye utilidades para empaquetar matrices en el formato Tensix y verificar la equivalencia numerica tras el round-trip al dispositivo.

## Capacidades

- Generacion de texto y continuacion de secuencias en ingles, heredadas del modelo base preentrenado.
- Modelo base sin plantilla de chat: no esta ajustado para dialogo ni sigue instrucciones de forma nativa.
- Razonamiento y conocimiento general en la medida en que el modelo base Granite 3.3 8B los posee.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `ttnn`, con layouts TILE y memoria DRAM.
- Compatibilidad con el ecosistema Transformers para inferencia en BF16 (carpetas cuantizadas cargables con `AutoModelForCausalLM`).
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada (el modelo base es solo texto).

## Casos de uso

- Evaluacion de hardware Tenstorrent: sirve para medir throughput y latencia reales de un modelo 8B en Wormhole o Blackhole antes de comprometerse con un despliegue en produccion sobre aceleradores Tensix.
- Investigacion en cuantizacion de bajo nivel: los formatos BFP4 y BFP8 con divergencia KL documentada permiten estudiar el impacto de la precision de bloque en la calidad de generacion frente a BF16.
- Generacion de texto por lotes en ingles: al ser un modelo base, encaja en tareas de continuacion, resumen extractivo o generacion de borradores donde no se requiere formato conversacional.
- Prototipado de pipelines de inferencia alternativos a GPU: el repositorio incluye scripts de empaquetado y verificacion que permiten validar la correccion numerica de los pesos en el dispositivo antes de desplegar.
- Benchmarking comparativo de formatos: la variante BFP8 (8,871 GB, KL 0,00103) y la BFP4 (4,886 GB, KL 0,05429) permiten elegir el punto de compromiso entre memoria y fidelidad segun la carga.
- Base para ajuste fino posterior: al conservar la estructura del modelo original y licencia Apache 2.0, puede servir como punto de partida para adaptaciones sobre el ecosistema Granite.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| Xylolabs BFP4 | 4,886 | 0,05429 |
| Xylolabs BFP8 | 8,871 | 0,00103 |
| Xylolabs Q4_K_M (llama.cpp) | 4,943 | 0,05298 |

La divergencia KL se calcula sobre 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 4,886 GB para BFP4 y 8,871 GB para BFP8 en pesos empaquetados; el modelo en BF16 completo requiere aproximadamente 16 GB.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole con la libreria tt-metal/ttnn; no esta pensado para GPU convencionales en su formato cuantizado nativo.
- Ejecucion en GPU: posible cargando las carpetas con Transformers en dtype bfloat16, aunque en ese caso no se aprovecha la cuantizacion BFP.
- Despliegue: `ttnn` para Tensix, Transformers para BF16, y variante GGUF Q4_K_M para llama.cpp en un repositorio separado.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Granite 3.3 8B Base Tensix (esta ficha) | 8B | no disponible | BFP4, BFP8, GGUF Q4_K_M | Apache 2.0 | Hugging Face, requiere Tensix para formato nativo |
| ibm-granite/granite-3.3-8b-base | 8B | no disponible | BF16 original | Apache 2.0 | Hugging Face, ampliamente soportado |
| Xylolabs granite-3.3-8b-base-GGUF | 8B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos; no se dispone de datos de benchmarks de tareas para contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no sigue instrucciones ni mantiene dialogos; su uso previsto es la continuacion de texto.
- Idiomas: declarado solo para ingles; el resto de idiomas no esta garantizado, aunque la evaluacion KL incluya coreano.
- Divergencia por cuantizacion: BFP4 presenta una KL de 0,05429, notablemente superior a la de BFP8 (0,00103); para tareas sensibles a la fidelidad conviene BFP8 o BF16.
- Dependencia de hardware: el formato nativo requiere aceleradores Tenstorrent Wormhole o Blackhole y la libreria ttnn; no es portable directamente a GPU sin recargar en BF16.
- Riesgo de alucinacion: inherente a los modelos de lenguaje base; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada; deben asumirse los del modelo original de IBM.
- Licencia Apache 2.0 permisiva para uso comercial, sujeta a los terminos del modelo base y al aviso NOTICE del repositorio.
- Contexto maximo: no disponible; conviene consultar la model card del modelo base antes de desplegar con secuencias largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio
