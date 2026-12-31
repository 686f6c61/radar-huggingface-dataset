# Xylolabs/Qwen3-4B-Mobilint-ARIES

## Resumen

Qwen3-4B-Mobilint-ARIES es un paquete de pesos cuantizados y compilados para el acelerador NPU Mobilint ARIES (MLA100) a partir del modelo base Qwen/Qwen3-4B. Lo publica Xylolabs bajo su licencia propietaria 1.0, con formato `.mxqpack` generado mediante `mblt-open-compiler` y soporte de ejecución a través de `aries-rt` sobre el driver `aries-open-driver` en `/dev/aries0`.

El repositorio distribuye seis variantes con precisiones de peso entre 6 y 8 bits (incluyendo configuraciones Global8, 4-core y una variante W4A16 mixta), con tamaños de entre 3,80 GB y 4,87 GB y consumo de DRAM del NPU entre 2.927 MiB y 3.883 MiB. La ficha del autor compara calidad frente a BF16 sobre WikiText-2 (KL y top-1) y ofrece mediciones en vivo en MLA100 de prefill, throughput, potencia y energía por token.

Es relevante porque expone una vía de despliegue de un modelo abierto de 4B parámetros sobre NPU de borde con trade-offs explícitos entre precisión, tamaño, velocidad y consumo energético, algo habitual en despliegues locales. Advertencia: es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen/Qwen3-4B (tipo arquitectura no detallada en la información disponible) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (sí se documenta ventana de lectura de prompt de 64 tokens para archivos Global8 y de 1 token para el resto) |
| Tipos de cuantizacion | W6A16 Global8, W8/W6A16 Global8, W8A16 Global8, W8A16 4-core, W8A8 4-core y W4A16 mixta |
| Idiomas soportados | en, ko, multilingüe |
| Licencia | Xylolabs Proprietary License 1.0 (archivos compilados y textos); modelo original Qwen3-4B bajo Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundles para NPU Mobilint ARIES MLA100) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B, etiquetado en el repositorio como base cuantizada pero sin detalles específicos sobre capas, atención o composición del entrenamiento en la información disponible. Xylolabs no publica aquí un proceso de entrenamiento propio: el trabajo consiste en cuantizar y compilar el modelo base para el NPU ARIES (MLA100) usando `mblt-open-compiler`, con builds 6-bit asociados a `v0.2.0` (y builds de desarrollo 8-bit Global8 anteriores a `v0.1.1` y otras variantes anteriores a `v0.1.0`).

Las innovaciones prácticas documentadas son de compilación e inferencia: bundles con precisión Global8 que leen 64 tokens de prompt por ciclo, variantes 4-core para el runtime `v0.5.0` (xyloNPU v0.2.3), y una variante W4A16 mixta para reducir huella de memoria. El autor compara cada bundle frente a BF16 sobre 2.048 tokens de WikiText-2 con métrica KL y top-1, y reporta MMLU en varios archivos. No se indica en la información disponible si hubo RLHF/DPO adicional sobre el modelo base.

## Capacidades

- Generación de texto en inglés, coreano y multilingüe, según los metadatos del modelo.
- Razonamiento, código y matemáticas: capacidades heredadas de Qwen3-4B (no se detallan en la ficha del autor).
- Ejecución en NPU Mobilint ARIES (MLA100) mediante `aries-rt` y el driver `aries-open-driver` en `/dev/aries0`.
- Modo chat a través de `aries-rt pack-llm ... --chat --prompt ... --max-tokens ...`.
- Soporte de agentes: la ficha incluye un flujo "Quickstart with agents" con un prompt para que un agente de código ejecute el modelo en `aries-rt`.
- Selección de trade-offs de precisión, tamaño, velocidad y energía entre seis bundles.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue local en hardware NPU de borde: ejecutar Qwen3-4B en un MLA100 con 2.936 MiB de DRAM usando el bundle W6A16 Global8, útil cuando no hay GPU disponible o se busca bajo consumo (24,20 W medidos).
- Asistentes conversacionales en inglés o coreano: usar el modo `--chat` de `aries-rt` con los bundles Global8, que procesan prompts de 64 tokens por ciclo para reducir latencia de prefill.
- Entornos con presupuesto energético estricto: elegir el bundle W6A16 Global8 (1,418 J/tok) o el W4A16 mixto (1,624 J/tok) frente al W8A16 (1,771 J/tok) según la precisión aceptable.
- Aplicaciones con restricción de memoria: los bundles con 2.927-2.936 MiB de DRAM permiten cargar el modelo en aceleradores con menos de 3 GB disponibles.
- Evaluación y benchmarking de cuantización: reproducir las métricas KL, top-1 y MMLU documentadas con los scripts de `npu-benchmarks` para seleccionar el bundle óptimo.
- Integración en pipelines de agentes de código: usar el prompt de inicio rápido para que un agente instale `mblt-open-runtime` v0.1.5 o superior y ejecute el modelo en `/dev/aries0`.
- Experimentación con configuraciones 4-core: escenarios que aprovechan los archivos 4-core con `aries-rt` v0.5.0 o xyloNPU v0.2.3, con throughput de 11,40-11,72 tok/s medidos.

## Benchmarks y rendimiento

