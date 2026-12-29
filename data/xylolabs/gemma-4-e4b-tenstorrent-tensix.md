# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` es una exportación cuantizada del modelo base `google/gemma-4-E4B` de Google, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent. No es un modelo nuevo: es una conversión de pesos a formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) dispuestos en teselas (tiles) nativas de Tensix, pensada para ejecutarse con el runtime `tensix-runner` (v0.4.0 o superior) sobre hardware Wormhole y Blackhole.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de tipo any-to-any (texto, imagen y audio) en silicio de Tenstorrent en lugar de GPU convencionales, con métricas publicadas de rendimiento, consumo y fidelidad numérica frente a BF16. El repositorio ocupa 16,0 GB e incluye dos carpetas de pesos: `bfp4-packed/` (11,775 GB) y `bfp8-packed/` (13,720 GB), con una divergencia KL media frente a BF16 de 0,05101 y 0,00186 respectivamente.

La información disponible es la de la model card del autor; los datos sobre arquitectura interna, número de parámetros, longitud de contexto o composición del entrenamiento del modelo base no aparecen en la información proporcionada y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E4B`; exportación con pesos en teselas Tensix y formatos `bfloat4_b`/`bfloat8_b`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atención y MLP; resto en `bf16`; cuantización de bloque (block-floating-point) con empaquetado en teselas |
| Idiomas soportados | no disponible (la evaluación KL cubre texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados en teselas Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a `bf16` mediante `tensix_bfp.packed unpack` |
| Pipeline | any-to-any (texto, imagen, audio) |
| Tamaño del repositorio | 16,0 GB |
| Runtime requerido | `tensix-runner` v0.4.0 o superior; kernels `tensix-kernels` v0.4.0; `ttnn 0.83.0` en los benchmarks |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base `google/gemma-4-E4B` (tipo de transformer, número de capas, dimensiones, mecanismos de atención ni si emplea mezcla de expertos). Lo que sí se documenta es el proceso de transformación aplicado por Xylolabs: los pesos de atención y MLP se convierten a formatos de bloque de coma flotante (`bfloat4_b` o `bfloat8_b`) y se empaquetan en teselas compatibles con Tensix, mientras el resto de tensores permanece en `bf16`. El pipeline declarado es `any-to-any`, lo que indica soporte multimodal de entrada y salida.

No hay datos sobre tokens de entrenamiento, composición del dataset, fases de RLHF o DPO, ni innovaciones de entrenamiento. La única métrica de fidelidad publicada es la divergencia KL media frente a BF16, calculada sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,05101 para BFP4 y 0,00186 para BFP8. Según la model card, BFP4 ahorra 1,9 GB y decodifica entre un 7 % y un 16 % más rápido en un solo chip, a costa de multiplicar por unas 27 la divergencia KL.

## Capacidades

- Generación de texto multimodal con pipeline `any-to-any`; la model card menciona ejecución con `--image` y `--audio` en Blackhole a partir de `tensix-runner` v0.4.0.
- Decodificación autoregresiva codiciosa verificada: las filas de benchmark coinciden con `transformers` en 32 de 32 tokens greedy.
- Ejecución en NPU Tensix con trazado de kernels (`--kernels`, `--trace`) y paralelismo de tensor por 2 y 4 chips (TP2, TP4).
- Soporte de decodificación en contexto largo: se reportan mediciones en `tg128` con profundidad 0 y profundidad 4096.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponibles en la información proporcionada.
- Idiomas: no se declara una lista oficial; la evaluación de calidad cubre inglés y coreano.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo any-to-any sobre TT-QuietBox 2 o tarjetas Blackhole p300c sin GPU, usando `tensix-runner run` con las carpetas `bfp8-packed/` o `bfp4-packed/`.
- Servicio de generación de texto con restricción de consumo: con BFP8 en un chip se miden 64,4 W y 1,091 J/token en `tg128` a profundidad 0, lo que encaja en despliegues con presupuesto energético estricto.
- Escalado por paralelismo de tensor: en TP4 con BFP8 se alcanzan 3.961 tok/s en `pp512` y 71,22 tok/s en `tg128` a profundidad 4096, útil para servir prefijos largos en lote 1.
- Evaluación de fidelidad de cuantización: comparar BFP4 y BFP8 frente a BF16 con la métrica KL publicada (0,05101 frente a 0,00186) antes de fijar el formato en producción.
- Integración en pipelines de agentes de código: la model card incluye un prompt listo para que un agente de programación descargue el repositorio y lo ejecute con `tensix-runner`, lo que facilita la automatización del despliegue.
- Prototipado con entrada de imagen y audio: las banderas `--image` y `--audio` permiten probar flujos multimodales en Blackhole con `tensix-runner` v0.4.0 o posterior.
- Investigación sobre formatos de bloque: el repositorio `tensix-bfp-gptq` permite desempaquetar a `bf16` y estudiar el impacto de `bfloat4_b`/`bfloat8_b` en la calidad de salida.

## Benchmarks y rendimiento

Rendimiento en Blackhole p300c (TT-QuietBox 2, lote 1, decodificación simple, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 chip trazado | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2 chips TP2 | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4 chips TP4 | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1 chip trazado | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp8-packed/` | 2 chips TP2 | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| `bfp8-packed/` | 4 chips TP4 | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |

