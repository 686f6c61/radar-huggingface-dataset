# Xylolabs/INTELLECT-4-Strata

## Resumen

INTELLECT-4-Strata es una cuantizacion del modelo MoE PrimeIntellect/INTELLECT-4 (284B parametros totales) publicada por Xylolabs, optimizada para ejecutarse en cuatro chips Tenstorrent Blackhole, en concreto sobre un TT-QuietBox 2 (configuracion P300x2). El repositorio ocupa 116,9 GB y genera 21,8 tok/s en ese hardware, con una divergencia KL media de 0,259 respecto a los pesos originales y un Top-1 del 83,9 %.

El modelo resuelve el problema de desplegar un MoE de gran tamano fuera del ecosistema GPU convencional: la cuantizacion combina 2 y 3 bits calibrada sobre datos que no forman parte del conjunto de evaluacion, y se sirve mediante el paquete `tt-model` sobre la pila de Tenstorrent. Es relevante ahora porque permite inferencia local de un modelo de 284B en un nodo de cuatro chips con 179,2 W de consumo y 29,25 GiB por chip.

La ficha se centra en los datos publicados en la model card; no hay informacion sobre arquitectura interna del modelo base, idiomas soportados ni resultados de benchmarks estandar en el material disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun tags: moe, deepseek_v4); detalles internos no disponibles |
| Parametros totales | 284B (modelo base PrimeIntellect/INTELLECT-4) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (prompt y respuesta juntos, segun la model card) |
| Tipos de cuantizacion | mixta de 2 y 3 bits, calibrada (codes ajustados con 128 fragmentos de 2.048 tokens) |
| Idiomas soportados | no disponible (la evaluacion publicada se hizo sobre prosa en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible de forma explicita; distribuido como paquete `tt-model` y store de 116,9 GB |
| Tamano del repositorio | 116,9 GB |
| Paralelismo recomendado | TP4-EP4 (tensor paralelo 4, experto paralelo 4) |
| Modelo base | PrimeIntellect/INTELLECT-4 (relacion: quantized) |
| Hardware objetivo | 4 chips Tenstorrent Blackhole (TT-QuietBox 2 / P300x2) |

## Arquitectura y entrenamiento

INTELLECT-4-Strata no entrena un modelo nuevo: es una cuantizacion post-entrenamiento (relacion `quantized`) del MoE PrimeIntellect/INTELLECT-4 de 284B parametros. Los tags indican arquitectura MoE con referencias a `deepseek_v4`, pero la model card no detalla numero de capas, dimensiones, numero de expertos, datos de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica de esta version es el esquema de cuantizacion: pesos calibrados en 2 y 3 bits con codigos (codes) ajustados sobre 128 fragmentos de 2.048 tokens ajenos al conjunto de prueba, y un formato orientado a la pila Tensix de Tenstorrent (`mckp`, referenciado en el repositorio `tensix-bfp-gptq` de Xylolabs). La evaluacion de fidelidad se hizo en los propios chips, midiendo divergencia KL frente a los pesos originales en 180 posiciones con 272 a 496 tokens de contexto previo. El resultado es una perdida media de KL de 0,259 (rango del 95 %: 0,167 a 0,370) y una coincidencia Top-1 del 83,9 %.

## Capacidades

- Generacion de texto en modo texto unicamente (text only, segun la model card).
- Servido de un unico usuario simultaneo; no se documenta soporte multiusuario.
- Ventana efectiva de 4.096 tokens compartida entre prompt y respuesta.
- Ejecucion de un MoE de 284B en paralelo tensor 4 y paralelo experto 4 sobre cuatro chips Blackhole.
- Servicio mediante `tt-model serve` en el puerto 20000, con verificacion mediante `tt-model check`.
- MTP (multi-token prediction) desactivado en las mediciones publicadas.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Idiomas: no disponible; la medicion de rendimiento se realizo con prosa en ingles.

## Casos de uso

- Prototipado local de un MoE de 284B sin GPU: con un TT-QuietBox 2 (P300x2) y `tt-model` se puede levantar el modelo con un unico comando (`tt-model pull` y `tt-model serve`) y consumir 29,25 GiB por chip, lo que evita depender de nodos de GPU de gran memoria.
- Evaluacion de cuantizacion en produccion: la tabla de KL (WikiText 0,596, chat 0,046, held-out 0,134) permite decidir si la degradacion respecto al modelo original es aceptable antes de desplegar.
- Generacion de texto en ingles de un solo usuario: con 21,75 tok/s de generacion y 274 tok/s de procesado de prompt, es adecuado para asistentes interactivos de un usuario con prompts de hasta 512 tokens y respuestas de 128 tokens.
- Investigacion en hardware alternativo: sirve como banco de pruebas para medir coste energetico por token (8,24 J/token, 179,2 W) en chips Tenstorrent frente a GPU.
- Despliegue en entornos con restricciones de consumo: un nodo de 180 W por chip y 29,25 GiB por chip encaja en laboratorios o sedes con limites de potencia y espacio.
- Reproduccion de fidelidad de cuantizacion: los codigos calibrados y el metodo `tensix-bfp-gptq` permiten replicar el ajuste con 128 fragmentos de 2.048 tokens y verificar KL en 180 posiciones.
- Integracion en pipelines de inferencia experimentales basados en vLLM con backend Tenstorrent, segun el tag `vllm` del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de fidelidad respecto al modelo original y de rendimiento en hardware Tenstorrent:

| Metrica | Valor |
|---|---|
| KL, WikiText | 0,596 |
| KL, chat | 0,046 |
| KL, held-out | 0,134 |
| KL media (rango 95 %) | 0,259 (0,167 a 0,370) |
| Top-1 (coincidencia de token) | 83,9 % |
| Posiciones evaluadas | 180, con 272 a 496 tokens de contexto previo |

Rendimiento medido en TT-QuietBox 2 (180 W/chip), un usuario, MTP desactivado, boost de CPU host desactivado, prosa en ingles, tt-strata v0.1.8:

| Prompt | Respuesta | TTFT | Velocidad de prompt | Generacion | Potencia | J/token | Memoria por chip |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 128 | 1,87 s | 274,0 tok/s | 21,75 tok/s | 179,2 W | 8,24 | 29,25 GiB |

## Requisitos de hardware

- Hardware objetivo: 4 chips Tenstorrent Blackhole en configuracion TT-QuietBox 2 (P300x2), con TP4-EP4.
- Memoria: 29,25 GiB por chip medidos durante la generacion; el store de pesos ocupa 116,9 GB en disco.
- Potencia: 179,2 W medidos en la configuracion de prueba, con limite de 180 W por chip.
- No se documenta ejecucion en GPU comerciales (A100, H100, RTX 4090) ni en GPU de consumo; el formato y la pila de inferencia estan orientados a Tensix/Blackhole.
- Despliegue: `tt-model` (tt-model-manager) con el paquete `Xylolabs/INTELLECT-4-Strata-tt-model`; el tag del repositorio menciona `vllm`.
- Latencia y throughput: TTFT de 1,87 s para prompt de 512 y respuesta de 128; 274,0 tok/s de procesado de prompt; 21,75 tok/s de generacion; 8,24 J/token.
- No cabe en GPU de consumo: no hay soporte documentado para ese tipo de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/INTELLECT-4-Strata | 284B (MoE, cuantizado 2-3 bits) | 4.096 tokens | MIT | 4 chips Tenstorrent Blackhole (TT-QuietBox 2) | 21,75 tok/s; KL media 0,259; 83,9 % Top-1 |
| PrimeIntellect/INTELLECT-4 | 284B (MoE) | no disponible | no disponible | no disponible | no disponible |
| Xylolabs/INTELLECT-4-Strata-tt-model | 284B (MoE, cuantizado) | 4.096 tokens | no disponible | 4 chips Tenstorrent Blackhole | Paquete de despliegue de estas mismas pesas |

No se dispone de datos de otros modelos comparables en la misma categoria (MoE de gran tamano cuantizado para aceleradores no GPU) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no hay soporte de vision, audio ni multimodalidad.
- Un unico usuario simultaneo; no se documenta concurrencia ni batching multiusuario.
- Contexto limitado a 4.096 tokens compartidos entre prompt y respuesta, muy por debajo de los contextos habituales en modelos de este tamano.
- Idiomas no disponibles de forma declarada; la evaluacion de rendimiento se hizo con prosa en ingles, por lo que el comportamiento en castellano no esta verificado.
- Calidad degradada respecto al modelo original: KL media de 0,259 y un 16,1 % de discrepancias Top-1 remanentes frente a los pesos base.
- La cuantizacion es dependiente del hardware: no hay ruta documentada para GPU, lo que ata el despliegue a chips Tenstorrent Blackhole y a la pila `tt-model`.
- Las mediciones se realizaron con MTP desactivado y con el boost de CPU host desactivado; el rendimiento puede variar con otras configuraciones.
- Licencia MIT para los pesos, con atribucion en el fichero NOTICE; conviene revisar las condiciones de la licencia del modelo base PrimeIntellect/INTELLECT-4 antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser una cuantizacion agresiva de 2 y 3 bits, debe validarse en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-Strata
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Paquete de despliegue: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/intellect-4-strata/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md: https://huggingface.co/Xylolabs/INTELLECT-4-Strata/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/INTELLECT-4-Strata/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/INTELLECT-4-Strata/blob/main/NOTICE
