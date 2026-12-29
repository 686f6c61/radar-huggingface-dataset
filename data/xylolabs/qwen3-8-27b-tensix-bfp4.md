# Xylolabs/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una distribucion cuantizada en punto flotante por bloques (block floating point) del modelo denso multimodal Qwen3.8-27B, empaquetada por Xylolabs especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: reutiliza los pesos del modelo base de Qwen y los reempaqueta en formatos `bfloat4_b` y `bfloat8_b` que el stack tt-metal/ttnn puede ejecutar de forma nativa, evitando la conversion en tiempo de carga.

El modelo base es un transformer denso de 27.000 millones de parametros de la familia Qwen3.8, con capacidad nativa de vision-lenguaje (entrada image-text-to-text, comprension de imagenes y video), control flexible de razonamiento y soporte para tareas agenticas de largo horizonte. La version de Xylolabs reduce el peso empaquetado a 19,414 GB en BFP4 (frente a 32,770 GB en BFP8 y 47,9 GB de repositorio total), lo que permite que el modelo quepa en una sola chip Blackhole de 32 GB con cache para contexto de 32K.

Su relevancia es practica: demuestra que un modelo de 27B con vision puede servirse en hardware acelerador no-GPU con perdida de calidad medida y acotada (KL media de 0,02894 en BFP4 y 0,00074 en BFP8 respecto al modelo original), con throughputs de 21 a 51 tokens/s segun el numero de chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion, capas DeltaNet y MLP (modelo base Qwen3.8-27B); pesos reempaquetados para Tensix |
| Parametros totales | 27B (segun el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K documentado en las pruebas de cache (2,1 GB de cache para 32K); el servicio alojado de Qwen anuncia 1M, no confirmado para esta distribucion |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion, DeltaNet y MLP; LM head en `bfloat8_b`; resto `bf16`) y BFP8 (`bfloat8_b` en atencion, DeltaNet y MLP; resto `bf16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base; modificaciones anotadas en NOTICE) |
| Formato de pesos | Pesos empaquetados Tensix (`bfp4-packed/`, `bfp8-packed/`), desembalables a BF16 con tensix-bfp-gptq; repo en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la generacion Qwen3.8, construida sobre la base arquitectonica de Qwen3.5. La model card del modelo base menciona explicitamente bloques de atencion, DeltaNet y MLP, lo que indica una arquitectura hibrida con capas de atencion lineal tipo DeltaNet intercaladas con atencion estandar. Es un modelo nativo de vision-lenguaje (pipeline image-text-to-text) con soporte de imagen y video, y con control flexible de razonamiento: el modo thinking viene activado por defecto, se puede desactivar por peticion, la profundidad se ajusta con `reasoning_effort` y el contexto de razonamiento historico se conserva con `preserve_thinking`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO: la informacion proporcionada no los incluye. La innovacion tecnica de esta distribucion concreta es el empaquetado en punto flotante por bloques para Tensix: Xylolabs aplica GPTQ para obtener los pesos cuantizados y los empaqueta en layouts que tt-metal consume directamente, con kernels propios (tensix-kernels) y un runner (tensix-runner). Se reporta coincidencia greedy-32 con transformers (32/32) y PCC por capa >= 0,999978 en configuraciones de 1 y 2 chips.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con profundidad configurable (`reasoning_effort`) y desactivacion por peticion.
- Comprension de imagenes y video de forma nativa (entrada image-text-to-text); en esta distribucion, la ejecucion con imagen (`--image`) requiere tensix-runner v0.4.0 o superior.
- Programacion y tareas de trabajo profesional y de investigacion, segun las mejoras declaradas por Qwen para la generacion 3.8.
- Ejecucion agentica de largo horizonte: planificacion autonoma y manejo de retroalimentacion del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares (declarado en la model card del modelo base).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado explicitamente para esta distribucion; el servicio alojado de Qwen menciona herramientas integradas, pero no se detalla en el modelo base abierto.

## Casos de uso

- Inferencia en NPU Tenstorrent sin GPU: desplegar un modelo de 27B con vision en una Blackhole de 32 GB usando `bfp4-packed/` (21,6 GB con cache de 32K), con 21,26 tokens/s en un chip y hasta 51,56 tokens/s en cuatro.
- Analisis de documentos y diagramas STEM: el modelo base entiende imagenes y documentos tecnicos; se puede usar para extraer y razonar sobre figuras, tablas y esquemas en pipelines de investigacion.
- Asistentes de codigo con razonamiento: el modo thinking configurable permite activar razonamiento profundo para refactorizaciones complejas y desactivarlo para autocompletado de baja latencia.
- Agentes autonomos multi-paso: la mejora declarada en planificacion y manejo de feedback del entorno lo hace adecuado para tareas encadenadas con verificacion intermedia, ejecutadas en hardware de bajo consumo (77,8 W en un chip).
- Procesamiento por lotes con contexto largo: con 32K de contexto y cache de 2,1 GB, sirve para resumir o analizar documentos extensos en entornos con restricciones de energia (3,550 J/token en BFP4 a 1 chip).
- Evaluacion comparativa de cuantizacion: los dos formatos empaquetados (BFP4 con KL 0,02894 y BFP8 con KL 0,00074) permiten medir el compromiso calidad/memoria antes de fijar una configuracion de produccion.
- Prototipado en entornos edge o de laboratorio: el stack tensix-runner + tensix-kernels permite ejecutar el modelo localmente con un flujo de descarga y ejecucion en dos comandos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Calidad de cuantizacion (KL media frente al modelo original):

| Formato | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 19,414 | 0,02894 |
| Xylolabs BFP8 (`bfp8-packed/`) | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: `bfp4-packed/` ocupa 19,414 GB empaquetado y 21,6 GB con cache de contexto de 32K; cabe en una sola Blackhole de 32 GB. `bfp8-packed/` ocupa 32,770 GB empaquetado y 34,9 GB con cache de 32K, por lo que necesita al menos dos chips (probado en cuatro).
- GPU recomendadas: no aplica; esta distribucion esta pensada para NPU Tenstorrent Wormhole y Blackhole. Para GPU se deberia usar el modelo base Qwen3.8-27B en formato transformers.
- Consumer GPU: no disponible para esta distribucion; los pesos empaquetados Tensix no son cargables en GPU sin desembalarlos a BF16 (47,9 GB de repositorio), lo que exige memoria muy superior a la de una GPU de consumo.
- Opciones de despliegue: tensix-runner (v0.4.0 o superior para entrada con imagen) con tensix-kernels sobre TT-NN 0.83.0; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: 21,26 tokens/s (tg128) en 1 chip, 31,92 en 2 chips y 51,56 en 4 chips con BFP4; 38,72 tokens/s en 4 chips con BFP8. Consumo de 77,8 W a 1 chip y 231,6 W a 4 chips en BFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Calidad | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 (esta ficha) | 27B denso | 32K documentado | Pesos Tensix BFP4, NPU Blackhole/Wormhole | KL 0,02894 vs base | Apache 2.0 |
| Qwen3.8-27B-Tensix-BFP8 | 27B denso | 32K documentado | Pesos Tensix BFP8, NPU Blackhole/Wormhole | KL 0,00074 vs base | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible en la informacion (servicio alojado anuncia 1M) | Transformers/safetensors, GPU | Referencia | Apache 2.0 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan tasas medidas. La cuantizacion BFP4 introduce una divergencia adicional medible (KL media 0,02894), mayor que BFP8 (0,00074).
- Limitaciones de contexto o idioma: el contexto documentado en las pruebas es de 32K; no se confirma soporte de contextos mayores en esta distribucion. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con la condicion de conservar avisos de licencia y NOTICE con las modificaciones.
- Compatibilidad: los pesos empaquetados solo son utiles en el stack Tensix (tt-metal/ttnn, tensix-runner, tensix-kernels); no se pueden cargar directamente en transformers, vLLM ni llama.cpp. Para esos entornos hay que usar el modelo base o desembalar a BF16.
- Requisito de version: la entrada con imagen necesita tensix-runner v0.4.0 o superior.
- Primera ejecucion: compila los kernels y tarda mas de lo normal.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Recuento de parametros no verificado: el tamano de 27B proviene del nombre y del modelo base, no de un recuento confirmado de los pesos de esta distribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficha del servicio alojado Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md (relativo al repo de Hugging Face)
