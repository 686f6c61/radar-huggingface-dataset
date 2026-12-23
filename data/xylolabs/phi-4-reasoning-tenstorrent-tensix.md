# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix es una cuantización de los pesos de microsoft/Phi-4-reasoning empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y su objetivo es hacer ejecutable el modelo de razonamiento de Microsoft sobre hardware Tensix mediante el stack tt-metal/ttnn y el runner tensix-runner.

El paquete usa block floating point: capas MLP en `bfloat4_b`, atención en `bfloat8_b` y el resto en `bf16`, con un tamaño total de 11,042 GB en el directorio `bfp4-packed/`. La cuantización mantiene una divergencia KL media de 0,01581 frente a BF16 sobre 14.528 posiciones de texto en inglés y coreano.

Es relevante porque ofrece una vía práctica de desplegar un modelo de razonamiento de la familia Phi-4 en hardware no GPU, con métricas de rendimiento y consumo publicadas para configuraciones de 1, 2 y 4 chips Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de microsoft/Phi-4-reasoning); empaquetado en tiles Tensix |
| Parametros totales | no disponible (el repo ocupa 11,0 GB en formato empaquetado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto) |
| Idiomas soportados | en (la evaluación KL incluye también texto en coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); conversión a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning, un transformer decoder-only orientado a razonamiento. Esta ficha no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base.

La innovación de esta versión es el esquema de cuantización block floating point específico para Tensix: las capas MLP se almacenan en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`, empaquetadas en tiles Tensix que el runtime tensix-runner consume directamente. La fidelidad se mide con divergencia KL media de 0,01581 frente a BF16 sobre 14.528 posiciones (WikiText-2 test y Wikipedia en coreano), y la decodificación greedy de 32 tokens coincide con transformers (32/32, PCC por capa >= 0,999992). Los pesos pueden desempaquetarse a BF16 con tensix-bfp-gptq.

## Capacidades

- Generación de texto en inglés con modo de razonamiento heredado de Phi-4-reasoning (etiquetas think en el modelo base).
- Razonamiento multi-paso y resolución de problemas, según las capacidades del modelo base.
- Generación de código y matemáticas, heredadas del modelo base.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Decodificación trazada (traced decode) en tensix-runner; MTP desactivado en las mediciones publicadas.
- No se documentan en esta ficha capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: desplegar Phi-4-reasoning en Blackhole o Wormhole usando tensix-runner y los tiles empaquetados, evitando GPUs NVIDIA.
- Servicio de bajo consumo energético: con 1 chip Blackhole se miden 91,2 W y 2,194 J/token en decodificación, adecuado para entornos con límite térmico o eléctrico.
- Escalado horizontal en TT-QuietBox 2: pasar de 1 a 2 o 4 chips eleva el prefill de 1.587 a 4.198 tok/s y la decodificación sostenida de 41,60 a 75,80 tok/s.
- Evaluación de cuantización block floating point: usar el paquete como referencia para estudiar el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 con la métrica KL publicada.
- Investigación en compiladores y kernels: servir como caso de prueba para tt-metal, ttnn y tensix-kernels con un modelo de razonamiento real.
- Desempaquetado a BF16 para validación cruzada: convertir `bfp4-packed/` a BF16 con tensix-bfp-gptq y comparar salidas con transformers.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| `bfp4-packed/` | 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| `bfp4-packed/` | 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Calidad de cuantización: KL media de 0,01581 frente a BF16 sobre 14.528 posiciones (WikiText-2 test y Wikipedia en coreano). Coincidencia greedy-32 con transformers: 32/32, PCC por capa >= 0,999992. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole p300c en TT-QuietBox 2.
- Tamaño en disco: 11,0 GB para `bfp4-packed/`; el desempaquetado a BF16 ocupa más espacio.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole, con límite de placa de 180 W.
- No cabe en GPU consumer: el formato está pensado para Tensix, no para CUDA.
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con `hf download`; conversión a BF16 con tensix-bfp-gptq.
- Latencia y throughput: ver tabla de benchmarks (prefill hasta 4.198 tok/s con 4 chips; decodificación sostenida hasta 75,80 tok/s).

## Comparativa con modelos similares

| Modelo | Formato | Hardware | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix | BFP4/BFP8 empaquetado Tensix | Tenstorrent Blackhole/Wormhole | MIT | Hasta 4.198 tok/s prefill y 75,80 tok/s decode con 4 chips |
| microsoft/Phi-4-reasoning | BF16 original | GPU/CPU | MIT | No disponible en esta ficha |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, AWQ, etc.) | GGUF/AWQ | GPU/CPU | MIT | No disponible en esta ficha |

## Limitaciones y advertencias

- Solo está disponible en inglés según la etiqueta de idioma; la evaluación KL incluye coreano, pero no se garantiza soporte multilingüe.
- La cuantización `bfloat4_b` en MLP introduce una divergencia KL de 0,01581 frente a BF16; puede afectar tareas sensibles a precisión.
- Requiere hardware Tenstorrent y el stack tt-metal/ttnn; no es ejecutable directamente en GPU NVIDIA o CPU sin desempaquetar a BF16.
- Las mediciones se hicieron con batch 1 y decodificación trazada sin MTP; el rendimiento con lotes mayores no está documentado.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación heredado del modelo base; no se documentan mitigaciones específicas en esta ficha.
- Licencia MIT, compatible con uso comercial, pero se debe citar microsoft/Phi-4-reasoning y respetar el NOTICE de modificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guía de ejecución: https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
