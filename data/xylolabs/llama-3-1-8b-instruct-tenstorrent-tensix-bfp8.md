# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una exportación cuantizada en block floating point (BFP) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: es el mismo transformer decoder de 8.000 millones de parámetros de Meta, con los pesos reorganizados en tiles y cuantizados a formatos `bfloat8_b` y `bfloat4_b` para ejecutarse sobre el stack `tt-metal`/`ttnn` mediante el runtime `tensix-runner`.

El problema que resuelve es la brecha entre un modelo de pesos estándar (safetensors en bf16) y el formato nativo de las NPU Tensix, que requieren tensores empaquetados en bloques con exponentes compartidos por tile. El repositorio ofrece dos variantes: `bfp8-packed` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,535 GB) y `bfp4-packed` (MLP gate/up en `bfloat4_b`, atención, MLP down y LM head en `bfloat8_b`, resto en `bf16`, 7,163 GB).

Es relevante para investigadores y desarrolladores que trabajan con aceleradores alternativos a GPU y quieren evaluar la fidelidad de la cuantización BFP: la variante `bfp8-packed` reporta una KL media de 0,00085 sobre 16.056 posiciones, y la `bfp4-packed` de 0,02282, lo que permite medir el coste de degradación por precisión en hardware real (Blackhole p300c).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1) con pesos empaquetados en tiles para NPU Tensix |
| Parametros totales | 8,03 mil millones (modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | `bfloat8_b` (bloque de 8 bits con exponente compartido), `bfloat4_b` (bloque de 4 bits), `bf16` para capas residuales |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (los ocho oficiales de Llama 3.1) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | Safetensors empaquetados en tiles (`bfp8-packed/`, `bfp4-packed/`); convertible a `bf16` mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct: un transformer decoder denso con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU en el MLP y embeddings rotatorios (RoPE). Meta lo entrenó sobre más de 15 billones de tokens con un pipeline de post-entrenamiento que incluye SFT, RLHF y DPO, lo que produce el comportamiento instructivo y el soporte de tool calling del modelo original.

La contribución de Xylolabs no es de entrenamiento, sino de formato y despliegue. Los pesos se reorganizan en tiles compatibles con el motor Tensix y se cuantizan con block floating point: cada bloque comparte un exponente y los mantisos se almacenan en 8 o 4 bits. El empaquetado se realiza con la herramienta `tensix-bfp-gptq`, que también permite desempaquetar a `bf16` para usarse en Transformers. La inferencia se ejecuta con `tensix-runner` (commit `e4361257` o posterior) sobre `ttnn 0.83.0`. En la variante `bfp4-packed` se usan esquemas mixtos (31+1/32 en 1 y 2 chips, 32/32 en TP4) para mantener la fidelidad numérica en las capas más sensibles.

## Capacidades

- Generación de texto instructiva en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento multi-paso y respuesta a instrucciones complejas, heredados del modelo base Instruct.
- Generación y edición de código, con soporte de lenguajes habituales del modelo base.
- Tool calling / function calling nativo en el formato de Llama 3.1.
- Uso en agentes y flujos multi-turno con contexto largo (hasta 128.000 tokens en el modelo original).
- Modo instructivo con plantilla de chat de Llama 3.1 (system/user/assistant).
- Inferencia en NPU Tensix (Wormhole y Blackhole) con tensor parallelism (TP2, TP4).
- Conversión bidireccional entre el formato empaquetado y `bf16` para depuración o ejecución en Transformers.
- No incluye visión, audio ni modo thinking explícito (no son capacidades del modelo base).

## Casos de uso

- Evaluación de fidelidad de cuantización BFP en hardware real: comparar `bfp8-packed` frente a `bfp4-packed` midiendo KL sobre WikiText-2 y Wikipedia en coreano, para decidir qué precisión es aceptable en producción.
- Despliegue en clústeres de NPU Tenstorrent: servir el modelo con `tensix-runner` en configuraciones de 1, 2 o 4 chips (TP2/TP4) para maximizar throughput (hasta 114,31 tokens/s en `bfp4-packed` con 4 chips) con un consumo de 245,8 W.
- Investigación en eficiencia energética: usar las métricas de J/tok publicadas (1,325 J/tok en `bfp4-packed` con 1 chip; 2,019 J/tok con 4 chips) para comparar el coste energético frente a GPU.
- Generación de código en pipelines internos: el modelo base soporta tool calling y plantilla de chat, por lo que puede integrarse en asistentes de desarrollo que corren sobre NPU en lugar de GPU.
- Atención al cliente multilingüe: los ocho idiomas oficiales y el contexto de 128.000 tokens permiten conversaciones multi-turno con historial extenso.
- Prototipado de agentes con razonamiento multi-paso: usar la variante `bfp8-packed` (KL 0,00085) cuando la fidelidad frente al modelo original sea crítica.
- Conversión y validación en Transformers: desempaquetar a `bf16` con `tensix_bfp.packed unpack` para ejecutar benchmarks de referencia o depurar diferencias numéricas.
- Educación y demostraciones de hardware alternativo: el Model Zoo de Xylolabs incluye una guía de ejecución paso a paso para mostrar el flujo completo desde la descarga hasta la inferencia en Tensix.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento en hardware Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`). No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed/` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Fidelidad de cuantización (KL media sobre 16.056 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; attn, MLP down y LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| `bfp8-packed/` | Attn y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

## Requisitos de hardware

- NPU Tensix de Tenstorrent (Wormhole o Blackhole). Los benchmarks publicados corresponden a Blackhole p300c en TT-QuietBox 2 (180 W TDP por chip).
- Configuraciones validadas: 1 chip, 2 chips en TP2 y 4 chips en TP4.
- Tamaño en disco de los pesos empaquetados: 7,163 GB (`bfp4-packed`) y 9,535 GB (`bfp8-packed`).
- No está pensado para ejecutarse en GPU consumer: el formato tile-packed y los kernels `bfloat8_b`/`bfloat4_b` son específicos de Tensix. Para GPU o CPU hay que desempaquetar a `bf16` (16 GB de pesos) y usar Transformers o vLLM.
- Despliegue nativo: `tensix-runner` (commit `e4361257` o posterior) con `ttnn 0.83.0` y `tt-metal`. Ejemplo: `tensix-runner run Llama-3.1-8B-Instruct-Tenstorrent-Tensix/bfp4-packed "What is the capital of France?"`.
- Despliegue en Transformers tras desempaquetar: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput y latencia medidos: entre 49,35 tok/s (1 chip, `bfp8-packed`, tg128) y 114,31 tok/s (4 chips, `bfp4-packed`, tg128); prefill pp512 entre 3.153 y 8.335 tok/s.
- Consumo: entre 88,7 W y 246,9 W según configuración y precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 | 8,03 B | 128.000 tokens (base) | Llama 3.1 Community | Hugging Face, 78 descargas | Pesos tile-packed para NPU Tensix, precisión BFP8/BFP4 |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Llama 3.1 Community | Hugging Face, ampliamente usado | Pesos `bf16` estándar, ejecutable en GPU/CPU con Transformers, vLLM, llama.cpp |
| Llama-3.1-8B-Instruct cuantizado GGUF (Q4_K_M, Q8_0) | 8,03 B | 128.000 tokens | Llama 3.1 Community | Múltiples repos comunitarios | Cuantización entera para llama.cpp/Ollama; ~4,9 GB en Q4_K_M |
| Llama-3.1-8B-Instruct AWQ / GPTQ (W4A16) | 8,03 B | 128.000 tokens | Llama 3.1 Community | Múltiples repos comunitarios | Cuantización para GPU con kernels específicos |

Frente al modelo original y a las cuantizaciones GGUF/AWQ, la diferencia clave es el target de hardware (NPU Tensix frente a GPU/CPU) y el esquema de cuantización (block floating point con exponente compartido por tile frente a cuantización entera por grupo). No hay comparativas de calidad publicadas frente a otros esquemas en la información disponible.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix; no es ejecutable directamente en GPU o CPU sin desempaquetar a `bf16`.
- Dependencia de versiones concretas: `tensix-runner` commit `e4361257` o posterior y `ttnn 0.83.0`; versiones distintas pueden romper la carga.
- La variante `bfp4-packed` introduce una KL media de 0,02282 frente al modelo original, notablemente superior a la de `bfp8-packed` (0,00085); puede degradar tareas sensibles a precisión numérica.
- Los benchmarks publicados son de throughput y latencia, no de calidad (no hay MMLU, HumanEval ni GSM8K en la información disponible).
- La licencia Llama 3.1 Community impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales para titulares) y obligaciones de atribución y política de uso aceptable.
- El modelo es un derivado no oficial de Meta: no está afiliado ni respaldado por Meta ni por Tenstorrent; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Al ser una cuantización del modelo base, hereda sus sesgos y su riesgo de alucinación; el proceso de cuantización puede amplificarlos en la variante `bfp4-packed`.
- El contexto de 128.000 tokens es teórico del modelo base; no se han publicado mediciones de rendimiento o fidelidad a esa longitud en el hardware Tensix.
- El repositorio tiene un tamaño de 15,6 GB, aunque cada carpeta empaquetada ocupa 7,163 GB o 9,535 GB; conviene descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks del repositorio: BENCHMARKS.md (en la raíz del repositorio de Hugging Face)
