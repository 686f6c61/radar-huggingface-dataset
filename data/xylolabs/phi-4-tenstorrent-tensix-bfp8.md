# Xylolabs/phi-4-Tenstorrent-Tensix-BFP8

## Resumen

phi-4-Tenstorrent-Tensix-BFP8 es una cuantización comunitaria de microsoft/phi-4 empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La desarrolla Xylolabs, un proyecto independiente no afiliado a Tenstorrent Inc., y publica los pesos en dos variantes de bloques de coma flotante (BFP4 y BFP8) con el resto de capas en bf16.

El objetivo es ejecutar un modelo Phi-4 de 14 700 millones de parámetros sobre aceleradores Tenstorrent usando el runtime tensix-runner y los kernels tensix-kernels, en lugar de GPUs NVIDIA. El repositorio ocupa 26,0 GB e incluye carpetas bfp4-packed (11,563 GB empaquetados) y bfp8-packed (16,544 GB empaquetados), además del desmpaquetado a BF16 mediante tensix-bfp-gptq.

Es relevante ahora porque demuestra que el formato block-floating-point (bfloat4_b/bfloat8_b) permite servir modelos de 14B en Blackhole p300c con un consumo de 87 W a un chip y 65,97 tokens/s en configuración de 4 chips, con una divergencia KL media de 0,00071 (BFP8) frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: microsoft/phi-4), con pesos cuantizados en block-floating-point Tensix |
| Parametros totales | No disponible (recuento sin verificar; no se debe inferir tamaño de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de phi-4) |
| Tipos de cuantizacion | BFP4: attention y MLP gate/up en bfloat4_b, MLP down en bfloat8_b, resto bf16. BFP8: attention y MLP en bfloat8_b, resto bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (coincide con el modelo base) |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); desmpaquetado a BF16 |

## Arquitectura y entrenamiento

El modelo base es microsoft/phi-4, un transformer decoder-only denso de aproximadamente 14B parámetros. Esta versión no reentrena el modelo: aplica una cuantización GPTQ-like en formato block-floating-point nativo de los núcleos Tensix, donde las capas de atención y MLP gate/up usan bloques bfloat4_b (o bfloat8_b en la variante BFP8) y la capa down del MLP usa bfloat8_b, manteniendo el resto en bf16. Los pesos se empaquetan para su ejecución directa con tt-metal/ttnn y tt-forge.

