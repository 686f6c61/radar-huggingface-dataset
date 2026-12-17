# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tensix-BFP4-MLP es una cuantización comunitaria del modelo microsoft/Phi-4-reasoning-plus, desarrollada por Xylolabs y empaquetada específicamente para las NPUs Tensix de Tenstorrent (Wormhole y Blackhole). El repositorio redistribuye los pesos del modelo original en formato de bloques empaquetados (`bfp4-packed/`), pensados para ejecutarse sobre la pila de software tt-metal/ttnn, no para transformers estándar.

La cuantización aplica `bfloat4_b` (block floating point de 4 bits) a las capas MLP y mantiene `bfloat8_b` en las capas de atención, dejando el resto de pesos en `bf16`. El repositorio empaquetado ocupa 11,0 GB y reporta una divergencia media de KL de 0,02118 frente al modelo en BF16, medida sobre 14.528 posiciones de texto de referencia en inglés y coreano.

El interés de esta ficha radica en que ofrece un punto de despliegue de bajo consumo para hardware Tenstorrent: con una sola Blackhole p300c (límite de placa de 180 W) se alcanzan 41,10 tok/s en decode tg128 y 2.360,40 tok/s en prefill pp512, con un consumo medido de 85,5 W. Es relevante para quienes evalúan alternativas de inferencia fuera de GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/Phi-4-reasoning-plus); no se detalla en la información disponible |
| Parametros totales | No disponible (el recuento de parámetros figura sin verificar) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`; pesos empaquetados en tiles Tensix |
| Idiomas soportados | Inglés (etiqueta `en`); las métricas de KL se evaluaron sobre inglés y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (11,040 GB); descompactable a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint microsoft/Phi-4-reasoning-plus. La información disponible no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento (tokens, composición del dataset, RLHF o DPO); únicamente consta que se trata de un modelo de generación de texto orientado a razonamiento, con etiqueta de idioma inglés.

La innovación técnica de este repositorio es el esquema de cuantización con block floating point orientado a Tensix: las capas MLP se cuantizan a 4 bits (`bfloat4_b`) y las capas de atención a 8 bits (`bfloat8_b`), manteniendo el resto en `bf16`. Los pesos se empaquetan en tiles nativos de Tensix para ejecutarse con tensix-runner y tensix-kernels sobre TT-NN 0.83.0. Según la model card, el decode greedy de 32 tokens coincide con transformers (32/32) y la PCC por capa es igual o superior a 0,999993, con una KL media de 0,02118 frente a BF16.

## Capacidades

- Generación de texto en inglés con modo de razonamiento heredado de Phi-4-reasoning-plus.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base está orientado a reasoning).
- Capacidades de código y matemáticas propias del modelo base (no se documentan métricas específicas en la información disponible).
- Inferencia en hardware Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Soporte de ejecución multi-chip con tensor parallelism (TP2 y TP4).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: [en]`.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue en NPUs Tenstorrent Blackhole: el paquete `bfp4-packed/` está pensado para ejecutarse directamente con tensix-runner sobre TT-QuietBox 2, con 1, 2 o 4 chips en TP, lo que permite servir el modelo sin GPU.
- Inferencia de bajo consumo energético: con una sola Blackhole p300c se miden 85,5 W y 1,951 J/tok en decode, adecuado para entornos con restricciones térmicas o de potencia.
- Evaluación de cuantización BFP4 en producción: permite comparar la calidad del modelo cuantizado (KL 0,02118 frente a BF16) antes de adoptar el esquema en otros modelos.
- Razonamiento asistido en entornos edge o de laboratorio: el modelo base está orientado a reasoning, por lo que puede usarse para tareas de análisis y resolución de problemas en inglés sobre hardware Tenstorrent.
- Investigación en compilación e inferencia: el repositorio sirve como referencia para empaquetado de tiles Tensix y kernels de atención y MLP cuantizados.
- Prototipado de pipelines de generación de texto: la coincidencia greedy 32/32 con transformers permite validar resultados frente a la implementación de referencia antes de migrar cargas de trabajo.
- Descompactado a BF16 para uso en transformers: mediante tensix-bfp-gptq se puede recuperar una versión BF16 del checkpoint para entornos sin NPU Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Calidad de la cuantización:

| Métrica | Valor |
|---|---|
| KL media frente a BF16 | 0,02118 |
| Posiciones evaluadas | 14.528 (inglés y coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa mínima | 0,999993 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); no está pensado para GPU convencional en su formato empaquetado.
- Tamaño del repositorio empaquetado: 11,0 GB en `bfp4-packed/`.
- Configuración mínima medida: 1 chip Blackhole p300c, 85,5 W, 41,10 tok/s en decode tg128.
- Configuración escalada: 2 chips (167,2 W, 68,55 tok/s) y 4 chips (263,4 W, 79,44 tok/s) con TP2 y TP4.
- VRAM estimada en GPU: no disponible; el repositorio no documenta despliegue en GPU.
- Despliegue: tensix-runner (`ce67aea` para 1 chip, `f80b900` para TP2/TP4) con tensix-kernels `02d7470` sobre TT-NN 0.83.0.
- Descompactado a BF16: posible con tensix-bfp-gptq, pero no se documentan requisitos de memoria para esa ruta.
- Latencia y throughput: ver tabla de benchmarks; el throughput sostenido en decode es de 43,80 tok/s con 1 chip y 84,38 tok/s con 4 chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Phi-4-reasoning-plus-Tensix-BFP4-MLP | No disponible (recuento sin verificar) | No disponible | MIT | Tenstorrent Tensix (Wormhole, Blackhole) | Hugging Face, 127 descargas |
| microsoft/Phi-4-reasoning-plus | No disponible en esta información | No disponible | MIT (según la model card) | GPU convencional | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning-plus (GGUF, AWQ, etc.) | No disponible | No disponible | MIT | CPU/GPU | No verificado en esta información |

La comparativa se limita al modelo base y a la versión BF16 descompactable; no se dispone de datos de benchmarks de tareas para comparar el rendimiento de razonamiento frente a alternativas.

## Limitaciones y advertencias

- El paquete está empaquetado para tiles Tensix y no se carga directamente con transformers pese a la etiqueta de librería; requiere tensix-runner o descompactado previo a BF16.
- La cuantización BFP4 introduce pérdida de calidad medible (KL 0,02118 frente a BF16); no se documenta el impacto en tareas de razonamiento de larga cadena.
- El modelo está etiquetado únicamente en inglés; el rendimiento en otros idiomas no está garantizado, aunque la evaluación de KL incluyó coreano.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en contextos largos.
- El recuento de parámetros figura sin verificar y no debe usarse para estimar tamaño de pesos ni VRAM.
- La licencia MIT permite uso comercial, pero se recomienda revisar el `NOTICE` por las modificaciones introducidas y citar el modelo original de Microsoft.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El repositorio tiene 127 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- La fecha de creación del repositorio (2026-11-13) y la actualización (2026-12-16) indican un proyecto reciente; conviene verificar la compatibilidad de versiones de tensix-runner y tensix-kernels antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
