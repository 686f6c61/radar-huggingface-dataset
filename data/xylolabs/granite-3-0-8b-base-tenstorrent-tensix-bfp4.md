# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4

## Resumen

Granite 3.0 8B Base para Tenstorrent Tensix es una cuantizacion del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, publicada por Xylolabs y adaptada especificamente al hardware acelerador Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de pesos en formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix puede consumir directamente a traves de la libreria `ttnn`/`tt-metal`.

El modelo resuelve un problema de despliegue: ejecutar un transformer de 8.372 millones de parametros en aceleradores Tensix requiere pesos en formatos nativos como `bfloat4_b` (BFP4) o `bfloat8_b` (BFP8), no en safetensors bf16 convencionales. Xylolabs proporciona ambos formatos empaquetados junto con scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`), de modo que el usuario puede cargar las matrices directamente en DRAM del dispositivo.

La relevancia actual es doble: por un lado, permite evaluar el ecosistema de inferencia de Tenstorrent con un modelo de tamano medio y licencia Apache 2.0; por otro, la model card reporta metricas de divergencia (KL medio frente a BF16) para cada formato, lo que facilita decisiones de compromiso entre precision y huella de memoria. El contexto nativo del modelo base es de 4.096 tokens y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 3.0 8B Base) |
| Parametros totales | 8.372.162.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base declara 4.096 tokens) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) en atencion y MLP; resto en bf16/float32. Tambien existe variante GGUF Q4_K_M en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con tensores empaquetados para Tensix; indexado mediante `model.safetensors.index.json` y metadatos en `quant4.json` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `ibm-granite/granite-3.0-8b-base`, que es un transformer decoder-only denso de 8.372 millones de parametros. Xylolabs no reentrena ni ajusta el modelo: aplica una conversion a formatos de coma flotante por bloques (BFP) sobre las matrices de atencion y MLP, manteniendo el resto de tensores en bf16 o float32. La innovacion tecnica es el empaquetado especifico para Tensix: cada matriz se serializa con su formato declarado en `quant4.json` y se puede cargar en el dispositivo como tensor `ttnn` con layout `TILE_LAYOUT` y memoria DRAM.

La model card reporta la divergencia de cada formato respecto a la referencia BF16 medida sobre 8.184 posiciones de texto en ingles y coreano. El formato BFP8 alcanza un KL medio de 0,00090, practicamente indistinguible del original, mientras que BFP4 sube a 0,05162. La variante GGUF Q4_K_M, publicada en un repositorio aparte, presenta un KL de 0,04580, ligeramente mejor que BFP4 pese a ocupar un tamano similar (4,943 GB frente a 4,886 GB empaquetados). No se detalla en la informacion proporcionada el proceso de calibracion ni el dataset empleado mas alla de la mencion a texto en ingles y coreano.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Granite 3.0 8B.
- Continuacion de texto y tareas de modelado de lenguaje; al ser un modelo base no incluye plantilla de chat ni ajuste por instrucciones.
- Razonamiento y conocimiento general derivados del entrenamiento original de IBM, sin garantia de rendimiento tras la cuantizacion BFP4.
- Capacidad multilingue limitada: el campo `language` declara unicamente `en`, aunque la evaluacion KL incluye texto en coreano.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.
- No se documenta soporte de vision ni audio.
- Compatibilidad de despliegue con `transformers` (cargando la carpeta `bfp4` o `bfp8` con `dtype="bfloat16"`) y con el stack `ttnn`/`tt-metal` de Tenstorrent.

## Casos de uso

- Evaluacion de hardware Tenstorrent: cargar el modelo en Wormhole o Blackhole para medir throughput y latencia reales del stack `tt-metal` con un transformer de 8B, usando los scripts `pack_tensix.py` y `verify_grid.py` incluidos.
- Prototipado de inferencia de bajo consumo en aceleradores: el formato BFP8 ocupa 8,871 GB empaquetados y mantiene un KL de 0,00090, adecuado para validar pipelines de generacion de texto sin degradacion apreciable.
- Investigacion en cuantizacion: comparar BFP4, BFP8 y Q4_K_M sobre el mismo checkpoint base usando las metricas KL publicadas como referencia reproducible.
- Generacion de texto en ingles en entornos con memoria limitada: BFP4 reduce la huella a 4,886 GB, lo que permite desplegar el modelo en dispositivos con DRAM restringida a costa de un KL de 0,05162.
- Fine-tuning posterior sobre el checkpoint cuantizado o sobre el base: al conservar la licencia Apache 2.0 y el tokenizer original, se puede adaptar a dominios especificos y volver a empaquetar para Tensix.
- Benchmarking interno de alternativas de despliegue: comparar la variante Tensix contra la GGUF Q4_K_M en llama.cpp para decidir que backend usar en produccion segun latencia y precision.

## Benchmarks y rendimiento

La model card solo publica metricas de divergencia KL frente a BF16, no resultados en tareas estandar como MMLU, HumanEval o GSM8K.

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 4,886 | 0,05162 |
| Xylolabs BFP8 (`bfp8/`) | 8,871 | 0,00090 |
| Xylolabs Q4_K_M (llama.cpp) | 4,943 | 0,04580 |

Las metricas KL cubren 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 requiere unos 4,886 GB empaquetados; BFP8 unos 8,871 GB. A esto hay que sumar el resto de tensores en bf16/float32 y el overhead del runtime `ttnn`.
- GPU/acceleradores objetivo: exclusivamente Tenstorrent Wormhole y Blackhole segun la model card. No se declara soporte para A100, H100 ni RTX 4090 en el flujo Tensix.
- Cabe en consumer GPU: no esta disenado para GPU de consumo; la carga via `transformers` con `device_map="auto"` es posible pero no es el objetivo del repositorio.
- Opciones de despliegue: `transformers` (carpeta `bfp4` o `bfp8`), `ttnn`/`tt-metal` para Tensix, y llama.cpp mediante la variante GGUF Q4_K_M publicada en repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-base-Tenstorrent-Tensix-BFP4 | 8,37B | no disponible (base: 4.096) | safetensors BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 45 descargas |
| ibm-granite/granite-3.0-8b-base | 8,37B | 4.096 | safetensors bf16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs granite-3.0-8b-base-GGUF (Q4_K_M) | 8,37B | no disponible | GGUF para llama.cpp | Apache 2.0 | Hugging Face (repo separado) |

No se dispone de datos de rendimiento en tareas que permitan comparar cualitativamente con otros modelos de 8B; la comparativa se limita a formato, backend y licencia.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat ni ajuste por instrucciones: no responde a preguntas, solo continua texto.
- Idioma declarado exclusivamente ingles; el rendimiento en otros idiomas no esta garantizado pese a la evaluacion KL con texto en coreano.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05162 frente a BF16, notablemente superior a BFP8 (0,00090); puede degradar tareas sensibles a la precision numerica.
- El repositorio esta orientado a hardware Tenstorrent; cargarlo en GPU convencional mediante `transformers` no aprovecha el empaquetado BFP y puede no reproducir el comportamiento esperado.
- Riesgo de alucinacion inherente al modelo base de IBM; no se documenta mitigacion adicional.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` para conocer los cambios introducidos por Xylolabs.
- Solo 45 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy reducido.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Comparativa completa de formatos: BENCHMARKS.md dentro del repositorio del modelo