Métricas de fidelidad:

| Carpeta | Formatos | Tamaño (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

La KL se calcula sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent; los benchmarks se han tomado en chips Blackhole p300c (TT-QuietBox 2). La model card cita también Wormhole como marca de Tenstorrent, sin datos de rendimiento para esa familia.
- Memoria: no se indica VRAM ni capacidad de memoria necesaria; los tamaños de pesos son 11,775 GB (BFP4) y 13,720 GB (BFP8), más el resto de tensores en `bf16`.
- Configuraciones medidas: 1 chip, 2 chips con TP2 y 4 chips con TP4.
- GPU consumer: no aplica; el formato está empaquetado en teselas Tensix y requiere `tensix-runner`. Para GPU habría que usar el modelo base `google/gemma-4-E4B` en su formato original.
- Despliegue: `tensix-runner` v0.4.0 o superior con `tensix-kernels` v0.4.0; descarga con `hf download`; desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks; la primera ejecución compila los kernels y tarda más.
- Potencia: entre 64,4 W (1 chip, BFP8) y 202,8 W (4 chips TP4, BFP8); energía por token entre 0,870 J/token (1 chip, BFP4) y 2,439 J/token (4 chips TP4, BFP8).

## Comparativa con modelos similares

| Modelo | Formato / destino | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` (BFP8) | Teselas Tensix, `bfloat8_b` | 13,720 GB | Apache 2.0 | KL 0,00186; 54,84 tok/s en 1 chip (tg128 d0) |
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` (BFP4) | Teselas Tensix, `bfloat4_b` | 11,775 GB | Apache 2.0 | KL 0,05101; 58,83 tok/s en 1 chip (tg128 d0) |
| `google/gemma-4-E4B` | Pesos originales del modelo base | no disponible | no disponible en la información proporcionada | Referencia de fidelidad BF16 frente a la que se mide la KL |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | No se proporcionan modelos comparables |

La comparativa se limita a las dos variantes de cuantización del propio repositorio y al modelo base; no hay datos de terceros en la información disponible.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,05101 frente a BF16, unas 27 veces mayor que BFP8 (0,00186); para tareas sensibles a la precisión conviene usar `bfp8-packed/`.
- El formato está empaquetado en teselas Tensix y no es portable a GPU ni a runtimes estándar como vLLM, llama.cpp u Ollama; requiere `tensix-runner` v0.4.0 o superior.
- La primera ejecución compila kernels y presenta mayor latencia; los datos de rendimiento corresponden a ejecuciones trazadas con versiones concretas de `tensix-runner` (fuentes del 15, 16 y 18 de diciembre de 2026) y `ttnn 0.83.0`, por lo que pueden variar con otras versiones.
- Los benchmarks son de lote 1 y decodificación simple; no hay datos de lote mayor ni de cargas concurrentes.
- La evaluación de calidad se limita a 8.176 posiciones de inglés y coreano; no hay cobertura declarada de otros idiomas ni de tareas de razonamiento, código o matemáticas.
- No se dispone de información sobre sesgos, tasa de alucinación, longitud de contexto efectiva ni restricciones adicionales de la licencia del modelo base.
- La licencia del repositorio es Apache 2.0, con los cambios listados en `NOTICE`; el proyecto es independiente y no está afiliado ni patrocinado por Tenstorrent Inc., cuyas marcas (Tenstorrent, Tensix, Blackhole, Wormhole) se mencionan solo a título identificativo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramientas de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face
