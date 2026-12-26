# Xylolabs/flint-Tensix-BFP4

## Resumen

`flint-Tensix-BFP4` es una version cuantizada del modelo base `RecursiveSI/flint` publicada por Xylolabs, pensada para ejecutarse sobre las unidades NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`/`tt-forge`. El autor no distribuye pesos en BF16 ni en formatos convencionales para GPU, sino un formato propio empaquetado por tiles, `bfp4-packed/`, en el que las capas de atencion, MLP y expertos enrutados/compartidos se almacenan en `bfloat4_b` (block floating point de 4 bits) mientras el resto de pesos permanece en BF16. El repositorio ocupa 23,3 GB.

Segun la model card, la cuantizacion se valida con una metrica de divergencia: KL media de 0,374 frente al modelo BF16 sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat), con un limite fijado en 1,5 veces la referencia Q4_K_M. La ficha de Hugging Face declara licencia Apache 2.0 heredada del modelo base.

Es relevante para desarrolladores que trabajan en despliegue de modelos sobre aceleradores no-GPU de Tenstorrent, porque ofrece pesos ya empaquetados y utilidades de desempaquetado para inspeccionar o reconvertir la rejilla a BF16 con Transformers, aun siendo un artefacto de nicho con muy poca adopcion publica (33 descargas, 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada; la model card menciona capas de atencion, MLP y "routed/shared experts", lo que indica un bloque MoE dentro del modelo base, pero no detalla el transformer ni el resto de la arquitectura |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block floating point de 4 bits) en atencion, MLP y expertos enrutados/compartidos; resto en BF16; pesos empaquetados por tiles para Tensix |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano, pero no implica una lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados por tiles (`bfp4-packed/`) para Tenstorrent Tensix; desempaquetables a rejilla BF16 safetensors para Transformers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base `RecursiveSI/flint` mas alla de la existencia de bloques con atencion, MLP y expertos enrutados y compartidos, lo que apunta a una mezcla de expertos (MoE) al menos en parte de las capas. No hay datos sobre numero de capas, dimensiones de atencion, cabezas, tipo de activacion, mecanismos de atencion lineal o decodificacion especulativa.

Tampoco se detalla el proceso de entrenamiento del modelo base: no hay numero de tokens, composicion del dataset, ni menciones a RLHF, DPO o SFT. Lo que si documenta el autor es el proceso de cuantizacion post-entrenamiento: las matrices de atencion, MLP y expertos se convierten a BFP4 por bloques, se empaquetan en tiles compatibles con Tensix y se validan con una medida de KL media frente a BF16. El empaquetado y la verificacion usan scripts incluidos en el repositorio de Xylolabs (`pack_tensix.py` y `verify_grid.py`), y el desempaquetado se hace con `python -m tensix_bfp.packed unpack`, lo que permite reconstruir una rejilla BF16 safetensors para su carga en Transformers 5.22.2 o superior.

## Capacidades

- Generacion de texto autoregresiva, con pipeline `text-generation` declarado en Hugging Face.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tt-metal`, `ttnn` y `tt-forge`.
- Desempaquetado a BF16 para entornos GPU o CPU con Transformers, util para verificacion o como paso intermedio.
- Capacidades de razonamiento, codigo, matematicas o multilingue: no documentadas explicitamente en la informacion disponible; solo se constata evaluacion en ingles y coreano.
- Soporte de tool calling, function calling, agentes o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado especificamente para Wormhole y Blackhole, de modo que un equipo con aceleradores Tensix puede cargar `bfp4-packed/` sin conversion previa y ejecutar generacion de texto con `ttnn` o `tt-forge`, aprovechando el formato BFP4 para reducir el espacio de pesos en memoria respecto a BF16.
- Evaluacion de precision de cuantizacion en BFP4: los scripts `pack_tensix.py`, `verify_grid.py` y el comando de desempaquetado permiten reproducir la verificacion de KL frente a BF16, util para equipos que estudian cuantizacion por bloques o comparan BFP4 con formatos como Q4_K_M.
- Desempaquetado a BF16 para pipelines con Transformers: tras ejecutar `hf download` y el comando de `unpack`, los pesos se pueden cargar en Transformers 5.22.2 o superior, lo que permite usar el modelo como referencia BF16 o evaluarlo en GPU antes de decidir un despliegue en NPU.
- Experimentos de investigacion sobre cuantizacion de modelos MoE: al convertir solo atencion, MLP y expertos a `bfloat4_b` y mantener el resto en BF16, el artefacto es un caso concreto para estudiar como afecta la precision por bloque a las capas mas sensibles.
- Integracion en un runner de agentes: el README sugiere entregar a un agente de programacion una instruccion para descargar y desempaquetar el modelo, lo que encaja en flujos de prototipado rapido sobre tensix-runner.
- Pruebas de compatibilidad de herramientas: util para validar versiones de `tt-metal`, `ttnn`, `tt-forge` y Transformers contra un checkpoint real, verificando que el empaquetado por tiles y el desempaquetado funcionan extremo a extremo.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| KL media frente a BF16 | 0,374 | Sobre 16.320 posiciones de ingles y coreano (WikiText-2 y Wikipedia en coreano, plano y con plantilla de chat) |
| Limite de aceptacion | 1,5 veces la referencia Q4_K_M | Criterio declarado por el autor |
| Tamano empaquetado | 23,330 GB | Carpeta `bfp4-packed/` |
| MMLU, HumanEval, GSM8K u otros | No disponibles | No se han publicado en la informacion proporcionada |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no determinable con precision a partir de la informacion (el tamano del repo es 23,3 GB en BFP4 empaquetado, y no se publican parametros totales). Como orientacion, cargar los pesos empaquetados requiere al menos ~23,3 GB de memoria en el dispositivo, mas buffers de activacion y KV; la version BF16 será mayor.
- GPU: no aplica al formato nativo; la ejecucion esta orientada a NPUs Tenstorrent Wormhole y Blackhole.
- Consumer GPU: no hay datos publicados sobre ejecucion en GPUs de consumo; el camino documentado hacia GPU es desempaquetar a BF16 safetensors y cargar en Transformers, sin cifras de VRAM confirmadas.
- Despliegue: NPUs Tenstorrent con `tt-metal`, `ttnn` y `tt-forge`, y el runner `XylolabsInc/tensix-runner`; en el lado estandar, Transformers 5.22.2 o superior tras desempaquetar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo modelo base cuantizado por otros autores, o modelos BFP4 para Tensix). La model card menciona un unico rival de referencia, Q4_K_M, pero solo como umbral de aceptacion de KL, no con cifras concretas de comparacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-Tensix-BFP4 | No disponible | No disponible | KL media 0,374 vs BF16 | Apache 2.0 | Hugging Face (33 descargas) |
| RecursiveSI/flint (BF16) | No disponible | No disponible | Referencia | Apache 2.0 (segun model card) | Hugging Face |
| Q4_K_M (referencia) | No disponible | No disponible | Usado como limite 1,5x KL | No disponible | No disponible |

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos, idiomas oficiales, alucinacion ni comportamiento fuera de la evaluacion KL en ingles y coreano.
- La cuantizacion BFP4 introduce una divergencia medida de 0,374 de KL media frente a BF16; para aplicaciones sensibles a la precision conviene validar con datos propios antes de produccion.
- El formato nativo solo funciona en NPUs Tenstorrent Tensix; en GPU o CPU hay que desempaquetar a BF16, con el aumento de memoria que ello implica.
- Requiere Transformers 5.22.2 o superior para el quickstart; versiones anteriores pueden no reconocer el formato.
- No hay informacion sobre tool calling, function calling, agentes ni modo de razonamiento; asumir esas capacidades no es seguro.
- El repositorio es un proyecto de comunidad independiente, no afiliado ni patrocinado por Tenstorrent; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; antes de uso comercial conviene revisar `NOTICE` y `LICENSE` del repositorio por si hay atribuciones o condiciones adicionales.
- Proyecto joven (creado en noviembre de 2026, con muy pocas descargas), sin comunidad amplia que documente incidencias.
- El README contiene un modelo distinto en el nombre del repo (`flint-Tenstorrent-Tensix` en lugar de `flint-Tensix-BFP4`); conviene verificar las rutas antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/flint-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio de Hugging Face
