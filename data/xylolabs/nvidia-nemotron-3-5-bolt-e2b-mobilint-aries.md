# Xylolabs/NVIDIA-Nemotron-3.5-Bolt-E2B-Mobilint-ARIES

## Resumen
Xylolabs/NVIDIA-Nemotron-3.5-Bolt-E2B-Mobilint-ARIES es una compilación cuantizada en formato `.mxqpack` del modelo de texto NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, preparada específicamente para la NPU Mobilint ARIES (MLA100). El modelo emplea 8 bits para los pesos y 16 bits para las activaciones (W8A16) e incluye un pack de 5,15 GB orientado a inferencia local sobre aceleradores de bajo consumo. Está publicado por Xylolabs, es un proyecto comunitario independiente y no está afiliado a Mobilint.

El paquete resuelve el problema de ejecutar un modelo Nemotron de la serie Bolt/E2B sobre hardware NPU especializado sin necesidad de conversiones manuales: junto al archivo `.mxqpack` se distribuyen el manifiesto y las herramientas de ejecución (`aries-rt`) que permiten lanzar inferencia con `pack-llm`. Según la model card, el modelo rinde 18,89 tokens/s en decodificación, 343 ms hasta el primer token y 21,3 W de consumo en decodificación, con una divergencia KL de 0,0040 frente al original FP32 en 256 tokens y un top-1 del 97,3%.

La ficha se centra en el artefacto cuantizado y en sus requisitos de ejecución. Los datos de entrenamiento, la arquitectura interna y el número exacto de parámetros no se detallan en la información disponible y se marcan como no disponibles. La licencia es OpenMDW-1.1, la misma que la del modelo original, y la model card indica que el original se post-entrena a partir de Gemma 4 (Apache 2.0).

## Especificaciones tecnicas

| Parameter | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base NVIDIA-Nemotron-3.5-Bolt-E2B-BF16; el pack es W8A16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (8 bits en pesos, 16 bits en activaciones) empaquetado en `.mxqpack` (`global8`) |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | OpenMDW-1.1 (etiqueta `license: other`) |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES) |
| Tamano del archivo principal | 5,15 GB |
| DRAM de NPU | 2,17 GiB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (revision a72c56a64f) |
| Libreria / pipeline | mobilint, text-generation |

