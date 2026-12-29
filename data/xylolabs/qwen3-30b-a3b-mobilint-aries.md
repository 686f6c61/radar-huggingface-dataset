# Xylolabs/Qwen3-30B-A3B-Mobilint-ARIES

## Resumen

Qwen3-30B-A3B-Mobilint-ARIES es un empaquetado en formato `.mxqpack` del modelo Qwen/Qwen3-30B-A3B, preparado por Xylolabs para ejecutarse sobre el acelerador NPU Mobilint ARIES (MLA100). Mantiene la arquitectura MoE del Qwen3-30B-A3B original: 30.000 millones de parámetros totales con unos 3.000 millones activos por token, lo que le permite ofrecer calidad de un modelo grande con un coste de cómputo por token propio de un modelo pequeño.

El pack aplica cuantización heterogénea orientada a memoria: expertos en 4 bits, atención en 6 bits y activaciones en 16 bits, con un tamaño final de 16,19 GB y un consumo de DRAM en NPU de 14,96 GiB. Según la model card, la pérdida KL frente al original en FP32 es de 0,0397 sobre WikiText-2 y 0,0283 en modo chat, con un top-1 del 93,0% y 91,8% respectivamente.

Su relevancia radica en que demuestra cómo un MoE de 30B puede ejecutarse en hardware de borde o embebido con NPU dedicada, a 10,74 tokens/s en decodificación y 18,2 W de potencia en decodificación, sin requerir GPU de datacenter. Es un artefacto de despliegue altamente específico, no un modelo generalista para vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3 MoE) |
| Parametros totales | 30B (aprox. 30.000 millones) |
| Parametros activos | 3B (aprox. 3.000 millones, MoE A3B) |
| Longitud de contexto | No disponible en la model card del pack (heredada de Qwen3-30B-A3B) |
| Tipos de cuantizacion | Expertos 4 bits, atencion 6 bits, activaciones 16 bits; <4,5 bits por peso de media |
| Idiomas soportados | No disponible (heredado de Qwen3-30B-A3B, multilingue en el original) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES/MLA100) |

## Arquitectura y entrenamiento

El checkpoint es una conversión cuantizada del Qwen/Qwen3-30B-A3B (commit `ad44e777bc` de Qwen), que emplea una arquitectura Mixture-of-Experts con 30B parámetros totales y ~3B activos por token. El pack no re-entrena el modelo: aplica cuantización post-entrenamiento con precisión diferenciada por componente (expertos 4 bits, atención 6 bits, activaciones 16 bits) y empaqueta los pesos en el formato `.mxqpack` consumible por el runtime `aries-rt` de Mobilint.

La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO del modelo base; esos detalles corresponden a la documentación oficial de Qwen3-30B-A3B. La innovación destacable del pack es el equilibrio precisión/memoria: pérdida KL de 0,0397 (WikiText-2) y 0,0283 (chat) respecto al FP32 original sobre 256 tokens, con top-1 del 93,0% y 91,8%, lo que permite cargar un MoE de 30B en ~15 GiB de DRAM de NPU.

## Capacidades

- Generación de texto y modo chat (`--chat` con prompt directo).
- Modo razonamiento ("thinking"): la card indica que `--thought-stub false` activa el pensamiento; por defecto responde directo sin cadena de razonamiento.
- Razonamiento, código, matemáticas y capacidades multilingües heredadas del Qwen3-30B-A3B original (no detalladas en la card del pack).
- Soporte de tool calling / function calling: no documentado en la model card del pack.
- Soporte de agentes multi-paso: no documentado; existe una "Quickstart with agents" orientada a que un agente programador ejecute el pack con el runtime.
- Capacidades de visión o audio: no soportadas (pipeline `text-generation`).
- Ejecución en NPU dedicada Mobilint ARIES (MLA100) con runtime `mblt-open-runtime` ≥ v0.8.0 y driver `aries-open-driver` ≥ v0.2.0 en Linux x86-64.

## Casos de uso

