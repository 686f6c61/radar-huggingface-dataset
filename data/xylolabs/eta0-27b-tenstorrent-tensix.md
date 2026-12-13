# Xylolabs/ETA0-27B-Tenstorrent-Tensix

## Resumen

ETA0-27B-Tenstorrent-Tensix es una version cuantizada del modelo OpenMOSS-Team/ETA0-27B, un modelo de 27.000 millones de parametros desarrollado por el equipo OpenETA del Shanghai Innovation Institute para tareas de agente encarnado (embodied agent). El modelo base es un derivado afinado de Qwen3.8-27B que lee multiples vistas de camara y el estado de un robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que el bucle de control OpenETA ejecuta y devuelve como observaciones.

Esta variante concreta la publica Xylolabs y aplica cuantizacion de precision reducida orientada al hardware Tensix de Tenstorrent: empaquetado `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) en formato packed-only, sin rejillas BF16 desempaquetadas. Se ha generado con Full-Hessian OBS, busqueda de exponentes y descenso de coordenadas discreto exacto, e incluye el codificador de vision completo de 27 capas (333 tensores).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 27B con contexto de hasta 262.144 tokens en aceleradores Tenstorrent, con tamanos de artefacto de 30,57 GB (bfp8) y 18,41 GB (bfp4), manteniendo una divergencia KL muy baja respecto a la referencia BF16 en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal condicional (Qwen3_5ForConditionalGeneration), con codificador de vision de 27 capas y cabezas MTP |
| Parametros totales | 27B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo segun configuracion; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | bfp8-packed (bfloat8_b) y bfp4-packed (bfloat4_b); formato packed-only |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors packed (bfp8-packed/ y bfp4-packed/), compatible con tensix_bfp.packed y tt-metal/ttnn |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer condicional multimodal (`Qwen3_5ForConditionalGeneration`) afinado a partir de Qwen3.8-27B. Integra un codificador de vision de 27 capas que procesa multiples vistas de camara junto con el estado del robot, y genera llamadas a herramientas estructuradas que el entorno OpenETA ejecuta para devolver observaciones. El checkpoint original incluye pesos de prediccion multi-token (MTP) entrenados en un fichero `model-mtp.safetensors` separado, aunque en esta version cuantizada se omiten porque los pesos MTP del modelo base upstream estan a cero (min=0, max=0, std=0). El checkpoint corresponde al paso JSON 2279.

La cuantizacion de Xylolabs emplea Full-Hessian OBS, busqueda de exponentes y descenso de coordenadas discreto exacto (formato `tensix-bfp-tiles v1`), con 0 errores de roundtrip y una correlacion de coeficiente de Pearson (PCC) en matmul TT-NN mayor o igual a 0,99991. Se cuantizaron los 333 tensores del codificador de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Razonamiento multimodal sobre multiples vistas de camara y estado del robot para planificacion de acciones.
- Generacion de llamadas a herramientas estructuradas (tool calling) en formato XML, verificado como correcto en la evaluacion del autor.
- Razonamiento multi-paso con bucle de observacion-accion: el modelo emite una llamada, recibe la observacion y ajusta el siguiente paso.
- Comprension de imagen y texto conjuntamente (pipeline image-text-to-text).
- Contexto largo de hasta 262.144 tokens, adecuado para historiales de interaccion extensos.
- Capacidades de agente encarnado orientadas a manipulacion robotica de horizonte corto y medio.
- No se documentan capacidades de audio ni modo de pensamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo recibe vistas de camara y estado del robot, razona el siguiente paso y emite llamadas que OpenETA ejecuta en entornos como LIBERO o RoboCasa, permitiendo prototipar politicas de control antes de pasar a hardware.
- Planificacion de tareas de horizonte largo: con 262.144 tokens de contexto puede mantener el historial completo de una sesion de manipulacion y ajustar acciones en funcion de observaciones acumuladas.
- Evaluacion de modelos de agente encarnado: sirve como referencia cuantizada para medir el impacto de la precision reducida (bfp8/bfp4) en tareas de razonamiento visual y tool calling.
- Despliegue en aceleradores Tenstorrent: los formatos packed-only permiten ejecutar el modelo en hardware Tensix mediante tt-metal/ttnn, util en entornos con requisitos de eficiencia energetica o sin GPUs convencionales.
- Investigacion en cuantizacion de modelos multimodales: el artefacto incluye metricas detalladas de divergencia KL y top-1 frente a BF16, util para estudiar tecnicas de cuantizacion post-entrenamiento.
- Integracion en pipelines de agentes con tool calling: el soporte XML de llamadas permite conectar el modelo a orquestadores que ejecutan acciones y devuelven resultados, en escenarios de automatizacion mas alla de la robotica.
- Prototipado con recursos limitados: la variante bfp4 (18,41 GB) reduce el espacio de almacenamiento y facilita pruebas en entornos con memoria restringida, a costa de mayor divergencia KL.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base (checkpoint BF16, no de las variantes cuantizadas):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79% | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10.

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tensix BFP4-packed | 18,41 GB | 0,028692 | 93,00% | 0,467966 | 87,80% | 0,051361 | 92,66% | 7/7 |
| Tensix BFP8-packed | 30,57 GB | 0,000840 | 98,74% | 0,047487 | 97,47% | 0,000953 | 98,85% | 7/7 |

## Requisitos de hardware

- VRAM/almacenamiento: 30,57 GB para bfp8-packed y 18,41 GB para bfp4-packed (tamano del artefacto de pesos).
- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix, ejecutados mediante tt-metal/ttnn o la libreria tensix_bfp.packed.
- No se documenta compatibilidad directa con GPUs NVIDIA/AMD en esta variante; el formato packed-only esta pensado para Tensix.
- Opciones de despliegue: tt-metal/ttnn y `tensix_bfp.packed` (tensix-bfp-gptq). No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles. La evaluacion del modelo base uso inferencia TP2 con DFlash2 (K=7), pero no se reportan cifras de latencia para las variantes cuantizadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-Tenstorrent-Tensix (bfp8/bfp4) | 27B | 262.144 | packed bfp8/bfp4 para Tensix | Apache 2.0 | Hugging Face |
| OpenMOSS-Team/ETA0-27B (BF16) | 27B | 262.144 | safetensors BF16 + MTP | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (modelo base de partida) | 27B | no disponible | safetensors | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos entre estas variantes mas alla de las metricas de fidelidad de cuantizacion incluidas arriba.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10 (65/100 episodios exitosos).
- Los resultados de simulacion no garantizan tasas de exito en robots fisicos ni en variantes cuantizadas; el autor recomienda validar en simulacion antes de usar hardware y mantener limites de movimiento independientes y supervision humana.
- La cuantizacion bfp4 introduce una divergencia notable en chat (KL 0,467966, top-1 87,80%) frente a bfp8 (KL 0,047487, top-1 97,47%), por lo que bfp4 puede degradar el comportamiento conversacional.
- Los pesos MTP del modelo base estan a cero y se omiten; no se dispone de decodificacion especulativa MTP en esta variante.
- El formato es packed-only, sin rejillas BF16 desempaquetadas, lo que limita la portabilidad a otros runtimes.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni idiomas soportados.
- Uso comercial permitido bajo Apache 2.0, con la obligacion habitual de conservar avisos de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