## Arquitectura y entrenamiento
No se han publicado detalles de arquitectura en la información disponible. La model card indica que el paquete está generado a partir del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` y que el modelo original se post-entrena a partir de Gemma 4 (licencia Apache 2.0). Las etiquetas del repositorio incluyen `gemma4`, `nemotron`, `mobilint`, `aries`, `mla100`, `npu`, `mxqpack` y `quantized`.

El proceso de cuantización es W8A16 (pesos a 8 bits, activaciones a 16 bits) con configuración `global8`, empaquetado en el formato `.mxqpack` que consume la NPU MLA100 mediante el runtime `mblt-open-runtime` (`aries-rt`). La model card reporta una divergencia KL de 0,0040 / 0,0038 (WikiText-2 / chat) frente al original FP32 en 256 tokens, y un top-1 del 97,3 % en ambos casos, lo que indica una pérdida de calidad muy limitada por la cuantización. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se usó RLHF o DPO.

## Capacidades
- Generación de texto en 34 idiomas, incluido el español (`es`), con soporte multilingüe amplio.
- Modo de chat: el runtime `aries-rt` ofrece la opción `--chat`, por lo que el pack está preparado para conversaciones instruccionales.
- Ejecución sobre NPU Mobilint ARIES con bajo consumo (21,3 W en decodificación) y aceleración específica para modelos LLM.
- Decodificación de hasta 512 tokens por ejecución configurable mediante `--max-tokens` en la utilidad `pack-llm`.
- Razonamiento y código: no se documentan capacidades específicas ni benchmarks de razonamiento o programación en la información disponible.
- Tool calling / function calling: no documentado.
- Capacidades multimodales (visión, audio): no documentado; la etiqueta `text-generation` sugiere uso únicamente de texto.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso
- Inferencia local sobre NPU ARIES (MLA100): desplegar un LLM Nemotron en un dispositivo edge con un consumo medido de 21,3 W durante la decodificación y una NPU DRAM de 2,17 GiB, sin GPU.
- Chat asistencial multilingüe en dispositivo: atender conversaciones en español y otros idiomas europeos mediante el modo `--chat` del runtime, aprovechando el soporte de 34 idiomas.
- Prototipado rápido con `aries-rt`: uso de `pack-llm --chat` para validar prompts y respuestas conforme al procedimiento "Slowstart for humans" de la model card.
- Despliegue de agentes de desarrollo: la model card propone un prompt directo para que un agente de codificación ejecute el modelo con `mblt-open-runtime`, útil para integrarlo en flujos de desarrollo automatizados.
- Evaluación de calidad post-cuantización: usar el pack W8A16 junto con las métricas KL y top-1 reportadas para comparar el comportamiento del modelo cuantizado frente al BF16 original en tareas de generación.
- Entornos aislados con restricciones de cómputo: ejecutar un modelo Nemotron/Bolt/E2B en hardware Linux x86-64 con NPU cuando no se dispone de GPU dedicada.
- Aplicaciones de bajo consumo en movilidad: la combinación de NPU dedicada y 21,3 W permite ejecutar el modelo en dispositivos alimentados por USB4 o batería, aunque el rendimiento de 18,89 tok/s limita la interacción en tiempo real.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| KL WikiText-2 | 0,0040 | vs. original FP32, 256 tokens |
| KL chat | 0,0038 | vs. original FP32, 256 tokens |
| Top-1 WikiText-2 | 97,3 % | vs. original FP32 |
| Top-1 chat | 97,3 % | vs. original FP32 |
| Tamaño del pack | 5,15 GB | archivo `nemotron35_bolt_e2b_w8a16o16_global8.mxqpack` |
| NPU DRAM | 2,17 GiB | requisito de memoria |
| Decodificacion | 18,89 tok/s | 512 tokens generados tras prompt de 128 |
| Primer token | 343 ms | NPU ARIES en dock USB4 |
| Consumo | 21,3 W | solo decodificación |

No se han publicado resultados de benchmarks de razonamiento o tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden la fidelidad del pack cuantizado frente al original y el rendimiento en hardware ARIES.

## Requisitos de hardware
- NPU Mobilint ARIES (MLA100) como acelerador principal; la model card no contempla ejecución en GPU.
- Memoria: 2,17 GiB de NPU DRAM y un archivo `.mxqpack` de 5,15 GB, por lo que el almacenamiento debe prever al menos ~5,2 GB.
- Software: Linux x86-64, `aries-open-driver` v0.2.0 o superior y `aries-rt` de `mblt-open-runtime` v0.7.1 o superior.
- Instalación: script `install.sh` del repositorio `mblt-open-runtime` (v0.7.1) con `--prebuilt`.
- No aplica el apartado de cuantización GGUF/Ollama/llama.cpp: el formato es `.mxqpack` y solo lo consume el runtime de Xylolabs/Mobilint.
- Latencia y rendimiento: primer token en 343 ms y decodificación de 18,89 tok/s según la model card, medidos con la tarjeta en un dock USB4.
- Consumo: 21,3 W durante la decodificación, compatible con dispositivos de bajo consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Bolt-E2B-Mobilint-ARIES | no disponible | no disponible | OpenMDW-1.1 | HF, runtime propietario (`aries-rt`) | Pack W8A16 para NPU ARIES (MLA100), 5,15 GB, 18,89 tok/s |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | no disponible | no disponible | OpenMDW-1.1 | HF | Modelo base en BF16; puede ejecutarse en GPU con vLLM/TGI/etc. |
| Otros modelos de la familia Nemotron o de precisión similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (mismo tamaño o misma tarea) no está documentada en la información disponible. Los datos del modelo base se limitan a su identificador y licencia.

## Limitaciones y advertencias
- El pack está ligado al hardware Mobilint ARIES (MLA100) y al runtime `aries-rt`; no es portable a GPU, CPU ni a otros formatos de cuantización.
- El tamaño de 5,15 GB y los 2,17 GiB de NPU DRAM restringen su uso a dispositivos que cumplan esos requisitos de memoria y almacenamiento.
- El rendimiento de 18,89 tok/s y 343 ms hasta el primer token puede ser insuficiente para aplicaciones interactivas exigentes.
- La cuantización W8A16 introduce una pérdida pequeña pero medible: KL de 0,0040 / 0,0038 y top-1 del 97,3 % frente al original FP32.
- No hay información sobre longitud de contexto, sesgos, alucinación ni rendimiento en español o en otros idiomas distintos del inglés, por lo que conviene validar antes de producción.
- Licencia OpenMDW-1.1: sus términos deben revisarse antes de uso comercial; el modelo original se post-entrena a partir de Gemma 4 (Apache 2.0) y la model card indica que la licencia se mantiene del original.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- La model card no documenta tool calling, capacidades multimodales ni agentes multi-paso; no debe asumirse su disponibilidad.
- El paquete no incluye datos sobre evaluación de seguridad, sesgos o robustez frente a prompts maliciosos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-E2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Revision del modelo base referenciada en la model card: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16/tree/a72c56a64fbff24246ca8ffb44e7e445c1d08631
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Repositorio `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Script de instalación `install.sh` (v0.7.1): https://raw.githubusercontent.com/XylolabsInc/mblt-open-runtime/v0.7.1/scripts/install.sh
- Repositorio auxiliar `tensix-bfp-gptq` (logos y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos complementarios referenciados: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE`, `UPSTREAM_GEMMA_LICENSE` (disponibles en el repositorio de Hugging Face)
