# Xylolabs/gemma-4-12B-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-12B-Mobilint-ARIES` es un paquete de pesos cuantizados del modelo base `google/gemma-4-12B`, compilados en formato `.mxqpack` para la NPU Mobilint ARIES (ML100/MLA100). Lo publica Xylolabs Inc. (empaquetado por Jiyong Youn) y no tiene relación oficial con Mobilint. El problema que resuelve es ejecutar un modelo de 12.000 millones de parámetros en hardware NPU de baja potencia (25 W medidos) con pérdida de calidad mínima respecto al modelo original en BF16.

Se distribuye con dos precisiones: W8A16 (Global8), que ocupa 13,07 GB y usa 11,18 GiB de DRAM de la NPU, y W4A16 mixto (Global8), de 10,48 GB y 8,77 GiB. El modelo es el decodificador de texto del base pretrained (no es instruct), con soporte principal para inglés y coreano y capacidades multilingües generales. Su relevancia es la cuantización consciente de hardware para NPU: la variante W8A16 preserva el 98,8% del top-1 del modelo original en WikiText-2 (KL 0,0020) y W4A16 mantiene un 94,9%.

La licencia es Apache 2.0. El repo ocupa 23,5 GB y no hubo datos de descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `google/gemma-4-12B`) |
| Parámetros totales | 12B (según nomenclatura del modelo base) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de TTFT@512 sugiere evaluación a 512 tokens de prompt) |
| Tipos de cuantización | W8A16 Global8 y W4A16 mixto (Global8) en formato `.mxqpack` |
| Idiomas soportados | Inglés, coreano y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint, librería `mobilint`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del decodificador de texto de `google/gemma-4-12B` (commit `1a2c772939`), un transformer decoder-only de 12B parámetros. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF/DPO al modelo base; no se ha publicado información en la model card.

La innovación técnica principal es la cadena de cuantización y compilación: los pesos se procesan con `mblt-open-compiler` (v0.1.0, fuente de 2026-12-18) y se ejecutan con `mblt-open-runtime` (v0.1.5 o posterior) y `aries-open-driver` (v0.1.0, fuente de 2026-12-15). Se ofrecen dos configuraciones con granularidad Global8 y, en W4A16, una mezcla de precisión. El modelo empaquetado se ha validado con decodificación greedy y prefilling por lotes con `M=128` sobre una NPU MLA100 (PCIe 4.0 x8, firmware 1.2.8).

## Capacidades

- Generación de texto autoregresiva en inglés, coreano y otros idiomas (modelo base pretrained, no ajustado para seguir instrucciones).
- Razonamiento y conocimiento general evaluado con MMLU zero-shot (72,4% en BF16 y 72,4% en W8A16).
- El modelo base es de tipo pretrained, por lo que no incorpora de fábrica un modo de diálogo ni seguimiento de instrucciones estricto.
- Soporte de tool calling / function calling: no disponible (el paquete es solo el decodificador de texto pretrained).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; depende de las capacidades del base.
- Capacidades multilingües: sí, con soporte destacado de inglés y coreano.
- El paquete de cuantización incluye únicamente el decodificador de texto (sin cabezales de visión ni audio) y la model card menciona únicamente `text-generation`.

## Casos de uso

- **Inferencia en edge con NPU de bajo consumo (ML100/MLA100):** el paquete W4A16 consume 25 W y 4,08 J/token, lo que permite desplegar un modelo de 12B en un dispositivo con NPU de 8,77 GiB de DRAM frente a la alternativa de una GPU de escritorio.
- **Puntos de acceso de API en local con privacidad de datos:** al ejecutarse sobre un equipo con Ryzen 5 9600X y 64 GB DDR5, el modelo puede servir text-generation con datos que no abandonan el host, manteniendo un 98,8% del top-1 del base en W8A16.
- **Generación de texto en inglés y coreano para mercados asiáticos:** los prompts evaluados en EN+KO y la calidad de Wiki KL 0,0019 permiten usar el modelo en tareas de redacción y clasificación bilingüe con degradación mínima respecto al original.
- **Prototipado de pipelines con compilación para NPU:** el flujo `mblt-open-compiler` → `mblt-open-runtime` permite a ingenieros de sistemas integrar y compilar modelos en `.mxqpack`, y `aries-rt pack-llm` facilita las pruebas locales con instrucciones de una línea.
- **Investigación en cuantización consciente de hardware:** con dos variantes (W8A16 y W4A16 mixto) y métricas publicadas de KL y MMLU, sirve como referencia para estudiar el compromiso entre memoria, velocidad y calidad (4,89 vs 6,13 tok/s; 72,4% vs 70,5% en MMLU).
- **Validación de paridad de precisión:** los checksums, los archivos `BENCHMARKS.md` y `MANIFEST` y el repositorio `npu-benchmarks` permiten reproducir las mediciones de paridad frente a FP32, útil para auditorías de despliegue en producción.

