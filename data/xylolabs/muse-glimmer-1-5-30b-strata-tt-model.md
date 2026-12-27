# Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model

## Resumen

Muse-Glimmer-1.5-30B-Strata-tt-model es un paquete de pesos y scripts de despliegue publicado por Xylolabs para ejecutar el modelo base meta-models/Muse-Glimmer-1.5-30B (30 000 millones de parametros, 52 capas) sobre aceleradores Tenstorrent Blackhole P300x2. No se trata de un modelo entrenado desde cero, sino de un bundle de inferencia empaquetado para la pila `tt-model` de Tenstorrent mediante la herramienta tt-strata, con soporte de vLLM como servidor.

El valor del artefacto esta en la integracion con hardware especifico: los pesos se empaquetan en el primer arranque en un almacen de unos 22 GB y ocupan 6,1 GiB por chip en una configuracion de cuatro chips con paralelismo tensorial TP4 y paralelismo de expertos EP4. El rendimiento medido es de 16,3 tokens por segundo en decodificacion con 11,7 julios por token, sobre un TT-QuietBox 2.

Es relevante ahora porque demuestra un camino reproducible para servir modelos de 30B en hardware alternativo a GPU, con cifras de eficiencia energetica publicadas y una licencia permisiva Apache-2.0. El caso de uso es acotado: solo texto, un unico usuario concurrente y una ventana de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (modelo base Muse-Glimmer-1.5-30B); configuracion de despliegue TP4+EP4 sobre 4 chips Blackhole |
| Parametros totales | 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (empaquetado propio en formato de almacen tt-model; el bundle se describe como empaquetado a partir de los pesos originales) |
| Idiomas soportados | no disponible (la model card indica solo texto; la evaluacion se hizo con prosa en ingles) |
| Licencia | Apache-2.0 (scripts y configuracion del bundle); pesos sujetos a Apache-2.0 y a la politica de uso de Meta |
| Formato de pesos | Almacen tt-model (store de unos 22 GB generado en el primer arranque); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un transformer de 30B parametros y 52 capas desarrollado por meta-models. La model card del bundle no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO, por lo que esos datos no estan disponibles en la informacion proporcionada.

La aportacion tecnica de esta publicacion es el sistema de empaquetado y ejecucion: Xylolabs utiliza tt-strata (v0.1.5 en la revision del 27 de diciembre) sobre tt-model de Tenstorrent, con un perfil `p300x2` que reparte el modelo en cuatro chips mediante TP4 y EP4. El primer arranque compila los kernels para cada longitud de prompt antes de que el servidor escuche peticiones; los arranques posteriores tardan unos 3 minutos. La decodificacion reproduce un paso grabado (traced), lo que explica el throughput estable de 16,3 tok/s. La revision del 27 de diciembre corrige la generacion para que termine donde el modelo la termina y devuelve las llamadas a herramientas y el razonamiento en campos separados.

## Capacidades

- Generacion de texto en modo conversacional de un solo turno o multi-turno dentro de 4096 tokens.
- Soporte de llamadas a herramientas y function calling: las tool calls se devuelven en su propio campo de la respuesta desde la version del 27 de diciembre.
- Razonamiento: el bundle separa el razonamiento en un campo dedicado, lo que sugiere soporte de modo de pensamiento en el modelo base.
- Capacidades de agentes limitadas por el limite de `max_num_seqs: 1` y de 4096 tokens de contexto.
- Solo texto: no hay vision, audio ni multimodalidad.
- Capacidades multilingues: no documentadas; las pruebas se realizaron con prosa en ingles.
- No hay datos publicados sobre matemeticas, codigo o evaluaciones de conocimiento.

## Casos de uso

