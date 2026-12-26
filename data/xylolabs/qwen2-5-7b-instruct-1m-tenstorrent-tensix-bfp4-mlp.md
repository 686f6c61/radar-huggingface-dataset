# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP es una cuantificacion del modelo Qwen2.5-7B-Instruct-1M (Qwen, 7.000 millones de parametros, ventana de contexto de 1M de tokens) orientada al hardware de aceleracion de IA de Tenstorrent. El modelo base es un transformer de tipo decoder-only ajustado por instrucciones, y esta version sustituye los pesos originales por teselas empaquetadas de 32x32 en formato block floating point (bfloat4_b y bfloat8_b) para ejecutarse sobre nucleos Tensix mediante la pila de software tt-metal, ttnn y tt-forge.

El interes practico de esta ficha no esta en mejorar al modelo de Qwen, sino en habilitar su ejecucion en un NPU alternativo a GPU (Tenstorrent Blackhole p300c en una QuietBox 2), con un paquete de solo 6,269 GB en la variante BFP4 frente a los 9,121 GB de la BFP8. Segun los datos del autor, la variante BFP4 presenta una divergencia media de KL de 0,03451 frente a la version original en BF16, mientras que la BFP8 la reduce hasta 0,00154, una diferencia relevante para decidir la variante en produccion.

La publicacion es reciente (creada el 12 de noviembre de 2026 y actualizada el 24 de diciembre de 2026) y tiene muy poca traccion en la plataforma (29 descargas, 0 me gusta), lo que la convierte en una opcion de nicho con soporte dependiente de un proyecto externo (tensix-runner) en versiones muy concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-7B-Instruct-1M), cuantificado en tensores block floating point de teselas 32x32 |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros de Hugging Face esta sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | Block floating point: bfloat4_b y bfloat8_b; el resto de tensor en bf16. Variante BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16. Variante BFP8: atencion y MLP en bfloat8_b, resto en bf16 |
| Idiomas soportados | Ingles (declarado en la ficha). El autor evalua la cuantizacion tambien con texto en coreano |
| Licencia | Apache 2.0 (heredada del modelo base, con cambios detallados en NOTICE) |
| Formato de pesos | Tensores empaquetados para Tensix (tensix_pack.json, quant4.json, safetensors en repo); conversiones a BFP4 y BFP8 empaquetadas; posible desempaquetado a BF16 mediante tensix-bfp-gptq |
| Tiempo de carga con configuracion de MLP BFP4 | 6,269 GB empaquetados en la variante BFP4; 9,121 GB en la variante BFP8 |
| Modelo base | Qwen/Qwen2.5-7B-Instruct-1M |

## Arquitectura y entrenamiento

Esta ficha no aporta entrenamiento nuevo: se trata de una cuantificacion post-entrenamiento del modelo Qwen2.5-7B-Instruct-1M, con los pesos transformados a bloque floating point para el NPU Tensix de Tenstorrent. La arquitectura subyacente es la de dicho modelo base, un transformer denso de 7.000 millones de parametros ajustado por instrucciones, con soporte de contexto largo de hasta un millon de tokens. La cuantizacion se organiza en teselas de 32x32 con dos formatos: bfloat4_b, aplicado a las capas MLP en la variante BFP4, y bfloat8_b, aplicado a las capas de atencion y, en la variante BFP8, tambien al MLP. El resto de tensores permanece en bf16.

El autor publica dos carpetas de pesos empaquetados (bfp4-packed y bfp8-packed) junto con metadatos de empaquetado (tensix_pack.json, quant4.json). La ejecucion sobre el hardware se realiza con tensix-runner (version v0.2.0 o posterior, con soporte de Dual-Chunk Attention, introducido para manejar el contexto largo del modelo base). Para inspeccionar o usar los pesos fuera del NPU, tensix-bfp-gptq permite desempaquetar a BF16. No se detallan en la model card los datos de entrenamiento del modelo base ni los detalles del procedimiento de calibracion de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno mediante instrucciones, heredado del modelo base.
- Contexto de hasta 1.000.000 de tokens, adecuado para documentos extensos y dialogos muy largos.
- Capacidades de programacion y comprension de codigo (heredadas de Qwen2.5-7B-Instruct), aunque no hay evaluacion especifica en esta ficha.
- Capacidades multilingues limitadas: la ficha declara solo ingles, y la evaluacion de la cuantizacion usa ingles y coreano.
- Atencion dual-chunk (Dual-Chunk Attention) implementada en el runtime para procesar el contexto largo del modelo base.
- Ejecucion trazada (traced) con coincidencia estricta 32/32 entre modo eager y trazado en decodificacion greedy, segun el autor.
- Compatibilidad de despliegue orientada a agentes: el autor incluye un flujo de inicio rapido para agentes de programacion que ejecutan el modelo en tensix-runner.

## Casos de uso

