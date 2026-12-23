# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix es una version cuantizada del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs y empaquetada especificamente para aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole). El modelo base es un transformer decoder-only de 7.000 millones de parametros con una ventana de contexto extendida a 1 millon de tokens, orientado a generacion de texto e instrucciones en ingles.

La aportacion principal de esta variante es el formato de pesos: tiles empaquetados de 32x32 en block floating point (bfloat4_b y bfloat8_b) que se cargan mediante el runtime `tensix-runner` o se desempaquetan a BF16 con `tensix-bfp-gptq`. Se ofrecen dos carpetas: BFP4 (6,269 GB empaquetados, KL medio de 0,03451 frente a BF16) y BFP8 (9,121 GB, KL medio de 0,00154), lo que permite elegir entre eficiencia de memoria y fidelidad numerica.

Es relevante ahora porque demuestra que un modelo de 7B con contexto de 1M puede ejecutarse en hardware NPU no convencional con consumo medido de 75,9 W en un solo chip Blackhole p300c y 59,07 tok/s en decodificacion, una alternativa de bajo consumo frente a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | Block floating point: bfloat4_b (MLP), bfloat8_b (atencion), resto BF16; carpetas bfp4-packed y bfp8-packed |
| Idiomas soportados | en (etiqueta oficial); la evaluacion KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles 32x32 (`tensix_pack.json`, `quant4.json`); desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only de 7B parametros afinado para instrucciones, con extension de contexto hasta 1 millon de tokens. Sobre ese checkpoint, Xylolabs aplica una cuantizacion post-entrenamiento a block floating point orientada a los kernels Tensix: los pesos se organizan en tiles de 32x32 y se cuantizan con formatos bfloat4_b y bfloat8_b segun el modulo.

En la carpeta BFP4, las capas MLP usan bfloat4_b, la atencion usa bfloat8_b y el resto de pesos permanece en BF16. En BFP8, tanto atencion como MLP usan bfloat8_b y el resto queda en BF16. La fidelidad se mide con divergencia KL frente al modelo BF16 sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para BFP4 y 0,00154 para BFP8. El runtime `tensix-runner` (v0.2.0 o superior) implementa Dual-Chunk Attention para manejar el contexto largo.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del checkpoint Instruct base.
- Ventana de contexto de 1M tokens en el modelo base, adecuada para documentos largos.
- Razonamiento multi-turno y seguimiento de instrucciones (variante Instruct).
- Capacidad de codigo y matematicas heredada de Qwen2.5-7B-Instruct (no se documentan benchmarks especificos en esta ficha).
- Ejecucion en NPUs Tenstorrent Tensix mediante `tensix-runner`, con modo trazado y modo eager (coincidencia exacta greedy 32/32 entre eager y trazado).
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para uso fuera del runtime Tensix.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en servidores con NPU Tenstorrent: el modelo BFP4 corre en un solo chip Blackhole p300c con 75,9 W de consumo de placa y 59,07 tok/s en `tg128`, util para despliegues donde la eficiencia energetica es prioritaria.
- Procesamiento de documentos muy largos: el contexto de 1M tokens del modelo base permite resumir o consultar contratos, informes o libros completos en una sola pasada sin troceado.
- Escalado horizontal en QuietBox 2: con dos chips se alcanzan 7.087,96 tok/s en prefill (`pp512`) y 77,72 tok/s en decodificacion, adecuado para servir varios usuarios concurrentes en un nodo.
- Prototipado en hardware abierto: `tensix-runner` v0.2.0 o superior carga las carpetas empaquetadas directamente, lo que simplifica experimentar con modelos de 7B en plataformas Tensix.
- Evaluacion comparativa de cuantizacion: las dos carpetas (BFP4 y BFP8) permiten medir el compromiso entre memoria (6,269 GB frente a 9,121 GB) y fidelidad (KL 0,03451 frente a 0,00154) en tareas reales.
- Integracion en pipelines de generacion de texto en ingles: el checkpoint Instruct base sirve para resumen, redaccion y respuesta a preguntas, siempre que el entorno de ejecucion sea compatible con el formato empaquetado o se desempaquete a BF16.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` de 2026-12-21, decodificacion trazada de usuario unico, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia de placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.309,19 | 59,07 | 54,72 | 59,61 | 75,9 W | 1,273 J/tok |
| `bfp4-packed/` | 2 | 7.087,96 | 77,72 | 70,91 | - | - | - |

Fidelidad numerica frente a BF16 (KL medio sobre 16.184 posiciones de ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,03451 |
| `bfp8-packed/` | 9,121 | 0,00154 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c; la model card menciona tambien Wormhole como marca registrada, aunque las mediciones son en Blackhole).
- Memoria: los pesos empaquetados ocupan 6,269 GB (BFP4) o 9,121 GB (BFP8); el repo completo suma 13,2 GB.
- Rendimiento en un chip Blackhole p300c: 4.309,19 tok/s en `pp512` y 59,07 tok/s en `tg128` con BFP4.
- Rendimiento en dos chips: 7.087,96 tok/s en `pp512` y 77,72 tok/s en `tg128` con BFP4.
- Consumo: 75,9 W de placa y 1,273 J/tok en un chip con BFP4.
- Despliegue: `tensix-runner` v0.2.0 o superior (Dual-Chunk Attention); descarga con `hf download` incluyendo `bfp4-packed/*`.
- Desempaquetado a BF16: `tensix-bfp-gptq`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni requisitos de VRAM en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix | 7B | 1M | Apache 2.0 | Tenstorrent Tensix (BFP4/BFP8) | 6,269-9,121 GB empaquetados; 59,07 tok/s en 1 chip Blackhole p300c |
| Qwen/Qwen2.5-7B-Instruct-1M | 7B | 1M | Apache 2.0 | GPU/CPU (BF16) | Modelo base sin cuantizar; referencia de fidelidad (KL 0) |
| Qwen2.5-7B-Instruct (sin 1M) | 7B | 128K (segun version estandar) | Apache 2.0 | GPU/CPU | Mismo tamano, contexto menor; no disponible en la informacion proporcionada para esta ficha |

No se dispone de datos de benchmarks de calidad para comparar directamente con alternativas; la unica comparacion cuantitativa documentada es la divergencia KL frente al modelo base BF16.

## Limitaciones y advertencias

- Idioma: la etiqueta oficial es solo `en`; la evaluacion KL incluye coreano, pero no se garantiza calidad multilingue en produccion.
- Fidelidad numerica: BFP4 introduce una divergencia KL media de 0,03451 frente a BF16, que puede degradar tareas sensibles a precision; BFP8 reduce el KL a 0,00154 a costa de mayor memoria.
- Riesgo de alucinacion: heredado del modelo base Qwen2.5-7B-Instruct-1M; no se documentan mitigaciones adicionales.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Dependencia de runtime: requiere `tensix-runner` v0.2.0 o superior para cargar los pesos empaquetados; fuera de Tensix es necesario desempaquetar a BF16 con `tensix-bfp-gptq`.
- Sin soporte documentado de tool calling, agentes, vision ni audio en esta variante.
- No se han publicado benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
