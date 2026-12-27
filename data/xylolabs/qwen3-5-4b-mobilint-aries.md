# Xylolabs/Qwen3.5-4B-Mobilint-ARIES

## Resumen

Qwen3.5-4B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3.5-4B, empaquetado específicamente para la NPU Mobilint ARIES (MLA100). El proyecto lo mantiene Xylolabs Inc. (Jiyong Youn) como proyecto comunitario independiente, no afiliado a Mobilint, Inc., y se distribuye bajo licencia Apache-2.0. Su propósito es permitir la ejecución local del modelo Qwen3.5-4B sobre aceleradores NPU en lugar de GPUs convencionales, mediante el compilador `aries-open-compiler` y el runtime `aries-rt`.

El modelo base Qwen3.5-4B es un modelo causal de lenguaje con codificador de visión, desarrollado por Qwen, que combina Gated Delta Networks (GDN) con un Mixture of Experts disperso y entrenamiento temprano fusionado de visión y lenguaje. Según la model card del modelo base, declara soporte para 201 idiomas y dialectos, aunque las etiquetas de este repositorio concreto listan solo inglés, chino, coreano y multilingüe.

La relevancia para desarrolladores está en los dos bundles publicados: uno W8A16 de 5,56 GB y otro W4A16 con Hadamard+GPTQ de 4,48 GB. Sobre una MLA100 con PCIe 4.0 x8, el bundle W4A16 alcanza 16,83 tok/s con un primer token en 556 ms y un consumo de 24,2 W (1,44 J/token), con una pérdida de fidelidad frente a FP32 medida como KL de 0,0307 en WikiText-2 y MMLU de 72,90%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated Delta Networks (GDN) + Mixture of Experts disperso; modelo causal de lenguaje con codificador de visión (del modelo base) |
| Parametros totales | 4B (según el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8) y W4A16 mixed-W8 con Hadamard+GPTQ; formato `.mxqpack` empaquetado para NPU |
| Idiomas soportados | Etiquetas del repo: en, zh, ko, multilingual. Model base declara 201 idiomas y dialectos; `aries-rt` anterior a v0.1.5 rechaza ciertos textos en hindi, bengalí, vietnamita descompuesto y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para runtime `aries-rt`); el modelo base original está en safetensors para Transformers, vLLM, SGLang y KTransformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B combina Gated Delta Networks con un Mixture of Experts disperso, una arquitectura híbrida orientada a obtener alto throughput con baja latencia y coste de inferencia. La model card del modelo base menciona además entrenamiento temprano fusionado de tokens multimodales (visión y lenguaje) y escalado de reinforcement learning sobre entornos multimillonarios de agentes; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

El paquete de Xylolabs no modifica la arquitectura: el compilador `aries-open-compiler` produce ficheros `.mxqpack` que contienen los pesos cuantizados y planificados para la NPU MLA100. Hay dos variantes: una W8A16 con "Global8" (prefill batcheado por lotes de 8 cores con M=64) y otra W4A16 que combina cuantización mixta W8 con transformada de Hadamard y GPTQ. La rama de cuantización procede del repositorio `tensix-bfp-gptq` de Xylolabs.

## Capacidades

- Generación de texto y chat multi-turno (modo `--chat` en `aries-rt`).
- Razonamiento, código, matemáticas y comprensión visual según las capacidades declaradas del modelo base Qwen3.5-4B (el paquete `.mxqpack` está etiquetado como `text-generation`, por lo que la parte de visión no se menciona en este bundle).
- Soporte multilingüe: inglés, chino y coreano en las etiquetas del repo; el modelo base declara 201 idiomas y dialectos.
- No se documenta tool calling, function calling, modo agente ni razonamiento multi-paso en este paquete específico.
- No se mencionan capacidades de audio ni etiquetas think en la información disponible.

## Casos de uso

- Inferencia local sobre acelerador NPU: desplegar Qwen3.5-4B en una MLA100 para entornos con restricciones de energía y espacio, aprovechando el consumo medido de 24,2 W y 1,44 J/token del bundle W4A16.
- Sistemas embebidos con presupuesto de memoria reducido: usar el bundle W4A16 (2,94 GiB de DRAM en NPU) para ejecutar el modelo en placas con poca memoria dedicada.
- Generación de texto offline en kioscos o dispositivos de campo: latencia de 556 ms al primer token y 16,83 tok/s permiten respuestas interactivas sin depender de la nube.
- Chat interno con contexto multilingüe (inglés, chino, coreano): el modo `--chat` de `aries-rt` proporciona una interfaz de conversación lista para integrar en aplicaciones corporativas.
- Prototipado de agentes de código con `aries-rt`: la propia model card propone pasar el enlace a un agente de programación para automatizar la puesta en marcha, útil en pipelines de desarrollo interno.
- Evaluación comparativa de cuantización: el bundle W8A16 (KL 0,0016) sirve como referencia cuasi FP32 y el W4A16 (KL 0,0307) permite medir el coste real de cuantizar a 4 bits en tareas de texto y chat.

