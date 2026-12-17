# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 es una version cuantizada en bloque de punto flotante (block floating point, BFP) del modelo microsoft/Phi-4-reasoning-plus, empaquetada en tiles Tensix para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El paquete ocupa 11,040 GB en el formato `bfp4-packed/`, con pesos MLP en `bfloat4_b`, atencion en `bfloat8_b` y el resto en `bf16`. La cuantizacion mantiene una divergencia media KL de 0,02118 frente a BF16 sobre 14.528 posiciones de referencia en ingles y coreano, y la generacion greedy coincide 32 de 32 con transformers (PCC por capa >= 0,999993).

Su relevancia es practica: permite ejecutar un modelo de razonamiento de la familia Phi-4 en hardware NPU de Tenstorrent con un stack propio (`tensix-runner` y `tensix-kernels`), con metricas publicadas de prefill, decode y consumo energetico por token en Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Phi-4-reasoning-plus (detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto); empaquetado Tensix en `bfp4-packed/` |
| Idiomas soportados | Ingles (segun metadatos); la evaluacion KL incluye texto de referencia en ingles y coreano |
| Licencia | MIT (coincide con el modelo original) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); safetensors como formato de repo; desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint microsoft/Phi-4-reasoning-plus, no un modelo entrenado desde cero. La cuantizacion aplica block floating point con precision diferenciada por modulo: `bfloat4_b` en las capas MLP, `bfloat8_b` en la atencion y `bf16` en el resto de tensores. Los pesos se reorganizan y empaquetan en tiles Tensix compatibles con TT-NN 0.83.0 y las librerias `tensix-runner` y `tensix-kernels`.

La evaluacion de calidad reportada es una divergencia KL media de 0,02118 frente a la referencia BF16, calculada sobre 14.528 posiciones de texto de referencia en ingles y coreano. La verificacion funcional se hizo con decodificacion greedy de 32 tokens, que coincide con la implementacion de transformers, y con una correlacion PCC por capa >= 0,999993. No se dispone de informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en los metadatos).
- Razonamiento de multiples pasos heredado de Phi-4-reasoning-plus, orientado a tareas que requieren cadenas de razonamiento largas.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tiles empaquetados y kernels TT-NN.
- Decodificacion greedy determinista verificada frente a transformers (32/32 coincidencias).
- Soporte de paralelismo de tensor (TP2 y TP4) en Blackhole con `tensix-runner`.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, vision, audio ni modo thinking explicito.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: el paquete `bfp4-packed/` esta disenado para ejecutarse directamente con `tensix-runner` sobre TT-QuietBox 2, con 2.360 tok/s de prefill y 41,10 tok/s de decode en un solo chip.
- Servicio de razonamiento en produccion con restricciones energeticas: el consumo medido es de 85,5 W y 1,951 J/token en un chip, lo que permite dimensionar coste energetico por consulta en despliegues de borde o centros de datos con presupuesto termico ajustado.
- Escalado horizontal con paralelismo de tensor: con 4 chips se alcanzan 4.210 tok/s de prefill y 79,44 tok/s de decode, adecuado para cargas de generacion concurrente en un nodo TT-QuietBox 2.
- Evaluacion y benchmarking de kernels: el modelo sirve como carga de referencia para validar kernels TT-NN y medir latencias pp512, tg128 y d4096 en Blackhole.
- Reutilizacion de pesos cuantizados en BF16: el desempaquetado con `tensix-bfp-gptq` permite inspeccionar la cuantizacion o usar los pesos en otros pipelines de transformers.
- Prototipado de modelos de razonamiento en hardware alternativo: util para equipos que quieren evaluar Phi-4-reasoning-plus fuera de GPU sin reentrenar ni recalibrar la cuantizacion.
- Generacion de texto en ingles con requisitos de reproducibilidad: la coincidencia greedy 32/32 con transformers facilita pruebas de regresion deterministas en CI.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP:

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,02118 |
| Posiciones evaluadas | 14.528 (ingles y coreano) |
| Coincidencia greedy con transformers | 32/32 |
| PCC minimo por capa | >= 0,999993 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, generaciones Wormhole y Blackhole.
- Tamano del paquete empaquetado: 11,040 GB en `bfp4-packed/`; el desempaquetado a BF16 ocupa mas y no se especifica su tamano exacto.
- Configuracion medida: Blackhole p300c en TT-QuietBox 2 con 1, 2 o 4 chips (TP2 y TP4).
- VRAM en GPU: no aplica al formato empaquetado; para ejecutar la version BF16 desempaquetada se necesitarian los requisitos del modelo base, no disponibles en la informacion proporcionada.
- No hay datos de ejecucion en GPU de consumo (RTX 4090 u otras).
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput y latencia: ver tabla de benchmarks (prefill hasta 4.210,72 tok/s y decode sostenido hasta 84,38 tok/s con 4 chips).
- Consumo: 85,5 W (1 chip), 167,2 W (2 chips) y 263,4 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Phi-4-reasoning-plus Tensix BFP4 | No disponible | No disponible | Tiles Tensix empaquetados (BFP4/BFP8/BF16) | MIT | Tenstorrent Tensix (Wormhole, Blackhole) |
| microsoft/Phi-4-reasoning-plus | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | BF16 (safetensors) | MIT | GPU / CPU |
| Otras cuantizaciones del mismo base (p. ej. GGUF o GPTQ) | No disponible | No disponible | GGUF, GPTQ, etc. | MIT | GPU / CPU |

La informacion disponible solo permite comparar con el modelo base y con cuantizaciones genericas del mismo checkpoint; no se proporcionan datos de rendimiento de esas alternativas.

## Limitaciones y advertencias

- Modelo declarado solo en ingles; el texto de referencia coreano se uso para medir KL, no implica soporte multilingue.
- La divergencia KL de 0,02118 frente a BF16 es no nula: puede haber degradacion en tareas de razonamiento largo o generacion extensa no cubiertas por la evaluacion de 32 tokens.
- La cuantizacion BFP4 afecta a las capas MLP, que suelen ser las mas sensibles a precision reducida; conviene validar la calidad en el dominio concreto de uso.
- El paquete esta acoplado al stack Tenstorrent (TT-NN 0.83.0, `tensix-runner`, `tensix-kernels` con commits concretos); cambios de version pueden romper la compatibilidad.
- No se documentan capacidades de tool calling, agentes ni function calling en la informacion disponible.
- No hay benchmarks de tareas publicados, por lo que no se puede comparar calidad con el modelo base en MMLU, HumanEval u otros.
- Proyecto comunitario independiente: no cuenta con soporte ni respaldo de Tenstorrent Inc.
- Licencia MIT heredada del modelo base; se debe citar microsoft/Phi-4-reasoning-plus y respetar el archivo NOTICE con las modificaciones.
- El recuento de parametros del repo no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