- Servicio de generacion de texto en local con hardware Tenstorrent: despliegue mediante `tt-model serve` en una maquina con Blackhole P300x2, util para entornos donde no se quiere depender de GPU NVIDIA y se valora la eficiencia energetica (11,7 J/tok).
- Evaluacion de modelos de 30B en infraestructura alternativa: el bundle permite medir TTFT (2,53 s con prompt de 512 tokens) y throughput sin tener que portar el modelo manualmente.
- Asistente conversacional interno para un unico operador: con `max_num_seqs: 1` y 4096 tokens de contexto, encaja en herramientas de terminal o asistentes de documentacion de un solo usuario.
- Automatizacion de agentes sencillos: la devolucion de tool calls en campos separados permite conectar el modelo a una capa de orquestacion que ejecute funciones locales (lectura de ficheros, consultas a una API interna).
- Reproduccion de evaluaciones: al incluir BENCHMARKS.md y un perfil de rendimiento trazado, sirve para comparar configuraciones de TT-KMD, tt-model y perfiles de reparto TP/EP.
- Prototipado de flujos de razonamiento: el campo separado de razonamiento permite inspeccionar el proceso antes de la respuesta final, util para depurar prompts.
- Demostracion de eficiencia energetica en herramientas de monitorizacion: el paquete reporta 190,5 W en el perfil p300x2, preparado para comparativas de coste por token.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento de inferencia, no de calidad de modelo.

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill (pp) | Generacion (tg) | Potencia | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 2,53 s | 202,4 tok/s | 16,30 tok/s | 190,5 W | 11,69 | 4 chips TP4+EP4, traced (6,12 GiB/chip) |

Condiciones de medida: TT-QuietBox 2 con 180 W por chip, batch 1, CPU anfitrion Ryzen 9 9950X con boost desactivado (4,3 GHz), prompt de prosa en ingles y decodificacion por reproduccion de paso grabado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Blackhole P300x2 (dos p300c, anillo 1x4, 128 GB GDDR6), Linux x86_64 y TT-KMD >= 2.11.
- Memoria por chip: 6,1 GiB en el perfil TP4+EP4; almacen en disco de unos 22 GB generado en el primer arranque.
- No cabe en GPU de consumo: el artefacto esta empaquetado para accionadores Tenstorrent, no para CUDA.
- Despliegue: tt-model (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`) con backend vLLM y tt-strata v0.1.5.
- Latencia y throughput: TTFT de 2,53 s con 512 tokens de entrada; prefill de 202,4 tok/s; generacion de 16,30 tok/s; 190,5 W en total y 11,69 J/tok.
- Tiempos de arranque: la primera ejecucion compila kernels para todas las longitudes de prompt; los arranques siguientes rondan los 3 minutos.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible. A modo de referencia estructural, frente al modelo base meta-models/Muse-Glimmer-1.5-30B, este bundle no cambia el modelo sino el formato y el motor de ejecucion: mismo tamano (30B), misma arquitectura de 52 capas, contexto limitado a 4096 tokens y requisito de hardware Tenstorrent en lugar de GPU.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model | 30B | 4096 | Apache-2.0 | Bundle para tt-model en Blackhole P300x2 |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Apache-2.0 (con politica de uso de Meta) | Pesos originales del modelo base |
| Alternativas de 30B en GPU | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: no hay soporte multimodal.
- Un unico usuario concurrente (`max_num_seqs: 1`) y contexto maximo de 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Hardware muy especifico: requiere Blackhole P300x2, TT-KMD >= 2.11 y Linux x86_64; no hay ruta de despliegue en CUDA ni en GPU de consumo.
- El rendimiento publicado (16,30 tok/s) se obtuvo con decodificacion trazada y batch 1; en produccion con entradas variables puede diferir.
- Primera ejecucion costosa: compilacion de kernels para cada longitud de prompt y generacion de un almacen de unos 22 GB.
- El bundle no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay datos de MMLU, HumanEval ni similares.
- Idiomas soportados no disponibles; la evaluacion se hizo en ingles, por lo que el comportamiento en castellano no esta verificado.
- Licencia Apache-2.0 para scripts y configuracion, pero los pesos conservan la politica de uso de Meta, que anade restricciones mas alla de Apache-2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole y Tensix son marcas de Tenstorrent.
- Con 0 descargas y 1 like en el momento de la consulta, el artefacto es muy reciente y no tiene validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio tt-strata / tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Benchmarks del bundle: BENCHMARKS.md (en el propio repositorio de la model card)
- Licencia: LICENSE (en el repositorio de la model card)
- Politica de uso de Meta: USAGE_POLICY.md (en el repositorio de la model card)
