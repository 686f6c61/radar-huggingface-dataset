# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos de meta-llama/Llama-3.1-8B realizada por Xylolabs para su ejecucion nativa en las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo, sino una conversion del checkpoint original a formatos de punto flotante en bloque (block floating point) empaquetados en tiles Tensix, con una precision distinta por carpeta: BFP4 y BFP8.

El objetivo es reducir el peso de los pesos y aprovechar el hardware de Tenstorrent, que opera con tiles de 32x32 y formatos bfloat4_b/bfloat8_b. La carpeta BFP4 ocupa 6,985 GB empaquetados (frente a los 9,535 GB de BFP8) y mantiene una divergencia media de KL de 0,03860 respecto a BF16, medida sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

Es relevante porque permite ejecutar un modelo de 8.000 millones de parametros en aceleradores Tenstorrent con un consumo de 79,8 W en un solo chip Blackhole y 72,53 tok/s de decodificacion sostenida, lo que abre la puerta a despliegues de bajo consumo energetico fuera del ecosistema GPU habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado a block floating point |
| Parametros totales | 8.030 millones (modelo base Llama-3.1-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y gate/up del MLP; bfloat8_b en down del MLP; resto bf16) y BFP8 (bfloat8_b en atencion y MLP; resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (safetensors), con carpetas bfp4-packed/ y bfp8-packed/ |
| Tamano del repo | 14,4 GB |
| Modelo base | meta-llama/Llama-3.1-8B |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B, un transformer decoder-only con atencion por grupos (GQA) y RoPE, entrenado por Meta sobre varios billones de tokens con un pipeline que incluye pretraining, instruction tuning y RLHF/DPO. Xylolabs no reentrena el modelo: aplica una cuantizacion de punto flotante en bloque (block floating point) mediante su herramienta tensix-bfp-gptq, que empaqueta los pesos en tiles Tensix y asigna una precision por bloque.

La innovacion tecnica reside en el formato: bfloat4_b y bfloat8_b comparten exponente por bloque de 32 elementos, lo que reduce el coste de almacenamiento y aprovecha las unidades de calculo de Tensix. La carpeta BFP4 mezcla precisiones de forma selectiva (atencion y gate/up en 4 bits, down del MLP en 8 bits, resto en bf16), lo que limita la degradacion a una KL media de 0,03860 frente a BF16. La carpeta BFP8 mantiene una KL de 0,00095. No se documentan datos de entrenamiento adicionales ni procesos de calibracion mas alla de la cuantizacion post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento y respuesta a instrucciones heredados del checkpoint Llama 3.1 8B original.
- Generacion de codigo y matematicas basicas, con el rendimiento del modelo base.
- Soporte de tool calling y function calling segun la plantilla de chat de Llama 3.1.
- Capacidad de seguir conversaciones multi-turno con contexto de hasta 128.000 tokens.
- No incluye modo de razonamiento explicito ni etiquetas think.
- No dispone de vision, audio ni otras modalidades: es un modelo puramente de texto.

## Casos de uso

- Inferencia en NPU Tenstorrent de bajo consumo: el modelo se ejecuta en un chip Blackhole p300c con 79,8 W y 72,53 tok/s sostenidos, adecuado para servidores edge o estaciones de trabajo con presupuesto termico limitado.
- Atencion al cliente multi-turno: con 128.000 tokens de contexto puede mantener historiales largos de conversacion y documentacion de soporte en un unico prompt.
- Generacion de codigo asistida en entornos con hardware Tenstorrent: el modelo base de Llama 3.1 8B es competente en tareas de autocompletado y explicacion de codigo, y puede integrarse en pipelines de desarrollo que ya usen aceleradores Tensix.
- Procesamiento de documentos multilingues: los ocho idiomas declarados permiten clasificacion, resumen y extraccion de informacion en corpus europeos, indios y tailandeses.
- Despliegue de asistentes internos con requisitos de soberania de datos: al ejecutarse en hardware local Tenstorrent, no requiere servicios en la nube y facilita el cumplimiento de politicas de residencia de datos.
- Evaluacion e investigacion de cuantizacion BFP: las dos carpetas (BFP4 y BFP8) permiten comparar el impacto de la precision en la calidad de salida y en el rendimiento energetico sobre el mismo hardware.
- Prototipado de agentes con tool calling: el soporte de function calling de Llama 3.1 permite construir flujos multi-paso en entornos controlados con latencias de decodificacion conocidas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| bfp8-packed/ | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| bfp4-packed/ | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| bfp8-packed/ | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Calidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| bfp4-packed/ | 6,985 | 0,03860 |
| bfp8-packed/ | 9,535 | 0,00095 |

En 1 y 2 chips, la decodificacion greedy de 32 tokens coincide con transformers (32/32) y la PCC por capa es >= 0,999978. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No esta pensado para GPU convencionales.
- VRAM/espacio de pesos: BFP4 empaquetado ocupa 6,985 GB; BFP8 empaquetado 9,535 GB; el repo completo 14,4 GB.
- Configuracion minima documentada: 1 chip Blackhole p300c (limite de placa 180 W) con 79,8 W medidos en BFP4.
- Escalado multi-chip: 2 chips TP2 alcanzan 98,83 tok/s en tg128 y 106,74 tok/s sostenidos; 4 chips TP4 en BFP8 alcanzan 105,97 tok/s en tg128.
- Opciones de despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con tensix-kernels (XylolabsInc/tensix-kernels) sobre TT-NN 0.83.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Desempaquetado a BF16: posible con tensix-bfp-gptq (python -m tensix_bfp.packed unpack) para inspeccion o conversion posterior.
- Latencia y throughput: ver tabla de benchmarks; el prefill pp512 en 1 chip BFP4 es de 2.767,92 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---:|---:|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4 (este) | 8,03B | 128k | Tiles Tensix BFP4/BFP8 | Llama 3.1 Community | Tenstorrent Wormhole/Blackhole |
| meta-llama/Llama-3.1-8B | 8,03B | 128k | BF16 safetensors | Llama 3.1 Community | GPU (CUDA, ROCm), CPU |
| Llama-3.1-8B-Instruct-GPTQ-Int4 | 8,03B | 128k | GPTQ Int4 | Llama 3.1 Community | GPU con CUDA |
| Llama-3.1-8B-Instruct-AWQ | 8,03B | 128k | AWQ 4-bit | Llama 3.1 Community | GPU con CUDA |

Las alternativas cuantizadas en Int4/AWQ se ejecutan en GPU y no son directamente intercambiables con este checkpoint, que requiere el runtime de Tenstorrent. La comparativa de rendimiento entre ecosistemas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ejecuta en hardware Tenstorrent Tensix; no es utilizable en GPU o CPU sin desempaquetar a BF16, lo que anula la ventaja de tamano.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,03860 frente a BF16, mayor que la de BFP8 (0,00095); en tareas sensibles a la precision puede degradar la calidad respecto al modelo original.
- Hereda los sesgos y el riesgo de alucinacion de Llama 3.1 8B, incluidos sesgos de genero, raza y sesgos culturales presentes en los datos de entrenamiento de Meta.
- El contexto maximo de 128.000 tokens no esta verificado en este checkpoint cuantizado; la model card solo reporta pruebas de decodificacion greedy de 32 tokens y metricas KL.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales activos) y obliga a cumplir la Acceptable Use Policy; las modificaciones deben documentarse en NOTICE.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El numero de descargas (96) y de likes (0) indica una adopcion muy limitada, por lo que el soporte de la comunidad y la validacion en produccion son escasos.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