| File | Precisión | Tamaño | NPU DRAM | Calidad (vs BF16, WikiText-2 2048 tokens) | MLA100 en vivo (fw 1.2.8, greedy, 128 tokens) |
|---|---|---:|---:|---|---|
| `qwen3_4b_w6a16o16_global8.mxqpack` | W6A16, Global8 | 3,87 GB | 2.936 MiB | KL 0,0107; top-1 95,31%; MMLU 68,2% | pp128 656 ms / 17,06 tok/s; 24,20 W; 1,418 J/tok |
| `qwen3_4b_w8w6a16o16_global8.mxqpack` | W8/W6A16, Global8 | 4,36 GB | 3.400 MiB | KL 0,0042; top-1 96,78%; MMLU 67,5% | pp128 560 ms / 15,45 tok/s; 24,51 W; 1,587 J/tok |
| `qwen3_4b_w8a16o16_global8_m64_h4.mxqpack` | W8A16, Global8 | 4,87 GB | 3.882 MiB | KL 0,0030; top-1 97,80%; MMLU 67,2% | pp128 462 ms / 13,95 tok/s; 24,74 W; 1,771 J/tok |
| `qwen3_4b_w8a16_4core.mxqpack` | W8A16, 4-core | 4,85 GB | 3.883 MiB | KL 0,0023; top-1 98,00%; 7/8 QA | pp51 3.868 ms / 11,40 tok/s |
| `w8a8/qwen3_4b_w8a8_4core.mxqpack` | W8A8, 4-core | 4,85 GB | 3.874 MiB | KL 0,0341; top-1 89,50%; MMLU 68,4% | pp51 3.724 ms / 11,72 tok/s |
| `w4a16/qwen3_4b_w4a16o16_mixedw8_s8.mxqpack` | W4A16 mixta | 3,80 GB | 2.927 MiB | KL 0,1028; top-1 88,13%; MMLU 67,2% | pp51 3.028 ms / 13,92 tok/s; 22,61 W; 1,624 J/tok |

La ficha del autor recomienda empezar por el primer archivo (W6A16 Global8): indica que es un 22% más rápido que el archivo Global8 de 8 bits y usa un 24% menos de DRAM.

## Requisitos de hardware

- Acelerador: NPU Mobilint ARIES (MLA100). No es un modelo ejecutable en GPU convencional; los pesos están compilados en formato `.mxqpack`.
- DRAM del NPU: entre 2.927 MiB (W4A16 mixta) y 3.883 MiB (W8A16 4-core), según el bundle elegido.
- Tamaño en disco del repositorio: 26,6 GB (incluye todos los bundles).
- Software requerido: `aries-open-driver` y `aries-rt` de `mblt-open-runtime` v0.1.5 o superior en `/dev/aries0`; los archivos 4-core requieren v0.5.0 o xyloNPU v0.2.3.
- Throughput medido en MLA100 (fw 1.2.8, greedy, 128 tokens): 11,40-17,06 tok/s según bundle.
- Latencia de prefill medida: pp128 entre 462 ms y 656 ms en bundles Global8; pp51 entre 3.028 ms y 3.868 ms en bundles 4-core.
- Potencia medida: 22,61 W (W4A16 mixta) y 24,20-24,74 W (bundles Global8); no se reporta para los 4-core.
- Opciones de despliegue: `aries-rt` (comando `pack-llm`) y `mblt-open-compiler`; no se documentan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Hardware | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Qwen3-4B-Mobilint-ARIES | 4B | no disponible | W4A16 a W8A8 (`.mxqpack`) | NPU Mahmobilint ARIES (MLA100) | Xylolabs Proprietary 1.0 (compilados) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-4B (original) | 4B | no disponible en la informaciónConsulta | BF16 | GPU/CPU | Apache 2.0 | Hugging Face |
| Otros bundles de la misma familia | 4B | no disponible | W6A16/W8A16/W8A8 | NPU ARIES | Xylolabs Proprietary 1.0 | incluidas en este repositorio |

No se dispone en la información proporcionada de otros modelos cuantizados para NPU comparables.

## Limitaciones y advertencias

- Licencia propietaria: los archivos compilados y los textos están sujetos a Xylolabs Proprietary License 1.0; hay que revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Solo ejecutable en NPU Mahmobilint ARIES (MLA100) con el runtime y el driver de Xylolabs; no es portable a GPU o CPU estándar.
- No es un proyecto oficial de Mobilint: "Independent community project; not affiliated with, endorsed by, or sponsored by Mobilint, Inc."
- Riesgo de alucinación y sesgos propios de Qwen3-4B: no se documentan en esta ficha.
- Contexto y ventana de lectura: los archivos Global8 leen 64 tokens de prompt por ciclo y los demás solo 1, lo cual afecta a la latencia de prefill en prompts largos.
- Precisión variable: el bundle W4A16 mixta presenta KL 0,1028 y top-1 88,13% frente a BF16, muy por debajo de los bundles W8 (top-1 hasta 98,00%).
- Compatibilidad de runtime: los 4-core requieren `aries-rt` v0.5.0 o xyloNPU v0.2.3; los 6-bit se construyeron con `mblt-open-compiler` v0.2.0.
- Repositorio recién creado (17-12-2026) con 0 descargas y 0 likes: ecosistema y validación comunitaria aún incipientes.
- No se documentan capacidades de tool calling, agentes o multimodalidad; no asumirlas sin verificar.
- La fecha de última actualización (30-12-2026) indica cambios recientes en los `.mxqpack`; revisar el changelog antes de fijar versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-mobilint-aries/
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y compilador: https://github.com/XylolabsInc/tensix-bfp-gptq
