# Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix es una version cuantizada en block floating point (BFP) de Qwen/Qwen4-35B-A3B, preparada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y cubre el modelo de lenguaje, el codificador de vision (`model.visual.*`) y el modulo MTP base (`mtp.*`) del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35.000 millones de parametros (A3B, es decir, con unos 3.000 millones activos) sobre hardware Tenstorrent con precisiones de 4 y 8 bits en formato block floating point (`bfloat4_b` y `bfloat8_b`), reduciendo el repositorio a 64,2 GB y el paquete `bfp4-packed/` a 59,80 GiB. El modelo base Qwen4 apuesta por una arquitectura hibrida de atencion lineal y atencion dispersa con ventana de contexto nativa de 1.000.000 de tokens, orientada a cargas agenticas de largo horizonte.

El objetivo de esta publicacion es doble: servir como alternativa de despliegue en hardware no GPU y ofrecer pesos empaquetados por tiles (`tensix_pack.json`) listos para el runtime `tensix-runner`, con la posibilidad de desempaquetar a safetensors BF16 para usar `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de atencion lineal (GDN) y atencion dispersa, con MoE disperso, embeddings n-gram y modulo MTP; incluye codificador de vision ViT |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; `tensix-runner` limita la ejecucion a 2.048 tokens (prompt + respuesta) |
| Tipos de cuantizacion | Block floating point: `ttnn.bfloat4_b` (MoE enrutado y PLE) y `ttnn.bfloat8_b` (atencion densa, GDN, expertos compartidos, `lm_head` y ViT); tensores de control en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados por tiles (`bfp4-packed/`, `tensix_pack.json`); desempaquetables a safetensors BF16 para `transformers` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal (GDN, gated delta network) con atencion dispersa, lo que reduce el coste de cache KV y acelera la inferencia en secuencias largas hasta una ventana nativa de 1.000.000 de tokens. Sobre esa base se anade un bloque MoE disperso con expertos compartidos, embeddings n-gram para mejorar la calidad sin coste adicional de computo ni memoria de acelerador, y un modulo MTP (multi-token prediction) que habilita decodificacion especulativa.

La version de Xylolabs no reentrena el modelo: aplica una cuantizacion block floating point orientada a los tensor cores de Tensix, con precision `bfloat4_b` para las capas MoE enrutadas y PLE, `bfloat8_b` para atencion densa, GDN, expertos compartidos, `lm_head` y el ViT, y `bf16` para los tensores de control. Los pesos se almacenan empaquetados por tiles segun `tensix_pack.json`, y se distribuye tambien una utilidad (`python -m tensix_bfp.packed unpack`) para reconstruir safetensors BF16 compatibles con `transformers`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo decode plano y con soporte de MTP en el modelo base.
- Procesamiento multimodal de imagen y texto: el repositorio incluye el codificador de vision (`model.visual.*`) y el runtime admite la bandera `--image` desde `tensix-runner` v0.2.0.
- Razonamiento de largo horizonte y cargas agenticas, heredados del diseno de Qwen4 (ventana nativa de 1M de tokens en el modelo base).
- Capacidad MoE dispersa: solo se activan aproximadamente 3B de los 35B de parametros por token.
- Ejecucion en Tenstorrent Blackhole (p300c, TT-QuietBox 2) con paralelismo de tensor TP2 y TP4.
- Compatibilidad con el ecosistema Hugging Face Transformers, vLLM, SGLang y TokenSpeed tras desempaquetar los pesos a BF16.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada para esta variante concreta.

## Casos de uso

- Despliegue en hardware Tenstorrent: el paquete `bfp4-packed/` permite servir Qwen4-35B-A3B en Blackhole p300c con 1, 2 o 4 chips (TP2/TP4), con un consumo medido de 55,8 W a 1 chip y 188,2 W a 4 chips.
- Inferencia de bajo consumo energetico: a 1 chip se miden 0,756 J/token en decode, lo que hace viable el despliegue en entornos con restricciones termicas o de presupuesto electrico.
- Procesamiento de imagenes y texto en el borde: el codificador de vision incluido y la bandera `--image` de `tensix-runner` permiten consultas visuales (descripcion, VQA) sin GPU.
- Evaluacion y prototipado de cuantizacion BFP: las metricas publicadas de KL y top-1 frente a WikiText-2 y a un conjunto held-out permiten comparar la perdida de precision del formato `bfloat4_b`/`bfloat8_b` antes de adoptarlo en produccion.
- Flujos de agentes de contexto largo (modelo base): la ventana nativa de 1.000.000 de tokens de Qwen4 sirve para resumir documentos extensos y mantener estado de tareas prolongadas, siempre que se desempaquete a BF16 y se ejecute en un runtime sin el limite de 2.048 tokens de `tensix-runner`.
- Generacion de codigo y asistencia tecnica: el modelo base esta orientado a cargas de trabajo de conocimiento y productividad; puede integrarse en pipelines de desarrollo tras desempaquetar a BF16 y servir con vLLM o SGLang.
- Banco de pruebas de decodificacion especulativa: el modulo MTP incluido (`mtp.*`) permite experimentar con multi-token prediction y comparar su ganancia frente al decode plano medido en los benchmarks.

## Benchmarks y rendimiento

Calidad de la cuantizacion (paquete `bfp4-packed/`):

| Metrica | Valor |
|---|---|
| WikiText-2 KL | 0,100983 |
| WikiText-2 top-1 | 88,16 % |
| Held-out KL | 0,108900 |
| Held-out top-1 | 84,80 % |
| Vision encoder (109 lineales `bfloat8_b`), PCC medio | 0,997678 |
| Vision encoder, L2 relativo medio | 0,05672 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano sin MTP, kernels trazados, ttnn 0.83.0):

| Configuracion | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| Rejilla pre-pack (`bfp4`) | 1 | 1.453 | 74,38 | 73,88 | 55,8 | 0,756 |
| `bfp4-packed/` | 2 (TP2) | 538 | 61,23 | 77,81 | 99,5 | 1,279 |
| `bfp4-packed/` | 4 (TP4) | 1.802 | 70,86 | 78,29 | 188,2 | 2,403 |
| Rejilla pre-pack (`bfp4`) | 4 (TP4) | 1.852 | 75,38 | 75,42 | 178,3 | 2,364 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c; la model card cita Blackhole y Wormhole como marcas del ecosistema). No es un modelo para GPU convencional en su formato empaquetado.
- Tamano en disco: repositorio completo de 64,2 GB; paquete `bfp4-packed/` de 59,80 GiB.
- Configuraciones validadas: 1 chip (rejilla pre-pack), 2 chips en TP2 y 4 chips en TP4 con `bfp4-packed/`.
- VRAM en GPU: no disponible. Para GPU habria que desempaquetar a BF16 (safetensors) y usar `transformers`, vLLM, SGLang o TokenSpeed, pero no se publican requisitos de memoria en ese formato.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `hf download --include "bfp4-packed/*"`; alternativamente, desempaquetado con `python -m tensix_bfp.packed unpack` para `transformers`.
- Latencia y throughput: 74,38 tok/s en tg128 con un chip, 77,81 tok/s sostenidos en TP2 y 78,29 tok/s sostenidos en TP4; prefill pp512 de 1.453 tok/s (1 chip) y 1.802 tok/s (TP4).
- Consumo: 55,8 W a 1 chip, 99,5 W a 2 chips y 188,2 W a 4 chips, con 0,756 J/token en el caso de un chip.
- Limitacion de ejecucion: `tensix-runner` admite hasta 2.048 tokens entre prompt y respuesta, muy por debajo de la ventana nativa de 1.000.000 del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix | 35B totales, A3B activos | 1M nativo; 2.048 en `tensix-runner` | Apache 2.0 | Hugging Face, pesos BFP empaquetados | Cuantizado para Tensix, 64,2 GB de repo |
| Qwen/Qwen4-35B-A3B | 35B totales, A3B activos | 1M nativo | Apache 2.0 | Hugging Face, safetensors BF16 | Modelo base sin cuantizar; compatible con Transformers, vLLM, SGLang y TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | Servicio gestionado (Qwen Cloud) | Flagship ultra-disperso de la serie, orientado a agentes de largo horizonte |

No se dispone de datos de otros modelos comparables en la misma categoria de cuantizacion BFP para Tenstorrent en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: 0,100983 de KL y 88,16 % de top-1 en WikiText-2, y 84,80 % de top-1 en held-out.
- El runtime `tensix-runner` limita la ventana a 2.048 tokens (prompt y respuesta), lo que invalida en la practica los casos de contexto muy largo del modelo base salvo que se use otro runtime.
- Dependencia de hardware especifico: los pesos estan empaquetados por tiles para Tensix y no son directamente cargables en GPU; requieren desempaquetado a BF16.
- El proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idiomas soportados no documentados en la informacion disponible.
- Sesgos conocidos y tasas de alucinacion: no documentados en la informacion disponible; deben evaluarse en el modelo base Qwen/Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero los cambios respecto al modelo base se listan en `NOTICE` y deben conservarse las atribuciones.
- Los benchmarks de rendimiento se midieron con batch 1, decode plano sin MTP y kernels trazados; el throughput con MTP o lotes mayores no esta documentado.
- El repositorio figura con 0 descargas y 0 likes, y la model card cita el commit `e45bb9529f` del modelo base: conviene verificar la correspondencia exacta de pesos y configuracion antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-tenstorrent-tensix/
- Repositorio del runtime: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud (Qwen4-35B-A3B): https://www.qwencloud.com/models/qwen4-35b-a3b
