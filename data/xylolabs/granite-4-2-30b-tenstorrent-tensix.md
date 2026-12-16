# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` es una cuantizacion del modelo base `ibm-granite/granite-4.2-30b` de IBM, adaptada especificamente para aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y emplea una tecnica de cuantizacion en bloque de coma flotante (block-floating-point, BFP4 con formato `bfloat4_b`) aplicada a las capas de atencion y MLP, manteniendo el resto de pesos en bf16.

El modelo resuelve un problema de despliegue: ejecutar un LLM de 30.000 millones de parametros sobre hardware Tensix de bajo consumo y memoria limitada, reduciendo el peso empaquetado del repositorio a 17,658 GB. La cuantizacion se valida con una metrica de divergencia KL media de 0,09391 frente a la referencia BF16 sobre 16.216 posiciones de texto en ingles y coreano, dentro de un limite de 1,5 veces la referencia Q4_K_M.

Es relevante porque amplia el ecosistema de inferencia de Granite 4.2 a hardware no-GPU, con soporte declarado para 12 idiomas y licencia Apache 2.0, lo que facilita su uso comercial y su integracion en despliegues sobre TT-QuietBox 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `ibm-granite/granite-4.2-30b`; detalles especificos no disponibles en la informacion proporcionada) |
| Parametros totales | 30.000 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atencion y MLP; bf16 en el resto de capas |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles para Tensix (`bfp4-packed/`); desempaquetables a rejilla BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Granite 4.2 de 30.000 millones de parametros de IBM. Xylolabs aplica block-floating-point de 4 bits (`bfloat4_b`) a las matrices de atencion y de las capas MLP, dejando el resto de pesos en bf16. Los pesos se almacenan en formato tile-packed especifico para las NPU Tensix (Wormhole y Blackhole) dentro de la carpeta `bfp4-packed/`, y pueden convertirse de vuelta a una rejilla BF16 de safetensors para su uso en Transformers mediante la herramienta `tensix_bfp.packed unpack`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card solo documenta el proceso de cuantizacion. La validacion de la cuantizacion se realiza mediante divergencia KL media frente a BF16 (0,09391) sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Razonamiento y generacion de codigo heredados del modelo base Granite 4.2 (capacidades especificas no detalladas en la model card).
- Ejecucion sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el runtime `oTensix`, que sirve el modelo con el identificador `granite4.2:30b`.
- Compatibilidad con el ecosistema `tt-metal`, `ttnn` y `tt-forge` de Tenstorrent.
- Desempaquetado a BF16 para su uso en Transformers, lo que permite ejecutar el modelo en GPU o CPU como alternativa.
- Soporte de tool calling, function calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU de bajo consumo: el modelo esta empaquetado para ejecutarse en Wormhole y Blackhole, lo que permite desplegar un LLM de 30.000 millones de parametros en hardware Tensix con un peso de 17,658 GB, reduciendo el consumo energetico frente a soluciones basadas en GPU.
- Servicio local en TT-QuietBox 2: la model card indica que `oTensix` sirve el modelo como `granite4.2:30b` en Blackhole, lo que lo hace adecuado para estaciones de trabajo con esta plataforma.
- Aplicaciones multilingues en produccion: con soporte para 12 idiomas (incluido espanol), el modelo puede gestionar atencion al cliente, resumen y traduccion en entornos empresariales con requisitos de licencia permisiva (Apache 2.0).
- Prototipado e investigacion en cuantizacion: el repositorio incluye scripts `pack_tensix.py` y `verify_grid.py`, asi como la metrica KL frente a BF16, lo que permite reproducir y comparar el impacto de BFP4 en la calidad.
- Evaluacion de hardware alternativo a GPU: equipos que quieran validar cargas de trabajo LLM en NPU Tensix pueden usar este modelo como referencia frente a cuantizaciones Q4_K_M en GPU.
- Despliegue en entornos con restricciones de memoria: el empaquetado en BFP4 reduce el footprint a 17,658 GB, adecuado para nodos con memoria limitada.
- Uso como base para fine-tuning o adaptacion: al desempaquetar a BF16, el modelo puede cargarse en Transformers y servir de punto de partida en pipelines estandar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 (WikiText-2 test y Wikipedia en coreano, texto plano y plantilla de chat) |
| Limite de referencia | 1,5 veces la KL de Q4_K_M |
| Resultados en Blackhole (TT-QuietBox 2) | No disponibles; la model card indica que ningun folder del repo tiene resultado headline en Blackhole todavia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 17,658 GB de pesos empaquetados en BFP4; el modelo base en BF16 ocuparia aproximadamente 60 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole.
- Plataforma de referencia: TT-QuietBox 2 (Blackhole), donde `oTensix` sirve el modelo como `granite4.2:30b`.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; el modelo esta empaquetado para Tensix, aunque puede desempaquetarse a BF16 para Transformers.
- Opciones de despliegue: `oTensix` (runtime de Xylolabs para Blackhole); desempaquetado a BF16 para Transformers mediante `tensix_bfp.packed unpack`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` | 30.000 M | no disponible | BFP4 empaquetado para Tensix | Apache 2.0 | Cuantizacion para NPU Tenstorrent; KL 0,09391 frente a BF16 |
| `ibm-granite/granite-4.2-30b` (modelo base) | 30.000 M | no disponible | BF16 safetensors | Apache 2.0 | Referencia original de IBM en precision completa |
| Cuantizacion Q4_K_M del modelo base | 30.000 M | no disponible | GGUF | Apache 2.0 | Referencia de calidad usada en la evaluacion KL del repo |

No se dispone de datos de benchmarks comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,09391 frente a BF16; aunque queda por debajo del limite de 1,5 veces la referencia Q4_K_M, existe perdida de calidad respecto al modelo en precision completa.
- No hay resultados de rendimiento publicados en Blackhole (TT-QuietBox 2); la model card lo indica explicitamente.
- El modelo esta empaquetado en formato tile-packed especifico para Tensix; su uso en GPU o CPU requiere desempaquetar a BF16, lo que elimina la ventaja de memoria.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto ni detalles de entrenamiento del modelo base en la model card proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio para conocer los cambios introducidos respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
