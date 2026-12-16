# Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix-BFP8

## Resumen

Granite 3.3 8B Base para Tenstorrent Tensix es una cuantizacion del modelo base ibm-granite/granite-3.3-8b-base, desarrollada por Xylolabs, orientada especificamente al hardware acelerador de Tenstorrent (Wormhole y Blackhole). El modelo aplica cuantizacion de punto flotante por bloques (block floating point, BFP) con formatos bfloat8_b (BFP8) y bfloat4_b (BFP4) sobre las capas de atencion y MLP, manteniendo el resto en bf16, y almacena los pesos como tiles Tensix empaquetados para su carga directa mediante TT-NN.

El problema que resuelve es la ejecucion eficiente de un modelo de 8.000 millones de parametros en aceleradores Tensix de Tenstorrent, donde los formatos de cuantizacion nativos son BFP8 y BFP4 en lugar de los formatos habituales de GPU. La variante BFP8 ocupa 9,275 GB empaquetados con una divergencia media de KL de 0,00103 frente a BF16, mientras que la BFP4 ocupa 5,291 GB con una KL de 0,05429, ambas medidas sobre 8.184 posiciones de texto en ingles y coreano.

Es relevante porque ofrece una via de despliegue de Granite 3.3 8B en hardware no-GPU con pesos ya empaquetados en el formato nativo de Tensix, evitando la conversion manual y permitiendo ejecutar inferencia mediante el runtime tensix-runner. El modelo se publica bajo licencia Apache 2.0 y esta etiquetado como text-generation en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-3.3-8b-base); pesos almacenados como tiles Tensix empaquetados |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos del mismo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16) y BFP4 (bfloat4_b en atencion y MLP, resto bf16); tambien existe variante Q4_K_M en GGUF para llama.cpp en repo separado |
| Idiomas soportados | Ingles (etiqueta oficial); la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); safetensors en el repo; unpack a BF16 disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Granite 3.3 8B Base de IBM, un transformer denso de la familia Granite 3.3. Xylolabs no entrena el modelo desde cero: aplica un proceso de cuantizacion post-entrenamiento (GPTQ con block floating point, segun el repositorio tensix-bfp-gptq) sobre las capas de atencion y MLP, convirtiendo los pesos a bfloat8_b o bfloat4_b y dejando el resto en bf16. Los pesos resultantes se empaquetan como tiles Tensix para su carga directa en TT-NN.

La innovacion tecnica destacable es el uso de block floating point como formato de cuantizacion nativo de Tensix, con dos niveles de precision (BFP8 y BFP4) y una metrica de fidelidad explicita (divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO; esos datos corresponden a la model card de ibm-granite/granite-3.3-8b-base y no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation).
- Modelo base, no instruct: no incluye ajuste por instrucciones ni modo de razonamiento explicito.
- Inferencia sobre aceleradores Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Cuantizacion BFP8 y BFP4 con pesos empaquetados en tiles Tensix; opcion de desempaquetado a BF16 con tensix-bfp-gptq.
- Variante Q4_K_M en GGUF para llama.cpp disponible en repositorio separado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole: cargar la carpeta bfp8-packed o bfp4-packed con tensix-runner para ejecutar generacion de texto en hardware Tensix sin conversion manual de pesos, aprovechando que los tiles ya estan en el formato nativo.
- Evaluacion de fidelidad de cuantizacion: usar las dos variantes (BFP8 con KL 0,00103 y BFP4 con KL 0,05429) para medir el impacto de la precision en tareas de generacion sobre un mismo modelo base y elegir el compromiso tamano/calidad adecuado.
- Investigacion en block floating point: emplear los pesos empaquetados y el repositorio tensix-bfp-gptq para estudiar tecnicas de cuantizacion GPTQ con formatos bfloat8_b y bfloat4_b en arquitecturas no-GPU.
- Prototipado de pipelines de inferencia en TT-NN: integrar el modelo en aplicaciones de generacion de texto que corran sobre TT-QuietBox 2 (Blackhole) o placas Wormhole, usando tensix-runner como runtime.
- Generacion de texto en ingles como modelo base: punto de partida para fine-tuning posterior o para tareas de continuacion de texto, dado que es un modelo base y no instruct.
- Comparativa de backends: ejecutar el mismo modelo base en Tensix (BFP8/BFP4) y en llama.cpp (Q4_K_M, 4,943 GB, KL 0,05298) para comparar rendimiento y calidad entre plataformas.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 5,291 | 0,05429 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 9,275 | 0,00103 |
| Xylolabs Q4_K_M (llama.cpp) | GGUF Q4_K_M | 4,943 | 0,05298 |

La metrica KL cubre 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que ninguna carpeta del repo tiene resultado principal en Blackhole (TT-QuietBox 2) todavia; los datos se remiten a BENCHMARKS.md.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (TT-QuietBox 2). No es un modelo pensado para GPU convencional en su formato empaquetado Tensix.
- VRAM estimada: no aplica en el sentido habitual; el consumo de memoria en Tensix depende de la variante: 5,291 GB empaquetados para BFP4 y 9,275 GB para BFP8 (mas overhead de runtime y buffers de activaciones no cuantificados en la informacion).
- GPU recomendadas: no disponible; el despliegue documentado es en hardware Tensix, no en GPU.
- Cabe en GPU consumer: no disponible para el formato Tensix; la variante Q4_K_M GGUF (4,943 GB) en repositorio separado podria ejecutarse con llama.cpp en GPU consumer, aunque no se documenta en la informacion proporcionada.
- Opciones de despliegue: tensix-runner (version e4361257 o superior) para los tiles empaquetados; tensix-bfp-gptq para desempaquetar a BF16; llama.cpp para la variante GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Granite 3.3 8B Base Tensix BFP8 | 8B (base Granite 3.3) | No disponible | Tiles Tensix BFP8, 9,275 GB | Apache 2.0 | Hugging Face (46 descargas) |
| Xylolabs Granite 3.3 8B Base Tensix BFP4 | 8B (base Granite 3.3) | No disponible | Tiles Tensix BFP4, 5,291 GB | Apache 2.0 | Hugging Face |
| Xylolabs Granite 3.3 8B Base GGUF Q4_K_M | 8B (base Granite 3.3) | No disponible | GGUF Q4_K_M, 4,943 GB | Apache 2.0 | Hugging Face (repo separado) |
| ibm-granite/granite-3.3-8b-base | 8B | No disponible en la informacion | Safetensors BF16 | Apache 2.0 | Hugging Face (modelo base oficial) |

No se dispone de datos de benchmarks comparativos entre estas variantes mas alla de la divergencia KL frente a BF16 indicada en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo base, no instruct: no esta ajustado para seguir instrucciones ni para conversacion; requiere prompting de continuacion o fine-tuning.
- Idioma: etiquetado oficialmente solo en ingles; la evaluacion KL incluye coreano, pero no se garantiza calidad multilingue en generacion.
- Dependencia de hardware especifico: los pesos empaquetados solo son utiles en aceleradores Tenstorrent Wormhole y Blackhole con tensix-runner e4361257 o superior; no se pueden cargar directamente en GPU sin desempaquetar a BF16.
- Sin resultados en Blackhole: la model card indica que ninguna carpeta tiene resultado principal en Blackhole (TT-QuietBox 2) todavia.
- Riesgo de alucinacion: inherente a un modelo base de 8B; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Los cambios respecto al modelo base se documentan en el archivo NOTICE del repositorio.
- El recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos ni el consumo de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
