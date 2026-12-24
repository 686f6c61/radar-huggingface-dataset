# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen
`Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix` es una cuantizacion de los pesos de `Qwen/Qwen2.5-7B-Instruct` empaquetada especificamente para los aceleradores NPU Tensix de Tenstorrent (familias Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente y no tiene vinculo oficial con Tenstorrent Inc. El modelo conserva la tarea de generacion de texto del original, pero los pesos se han convertido al formato de tiles Tensix con precisiones de bloque BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) para su ejecucion directa sobre TT-NN (`tt-metal`/`ttnn`).

El problema que resuelve es la brecha entre los checkpoints estandar de Hugging Face y el hardware Tensix: en lugar de exportar un GGUF o un safetensors generico, el repositorio ofrece carpetas ya empaquetadas (`bfp4-packed/` y `bfp8-packed/`) junto con el runner `tensix-runner`, de modo que un desarrollador puede cargar el modelo en una TT-QuietBox 2 sin pasar por una capa de conversion propia. El repositorio ocupa 13,2 GB y esta dividido en dos variantes: BFP4 (6,269 GB empaquetados) y BFP8 (9,121 GB empaquetados).

Su relevancia actual es practica: introduce cifras de rendimiento y energia medidas sobre Blackhole p300c (180 W TDP), con throughput de decodificacion de 44 a 102 tok/s segun variante y numero de chips, y proporciona metricas de fidelidad (KL frente a BF16) que permiten decidir entre la variante agresiva y la conservadora. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct, cuantizado a tiles Tensix); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 7B (modelo base; parametros exactos tras cuantizacion no disponibles) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16` (mean KL 0,0470 frente a BF16). BFP8: atencion y MLP en `bfloat8_b`, resto en `bf16` (mean KL 0,00158) |
| Idiomas soportados | En etiqueta oficial: `en`. Las metricas KL se midieron sobre texto en ingles y coreano, pero los idiomas declarados son solo ingles |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | Tiles Tensix empaquetados en safetensors por carpeta (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
El modelo es una conversion de pesos, no un reentrenamiento. La arquitectura subyacente es la de `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7B parametros para generacion de texto con soporte de instrucciones. Xylolabs aplica una cuantizacion post-entrenamiento con GPTQ sobre representaciones de bloque (block-floating-point) y empaqueta los pesos en tiles Tensix con una precision por carpeta, adaptada a los formatos nativos `bfloat4_b` y `bfloat8_b` de TT-NN (`tt-metal`/`ttnn`/`tt-forge`).

No hay datos de pretraining, RLHF ni dataset de ajuste posteriores al modelo base en la informacion disponible; el proceso consistio en cuantizar, empaquetar y validar. La validacion de fidelidad se hizo calculando la divergencia KL frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), obteniendo 0,0470 para BFP4 y 0,00158 para BFP8. Ademas se comprueba coincidencia greedy a 32 tokens frente a `transformers` (31 de 32 para BFP4, 32 de 32 para BFP8, con PCC minima por capa >= 0,999813). La ruta de ejecucion usa decodificacion trazada simple con MTP desactivado.

## Capacidades
- Generacion de texto y seguimiento de instrucciones, heredados del modelo base `Qwen2.5-7B-Instruct`.
- Razonamiento, codigo y matematicas: capacidades potenciales del modelo base; no hay evaluaciones especificas publicadas en la informacion proporcionada para esta cuantizacion.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0,83.0.
- Dos niveles de precision intercambiables: BFP4 para minimizar memoria y energia, BFP8 para maximizar fidelidad numerica.
- Desempaquetado a BF16 para inspeccion o ejecucion fuera del entorno Tensix con `tensix-bfp-gptq`.
- Capacidades multilingues: los idiomas declarados oficialmente se limitan al ingles, aunque las pruebas de KL incluyen coreano.
- Soporte de tool calling, function calling, agentes o modos de razonamiento tipo thinking: no disponible en la informacion proporcionada para este repositorio.

