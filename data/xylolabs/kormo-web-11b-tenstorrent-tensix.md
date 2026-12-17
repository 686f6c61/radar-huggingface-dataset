# Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix

## Resumen

KORMo-Web-11B-Tenstorrent-Tensix es una version cuantizada en punto flotante por bloques (block-floating-point) del modelo base KORMo-VL/KORMo-Web-11B, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante la pila de software tt-metal y TT-NN. El checkpoint redistribuye los pesos del decodificador en el formato `bfloat8_b` de Tenstorrent, manteniendo normas y embeddings en `bf16`, de modo que las matrices lineales cuantizadas caen de forma bit-exacta sobre la rejilla numerica que espera el hardware Tensix.

El objetivo del modelo es ofrecer una ruta de despliegue eficiente del modelo base de 11.000 millones de parametros en hardware Tenstorrent (Blackhole y Wormhole), evitando la conversion en tiempo de carga y reduciendo el peso del repositorio a 13,3 GB empaquetados. La cuantizacion se ha realizado con tecnicas de cuantizacion post-entrenamiento basadas en OBS/GPTQ, con una perdida media de divergencia KL de 0,001044 respecto a los pesos originales en BF16 y un Top-1 del 98,48 %.

Su relevancia radica en que habilita la inferencia del modelo KORMo-Web-11B en un ecosistema de hardware alternativo al de NVIDIA, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers` y con el runtime TT-NN. No obstante, la model card no documenta la arquitectura interna, los idiomas soportados ni datos de entrenamiento del modelo base, por lo que buena parte de las especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KORMo-VL/KORMo-Web-11B; decodificador con capas lineales cuantizadas a `bfloat8_b`) |
| Parametros totales | 11B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat8_b` (TT-NN) en capas lineales del decodificador; `bf16` en normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 en disco, con matrices cuantizadas bit-exactas sobre la rejilla `ttnn.bfloat8_b`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base KORMo-Web-11B mas alla de su identificador y del pipeline `text-generation`. Lo que si se documenta es el proceso de cuantizacion: se parte del checkpoint `KORMo-VL/KORMo-Web-11B` (revision `ea9be463`) y se aplica una cuantizacion post-entrenamiento con metodos OBS/GPTQ que ajusta los pesos para que las matrices lineales del decodificador queden representadas en el formato `bfloat8_b` de Tenstorrent. Las capas de normalizacion y los embeddings se mantienen en `bf16` para preservar precision.

El resultado se empaqueta en la carpeta `bfp8-packed/` con un tamano de 13,270 GB. La cuantizacion reporta una divergencia KL media de 0,001044 frente a los pesos BF16 de referencia y un Top-1 del 98,48 %, metricas que el autor emplea para avalar que la perdida de calidad es reducida. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Inferencia optimizada para hardware Tenstorrent Tensix mediante TT-NN y tt-metal.
- Carga directa con `transformers` o con el runtime TT-NN (formatos `ttnn.bfloat4_b` y `ttnn.bfloat8_b`).
- Compatibilidad con el flujo de trabajo de `tensix-bfp-gptq` y `tensix-runner` para ejecucion en aceleradores Tenstorrent.
- Capacidades de vision, tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada (el modelo base tiene prefijo VL, pero la model card no detalla dichas capacidades).
- Soporte multilingue: no disponible.

## Casos de uso

- Despliegue de un LLM de 11B en aceleradores Tenstorrent: el checkpoint permite cargar directamente los pesos en la rejilla `bfloat8_b` de TT-NN sin conversion en tiempo de ejecucion, lo que simplifica la puesta en marcha en tarjetas Blackhole o Wormhole.
- Servicio de generacion de texto en entornos con hardware no NVIDIA: al estar cuantizado para Tensix, encaja en infraestructuras que apuestan por la pila tt-metal como alternativa a CUDA.
- Evaluacion de cuantizacion post-entrenamiento: investigadores pueden comparar el checkpoint BFP8 frente al BF16 original usando las metricas de KL y Top-1 reportadas como referencia.
- Prototipado con `transformers`: la carpeta `bfp8-packed/` se puede cargar con la libreria estandar para validar comportamiento antes de pasar al runtime TT-NN.
- Integracion en pipelines de investigacion sobre modelos web: el modelo base KORMo-Web-11B esta orientado a tareas de generacion de texto, y esta version permite experimentar con el en hardware Tensix.
- Benchmarking de hardware Tenstorrent: sirve como carga de trabajo representativa de 11B para medir throughput y latencia de la pila tt-metal en distintas configuraciones.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de la cuantizacion respecto al BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 13,270 |
| Divergencia KL media frente a BF16 | 0,001044 |
| Top-1 | 98,48 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 13,3 GB empaquetados; en inferencia con `bfloat8_b` el peso de los parametros ronda ese orden, mas overhead de activaciones y KV cache (no cuantificado, no disponible).
- GPU recomendadas: el checkpoint esta orientado a aceleradores Tenstorrent Tensix (Blackhole, Wormhole) mediante TT-NN; no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: no disponible (el formato `bfloat8_b` es especifico de TT-NN; su carga en GPU convencional requeriria conversion).
- Opciones de despliegue: TT-NN / tt-metal con `tensix-runner`; carga con `transformers` para validacion; `tensix-bfp-gptq` para el flujo de cuantizacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas. Como referencia estructural, el propio modelo base KORMo-VL/KORMo-Web-11B en BF16 seria la comparacion natural (mismos parametros, mayor tamano, sin cuantizacion Tensix), pero no se han facilitado sus especificaciones ni metricas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KORMo-Web-11B-Tenstorrent-Tensix | 11B | no disponible | apache-2.0 | safetensors (`bfloat8_b`) | Cuantizado para Tensix |
| KORMo-VL/KORMo-Web-11B | 11B | no disponible | no disponible | safetensors (BF16) | Modelo base |
| Alternativas de 11B | no disponible | no disponible | no disponible | no disponible | Sin datos |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de generacion de texto, aplican los riesgos habituales.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base KORMo-VL/KORMo-Web-11B, que no se indica en la informacion proporcionada.
- El checkpoint esta especializado en el formato `bfloat8_b` de Tenstorrent; su uso fuera de TT-NN puede requerir conversion y no se garantiza la misma fidelidad.
- La cuantizacion introduce una perdida no nula (KL 0,001044, Top-1 98,48 %); para tareas sensibles a precision conviene validar frente al BF16.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