## Benchmarks y rendimiento

| Métrica | W8A16 Global8 | W4A16 mixto Global8 | BF16 referencia |
|---|---|---|---|
| Tamaño del archivo | 13,07 GB | 10,48 GB | No disponible |
| DRAM NPU | 11,18 GiB | 8,77 GiB | No disponible |
| WikiText-2 KL | 0,0020 (98,8% top-1) | 0,0521 (94,9% top-1) | — |
| Chat KL | 0,0019 (98,4% top-1) | 0,0831 (88,3% top-1) | — |
| MMLU zero-shot (1.000 preguntas) | 72,4% | 70,5% | 72,4% |
| TG (tok/s) | 4,89 | 6,13 | — |
| TTFT@512 | 4,74 s | 4,58 s | — |
| Consumo | 25,2 W | 25,0 W | — |
| Eficiencia energética | 5,16 J/tok | 4,08 J/tok | — |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU Mobilint ARIES MLA100 con PCIe 4.0 x8, firmware 1.2.8, ejecutando el runtime `mblt-open-runtime` v0.1.5 o posterior y el driver `aries-open-driver` v0.1.0.
- DRAM NPU: 11,18 GiB para W8A16 y 8,77 GiB para W4A16.
- Configuración de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- No es compatible con GPU convencionales (el formato `.mxqpack` está ligado a la NPU Mobilint); no cabe en GPU de consumo mediante `llama.cpp`, Ollama, vLLM o TGI.
- Opciones de despliegue: librería `mobilint`, CLI `aries-rt`, suite `aries-open-suite` y guía en `modelzoo.xylolabs.com`.
- Latencia y throughput medidos en la MLA100: 4,89 tok/s y TTFT de 4,74 s en W8A16; 6,13 tok/s y TTFT de 4,58 s en W4A16; consuMo de 25 W y 4,08–5,16 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-4-12B-Mobilint-ARIES` (este) | 12B | `.mxqpack` (W8A16 / W4A16) | NPU MLA100 | Apache 2.0 | HF (Xylolabs) |
| `google/gemma-4-12B` (base) | 12B | Safetensors (BF16/FP32) | GPU/CPU | Apache 2.0 | HF (Google) |
| `gemma-4-12B` cuantizado GGUF / AWQ (terceros) | 12B | GGUF, AWQ | GPU de consumo / CPU | No disponible en la información | No disponible en la información |

Comparación cualitativa: frente al base `google/gemma-4-12B`, esta versión sacrifica flexibilidad de hardware (solo NPU MLA100) a cambio de menor huella de memoria (10,48–13,07 GB), bajo consumo (25 W) y calidad casi idéntica en W8A16 (98,8% top-1 y MMLU 72,4% igual al BF16). Frente a cuantizaciones GGUF para GPU de consumo, no se dispone de datos comparativos en la información proporcionada. Otros modelos comparables de la misma categoría: no disponible.

## Limitaciones y advertencias

- Es un modelo pretrained (no instruct): no está ajustado para seguir instrucciones ni para diálogo; la model card lo indica explícitamente.
- Solo incluye el decodificador de texto; no hay visión ni audio.
- Restricción de hardware severa: el `.mxqpack` solo funciona en NPU Mobilint ARIES MLA100 con las versiones exactas del compilador, runtime y driver indicadas (firmware 1.2.8, `mblt-open-runtime` ≥ 0.1.5).
- El throughput es bajo: 4,89–6,13 tok/s, adecuado solo para aplicaciones con requisitos de tiempo real laxos.
- El TTFT a 512 tokens ronda los 4,6–4,7 s; cargas interactivas pueden resultar lentas.
- Riesgo de alucinación inherente a modelos base; no se han publicado estudios de sesgo en la información disponible.
- Idiomas destacados: inglés y coreano; capacidades en otros idiomas no medidas.
- Licencia Apache 2.0 heredada del modelo base `google/gemma-4-12B`; el proyecto es independiente y sin afiliación con Mobilint (marcas registradas de Mobilint, Inc.).
- Los archivos se reconstruyeron el 2026-12-28 sin cambios en pesos, tamaños ni resultados; descargas anteriores siguen funcionando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B (commit `1a2c7729392586f5ecddae8807ee2ef741eabb9a`)
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-mobilint-aries/
- Suite de código abierto: https://github.com/XylolabsInc/aries-open-suite
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la cadena de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de referencia en el repo: `BENCHMARKS.md`, `MANIFEST`, `NOTICE`