En términos de fidelidad, la divergencia KL media reportada por el autor es 0,02224 para BFP4 y 0,00071 para BFP8, medida sobre 16 280 posiciones en texto inglés y coreano (WikiText-2 test y Wikipedia coreana), tanto en modo plano como con plantilla de chat. La comprobación greedy-32 coincide con transformers (31+1/32 o 32/32, con PCC mínimo por capa ≥ 0,999992). No se proporcionan datos sobre dataset de entrenamiento, RLHF/DPO ni innovaciones en decodificación especulativa (MTP desactivado en las mediciones).

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`.
- Razonamiento, matemáticas y generación de código heredados de microsoft/phi-4.
- Ejecución sobre NPU Tensix de Tenstorrent usando tensix-runner y tensix-kernels.
- Desmpaquetado a BF16 para inspección, evaluación o ejecución en otro runtime.
- Perfilado de rendimiento en TT-QuietBox 2 (1, 2 y 4 chips Blackhole p300c).
- Plantillas de chat soportadas (las pruebas KL incluyen modo chat-templated).
- No se documentan capacidades multimodales, audio ni tool calling específicas en esta versión.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un modelo de 14B en Wormhole o Blackhole sin GPU NVIDIA, usando tensix-runner y los pesos empaquetados directamente.
- Servicio de bajo consumo en borde: en Blackhole p300c con un chip y BFP4 se obtienen 40,36 tok/s con 87 W, adecuado para entornos con límite térmico o energético estricto (2,115 J/tok).
- Escalado horizontal en TT-QuietBox 2: configuración de 4 chips alcanza 65,25 tok/s en BFP4 y 65,97 tok/s en BFP8, útil para atender varias sesiones concurrentes.
- Evaluación de fidelidad de cuantización: comparar KL media (0,00071 vs 0,02224) entre BFP8 y BFP4 para decidir el compromiso precisión/rendimiento antes de producción.
- Investigación en formatos block-floating-point: uso de los pesos empaquetados y del desmpaquetado a BF16 para experimentar con bfloat4_b/bfloat8_b en arquitecturas Tenstorrent.
- Pipelines de inferencia en entornos con restricciones de licencia permisivas: la licencia MIT permite integrar el modelo y las modificaciones documentadas en NOTICE dentro de productos comerciales.

## Benchmarks y rendimiento

Rendimiento sobre Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W TDP, batch 1, decodificación trazada sin MTP, tt-metal/ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| bfp4-packed | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| bfp4-packed | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |
| bfp8-packed | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| bfp8-packed | 2 | 3.185,27 | 51,14 | 47,16 | 52,57 | 162,2 | 3,086 |
| bfp8-packed | 4 | 4.063,34 | 65,97 | 56,17 | 69,77 | 271,0 | 3,884 |

Fidelidad frente al modelo original:

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| bfp4-packed | 11,563 | 0,02224 |
| bfp8-packed | 16,544 | 0,00071 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión cuantizada.

## Requisitos de hardware

- Hardware específico: NPU Tensix de Tenstorrent, en concreto Wormhole y Blackhole (probado en TT-QuietBox 2 con p300c de 180 W TDP y relojes de fábrica).
- No se distribuye para GPU NVIDIA/AMD ni para CPU; el repositorio contiene pesos Tensix empaquetados.
- Tamaño de pesos empaquetados: 11,563 GB (BFP4) y 16,544 GB (BFP8); el repositorio completo ocupa 26,0 GB.
- VRAM estimada: no disponible (no aplica; depende del modelo de NPU Tenstorrent y del número de chips).
- Configuraciones escalables de 1, 2 y 4 chips Blackhole.
- Software requerido: tensix-runner, tensix-kernels v0.3.0, tt-metal/ttnn 0.83.0, tensix-bfp-gptq para desmpaquetar a BF16.
- Latencia y throughput estimados: ver tabla de benchmarks (tg128 de 30,12 a 65,97 tok/s según carpeta y número de chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento |
|---|---|---|---|---|---|
| phi-4-Tenstorrent-Tensix-BFP4 | No disponible (base 14B) | No disponible | MIT | Tensix Tenstorrent | tg128 40,36 (1 chip) / 65,25 (4 chips) |
| phi-4-Tenstorrent-Tensix-BFP8 | No disponible (base 14B) | No disponible | MIT | Tensix Tenstorrent | tg128 30,12 (1 chip) / 65,97 (4 chips) |
| microsoft/phi-4 (base) | ~14B | No disponible en la informacion | MIT | GPU NVIDIA/AMD, CPU | No disponible en la informacion |

No se dispone de comparativas con otras cuantizaciones Tensix o con variantes GGUF/AWQ/Q4 en los datos proporcionados.

## Limitaciones y advertencias

- Solo admite inglés; las pruebas de fidelidad KL usan también coreano, pero la model card declara únicamente `en`.
- Requiere hardware Tenstorrent específico (Wormhole/Blackhole); no es ejecutable en GPU convencional sin un flujo de desmpaquetado y recarga externo.
- La variante BFP4 introduce una divergencia KL media de 0,02224, unas 31 veces mayor que BFP8 (0,00071), lo que puede afectar a tareas sensibles a la precisión.
- El recuento de parámetros del repositorio está sin verificar según la información disponible; no se debe inferir tamaño de pesos ni requisitos de memoria a partir de él.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia MIT es permisiva, pero las modificaciones están documentadas en NOTICE y se debe citar microsoft/phi-4.
- Riesgo de alucinación inherente al modelo base Phi-4; no se han publicado evaluaciones de seguridad ni de sesgo para esta cuantización.
- Los datos de rendimiento corresponden a versiones concretas de tensix-runner, tensix-kernels y tt-metal/ttnn (fechas 2026-12-13 a 2026-12-17); cambios de versión pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/microsoft/phi-4
