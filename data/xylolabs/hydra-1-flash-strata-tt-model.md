# Xylolabs/hydra-1-flash-Strata-tt-model

## Resumen

hydra-1-flash-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que adapta el modelo base perplexity-ai/hydra-1-flash (un Mixture-of-Experts de 321.000 millones de parametros) para su ejecucion en hardware Tenstorrent Blackhole, concretamente en la configuracion P300x2 (dos tarjetas p300c en anillo 1x4, 128 GB de GDDR6). El modelo es de tipo texto a texto y se distribuye como artefacto listo para consumir con la herramienta tt-model-manager del ecosistema Tenstorrent.

El valor de este repositorio no reside en el modelo base, sino en los pesos calibrados de 2 y 3 bits que permiten comprimir el MoE hasta 128,02 GB y ejecutarlo en un nodo Blackhole de cuatro chips, con una divergencia KL media de 0,251 respecto a los pesos FP8 originales y un 81,7 % de coincidencia en top-1. En la configuracion p300x2 alcanza 27,73 tok/s con 195,1 W, es decir, 7,04 J/tok, y hasta 32,36 tok/s cuando se reparten los expertos entre los cuatro chips.

Es relevante ahora porque demuestra una via practica de servir un modelo MoE de 321B en aceleradores no-GPU con cuantizacion agresiva calibrada, y porque publica de forma abierta tanto el procedimiento de ejecucion como las metricas de rendimiento y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), modelo base perplexity-ai/hydra-1-flash |
| Parametros totales | 321.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens en total (prompt y respuesta combinados) en la configuracion tt-model documentada |
| Tipos de cuantizacion | Pesos calibrados de 2 y 3 bits (formato derivado de "tensix" y GPTQ segun los tags del proyecto) |
| Idiomas soportados | no disponible (el ejemplo de rendimiento se midio con prosa en ingles) |
| Licencia | MIT para los pesos; Apache-2.0 para los scripts |
| Formato de pesos | Bundle de tt-model-manager (128,02 GB); no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture-of-Experts de 321.000 millones de parametros, propiedad de Perplexity AI. Este repositorio no contiene un entrenamiento nuevo, sino una cuantizacion calibrada post-entrenamiento de los pesos FP8 originales de perplexity-ai/hydra-1-flash, realizada por Xylolabs con su pipeline tensix-bfp-gptq. La cuantizacion combina 2 y 3 bits por peso y se evalua midiendo la divergencia KL frente a los pesos FP8 de referencia en 180 posiciones, con prefijos de entre 272 y 496 tokens.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. En cuanto a innovaciones tecnicas destacables del paquete de despliegue, se documentan dos opciones de decodificacion que el script run.sh activa por defecto (controladas por las variables STRATA_PACK_DECODE_CCL y STRATA_REUSE_TRACE_INPUTS) y dos estrategias de reparto de expertos: "whole experts" (experto completo en un chip) y STRATA_MOE_SHARDING=tp4_i, que distribuye los expertos entre los cuatro chips y mejora el throughput a costa de una mayor latencia del primer token. El motor es tt-strata v0.1.7 y calibra el estado de disco al arrancar.

## Capacidades

- Generacion de texto autoregresiva en ingles (unico idioma verificado en las mediciones publicadas).
- Razonamiento y conocimiento general heredados de un MoE de 321B, con una fidelidad del 81,7 % en top-1 respecto a los pesos FP8 originales.
- Ejecucion local en aceleradores Tenstorrent Blackhole mediante tt-model-manager (pull, serve, check, stop).
- Modo de un solo usuario simultaneo (max_num_seqs: 1), pensado para inferencia interactiva mono-hilo.
- Dos modos de reparto de expertos (whole experts y tp4_i) para priorizar latencia o throughput.
- Decodificacion con opciones de packing de comunicacion y reutilizacion de trazas de entrada.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion de inferencia en aceleradores Tenstorrent: el bundle permite reproducir las cifras publicadas (27,73 tok/s a 195,1 W) con los comandos de tt-model, sirviendo como banco de pruebas de cuantizacion a 2-3 bits sobre hardware no-GPU.
- Evaluacion de cuantizacion calibrada: al publicar la divergencia KL por conjunto (0,444 en WikiText, 0,174 en chat, 0,135 en held-out) junto al 81,7 % de top-1, permite a un equipo medir el coste de fidelidad que asume al comprimir un MoE de 321B a 128,02 GB.
- Prototipos de generacion de texto sobre QuietBox 2: con el servidor levantado en el puerto 20000 y una ventana de 4.224 tokens, encaja en tareas de generacion de texto corto a medio, como resumenes o respuestas a preguntas de un solo turno.
- Demostraciones de eficiencia energetica: la metrica de 7,04 J/tok (6,32 J/tok con tp4_i) es util para caracterizar coste por token en despliegues con presupuesto de consumo limitado (180 W por chip en TT-QuietBox 2).
- Estudios de arquitectura MoE en produccion: la comparativa entre "whole experts" y tp4_i muestra el compromiso entre TTFT (2,43 s frente a 3,50 s) y velocidad de generacion (27,73 frente a 32,36 tok/s) en un mismo nodo, muy util para decidir politicas de despliegue.
- Base para pipelines de agentes automatizados: la propia model card ofrece un prompt listo para que un agente de codigo ejecute la instalacion y el arranque del modelo de forma autonoma, lo que sirve de caso de prueba para orquestacion agentica de entornos de inferencia.
- Integracion en el catalogo tt-model-catalog: el repositorio esta etiquetado para dicho catalogo y para tt-model-cache, por lo que puede consumirse como entrada de una cache o catalogo interno de modelos en una organizacion que use hardware Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Blackhole P300x2 (4 chips, 180 W por chip en TT-QuietBox 2, MTP desactivado, CPU boost desactivado, prosa en ingles):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | Potencia | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 2,43 s | 210,9 tok/s | 27,73 tok/s | 195,1 W | 7,04 | Expertos completos; d4096: 27,34 tok/s, 187,8 W; 30,4 GiB por chip |
| p300x2 | 512 | 128 | 1 | 3,50 s | 146,2 tok/s | 32,36 tok/s | 204,4 W | 6,32 | STRATA_MOE_SHARDING=tp4_i, expertos repartidos en 4 chips; d4096: 32,00 tok/s |

