# Xylolabs/Qwen3-32B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-32B-Tenstorrent-Tensix es una cuantizacion de Qwen/Qwen3-32B preparada por Xylolabs para ejecutarse en NPUs Tenstorrent Blackhole con arquitectura Tensix. El repositorio no contiene pesos en formato convencional (safetensors o GGUF), sino tiles Tensix empaquetados en `bfp4-packed/` con cuantizacion en bloque de punto flotante de 4 bits (`bfloat4_b`) aplicada a las capas de atencion y MLP, mientras el resto de tensores permanece en `bfloat16`. El tamano empaquetado del repositorio es de 20,678 GB.

El modelo resuelve un problema de despliegue concreto: llevar un transformer de 32.000 millones de parametros a hardware de inferencia no-GPU con presupuesto de memoria y potencia reducido. Segun la model card, la cuantizacion mantiene una KL media de 0,0533 respecto a BF16 y un top-1 del 90,61 % sobre 16.240 posiciones evaluadas en WikiText-2 y Wikipedia en coreano. Con 4 chips Blackhole se alcanzan 2.392,81 tok/s en prefill pp512 y 45,40 tok/s en decodificacion sostenida con 271,7 W de consumo.

Es relevante ahora porque el ecosistema de cuantizacion se esta desplazando mas alla de GGUF y AWQ hacia formatos especificos de acelerador, y este repositorio es un ejemplo trazable de ese patron: pesos empaquetados para un runtime propietario (`tensix-runner`), kernels abiertos (`tensix-kernels`) y una herramienta de desempaquetado a BF16 (`tensix-bfp-gptq`). El proyecto es comunitario e independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-32B (transformer decoder-only) cuantizado en tiles Tensix |
| Parametros totales | 32.000 millones (modelo base Qwen/Qwen3-32B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` en bloque (block-floating-point 4 bits) para atencion y MLP; `bf16` para el resto |
| Idiomas soportados | no disponible (la evaluacion cubre ingles via WikiText-2 y coreano via Wikipedia) |
| Licencia | Apache 2.0 |
| Formato de pesos | tiles Tensix empaquetados en `bfp4-packed/`; desempaquetable a BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3-32B, un transformer decoder-only de 32.000 millones de parametros. Este repositorio no reentrena ni hace ajuste fino: es una compresion post-entrenamiento con cuantizacion en bloque de punto flotante de 4 bits, usando el tipo `bfloat4_b` en las matrices de atencion y MLP. Los tensores restantes se conservan en `bfloat16` para limitar la degradacion numerica. El resultado se empaqueta como tiles compatibles con el flujo de ejecucion de TT-NN y los kernels Tensix.

La innovacion tecnica destacable es el propio formato de empaquetado y su cadena de herramientas. Segun la model card, el proceso de cuantizacion se documenta en el repositorio XylolabsInc/tensix-bfp-gptq, con una utilidad de desempaquetado a BF16 (`python -m tensix_bfp.packed unpack`). La evaluacion de calidad se hace frente al original en BF16 con KL media de 0,0533 y top-1 del 90,61 % sobre 16.240 posiciones en WikiText-2 y Wikipedia en coreano, en modo plano y con plantilla de chat. Para validar el runtime, se comprueba que una decodificacion codiciosa de 32 tokens coincide con `transformers` en los tres recuentos de chip probados (31+1/32 con 1 chip, 30+2/32 con 2 y 31+1/32 con 4), con una correlacion de Pearson por capa igual o superior a 0,999946.

No hay informacion sobre datos de entrenamiento, tokens procesados ni uso de RLHF o DPO en este repositorio, ya que los pesos derivan del modelo base publicado por Qwen.

## Capacidades

- Generacion de texto en modo plano y con plantilla de chat, segun los formatos evaluados en la model card.
- Procesamiento de contexto en dos fases explicitas: prefill (medido en pp512) y decodificacion autoregresiva (medidas tg128, d4096 y sostenida).
- Razonamiento y codigo heredados del modelo base Qwen3-32B; no hay evaluaciones especificas de esas capacidades en la informacion proporcionada.
- Soporte de decodificacion multi-token (MTP) presente en el modelo base, pero desactivada en las mediciones de rendimiento (decode trazado simple con MTP apagado).
- Despliegue en configuracion tensor-parallel de 1, 2 o 4 chips Blackhole, con topologia `FABRIC_1D_RING` en el caso de 4 chips.
- Capacidades multilingues: el modelo base soporta varios idiomas, pero este repositorio no publica una lista de idiomas soportados; la evaluacion cubre ingles y coreano.
- No se declaran capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia en infraestructura no-GPU: el modelo esta pensado para ejecutarse en NPUs Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels`. Es adecuado cuando se quiere servir un modelo de 32.000 millones de parametros sin depender de aceleradores CUDA, con un consumo medido de 90,4 W por chip a plena carga.
- Servicio de chat y generacion de texto en produccion: admite plantilla de chat y una decodificacion sostenida de 23,30 tok/s con 1 chip, 38,66 tok/s con 2 y 45,40 tok/s con 4 chips, suficiente para interfaces interactivas de baja concurrencia en modo batch 1.
- Evaluacion de rendimiento energetico: el repositorio publica tanto potencia (W) como energia por token (J/tok), de modo que sirve para comparar eficiencia entre configuraciones de 1, 2 y 4 chips (3,879, 4,224 y 5,984 J/tok respectivamente) en estudios de coste por token.
- Ajuste y realimentacion de modelos sobre hardware Tensix: la utilidad `tensix-bfp-gptq` permite desempaquetar `bfp4-packed/` a BF16, lo que hace utilizable este repositorio como base para inspeccionar la perdida numerica, comparar con el original o preparar variantes de cuantizacion.
- Investigacion sobre cuantizacion en bloque de punto flotante: al publicar KL media y top-1 frente a BF16 junto con el codigo de cuantizacion y desqempaquetado, el repositorio sirve de referencia reproducible para medir el coste de `bfloat4_b` en un modelo de 32.000 millones de parametros.
- Prototipado de pipelines de inferencia con trazado: los comandos documentados (`hf download` con `--include "bfp4-packed/*"` y `tensix-runner run ... --kernels`) permiten montar un pipeline de evaluacion minimo con un prompt de prueba, como se ilustra en la model card con la pregunta sobre la capital de Francia.

## Benchmarks y rendimiento

Calidad de la cuantizacion frente a BF16 (16.240 posiciones, WikiText-2 test y Wikipedia en coreano, plano y con plantilla de chat):

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,0533 |
| Top-1 (%) | 90,61 |
| Tamano empaquetado (GB) | 20,678 |

Rendimiento en Tenstorrent Blackhole (p300c, limite de placa 180 W, batch 1, decode trazado simple con MTP desactivado, TT-NN 0.83.0):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1.085,94 | 22,92 | 21,14 | 23,30 | 90,4 | 3,879 |
| 2 | 1.866,56 | 37,23 | 33,82 | 38,66 | 163,3 | 4,224 |
| 4 | 2.392,81 | 42,90 | 39,28 | 45,40 | 271,7 | 5,984 |

Validacion funcional: la decodificacion codiciosa de 32 tokens coincide con `transformers` en las tres configuraciones (31+1/32 con 1 chip, 30+2/32 con 2 chips, 31+1/32 con 4 chips), con correlacion de Pearson por capa igual o superior a 0,999946.

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de calidad se refieren al modelo base Qwen3-32B y no estan incluidas aqui.

## Requisitos de hardware

- Memoria: el repositorio empaquetado ocupa 20,678 GB. No se publica la VRAM ni la memoria de dispositivo necesaria para inferencia; los pesos van empaquetados como tiles y se ejecutan en memoria local del chip.
- Hardware objetivo: NPUs Tenstorrent Blackhole, concretamente TT-QuietBox 2 segun la model card. Las mediciones se hicieron en Blackhole p300c con limite de placa de 180 W.
- Configuraciones soportadas: 1 chip, 2 chips con tensor-parallel (TP2) y 4 chips con TP4 y topologia `FABRIC_1D_RING`.
- Compatibilidad con GPU de consumo: no aplica. El formato `bfp4-packed/` requiere el runtime Tensix; la model card no declara ejecucion en GPU NVIDIA o AMD.
- Despliegue: `tensix-runner` (cliente de ejecucion) mas `tensix-kernels` (kernels compilados contra TT-NN 0.83.0). El codigo de cuantizacion y desempaquetado esta en `tensix-bfp-gptq`.
- Latencia y throughput: prefill 1.085,94 a 2.392,81 tok/s; decodificacion de 22,92 a 45,40 tok/s segun el numero de chips; consumo entre 90,4 y 271,7 W y energia entre 3,879 y 5,984 J/tok. Todas las cifras son con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-Tenstorrent-Tensix | 32.000 M | no disponible | 45,40 tok/s con 4 chips Blackhole; KL 0,0533 a BF16 | Apache 2.0 | Hugging Face, pesos en tiles Tensix |
| Qwen/Qwen3-32B (original) | 32.000 M | no disponible | no disponible en este contexto | Apache 2.0 | Hugging Face, BF16 |
| Cuantizaciones GGUF de Qwen3-32B | 32.000 M | no disponible | no disponible en este contexto | segun el autor de la cuantizacion | amplia disponibilidad en ecosistema llama.cpp |

La comparativa se limita al modelo base y a la categoria general de cuantizaciones de Qwen3-32B; no hay datos publicados en la informacion proporcionada para comparar cifras de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Los pesos solo son directamente ejecutables en hardware Tenstorrent Blackhole con `tensix-runner` y `tensix-kernels`; para cualquier otro entorno hay que desempaquetar a BF16, lo que elimina la ventaja de tamano.
- El repositorio no es un modelo nuevo: toda la calidad y los sesgos del modelo base Qwen3-32B se heredan integros, y no se documentan sesgos especificos.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 32.000 millones de parametros; no hay evaluaciones de veracidad publicadas en la model card.
- La perdida numerica de la cuantizacion es medible: KL media de 0,0533 y top-1 del 90,61 %, es decir, aproximadamente un 9,4 % de discrepancias de predireccion comparadas con BF16 en el conjunto evaluado.
- No se publica longitud de contexto, compatibilidad con tool calling, lista completa de idiomas ni resultados de benchmarks estandar; el uso en produccion con esas funciones requiere validacion propia.
- Las mediciones de rendimiento son de batch 1 y decodificacion trazada con MTP desactivado; el throughput con lotes grandes no esta documentado.
- El proyecto es comunitario e independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 ampara los pesos, con modificaciones anotadas en `NOTICE`; conviene revisar ese archivo antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-32b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (BENCHMARKS.md): ./BENCHMARKS.md
