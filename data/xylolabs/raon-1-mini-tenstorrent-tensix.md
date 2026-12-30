# Xylolabs/Raon-1-mini-Tenstorrent-Tensix

## Resumen

Raon-1-mini-Tenstorrent-Tensix es una cuantizacion de los pesos de KRAFTON/Raon-1-mini (commit `0e4f53b9`) preparada por Xylolabs para el acelerador Tensix de Tenstorrent. Los pesos se almacenan como mosaicos nativos de TT-NN, con matrices en formato de coma flotante por bloques (`bfloat4_b` y `bfloat8_b`) y routers, normalizaciones y embeddings en `bf16`. El repositorio ocupa 25,18 GB y se distribuye bajo licencia Apache 2.0.

El modelo es relevante porque ilustra una via distinta de cuantizacion encaminada al hardware: en lugar de empaquetar formatos estandar para GPU, se generan tiles que el stack TT-Metal/TT-NN consume directamente en silicio Tensix (Blackhole y Wormhole). La cuantizacion BFP4m se ha calibrado con GPTQ sobre 270.336 tokens de texto en ingles y coreano, lo que reduce la perdida de calidad medida frente al modelo original.

Conviene tener presente el estado de madurez: el proyecto es una iniciativa comunitaria independiente de Tenstorrent y, en el momento de publicar la ficha, solo tres capas han ejecutado en el simulador de Blackhole. No existe todavia un comando de ejecucion listo para produccion en la tarjeta del modelo; la ruta documentada pasa por desempaquetar a BF16 y cargar con `transformers` mediante `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la denominacion de "routed experts", "shared experts" y "routers" en la model card; detalles de cabezas, capas y dimension oculta no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (el modelo es MoE, pero no se indica cuantos expertos se activan por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (experto enrutados capa 4 a 20: gate y up), `bfloat8_b` (resto de expertos, atencion, MLP densa, shared experts y LM head), `bf16` (routers, normalizaciones y embeddings); espacio de bloque BFP, GPTQ para las matrices BFP4 |
| Idiomas soportados | Ingles y coreano evaluados en la cuantizacion; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles TT-NN empaquetados en `bfp4m-packed/`, con desempaquetado a BF16 mediante `tensix-bfp-gptq`; `safetensors` como tag del repositorio |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base KRAFTON/Raon-1-mini, solo la estructura de la cuantizacion. Por los nombres de los modulos afectados (expertos enrutados, expertos compartidos, routers, MLP densa y LM head) se puede afirmar que el modelo base es un transformer de tipo mezcla de expertos. Nada indica que Raon-1-mini cambie el grafo de atencion o el mecanismo de enrutamiento respecto al original: esta ficha solo documenta la transformacion de los pesos.

El proceso de cuantizacion es la parte con datos concretos. Las matrices BFP4 se redondearon con GPTQ usando 270.336 tokens de texto en ingles y coreano como conjunto de calibracion. Para evitar que los expertos raramente activados quedaran con estadisticas pobres, la entrada de cada experto se mezclo con las de 8.192 tokens aleatorios de su capa. El resultado reportado es una divergencia media de Kullback-Leibler de 0,0508 y un top-1 del 91,67% sobre 16.320 posiciones (4.096 tokens de WikiText-2, 4.096 de Wikipedia en coreano, en texto plano y en plantilla de chat). El redondeo directo al mas cercano con los mismos formatos empeora hasta 0,0779 de KL. La responsabilidad del trabajo recae en Xylolabs; no consta ningun entrenamiento posterior del modelo base, solo calibracion.

## Capacidades

- Generacion de texto autoregresiva, con plantilla de chat: la evaluacion incluye posiciones generadas en contexto de plantilla de chat tanto en ingles como en coreano.
- Razonamiento a traves de mezcla de expertos: el modelo base enruta tokens a expertos especializados, aunque la model card no detalla tareas.
- Soporte multilingue en ingles y coreano, con persistencia evaluada de la calidad tras la cuantizacion (KL 0,0104 en coreano con plantilla de chat frente a 0,0899 en ingles).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de vision, audio ni generacion de codigo especifica.

## Casos de uso

- Inferencia sobre hardware Tenstorrent: el repositorio existe para ejecutar Raon-1-mini en aceleradores Blackhole o Wormhole con el stack TT-Metal y TT-NN, aprovechando los tiles preformateados para evitar cuantizacion en el momento de carga. Es el unico caso de uso maduro, aunque hoy limitado al simulador de Blackhole para las tres primeras capas.
- Validacion de calidad de una cuantizacion para silicio: investigadores que comparen formatos BFP frente a int8 o FP8 pueden usar la ficha y `BENCHMARKS.md` como referencia de KL y top-1 con protocolos reproducibles.
- Prototipado y estudio en BF16: desempaquetando `bfp4m-packed` y cargando con `transformers` y `trust_remote_code=True`, el modelo sirve para evaluar el modelo base en entornos GPU o CPU antes de comprometerse con Tenstorrent.
- Aplicaciones en coreano de bajo coste energetico: la perdida de calidad mas baja en coreano (KL 0,0104 en chat) sugiere que el modelo puede destinarse a generacion de texto en coreano sobre aceleradores Tenstorrent, aunque las cifras de rendimiento en silicio aun no estan publicadas.
- Generacion de texto en ingles con fines de experimentacion: las cifras de KL de 0,0899 a 0,0919 y top-1 en torno al 88-89% acotan el error esperado antes de usar el modelo en una demo.
- Investigacion sobre cuantizacion con GPTQ para redes MoE: la metodologia de mezclar estadisticas de 8.192 tokens aleatorios por capa es replicable por grupos que necesiten cuantizar expertos poco visitados en modelos MoE propios.

## Benchmarks y rendimiento

No hay datos de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Lo que si se publica es una evaluacion de fidelidad frente al modelo original tras la cuantizacion, sobre 16.320 posiciones en total:

| Conjunto | Mean KL | Top-1 |
|---|---:|---:|
| Agregado (ingles + coreano, plano y chat) | 0,0508 | 91,67% |
| Ingles, texto plano | 0,0919 | 89,25% |
| Ingles, plantilla de chat | 0,0899 | 88,34% |
| Coreano, texto plano | 0,0111 | 94,48% |
| Coreano, plantilla de chat | 0,0104 | 94,61% |
| Redondeo al mas cercano con los mismos formatos | 0,0779 | No disponible |

La evaluacion se ejecuto con el backend de expertos `dequantize` del modelo original.

## Requisitos de hardware

- VRAM estimada: el repositorio empaquetado ocupa 25,18 GB; para ejecucion en tarjeta grafica hay que contar con el desempaquetado a BF16, cuyo tamano no se indica en la model card. Como referencia, el doble de ocupacion respecto a los formatos reducidos no basta para fijar una cifra fiable, por lo que no se da una estimacion en GB.
- GPU recomendadas: no aplica al destino del modelo. Las tarjetas objetivo son los aceleradores Tensix de Tenstorrent (Blackhole y Wormhole), con el stack TT-Metal y TT-NN. Para uso con `transformers` en BF16 haria falta una GPU de gran memoria, sin cifra confirmada en la documentacion.
- Cabida en GPU de consumo: no hay datos publicados; el tamano de 25 GB en formato BFP impide un juicio directo y el modelo no se distribuye en GGUF ni en cuantizaciones pensadas para tarjetas de consumo.
- Opciones de despliegue: TT-NN/TT-Metal con el runner `XylolabsInc/tensix-runner` (desde la version 0.2.1 incluye codigo para este modelo, pero solo tres capas verificadas en el simulador de Blackhole) y carga en `transformers` tras desempaquetar con `tensix-bfp-gptq` (`trust_remote_code=True`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card declara explicitamente que no hay comando de ejecucion en hardware todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Tenstorrent-Tensix | No disponible | No disponible | Apache 2.0 | Pesos empaquetados TT-NN, ejecucion verificada solo en simulador para 3 capas |
| KRAFTON/Raon-1-mini (modelo base) | No disponible | No disponible | No disponible | Pesos originales, backend de expertos `dequantize` |
| Cuantizaciones BFP4m con redondeo al mas cercano | No disponible | No disponible | No disponible | Variante de comparacion interna con KL 0,0779 |

No se dispone de datos sobre modelos alternativos comparables en tamano, contexto o rendimiento distintos del propio modelo base.

## Limitaciones y advertencias

- Estado experimental: la model card indica que solo se han ejecutado tres capas en el simulador de Blackhole; no hay evidencia de ejecucion completa en hardware Tenstorrent ni comandos de ejecucion listos.
- Proyecto comunitario sin respaldo del fabricante: Xylolabs declara que no esta afiliada, avalada ni patrocinada por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Perdida de calidad medible: KL de 0,0919 en ingles plano frente a 0,0111 en coreano; el error es netamente mayor en ingles, por lo que conviene auditar tareas en ese idioma antes de produccion.
- Sesgos: no hay informacion sobre sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: inherente a modelos de lenguaje y no cuantificado en la model card.
- Cobertura de idiomas: solo se documenta evaluacion en ingles y coreano; el soporte en otros idiomas no esta acreditado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base KRAFTON/Raon-1-mini no aparece en la informacion disponible y debe verificarse antes de redistribuir.
- Dependencia de codigo remoto: la carga con `transformers` requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio.
- Datos ausentes para planificacion: no constan parametros totales ni activos, longitud de contexto ni rendimiento en silicio, lo que impide estimar costes de servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner para Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-mini-tenstorrent-tensix/
- Documento de benchmarks citado en la card (BENCHMARKS.md, ruta relativa, sin URL directa en la informacion disponible)
- Activos graficos citados en la card, en el repositorio tensix-bfp-gptq (`assets/xylolabs-lockup.svg`, `assets/xylolabs-lockup-dark.svg`)