Fidelidad de la cuantizacion frente a los pesos FP8 originales (divergencia KL medida en 180 posiciones, con 272 a 496 tokens de prefijo; menor es mejor):

| Pesos | Tamano | KL WikiText | KL chat | KL held-out | KL medio (rango 95 %) | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Calibrados, 2 y 3 bits | 128,02 GB | 0,444 | 0,174 | 0,135 | 0,251 (0,164 a 0,338) | 81,7 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Blackhole P300x2, compuesto por dos p300c en anillo 1x4 y 128 GB de GDDR6; no existe configuracion en GPU documentada para este bundle.
- Tamano de pesos en disco y en memoria: 128,02 GB en total, con aproximadamente 30,4 GiB por chip en la configuracion de expertos completos.
- Sistema operativo: Linux x86_64.
- Requisito de software: TT-KMD igual o superior a 2.11 y tt-model-manager (tt-model) del ecosistema Tenstorrent; el motor tt-strata se instala y actualiza con el propio bundle (v0.1.7, con v0.1.5.1 en la entrada del changelog del 28 de diciembre).
- Consumo: 195,1 W con expertos completos y 204,4 W con tp4_i; 180 W por chip de referencia en TT-QuietBox 2.
- Arranque: la primera puesta en marcha descarga los pesos (128 GB, redirigibles con --store CARPETA) y compila los kernels.
- No cabe en GPU de consumo (RTX 4090 u otras) ni se ofrecen opciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada. El unico servidor documentado es tt-model serve en el puerto 20000.
- Limites del servidor: solo texto, un usuario (max_num_seqs: 1) y 4.224 tokens entre prompt y respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-Strata-tt-model | 321B (MoE, base) | 4.224 tokens | 27,73-32,36 tok/s; KL medio 0,251; top-1 81,7 % | MIT (pesos) / Apache-2.0 (scripts) | Tenstorrent Blackhole P300x2 (4 chips) |
| Xylolabs/hydra-1-flash-Strata | 321B (MoE, base) | no disponible | Pesos calibrados 2 y 3 bits, no orientados a tt-model | no disponible en la informacion proporcionada | no disponible |
| perplexity-ai/hydra-1-flash | 321B (MoE) | no disponible | Referencia FP8 de la que se mide la divergencia KL | no disponible en la informacion proporcionada | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos MoE de 300B en GPU (por ejemplo variantes abiertas de esa escala), por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo entrenado predominantemente en ingles, no se garantiza un comportamiento equivalente en otros idiomas.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad; la cuantizacion a 2-3 bits introduce una divergencia KL media de 0,251 y un 81,7 % de coincidencia en top-1, de modo que las salidas no son identicas a las del modelo FP8.
- Limite de ventana muy estrecho: 4.224 tokens sumando prompt y respuesta, lo que excluye tareas de contexto largo, RAG extenso o conversaciones multi-turno largas.
- Concurrencia: max_num_seqs: 1; no es adecuado para servicios con multiples usuarios simultaneos.
- Restricciones de licencia: los pesos se publican bajo MIT con copyright de Perplexity AI, Inc., y los scripts bajo Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; conviene verificar las condiciones del modelo base antes de uso comercial.
- Dependencia de hardware propietario: requiere Blackhole P300x2, TT-KMD igual o superior a 2.11 y la herramienta tt-model; no se documentan alternativas en GPU ni en CPU.
- Versionado fragil: el bundle ha cambiado dos veces en pocos dias (28 y 31 de diciembre de 2026); con la entrada del 28 de diciembre es necesario volver a descargar el bundle porque el arranque sustituye el "store" anterior.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las opciones de decodificacion activadas por defecto (STRATA_PACK_DECODE_CCL y STRATA_REUSE_TRACE_INPUTS) deben desactivarse explicitamente si se quiere reproducir exactamente la configuracion base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Pesos calibrados 2 y 3 bits: https://huggingface.co/Xylolabs/hydra-1-flash-Strata
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-strata-tt-model/
- Repositorio tensix-bfp-gptq (pipeline de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md (metodo y comprobaciones): ./BENCHMARKS.md en el repositorio del modelo
- Paper: no disponible
- Demo: no disponible
