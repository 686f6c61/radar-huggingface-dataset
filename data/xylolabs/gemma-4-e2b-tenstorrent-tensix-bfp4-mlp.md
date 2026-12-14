# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Gemma 4 E2B es un modelo multimodal de Google (familia Gemma 4, descrita en el informe tecnico arXiv:2607.02770) que Xylolabs ha cuantizado y empaquetado especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Este repositorio no contiene los pesos originales en formato estandar, sino los pesos del modelo base convertidos a formatos de coma flotante en bloque (BFP4 y BFP8) y almacenados como tiles Tensix, listos para cargarse con el runtime `tensix-runner`.

El interes de esta publicacion es practico: permite ejecutar un modelo de la familia Gemma 4 sobre hardware de inferencia de Tenstorrent en lugar de GPU convencionales, con dos compromisos distintos de precision y rendimiento. La variante BFP4 cuantiza las capas MLP a `bfloat4_b` y la atencion a `bfloat8_b`, mientras que BFP8 mantiene atencion y MLP en `bfloat8_b`; el resto de pesos permanece en bf16.

El modelo base es multimodal (pipeline `any-to-any`), aunque en esta version para Tensix solo se ha validado la ruta de texto: la torre de vision todavia no se ejecuta en el dispositivo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4); pesos empaquetados como tiles Tensix |
| Parametros totales | no disponible (el recuento del hub esta sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido decodificaciones a profundidad 4096, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atencion `bfloat8_b`, resto bf16. BFP8: atencion y MLP `bfloat8_b`, resto bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); conversion a bf16 para Transformers mediante `tensix_bfp.packed`; safetensors como tag del repo |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google, documentada en el informe tecnico Gemma 4 (arXiv:2607.02770). Esta publicacion no describe la arquitectura interna del modelo original ni su proceso de entrenamiento: no se detallan el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifica si el modelo base emplea mezcla de expertos, atencion lineal u otras innovaciones.

Lo que si documenta el autor es el proceso de cuantizacion. Los pesos se convierten a formatos de coma flotante en bloque propios de Tensix (BFP4 y BFP8) mediante el proyecto `tensix-bfp-gptq` y se almacenan como tiles nativos de TT-NN. La calidad de la cuantizacion se mide con divergencia KL frente al checkpoint bf16 sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,03708 de KL medio para BFP4 y 0,00151 para BFP8, con un limite de referencia de 1,5 veces el Q4_K_M. En el dispositivo, 32 tokens con decodificacion greedy coinciden con Transformers sobre los mismos pesos, y las capas 0, 17 y 34 presentan un PCC de al menos 0,99996.

## Capacidades

- Generacion de texto en el dispositivo Tensix, con prompts de solo texto.
- Razonamiento y respuesta conversacional heredados del modelo base Gemma 4 E2B.
- Capacidad multimodal declarada en el pipeline (`any-to-any`), pero la torre de vision no se ejecuta aun en Tensix.
- Dos perfiles de precision intercambiables (BFP4 y BFP8) segun el equilibrio deseado entre calidad y velocidad.
- Conversion de los pesos empaquetados a un checkpoint bf16 para su uso con Transformers.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: desplegar un modelo Gemma 4 sobre Wormhole o Blackhole sin GPU, usando `tensix-runner` para cargar los tiles empaquetados y responder consultas de texto.
- Evaluacion de hardware Tensix: comparar el rendimiento real de BFP4 frente a BFP8 en un mismo chip (prefill, latencia de primer token, decodificacion) antes de comprometerse con una configuracion de produccion.
- Servicio de chat de baja potencia: con 48,6 W de consumo en decodificacion para BFP4 en un chip Blackhole, resulta adecuado para despliegues donde el presupuesto energetico es la restriccion principal.
- Prototipado de pipelines de cuantizacion: usar los pesos empaquetados y las herramientas de `tensix-bfp-gptq` para validar flujos de cuantizacion BFP sobre otros modelos de la familia Gemma.
- Investigacion sobre cuantizacion en coma flotante en bloque: los datos de KL medio frente a bf16 permiten estudiar el impacto de BFP4 y BFP8 en la calidad de salida con una referencia reproducible.
- Generacion de texto en ingles y coreano: la evaluacion de calidad cubre ambos idiomas, por lo que es una opcion razonable para cargas de trabajo en esas lenguas sobre hardware Tensix.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole (placa p300c, batch 1, decodificacion sin MTP, clocks de stock, media de 3 ejecuciones con `tensix-runner` sobre TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 `bfp4-packed/` | 8.024 | 63,8 | 45,1 | 43,9 | 48,6 |
| BFP8 `bfp8-packed/` | 7.747 | 66,1 | 42,4 | 41,4 | 54,0 |

Calidad de cuantizacion (KL medio frente a bf16 sobre 8.176 posiciones):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto bf16 | 8,585 | 0,03708 |
| BFP8 `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto bf16 | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole (probado en un chip Blackhole de una placa p300c).
- VRAM: no aplica; el modelo se ejecuta en la memoria del dispositivo Tensix, no en GPU.
- Tamano en disco: 8,585 GB para la carpeta BFP4 y 9,364 GB para la BFP8 (tamanos de carpeta empaquetada).
- GPU recomendadas: no disponible; este repositorio no esta pensado para GPU. La conversion a bf16 permite usar Transformers, pero el autor no detalla requisitos de GPU para esa ruta.
- Opciones de despliegue: `tensix-runner` (version `e4361257` o posterior) para ejecucion en Tensix; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a bf16 y usar con Transformers.
- Latencia y throughput: primer token en 63,8 ms (BFP4) y 66,1 ms (BFP8) con prompt de 512 tokens; decodificacion de 45,1 y 42,4 tok/s respectivamente a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E2B Tensix BFP4 (este) | no disponible | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| Xylolabs gemma-4-E2B Tensix BFP8 (misma familia) | no disponible | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| google/gemma-4-E2B (modelo base) | no disponible | no disponible | Pesos originales (bf16) | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes o con otras tecnicas de cuantizacion (por ejemplo, Q4_K_M) no esta disponible en la informacion proporcionada; el autor solo la menciona como referencia del limite de KL admisible.

## Limitaciones y advertencias

- Solo se ha validado la ruta de texto: la torre de vision no se ejecuta en el dispositivo Tensix.
- Los pesos estan empaquetados como tiles Tensix y no se cargan directamente con Transformers; requieren `tensix-runner` o un desempaquetado previo a bf16.
- La cuantizacion BFP4 introduce una divergencia de KL media de 0,03708 frente a bf16, considerablemente mayor que la de BFP8 (0,00151); en aplicaciones sensibles a la precision conviene evaluar BFP8.
- La evaluacion de calidad cubre solo ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se declara la longitud de contexto maxima soportada ni los idiomas oficiales del modelo.
- El recuento de parametros del hub esta sin verificar y no debe usarse para estimar requisitos de memoria.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base Gemma 4 E2B.
- Licencia Apache 2.0, que permite uso comercial; deben conservarse el aviso de licencia y el fichero `NOTICE` con los cambios realizados.
- Dependencia de una version concreta del runtime (`tensix-runner` `e4361257` o posterior) y de TT-NN 0.83.0 para reproducir los numeros publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
