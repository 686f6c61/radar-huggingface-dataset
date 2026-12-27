# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix es una distribución de pesos cuantizados del modelo Qwen/Qwen2.5-7B-Instruct de Alibaba Qwen, empaquetados por Xylolabs específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: es un formato de pesos optimizado para el silicio Tensix, con cuantización en bloque de punto flotante (block floating point, BFP) en precisiones `bfloat4_b` y `bfloat8_b`, listo para ejecutarse vía `tt-metal`/`ttnn` y `tt-forge`.

El repositorio ofrece dos carpetas con una precisión cada una: `bfp4-packed` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`) con 6,269 GB empaquetados, y `bfp8-packed` (atención y MLP en `bfloat8_b`, resto en `bf16`) con 9,121 GB. Ambos formatos mantienen una divergencia de KL media frente a BF16 de 0,0470 (BFP4) y 0,00158 (BFP8), medida sobre 16.104 posiciones en inglés y coreano.

Su relevancia radica en que permite ejecutar un modelo instructivo de 7B parámetros en aceleradores Tenstorrent con decodificación trazada y throughput medido (hasta 102,11 tok/s sostenidos en 4 chips Blackhole con BFP4), con licencia Apache 2.0 heredada del modelo base. Está orientado a desarrolladores que evalúan despliegues en NPU alternativas a GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5, base Qwen/Qwen2.5-7B-Instruct); empaquetado en tiles Tensix |
| Parametros totales | 7 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base y del runner) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), capas residuales en `bf16`; generado con GPTQ (`tensix-bfp-gptq`) |
| Idiomas soportados | Inglés (según la model card); el benchmark de KL evalúa también coreano |
| Licencia | Apache 2.0 (misma que el modelo base; modificaciones en `NOTICE`) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); unpacka a BF16 con `tensix-bfp-gptq` |
| Tamano del repositorio | 13,2 GB |
| Hardware objetivo | Tenstorrent Tensix NPU (Wormhole, Blackhole) |
| Software requerido | `tt-metal`, `ttnn`, `tt-forge`, `tensix-runner`, `tensix-kernels` |
| Idioma de model card | `en` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros ajustado para instrucciones. Xylolabs no publica detalles adicionales sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la model card; esos datos corresponden al autor original, Qwen.

La innovación técnica reside en el formato de pesos: los tensores se empaquetan en "Tensix tiles" con una precisión de block floating point por carpeta, calibrados mediante GPTQ. En `bfp4-packed`, las capas MLP usan `bfloat4_b`, las de atención `bfloat8_b` y el resto `bf16`; en `bfp8-packed`, atención y MLP usan `bfloat8_b` con residuo en `bf16`. Se reporta que con decodificación greedy-32 coincide con `transformers` (31+1/32 en BFP4 con 1, 2 y 4 chips; 32/32 en BFP8; PCC mínimo por capa >= 0,999813). El flujo de despliegue usa `tensix-runner` con kernels de `tensix-kernels` sobre TT-NN 0.83.0 y decodificación trazada simple (MTP desactivado).

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento conversacional multi-turno (modelo instruct).
- Ejecución en NPU Tensix mediante tiles de block floating point con una precisión de cuantización seleccionable (BFP4 más compacto, BFP8 más fiel).
- Despliegue en 1, 2 o 4 chips Blackhole con escalado medido de throughput.
- Compatibilidad con el pipeline de `text-generation` de Hugging Face y con el ecosistema `tt-metal`/`ttnn`/`tt-forge`.
- Generación de código, matemáticas o tool calling: no se detalla en la información proporcionada; dichas capacidades dependerán del modelo base, no confirmadas en la model card.

## Casos de uso

- Investigación en NPU alternativas: usar `tensix-runner` y los pesos empaquetados para benchmarkear throughput y consumo energético en TT-QuietBox 2 (Blackhole p300c) frente a GPU; el modelo es adecuado porque la model card ofrece cifras reproducibles de prefill/decode y consumo en vatios.
- Prototipos de asistente en inglés de baja energía: desplegar `bfp4-packed` en 1 chip con 75,6 W de consumo y 1,305 J/token para aplicaciones coste-energía sensibles.
- Evaluación de compresión GPTQ/BFP: comparar la divergencia KL del propio pipeline (0,0470 en BFP4 y 0,00158 en BFP8) como referencia en experimentos de cuantización.
- Despliegue on-premise en hardware Tenstorrent Wormhole/Blackhole: integrar el modelo en entornos donde no se dispone de GPU NVIDIA pero sí de NPU Tensix.
- Benchmarking de kernels: usar el par de carpetas BFP4/BFP8 como pares de referencia para validar nuevas versiones de `tensix-kernels` y TT-NN (greedy-32 y PCC por capa).
- Validación de calidad multilingüe en coreano e inglés: el benchmark de KL cubre WikiText-2 test y Wikipedia en coreano, útil para comprobar degradaciones tras empaquetar.
- Flujos automatizados por agentes: la model card incluye un prompt listo para agentes de código que ejecutan el modelo vía `tensix-runner`, adecuado para pipelines de CI de modelos.

## Benchmarks y rendimiento

### Calidad (divergencia KL frente a BF16, 16.104 posiciones en inglés y coreano)

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 6,269 | 0,0470 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,121 | 0,00158 |

### Rendimiento en Blackhole (TT-QuietBox 2, p300c, batch 1, traced decode, MTP off)

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Condiciones declaradas: fuente `tensix-runner` del 2026-12-15 al 2026-12-18 y `tensix-kernels` del 2026-12-14 al 2026-12-17, sobre TT-NN 0.83.0. Coincidencia greedy-32 con `transformers`: 31+1/32 (BFP4, 1/2/4 chips) y 32/32 (BFP8, 1/2/4 chips); PCC mínimo por capa >= 0,999813.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Tenstorrent Tensix (Wormhole o Blackhole). No es ejecutable en GPU comercial ni CPU sin herramienta de unpack a BF16. El repo pesa 13,2 GB; la carpeta BFP4 empaquetada ocupa 6,269 GB y la BFP8 9,121 GB.
- Aceleradores recomendados: Blackhole p300c (180 W TDP) en configuraciones de 1, 2 o 4 chips (referencia TT-QuietBox 2). Rendimiento medido en esas configuraciones.
- GPU consumer: no aplica; el formato de tiles Tensix no se carga en CUDA. Es posible desempaquetar a BF16 (16 bits por peso, aproximadamente 14-15 GB de pesos) para inferencia estándar con herramientas no Tensix, aunque este flujo no está documentado como caso de uso oficial.
- Memoria: no se especifican requisitos de memoria de cada chip en la información disponible.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre `tt-metal`/`ttnn` (TT-NN 0.83.0). No se indican soportes oficiales de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: según la tabla anterior; en 1 chip BFP4 se obtienen 57,32 tok/s de decode y 4.277,98 tok/s de prefill; en 4 chips, 102,11 tok/s sostenidos con 214,9 W y 2,104 J/token. BFP8 reduce el consumo por chip (68,0 W en 1 chip) a costa de menor throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Acelerador | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix (BFP4) | 7B | No disponible | Tiles Tensix BFP4/BFP8 | Tenstorrent Blackhole/Wormhole | Apache 2.0 | Hasta 102,11 tok/s (4 chips); KL 0,0470 | HF, 21 descargas |
| Qwen/Qwen2.5-7B-Instruct (base en BF16) | 7B | No disponible en la información | safetensors BF16 | GPU/CPU | Apache 2.0 | Referencia de calidad (KL 0) | Ampliamente disponible en HF |
| Version GGUF/llama.cpp de Qwen2.5-7B-Instruct | 7B | No disponible | GGUF (Q4/Q8) | CPU/GPU consumer | Apache 2.0 | No comparable en datos aquí | Ampliamente distribuida en la comunidad |

No se han proporcionado comparaciones directas con modelos como Llama 3.1 8B Instruct o Mistral 7B Instruct en la información disponible; cualquier comparación numérica añadida sería especulativa.

## Limitaciones y advertencias

- Restricción de hardware severa: los pesos están empaquetados como tiles Tensix y solo son directamente utilizables en NPU Tenstorrent (Wormhole, Blackhole) mediante `tensix-runner`. No hay soporte documentado para CUDA.
- Cuantización agresiva en la variante BFP4: KL media de 0,0470 frente a BF16, notablemente mayor que el 0,00158 de BFP8; puede degradar tareas sensibles a calidad. La coincidencia greedy-32 fue 31+1/32 (BFP4) y 32/32 (BFP8).
- Cobertura de idiomas limitada en la model card: `language: [en]`, aunque el benchmark de KL incluye coreano. No hay confirmación de rendimiento en castellano.
- Riesgo de alucinación: inherente a modelos instruct de 7B, no evaluado en la model card; no se publican benchmarks de veracidad ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-7B-Instruct el uso está sujeto a las condiciones del modelo base (revisar `LICENSE` y `NOTICE` del repo). Las modificaciones de Xylolabs se documentan en `NOTICE`.
- Dependencia de versiones concretas: las cifras de rendimiento se validaron con TT-NN 0.83.0 y commits específicos de `tensix-runner`/`tensix-kernels` (diciembre de 2026); otra combinación puede alterar resultados.
- Proyecto comunitario independiente: la model card declara que no está afiliado ni respaldado por Tenstorrent Inc., por lo que el soporte y la estabilidad dependen de Xylolabs.
- Descargas muy bajas (21) y 0 likes: exposición mínima de la comunidad, con menos validación externa.
- El campo `base_model_relation: quantized` indica que es una cuantización; no añade conocimiento nuevo respecto al base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `./BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `./LICENSE` y `./NOTICE` dentro del repositorio de Hugging Face