## Benchmarks y rendimiento

Métricas proporcionadas por la model card, medidas en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, Global8 con prefill M=64):

| Bundle | Precisión | Tamaño | DRAM NPU | Fidelidad vs FP32 | Rendimiento en MLA100 |
|---|---|---|---|---|---|
| `qwen35_4b_w8a16o16_global8.mxqpack` | W8A16 (Global8) | 5,56 GB | 3,95 GiB | Wiki KL 0,0016 (97,66% top-1); Chat KL 0,0016 (98,44% top-1) | 12,95 tok/s; TTFT@12 252,6 ms |
| `qwen35_4b_w4a16o16_had_gptq_mixedw8_global8.mxqpack` | W4A16 mixed-W8 Hadamard+GPTQ (Global8) | 4,48 GB | 2,94 GiB | Wiki KL 0,0307 (93,36% top-1); Chat KL 0,0367 (89,84% top-1); MMLU 72,90% | 16,83 tok/s (128 tokens tras prompt de 128); primer token 556 ms; 24,2 W; 1,44 J/token |

Evaluación sobre 256 tokens de WikiText-2 y prompts de chat EN+KO frente a FP32 de Hugging Face. Los ficheros de métricas, hashes SHA-256 y salidas en vivo están en `BENCHMARKS.md`, `MANIFEST` y el repositorio `npu-benchmarks`.

## Requisitos de hardware

- Acelerador específico: NPU Mobilint ARIES (MLA100), expuesta como `/dev/aries0`.
- Software obligatorio: `aries-open-driver` v0.1.1 o superior y `aries-rt` v0.1.5 o superior (versiones anteriores rechazan ciertos textos en hindi, bengalí y vietnamita/coreano descompuestos).
- DRAM en NPU: 3,95 GiB (W8A16) o 2,94 GiB (W4A16).
- Tamaño del repositorio: 10,0 GB.
- GPU recomendadas: no aplicable; el paquete `.mxqpack` no está pensado para GPUs A100, H100 ni RTX 4090. Para esas GPUs se usaría el modelo base Qwen/Qwen3.5-4B en safetensors con vLLM, SGLang o KTransformers.
- Despliegue: `aries-rt pack-llm <fichero>.mxqpack --chat --prompt ...` o `hf download Xylolabs/Qwen3.5-4B-Mobilint-ARIES --local-dir`.
- Latencia y throughput (MLA100, PCIe 4.0 x8): 12,95 tok/s y TTFT 252,6 ms en W8A16; 16,83 tok/s, primer token 556 ms, 24,2 W y 1,44 J/token en W4A16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / Runtime | Licencia | Rendimiento disponible |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Mobilint-ARIES | 4B | No disponible | `.mxqpack` / `aries-rt` (NPU MLA100) | Apache-2.0 | 16,83 tok/s W4A16, MMLU 72,90% |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | safetensors / Transformers, vLLM, SGLang, KTransformers | Apache-2.0 | No disponible en la información |
| Otras cuantizaciones GGUF de Qwen3.5-4B | No disponible | No disponible | GGUF / llama.cpp | No disponible | No disponible |

No hay en la información proporcionada modelos cuantizados comparables de otros fabricantes de NPU para esta misma base.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el paquete solo funciona en NPU Mobilint ARIES (MLA100) con drivers específicos; no es portable a GPUs genéricas.
- Requiere `aries-rt` v0.1.5 o superior; versiones anteriores rechazan algunos textos en hindi, bengalí, vietnamita descompuesto y coreano.
- La cuantización introduce pérdida de fidelidad: el bundle W4A16 cae a KL 0,0307 en WikiText-2 y 0,0367 en chat (frente a 0,0016 en W8A16), con 89,84% de coincidencia top-1 en chat.
- La cuantización W4A16 fue reemplazada el 2026-12-23; conviene verificar hashes con `MANIFEST` antes de producción.
- Etiquetas de idioma del repo (en, zh, ko, multilingual) son más restrictivas que las 201 lenguas declaradas por el modelo base; el soporte real de idiomas no está verificado en este bundle.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación comunitaria pública.
- Sesgos conocidos: no disponibles en la información proporcionada; el riesgo de alucinación inherente a modelos de 4B no está cuantificado en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc. y el proyecto es independiente y no afiliado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Repositorio del compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
