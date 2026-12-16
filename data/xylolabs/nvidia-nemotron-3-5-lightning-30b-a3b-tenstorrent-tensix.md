# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix es una cuantización de los pesos del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B (arquitectura híbrida de mezcla de expertos, 30.000 millones de parámetros totales y 3.000 millones activos por token) realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El repositorio empaqueta los pesos en tiles Tensix con formato de bloque de coma flotante (`bfp4-packed/`), con el objetivo de ejecutar el modelo sobre NPUs de Tenstorrent sin depender de GPUs NVIDIA.

La cuantización aplica `bfloat4_b` a los expertos enrutados, `bfloat8_b` a atención, Mamba-2 y experto compartido, y mantiene `bf16`/`fp32` en el resto de tensores. El resultado ocupa 19,554 GB empaquetados y presenta una divergencia media de KL de 0,0328 frente al modelo BF16 de referencia, medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. Se eliminan los tensores MTP opcionales (`num_nextn_predict_layers = 0`).

El proyecto es relevante porque demuestra una vía práctica de despliegue de modelos MoE de última generación sobre hardware no-GPU, con métricas de rendimiento y consumo energético publicadas para Blackhole p300c (hasta 116,21 tok/s en decodificación sostenida con TP2 y 0,977 J/token).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba-2 con mezcla de expertos (MoE) |
| Parametros totales | 30B (según denominación del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, Mamba-2, experto compartido), `bf16`/`fp32` (resto); block floating point (BFP) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); conversión a BF16 mediante `tensix-bfp-gptq` |
| Tamano del repositorio | 19,6 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina capas de atención con capas Mamba-2 (modelo de espacio de estados) y una capa MoE con 30B de parámetros totales y 3B activos por token. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la documentación del modelo base de NVIDIA.

La innovación técnica de esta ficha es el pipeline de cuantización de Xylolabs (`tensix-bfp-gptq`): convierte los pesos BF16 a bloques de coma flotante (`bfloat4_b`/`bfloat8_b`) y los empaqueta en el layout de tiles que consumen los núcleos Tensix, de modo que el modelo se ejecuta directamente sobre NPUs Wormhole y Blackhole mediante `tt-metal`, `ttnn` y `tt-forge`. Se excluyen los tensores MTP (multi-token prediction) opcionales, de forma que la decodificación se realiza en modo trazado simple sin predicción especulativa.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento y respuesta a instrucciones heredados del modelo base Nemotron 3.5 Lightning.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante el runtime `tensix-runner` y los kernels `tensix-kernels`.
- Soporte de paralelismo tensorial (TP2) en configuraciones de dos chips Blackhole.
- Decodificación en modo greedy verificada contra `transformers` (coincidencia 31+1/32 en un chip y 30+2/32 en TP2, con PCC por capa ≥ 0,999979).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para esta cuantización concreta.

## Casos de uso

- Inferencia en servidores con NPUs Tenstorrent: el modelo se ejecuta en TT-QuietBox 2 (Blackhole p300c) con `tensix-runner`, ofreciendo una alternativa a GPU para despliegues de texto en infraestructura propia.
- Procesamiento de bajo consumo energético: con 0,690 J/token en un chip y 0,977 J/token en TP2, es adecuado para entornos donde el coste energético por token es un criterio de selección.
- Evaluación de cuantización BFP: investigadores pueden medir el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 usando la métrica de KL publicada (0,0328) y reproducirla con `tensix-bfp-gptq`.
- Generación multilingüe en producción: cubre seis idiomas europeos y japonés, útil para asistentes de texto en aplicaciones con requisitos de idioma acotados.
- Prototipado de modelos MoE sobre hardware abierto: sirve como referencia para validar pipelines de conversión de pesos NVIDIA a tiles Tensix.
- Benchmarking de rendimiento en NPU: las métricas publicadas (pp512, tg128, d4096) permiten comparar configuraciones de uno y dos chips antes de desplegar.
- Investigación en decodificación paralela: aunque esta versión excluye MTP, el modelo base permite estudiar el impacto de la predicción multi-token frente al modo trazado simple.

## Benchmarks y rendimiento

Métricas de cuantización y rendimiento publicadas en la model card:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 (8.188 posiciones, WikiText-2 + Wikipedia coreano) | 0,0328 |
| Prefill pp512, 1 chip Blackhole | 854,89 tok/s |
| Decode tg128, 1 chip | 91,09 tok/s |
| Decode d4096, 1 chip | 89,80 tok/s |
| Decode sostenido tg, 1 chip | 97,74 tok/s |
| Consumo, 1 chip | 67,4 W |
| Energía, 1 chip | 0,690 J/tok |
| Prefill pp512, 2 chips (TP2) | 1.022,35 tok/s |
| Decode tg128, 2 chips (TP2) | 110,59 tok/s |
| Decode d4096, 2 chips (TP2) | 110,94 tok/s |
| Decode sostenido tg, 2 chips (TP2) | 116,21 tok/s |
| Consumo, 2 chips (TP2) | 113,5 W |
| Energía, 2 chips (TP2) | 0,977 J/tok |

Condiciones: Blackhole p300c con límite de placa de 180 W, batch 1, decodificación trazada simple (MTP desactivado), `tensix-runner` commit `ce67aea`, `tensix-kernels` commit `02d7470`, TT-NN 0.83.0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c y TT-QuietBox 2).
- Huella de almacenamiento: 19,554 GB empaquetados en `bfp4-packed/`.
- Configuración mínima probada: 1 chip Blackhole; escalado a 2 chips con paralelismo tensorial (TP2).
- Consumo medido: 67,4 W (1 chip) y 113,5 W (TP2), dentro del límite de placa de 180 W del p300c.
- No está pensado para ejecutarse en GPU consumer (RTX 4090, etc.) en este formato: los pesos están empaquetados como tiles Tensix y requieren el runtime `tensix-runner`.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; conversión a BF16 con `tensix-bfp-gptq` para inspección o uso fuera de Tenstorrent.
- Throughput medido: hasta 1.022,35 tok/s en prefill y 116,21 tok/s en decodificación sostenida con TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | openmdw-1.1 | NPUs Tenstorrent Wormhole/Blackhole | Hugging Face (19,6 GB) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | openmdw-1.1 | GPU (BF16) | Hugging Face |
| Otras cuantizaciones BFP/Tensix de modelos MoE de ~30B | no disponible | no disponible | no disponible | NPUs Tenstorrent | no disponible |

La comparativa se limita al modelo base y a la versión cuantizada; no se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia media de KL de 0,0328 frente a BF16; la calidad puede degradarse en tareas sensibles a precisión numérica.
- Los tensores MTP están excluidos, por lo que no se dispone de decodificación especulativa en esta versión.
- El formato de pesos es específico de Tenstorrent Tensix; no es directamente cargable en `transformers`, `vLLM`, `llama.cpp` ni Ollama sin conversión previa a BF16.
- No se documentan datos de sesgo, alucinación ni evaluación de seguridad para esta cuantización; deben heredarse del modelo base.
- La longitud de contexto no está indicada en la información disponible.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; los scripts auxiliares están bajo Apache 2.0.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El repositorio tiene 115 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Métricas detalladas: `BENCHMARKS.md` en el repositorio del modelo