- Inferencia de un MoE de 30B en dispositivo con NPU de bajo consumo: el pack cabe en 14,96 GiB de DRAM y decodifica a 10,74 tok/s con 18,2 W de potencia en decodificación, lo que permite servir el modelo en cajas USB4 o edge boxes.
- Procesamiento de prompts largos en local: con 128 tokens de prompt el primer token tarda 11,4 s y luego decodifica a 10,74 tok/s, adecuado para tareas por lotes modestas donde la latencia de arranque no es crítica.
- Chat con modo razonamiento desactivado por defecto para respuestas rápidas y activación opcional de "thinking" para tareas que requieran cadena de razonamiento.
- Automatización de agentes programadores: la "Quickstart with agents" permite que un agente lance el runtime y consuma el pack sin intervención manual, encajando en pipelines de evaluación reproducibles.
- Demostraciones y benchmarking de compresión MoE: modelos con <4,5 bits por peso y métricas KL/top-1 publicadas permiten comparar cuantización NPU frente a GPU.
- Escenarios con restricciones de consumo eléctrico (18 W en decodificación) y sin GPU, como laboratorios, coche o cajas de cliente con NPU ARIES.

## Benchmarks y rendimiento

La model card publica métricas del pack (no del modelo base frente a terceros):

| Métrica | Valor |
|---|---|
| Pérdida KL WikiText-2 (256 tokens, vs FP32) | 0,0397 |
| Pérdida KL chat (256 tokens, vs FP32) | 0,0283 |
| Top-1 WikiText-2 | 93,0% |
| Top-1 chat | 91,8% |
| Velocidad decodificación (512 tokens tras 128 de prompt) | 10,74 tok/s |
| Time to first token | 11,4 s |
| Consumo en decodificación | 18,2 W |
| Tamaño de archivo | 16,19 GB |
| DRAM NPU | 14,96 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU: Mobilint ARIES (MLA100), requisito obligatorio; no es ejecutable en GPU generalista con este formato.
- Memoria: ≈14,96 GiB de DRAM dedicada en la NPU para cargar el pack `qwen3-30b-a3b-mla100.mxqpack` de 16,19 GB.
- Host: Linux x86-64 con `aries-open-driver` ≥ v0.2.0 y `aries-rt` de `mblt-open-runtime` ≥ v0.8.0.
- GPU recomendadas: no aplicables al pack; el modelo base Qwen3-30B-A3B puede ejecutarse en GPU (A100/H100/multi-GPU consumer) con el checkpoint FP o cuantizado estándar, pero este pack está hecho para NPU.
- Cabe en consumer GPU: no en el contexto de este pack; el original Qwen3-30B-A3B sí puede caber en GPU consumer de gama alta con cuantización 4 bits (fuera del alcance de esta card).
- Opciones de despliegue: `aries-rt pack-llm` del runtime propio, descarga con `hf download`; no soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,4 s para el primer token y 10,74 tok/s de decodificación en las condiciones de la card (512 tokens generados tras prompt de 128 tokens, dock USB4, lectura del prompt token a token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Mobilint-ARIES | 30B totales / ~3B activos | No disponible en la card del pack | `.mxqpack` para NPU Mobilint ARIES | Apache 2.0 |
| Qwen/Qwen3-30B-A3B (original) | 30B totales / ~3B activos | No disponible en esta información (heredado del modelo base) | safetensors, ejecutable en GPU con vLLM/TGI | Apache 2.0 |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables empaquetados para NPU Mobilint ARIES.

## Limitaciones y advertencias

- El pack está ligado al hardware Mobilint ARIES (MLA100) y al runtime `aries-rt`; no es portable a GPU ni a otros NPU sin reconversión.
- El prompt se procesa token a token, por lo que el time to first token (11,4 s para 128 tokens) es elevado y crece con la longitud de entrada.
- Pérdida de precisión por cuantización: con <4,5 bits por peso, top-1 cae del 100% al 93,0% (WikiText-2) y 91,8% (chat); puede haber degradación adicional en tareas sensibles fuera de esas métricas.
- Modo razonamiento desactivado por defecto ("thought-stub"); requiere flag explícito `--thought-stub false` para activarlo.
- Riesgo de alucinación del modelo base Qwen3-30B-A3B no cuantificado en la card; sin datos específicos de evaluación en tareas factuales o de seguridad.
- Idiomas y contexto no documentados en la card del pack; verificar frente a la card del modelo base antes de usarlo en producción multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la card aclara que el proyecto es comunitario y no está afiliado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc.
- Sin datos sobre sesgos, evaluación de seguridad ni soporte de tool calling/agentes multi-paso en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B/tree/ad44e777bcd18fa416d9da3bd8f70d33ebb85d39
- Runtime (mblt-open-runtime): https://github.com/XylolabsInc/mblt-open-runtime
- Driver (aries-open-driver): https://github.com/XylolabsInc/aries-open-driver
- Repositorio de assets/herramientas: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