- Atencion al cliente sobre documentos: el modelo puede mantener conversaciones de varios turnos con contexto de hasta 1M de tokens, de modo que se puede cargar un manual de producto o un historial completo de interacciones y responder sin trocear el texto en resumenes previos.
- Analisis de documentos legales o financieros extensos: con un millon de tokens de ventana, se pueden introducir contratos completos o informes anuales para extraer clausulas o cifras sin recuperacion externa (RAG) en la misma conversacion.
- Prototipado en NPU de bajo consumo: la variante BFP4 ocupa 6,269 GB y el autor mide 75,9 W de consumo en la placa Blackhole p300c, lo que la hace adecuada para laboratorios o entornos con presupuesto energetico por debajo de una GPU dedicada.
- Inferencia de聊天 de codigo asistido: el modelo base soporta instrucciones y generacion de codigo; en una plataforma Tenstorrent con tt-forge y ttnn, puede usarse como asistente local de programacion en estaciones de desarrollo con conectividad reducida.
- Validacion de cuantizacion: comparar los KL medios frente a BF16 (0,03451 en BFP4 y 0,00154 en BFP8) sirve para elegir la variante que minimiza el degradado en tareas de clasificacion o extraccion, sin reentrenar.
- Investigacion de inferencia sobre aceleradores alternativos: la combinacion de tensix-runner, tt-metal y tt-forge permite estudiar latencias y throughput en chips Blackhole y compararlos con GPU equivalentes en decodificacion de contexto largo.
- Servicio de resumen de documentacion tecnica: con una ventana de 1M de tokens y decodificacion a unos 55-60 tok/s en una sola p300c (d0 y d4096), es viable resumir o responder consultas sobre conjuntos de manuales sin reordenarlos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion y de inferencia, no benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Por tanto:

No se han publicado resultados de benchmarks de rendimiento del modelo en la informacion disponible. Si se han publicado las siguientes metricas del autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Divergencia KL media a BF16 (BFP4) | 0,03451 | 16.184 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano) |
| Divergencia KL media a BF16 (BFP8) | 0,00154 | Mismo conjunto |
| Tamano empaquetado BFP4 | 6,269 GB | Carpeta bfp4-packed |
| Tamano empaquetado BFP8 | 9,121 GB | Carpeta bfp8-packed |
| Prompt processing pp512 | 4.309,19 tok/s (1 chip) y 7.087,96 tok/s (2 chips) | Blackhole p300c, tensix-runner de 2026-12-21, mediana de 3 ejecuciones |
| Decodificacion tg128 d0 / d4096 / tg512 | 59,07 / 54,72 / 59,61 tok/s (1 chip) | Misma configuracion, single-user trazado |
| Coincidencia greedy eager vs trazado | 32/32 exacta | Misma configuracion |
| Consumo y energia | 75,9 W de placa; 1,273 J/tok | 1 chip, durante la decodificacion |

## Requisitos de hardware

- VRAM no aplica directamente: los pesos estan empaquetados para ejecutarse en NPU Tensix (Tenstorrent), no en GPU convencional. El paquete BFP4 ocupa 6,269 GB y el BFP8, 9,121 GB.
- Hardware propietario requerido: un chip Tenstorrent Blackhole p300c (en la ficha se miden rendimientos con una QuietBox 2 con uno y dos chips). No se documenta soporte para Wormhole ni para otras placas en la informacion proporcionada.
- No cabe en GPU de consumo: la ficha no describe ejecucion en RTX 4090 ni en otras GPU. Seria posible desempaquetar a BF16 con tensix-bfp-gptq, pero no se publican requisitos de VRAM ni rendimiento para ese caso.
- Opciones de despliegue: tensix-runner (v0.2.0 o posterior, con Dual-Chunk Attention para contexto largo) como runtime principal; ejemplo de lanzamiento con descarga de la carpeta bfp4-packed y ejecucion mediante `tensix-runner run ... --trace`. tt-metal, ttnn y tt-forge forman la pila de kernels y trazado; tensix-bfp-gptq para desempaquetar.
- Latencia y throughput: en un Blackhole p300c con un chip, aproximadamente 59 tok/s en decodificacion (tg128) y 4.309 tok/s en procesamiento de prompt de 512 tokens; con dos chips se alcanza 7.088 tok/s en pp512 y 77,72 tok/s en tg128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP | Modelo base de 7B denso, cuantizado | 1M | Apache 2.0 | Hugging Face (29 descargas, 0 me gusta) | Requiere hardware Tenstorrent Blackhole y tensix-runner |
| Qwen/Qwen2.5-7B-Instruct-1M (original) | 7B denso | 1M | Apache 2.0 | Hugging Face, ampliamente usado | Pesos en BF16, ejecutables en GPU/CPU con transformers, vLLM, etc. |
| Variante BFP8 de Xylolabs (mismo repo) | 7B denso, cuantizado | 1M | Apache 2.0 | Carpeta bfp8-packed del mismo repositorio | 9,121 GB, KL 0,00154 a BF16, mayor fidelidad que BFP4 |

No se dispone de comparativa de rendimiento frente a otros modelos de la misma categoria publicada en la informacion proporcionada; solo el modelo base y la variante BFP8 son directamente comparables. No se han encontrado datos de versiones BFP4 para GPUs convencionales en la model card.

## Limitaciones y advertencias

- La variante BFP4 tiene una divergencia media de KL de 0,03451 frente a BF16, lo que implica una perdida de calidad apreciable en tareas sensibles a la precision (por ejemplo, generacion de codigo o matematicas). Para casos criticos conviene usar BFP8 (0,00154).
- La ficha declara solo ingles como idioma soportado; aunque las pruebas de cuantizacion incluyen coreano, no se garantiza un rendimiento multilingue equivalente al modelo base.
- El runtime presenta una version minima obligatoria de tensix-runner (v0.2.0 o posterior) y depende de versiones especificas de tt-metal y tt-forge; no se documenta compatibilidad con versiones anteriores.
- El paquete esta ligado a hardware Tenstorrent Blackhole p300c; no se documenta soporte para otras arquitecturas, y el proyecto se declara comunidad independiente sin afiliacion con Tenstorrent Inc.
- El modelo hereda los sesgos y el riesgo de alucinacion tipicos de un modelo ajustado por instrucciones de 7B, no mitigados por la cuantizacion.
- Al ser una publicacion con muy pocas descargas, no hay un historial amplio de uso en produccion ni validacion independiente de las metricas del autor.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE con los cambios realizados al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