## Casos de uso
- Inferencia en NPU Tenstorrent en produccion: cargar `bfp8-packed/` con `tensix-runner` en una TT-QuietBox 2 con Blackhole para servir generacion de texto en ingles con fidelidad cercana a BF16 (KL 0,00158) y 44 tok/s en un solo chip.
- Escenarios con restriccion energetica: la variante BFP4 consume 1,305 J/token en un Blackhole a 75,6 W medidos, lo que la hace adecuada para despliegues con limite de potencia (edge, entornos de laboratorio o servidores con presupuesto termico estricto).
- Evaluacion de hardware: usar las metricas de prefill (pp512) y decode (tg128, d4096) como referencia reproducible para comparar configuraciones de 1, 2 y 4 chips antes de decidir el escalado de un cluster Tensix.
- Cuantizacion de bajo bit como banco de pruebas: comparar BFP4 y BFP8 sobre el mismo checkpoint para medir el impacto de `bfloat4_b` frente a `bfloat8_b` en calidad de salida (mean KL 0,0470 frente a 0,00158) y decidir el equilibrio precision/coste.
- Escalado de servicios de generacion en batch 1: en un cluster de 4 chips, la variante BFP4 alcanza 9.213,78 tok/s de prefill y 99,10 tok/s de decode (tg128), apropiado para aplicaciones interactivas con baja concurrencia y baja latencia.
- Reproducibilidad de investigacion: el repo permite desempaquetar a BF16 y verificar coincidencias greedy frente a `transformers`, util para audits de calidad de una cuantizacion o para adaptar el pipeline BFP a otros modelos.

## Benchmarks y rendimiento
El autor publica mediciones de fidelidad y de rendimiento en Blackhole (TT-QuietBox 2, p300c a 180 W TDP, batch 1, decodificacion trazada sin MTP). Los datos de KL frente a BF16 son:

| Variante | Mean KL frente a BF16 | Tamano empaquetado (GB) |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 0,0470 | 6,269 |
| BFP8 (`bfp8-packed/`) | 0,00158 | 9,121 |

Rendimiento medido en Blackhole:

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| BFP4 | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| BFP4 | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| BFP8 | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| BFP8 | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| BFP8 | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible; la unica comparacion con rivales se remite a `BENCHMARKS.md` del repositorio.

## Requisitos de hardware
- Hardware objetivo exclusivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. La memoria necesaria depende del hardware: 6,269 GB de pesos empaquetados para BFP4 y 9,121 GB para BFP8, mas las estructuras de ejecucion de TT-NN.
- Configuraciones medidas: Blackhole p300c (180 W TDP) en 1, 2 y 4 chips, en una TT-QuietBox 2.
- No cabe en GPUs de consumo (RTX 4090, etc.) en su formato nativo: los pesos son tiles Tensix y no hay kernels CUDA asociados en la informacion disponible. El desempaquetado a BF16 (`tensix-bfp-gptq`) permitiria, en principio, ejecutar con un runtime estandar, aunque no se documenta el procedimiento ni tasas de rendimiento.
- Despliegue: `tensix-runner` (incluye el comando `tensix-runner run`), `tensix-kernels` y TT-NN 0,83.0; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmark; con 1 chip BFP4 se obtienen 57,32 tok/s en decode tg128; con 4 chips, 99,10 tok/s. La energia por token oscila entre 1,305 J/tok (BFP4, 1 chip) y 2,562 J/tok (BFP8, 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión/formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix (BFP4 / BFP8) | 7B (base) | No disponible | `bfloat4_b`/`bfloat8_b` sobre tiles Tensix | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | BF16 safetensors | Apache 2.0 | GPU/CPU genéricas |
| Cuantizaciones GGUF/AWQ de Qwen2.5-7B-Instruct | 7B (base) | No disponible | 4-8 bits | Apache 2.0 (heredada) | CPU/GPU genéricas |

Nota: para las filas del modelo base y cuantizaciones genericas no dispongo de datos verificados en la informacion proporcionada; se listan como alternativas de la misma categoria. Los datos de rendimiento y fidelidad de la cuantizacion Xylolabs son los unicos verificados aqui.

## Limitaciones y advertencias
- Idiomas declarados: solo `en`. Aunque se evaluo la fidelidad KL sobre coreano, la documentacion no garantiza rendimiento multilingue.
- La cuantizacion BFP4 introduce una divergencia media de 0,0470 en KL frente a BF16 y una coincidencia greedy de 31/32 tokens; puede degradar tareas sensibles a precision numerica (matematicas finas, codigo con sintaxis estricta).
- El repositorio esta disenado para NPU Tensix; no se documenta ejecucion funcional en GPU, CPU ni runtimes estandar sin un proceso manual de desempaquetado.
- El proceso de ejecucion depende de versiones concretas de fuente: `tensix-runner` (2026-12-15 a 2026-12-18), `tensix-kernels` (2026-12-14 a 2026-12-17) y TT-NN 0,83.0; cambios de version pueden romper los benchmarks o la ejecucion.
- Las mediciones de rendimiento son en batch 1 y con decodificacion trazada sin MTP; el throughput con mayor concurrencia o con MTP no esta documentado.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: los del modelo base Qwen2.5-7B-Instruct; no se aportan evaluaciones de seguridad ni de sesgo en la informacion disponible.
- Poca traccion publica en el momento de la ficha: 22 descargas y 0 likes, por lo que el soporte comunitario y la madurez del ecosistema son limitados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo (enlace relativo no resuelto en la informacion disponible)
