# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base ornith-ai/Ornith-1.5-9B (9B parametros, arquitectura de la familia Qwen3.5) realizada por Xylolabs para hardware Tenstorrent Tensix. El modelo transforma los pesos originales a tiles de punto flotante en bloque (block floating point) propios de Tensix, empaquetados en formato `bfloat4_b` y `bfloat8_b`, con el objetivo de ejecutar inferencia eficiente en aceleradores Tenstorrent (Blackhole y Wormhole) mediante el runtime `tensix-runner`.

El problema que resuelve es la brecha entre modelos de lenguaje de 9B y el hardware de inferencia de Tenstorrent: no existe soporte nativo en los frameworks habituales, y esta cuantizacion proporciona pesos listos para cargar en tiles Tensix con una perdida de fidelidad medida (KL medio de 0,0545 frente a BF16). Es relevante ahora porque el repositorio ocupa 9,6 GB y permite desplegar un modelo de 9B en un chip Blackhole p300c con 180 W TDP y unas 62 tok/s sostenidas en una sola chip, escalando a 130 tok/s con 4 chips.

La cuantizacion mantiene las entradas de DeltaNet, las Q/K/V de atencion y el MLP en `bfloat4_b`, las salidas de DeltaNet/atencion en `bfloat8_b` y el resto en BF16. Soporta solo ingles y coreano, y hereda la licencia MIT del modelo base con componentes Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 con componentes DeltaNet (atencion lineal hibrida) |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tensix block floating point: `bfloat4_b`, `bfloat8_b` y BF16 mixto, empaquetado en tiles Tensix (`bfp4-packed/`) |
| Idiomas soportados | en, ko |
| Licencia | MIT (base model); componentes Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | safetensors en tiles Tensix empaquetados (no GGUF estandar) |

## Arquitectura y entrenamiento

El modelo deriva de ornith-ai/Ornith-1.5-9B, que a su vez incorpora componentes de Qwen3.5. La arquitectura combina capas de atencion estandar con capas DeltaNet, un mecanismo de atencion lineal recurrente que reduce el coste de contexto largo. Los pesos se han transformado a tiles Tensix: las entradas de DeltaNet, las proyecciones Q/K/V y las capas MLP usan `bfloat4_b`; las salidas de DeltaNet y atencion usan `bfloat8_b`; el resto de tensores permanece en BF16. El formato de almacenamiento es el de tiles Tensix empaquetados, que pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

No se dispone de informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La cuantizacion reporta un KL medio de 0,0545 frente al modelo BF16 y una correlacion PCC de >= 0,999974 en las capas 0, 16 y 31, con decodificacion greedy coincidente con Transformers en 30 de 32 casos (1c/2c) y 31 de 32 (4c).

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y conversacion multi-turno (segun uso de `text-generation`).
- Capacidades de codigo y matematicas propias del modelo base Qwen3.5 (no documentadas explicitamente en la model card).
- Atencion lineal/DeltaNet para contexto largo con coste reducido.
- No se documenta soporte de tool calling, function calling, modo thinking ni vision en la informacion disponible.
- Despliegue nativo en hardware Tenstorrent Tensix (Blackhole/Wormhole) mediante `tensix-runner`.

## Casos de uso

- Inferencia en chips Tenstorrent Blackhole: cargar el modelo empaquetado con `tensix-runner` para servir generacion de texto en un TT-QuietBox 2, aprovechando las 62 tok/s sostenidas a 180 W en un solo chip.
- Prefill de alta velocidad: usar la tasa de pp512 de ~3.000 tok/s (1 chip) o ~5.550 tok/s (4 chips) para cargar prompts largos en aplicaciones interactivas.
- Servidores multichip: escalar a 4 chips en TP4 para alcanzar ~130 tok/s de decodificacion sostenida en cargas de produccion de un modelo de 9B.
- Evaluacion de cuantizacion BFP: comparar el KL de 0,0545 frente a BF16 para validar la fidelidad del modelo antes de adoptarlo en pipelines.
- Prototipado de agentes de codigo: usar el runtime con `tensix-runner run` para probar prompts y comparar decodificacion greedy con la version Transformers.
- Investigacion en atencion lineal: emplear la arquitectura hibrida DeltaNet/Qwen3.5 como base en entornos de bajo consumo energetico (1,246 J/tok en 1 chip).

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decode trazado, MTP desactivado, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano: repositorio de 9,6 GB empaquetado en `bfp4-packed/`; no se infiere VRAM de GPU a partir del recuento de parametros.
- GPU/accelerador recomendado: Tenstorrent Blackhole p300c (TT-QuietBox 2); tambien soportado en Wormhole segun los tags de hardware.
- No se documenta ejecucion en GPU consumer (RTX 4090, etc.).
- Despliegue: `tensix-runner` (v0.2.0 o superior) o desempaquetado a BF16 con `tensix-bfp-gptq` para cargar en Transformers.
- Latencia/throughput: ver tabla anterior; decodificacion greedy coincide con Transformers en 30-31 de 32 casos.
- Consumo: 77,7 W (1 chip), 131,7 W (2 chips), 236,2 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware de destino |
|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 | 9B | no disponible | MIT | Tenstorrent Tensix |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | MIT | GPU/CPU (BF16) |
| Componentes Qwen3.5 (upstream) | no disponible | no disponible | Apache 2.0 | GPU/CPU |

No hay datos de benchmarks de calidad comparativos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles y coreano; sin capacidades multilingues documentadas mas alla de esos idiomas.
- Riesgo de alucinacion propio de modelos de 9B; no se han publicado evaluaciones de factibilidad.
- La cuantizacion a BFP introduce perdida: KL medio de 0,0545 frente a BF16 y decodificacion greedy no idéntica en 1-2 de 32 casos.
- Requiere hardware Tenstorrent Tensix para el formato empaquetado; no es ejecutable directamente con llama.cpp, vLLM u Ollama.
- Licencia MIT heredada del base con componentes Qwen3.5 (Apache 2.0); revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- No se documenta soporte de tool calling ni modo thinking, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-9b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
