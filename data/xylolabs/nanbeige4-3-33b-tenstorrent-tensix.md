# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix es una version cuantizada del modelo base Nanbeige/Nanbeige4.3-33B, empaquetada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo original es un transformer de tipo Llama con 33.000 millones de parametros orientado a generacion de texto en ingles y chino, y esta variante lo redistribuye como tiles Tensix empaquetados con cuantizacion de bloques en punto flotante de 4 bits (`bfloat4_b`) en las capas de atencion y MLP, manteniendo el resto en `bf16`.

Su relevancia actual radica en que permite desplegar un modelo de 33B en hardware acelerador alternativo a las GPU de NVIDIA, con un tamano empaquetado de 22,1 GB y una divergencia media de KL de 0,0702 frente a BF16, medida sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano. El repositorio incluye datos de rendimiento en Blackhole (TT-QuietBox 2) con configuraciones de 1, 2 y 4 chips, asi como utilidades para desempaquetar los pesos a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tag `llama` del repo); detalles internos del modelo base no disponibles |
| Parametros totales | 33B (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` en atencion y MLP; resto en `bf16` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (safetensors); desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer de 33.000 millones de parametros, etiquetado como `llama` en los metadatos del repositorio, orientado a generacion de texto en ingles y chino. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion de esta variante es la cuantizacion y el empaquetado para Tenstorrent Tensix. Las capas de atencion y MLP se cuantizan a `bfloat4_b` (block floating point de 4 bits), mientras que el resto de pesos permanece en `bf16`. Los pesos se almacenan como tiles Tensix empaquetados en `bfp4-packed/`, con un tamano total de 22,092 GB. La fidelidad frente a BF16 se mide con una KL media de 0,0702 sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano. En inferencia, la coincidencia greedy-32 con transformers es de 30+2/32 en 1 y 4 chips y 31+1/32 en 2 chips, con PCC por capa >= 0,999987. El decode se ejecuta en modo "plain traced" con MTP desactivado.

## Capacidades

- Generacion de texto en ingles y chino.
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Ejecucion multi-chip con tensor parallelism (TP2 y TP4) en Blackhole.
- Desempaquetado a BF16 con `tensix-bfp-gptq` para inspeccion o uso fuera del empaquetado Tensix.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un LLM de 33B en hardware Tenstorrent: el modelo esta empaquetado especificamente para NPU Tensix (Wormhole, Blackhole) y se ejecuta con `tensix-runner`, lo que permite desplegar un modelo grande sin GPU de NVIDIA.
- Servicio de generacion de texto en ingles y chino: el modelo base cubre ambos idiomas, adecuado para asistentes o generacion de contenido bilingue.
- Despliegue de bajo consumo energetico: en Blackhole p300c con 1 chip el consumo medido es de 91,1 W con 3,976 J/token, lo que permite escenarios con restricciones termicas o de energia.
- Escalado con tensor parallelism: en configuraciones de 2 y 4 chips se alcanzan 37,48 y 46,05 tok/s en decode tg128 respectivamente, util para aumentar throughput en inferencia por lotes pequenos.
- Evaluacion de cuantizacion BFP4: el repositorio incluye la metrica KL frente a BF16 (0,0702) y la coincidencia greedy con transformers, util para validar la fidelidad de la cuantizacion en pipelines de investigacion.
- Prototipado en entornos de investigacion con NPU: la posibilidad de desempaquetar a BF16 con `tensix-bfp-gptq` permite comparar el modelo cuantizado con la version de referencia en el mismo entorno.
- Prefill de contexto largo: el rendimiento de prefill pp512 es de 711,76 tok/s en 1 chip y 627,00 tok/s en 4 chips, adecuado para cargar prompts extensos antes de la generacion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode "plain traced" con MTP desactivado:

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,0702 |
| Posiciones evaluadas | 16.220 (WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 (1 chip / 4 chips) | 30+2/32 |
| Coincidencia greedy-32 (2 chips) | 31+1/32 |
| PCC por capa | >= 0,999987 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole.
- Tamano empaquetado: 22,092 GB en `bfp4-packed/` (formato BFP4 con resto en BF16).
- Configuraciones probadas: Blackhole p300c con 1, 2 y 4 chips (TT-QuietBox 2), con limite de placa de 180 W.
- VRAM en GPU: no aplica; el modelo esta empaquetado para NPU Tensix. No se proporcionan requisitos de memoria para GPU.
- Software necesario: `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; `tensix-bfp-gptq` para desempaquetar a BF16.
- Rendimiento y latencia: ver tabla de benchmarks (prefill pp512 entre 627 y 711,76 tok/s; decode tg128 entre 22,62 y 46,05 tok/s segun numero de chips).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona "rivals" en `BENCHMARKS.md`, pero no se incluyen sus valores.

| Modelo | Parametros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix | 33B | No disponible | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | No disponible | Apache 2.0 | GPU / CPU (formato original) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0702 frente a BF16; la coincidencia greedy-32 con transformers es de 30+2/32 en 1 y 4 chips, no exacta.
- El modelo esta empaquetado exclusivamente para NPU Tenstorrent Tensix; no es directamente ejecutable en GPU o CPU sin desempaquetar a BF16.
- Solo soporta ingles y chino; no hay informacion sobre otros idiomas.
- No hay datos publicados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.
- El decode se ejecuta con MTP desactivado y en modo "plain traced"; no se reportan mejoras por decodificacion especulativa.
- Licencia Apache 2.0 con modificaciones documentadas en `NOTICE`; el proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o longitud de contexto maxima.
- El modelo tiene pocas descargas (69) y 0 likes en el momento de la consulta, lo que indica un uso comunitario muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
