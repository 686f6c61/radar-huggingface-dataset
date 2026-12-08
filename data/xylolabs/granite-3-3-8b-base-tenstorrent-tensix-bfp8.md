# Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix-BFP8

## Resumen

Granite 3.3 8B Base para Tenstorrent Tensix es una cuantizacion del modelo base `ibm-granite/granite-3.3-8b-base` de IBM, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el formato de coma flotante por bloques (block floating point) nativo de Tensix. El modelo conserva la arquitectura y los pesos originales de Granite 3.3 8B, pero reorganiza las matrices de atencion y MLP en formatos `bfloat8_b` y `bfloat4_b` que el hardware Tensix puede consumir directamente a traves de `ttnn` y `tt-metal`.

La relevancia de esta publicacion es practica: permite desplegar un modelo denso de 8.372 millones de parametros en hardware no-GPU con perdida de calidad medida y documentada. El autor reporta una divergencia KL media frente a BF16 de 0,00103 para la variante BFP8 y de 0,05429 para BFP4, calculada sobre 8.184 posiciones de texto en ingles y coreano. El repositorio empaqueta ambas variantes (BFP4 y BFP8) junto con scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y conserva el tokenizer y la configuracion de EOS del modelo original.

Se trata de un modelo base sin plantilla de chat: no esta alineado para instrucciones ni dialogo, sino que continua texto. La licencia es Apache 2.0, heredada del modelo de IBM, lo que facilita su uso comercial. El repositorio ocupa 32,7 GB e incluye pesos en `safetensors` con metadatos de cuantizacion en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Granite 3.3 8B Base) |
| Parametros totales | 8.372.162.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`), BFP4 (`bfloat4_b`); resto de tensores en bf16 |
| Idiomas soportados | en (ingles); el calculo de KL incluye texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `quant4.json` y `model.safetensors.index.json` para mapeo de shards) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del transformer denso Granite 3.3 8B Base de IBM. Xylolabs no ha reentrenado el modelo: aplica un esquema de cuantizacion por bloques (block floating point, BFP) sobre las matrices de atencion y MLP, dejando el resto de tensores en bf16. La cuantizacion se materializa en dos variantes: BFP8, que usa `bfloat8_b` con un exponente compartido por bloque, y BFP4, que usa `bfloat4_b` con menor precision. Los metadatos de que capa usa que formato se almacenan en `quant4.json`, y el mapeo de shards en `model.safetensors.index.json`.

El flujo de despliegue en Tensix consiste en transponer y empaquetar cada matriz con `ttnn.as_tensor` en `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`, verificando la ida y vuelta (`round-trip`) contra el tensor original en PyTorch. El autor incluye una comprobacion de igualdad exacta (`torch.equal`) tras la conversion, lo que indica que el empaquetado BFP es reversible bit a bit en el caso de prueba. No se documentan en la informacion disponible datos sobre el dataset de entrenamiento original de Granite 3.3 8B, el numero de tokens, ni si hubo RLHF o DPO; esos detalles corresponden a la model card de IBM, no a esta ficha.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados de Granite 3.3 8B Base.
- Generacion de codigo y matematicas, en la medida en que el modelo base las soporte.
- Capacidades multilingues limitadas: la model card declara solo `en`, aunque el calculo de KL incluye coreano.
- No incluye tool calling ni function calling especifico (es un modelo base, no instruct).
- No incluye modo de razonamiento explicito ni etiquetas think.
- No soporta vision ni audio.
- No soporta agentes multi-paso de forma nativa; requeriria scaffolding externo.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole o Blackhole: el modelo esta empaquetado para `ttnn` y `tt-metal`, por lo que se puede ejecutar en hardware Tensix sin GPU, usando la variante BFP8 para maxima fidelidad o BFP4 para reducir huella.
- Prototipado de inferencia de bajo coste energetico: al ejecutarse en aceleradores no-GPU con cuantizacion BFP, encaja en entornos donde el consumo y la disponibilidad de GPU son limitados.
- Continuacion de texto y generacion de documentos en ingles: al ser un modelo base, se usa para autocompletar, redactar borradores o generar corpus sinteticos en ingles.
- Evaluacion de calidad de cuantizacion: la divergencia KL documentada (0,00103 en BFP8, 0,05429 en BFP4) permite comparar el impacto de la precision en tareas downstream antes de comprometerse con un formato.
- Fine-tuning ligero sobre la variante BFP8: al conservar el tokenizer y la configuracion de EOS originales, se puede adaptar a dominios concretos y luego reempaquetar para Tensix.
- Benchmarking de hardware Tensix: sirve como carga de referencia de 8B parametros para medir throughput y latencia de `ttnn` en Wormhole y Blackhole.
- Investigacion en formatos block floating point: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y validar la reversion bit a bit.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no resultados de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | `bfloat4_b` en atencion y MLP; resto bf16 | 4,886 | 0,05429 |
| Xylolabs BFP8 | `bfloat8_b` en atencion y MLP; resto bf16 | 8,871 | 0,00103 |
| Xylolabs Q4_K_M (llama.cpp, repo separado) | GGUF Q4_K_M | 4,943 | 0,05298 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta pensado para memoria DRAM de aceleradores Tensix. Como referencia, el repo completo ocupa 32,7 GB y la variante BFP8 empaquetada 8,871 GB, mientras que BFP4 ocupa 4,886 GB.
- GPU recomendadas: no hay recomendacion de GPU en la model card; el destino es Tenstorrent Wormhole y Blackhole.
- Cabe en GPU de consumo: la variante BFP8 (8,871 GB) podria cargarse en GPUs con 12 GB o mas si se usa el codigo de transformers con `dtype="bfloat16"`, pero el empaquetado BFP esta pensado para Tensix, no para GPUs.
- Opciones de despliegue: `ttnn` / `tt-metal` sobre Tensix; `transformers` con `AutoModelForCausalLM` para la variante BFP8 en modo bf16; existe una version GGUF Q4_K_M en repositorio separado para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Granite 3.3 8B Base Tensix (este) | 8,37B | no disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-base | 8,37B | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Xylolabs Granite 3.3 8B Base GGUF | 8,37B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | 8,03B | 128K | multiples | Llama 3.1 Community | Hugging Face |

La comparativa con Llama 3.1 8B se ofrece solo como referencia de categoria (modelo denso de ~8B); no se dispone de resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones ni mantiene dialogos; no tiene plantilla de chat.
- Idioma declarado solo `en`; el rendimiento en otros idiomas no esta garantizado pese a que el calculo de KL incluya coreano.
- La variante BFP4 presenta una KL media de 0,05429, unas 50 veces superior a la de BFP8 (0,00103); puede degradar tareas sensibles a la precision.
- Riesgo de alucinacion propio de un modelo base de 8B sin RLHF; no apto para produccion sin validacion.
- Dependencia de hardware Tenstorrent: el empaquetado BFP esta disenado para Wormhole y Blackhole; en GPU requiere usar la ruta bf16.
- Sesgos: no se documentan en la informacion disponible; se heredan los del modelo base de IBM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y el archivo `NOTICE` con los cambios.
- El repositorio incluye dos variantes en un mismo repo desde 2026-11-27; versiones anteriores estaban separadas en `...-BFP4` y `...-BFP8`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Version GGUF: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
