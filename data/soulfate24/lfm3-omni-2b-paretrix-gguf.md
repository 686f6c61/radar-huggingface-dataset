# Soulfate24/LFM3-Omni-2B-Paretrix-GGUF

## Resumen

LFM3-Omni-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF de tipo híbrido ("Paretrix") del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario Soulfate24. El modelo base es un modelo "any-to-any" de Liquid AI de unos 1.728 millones de parámetros de pesos completos (metadato del Hub), capaz de procesar y generar audio, visión y texto, orientado a inferencia en el borde (edge) y conversación por voz extremo a extremo (speech-to-speech).

La relevancia de esta versión reside en su metodología de cuantización: en lugar de aplicar un único bitwidth uniforme a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización frente a los logits en BF16 y planifica cada escalón ("rung") mediante un problema de mochila exacto, con una verificación final en el régimen de veredicto (contexto 4096×8). El repositorio ofrece trece escalones desde Q8_0 (1761 MiB) hasta Femto-21pc (738 MiB), con métricas de PPL, KLD, RMS Δp y top-p, además de un borrador especulativo DSpark Lite de 142 MiB entrenado específicamente para acelerar la decodificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el tag indica "liquid"; arquitectura concreta no detallada en la información) |
| Parámetros totales | 1.728.801.600 (pesos completos según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32768 tokens (referido al vocabulario del borrador DSpark de 32K; la ventana nominal del modelo base no se detalla) |
| Tipos de cuantización | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y escalones Paretrix híbridos (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (24 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), con módulo borrador DSpark en GGUF BF16 y Paretrix-Balanced |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-Omni-2B (modelo multimodal any-to-any de Liquid AI); la model card no detalla dimensiones de capas, tipo de atención ni el esquema de fusión multimodal. El repositorio no contiene entrenamiento propio del modelo base: su trabajo diferencial es la cuantización realizada con la suite Paretrix Quantization Suite, que planifica cada escalón partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), moviendo cada clase de tensor individualmente a cada tipo y midiendo frente a los logits en BF16 para resolver después una mochila exacta. Cada plan se valida mediante un duelo contra el campeón vigente en el régimen de veredicto.

El componente DSpark es un borrador de decodificación especulativa "Lite" de 142 MiB, entrenado con el script `16_dspark-generator.py` de la suite: parte del borrador Lite de LFM3-1.7B, se entrena sobre respuestas del propio modelo a prompts de texto y aplica una "readout" sobre los 32.768 tokens que más genera (`d2t`). El autor indica que LiquidAI no publica borrador DSpark para este modelo.

## Capacidades

- Generación de texto, visión y audio (pipeline any-to-any: audio y visión como entrada).
- Conversación speech-to-speech de extremo a extremo, orientada a dispositivos de borde.
- Multilingüe: 24 idiomas declarados, incluidos español, inglés, árabe, chino, hindi, ruso, japonés y coreano.
- Decodificación especulativa mediante el borrador DSpark Lite (hasta 5 tokens de borrador con `--spec-draft-n-max 5`).
- Inferencia vía llama.cpp (build 13415 validado por el autor).
- Tool calling, agentes y razonamiento multi-paso: no se documentan en la información disponible.
- Modo de razonamiento ("thinking"): no se documenta.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo procesa audio y responde en audio, por lo que encaja en interfaces conversacionales de baja latencia; el borrador DSpark acelera la generación de tokens en un factor de ×1,77 a ×2,32 según la cuantización de KV.
- Despliegue en dispositivos de borde con poca VRAM: los escalones Nano-27pc (927 MiB), Pico-24pc (833 MiB) y Femto-21pc (738 MiB) permiten ejecutar un modelo omni en GPUs consumer de 4-8 GB, sacrificando fidelidad de forma medible (KLD de 0,039 a 0,144).
- Transcripción y descripción de imágenes en aplicaciones ofimáticas: con el escalón Compact-33pc (1114 MiB) se mantiene un KLD de 0,0136 y top-p del 93,8 %, suficiente para tareas de percepción de baja exigencia.
- Servidores locales multiusuario con llama.cpp: usando Mini-30pc (1021 MiB, el escalón recomendado por el autor) con KV en q5_1 se obtiene el mayor rendimiento medido (258,6 t/s, ×2,32 frente al modelo sin borrador) en una RTX 4060 de 8 GB.
- Integración en pipelines de asistentes multilingües: la cobertura de 24 idiomas permite atender consultas en español, francés, alemán, hindi o árabe sin cambiar de modelo.
- Evaluación comparativa de cuantizaciones: los criterios PPL, ΔPPL, KLD, RMS Δp y top-p publicados para los trece escalones sirven de referencia reproducible para elegir el punto de operación de la familia LFM3.
- Prototipado con especulación de borrador propio: el script generador de DSpark permite entrenar borradores específicos sobre respuestas del modelo para otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos publicados son de fidelidad de cuantización y velocidad:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Q8_0 (stock) | 1761 | 12,8832 | +0,0242 | 0,0011 | 0,85 % | 98,2 % |
| Fidelity-48pc | 1594 | 12,8958 | +0,0368 | 0,0016 | 1,02 % | 98,0 % |
| Precision-42pc | 1397 | 12,8698 | +0,0108 | 0,0030 | 1,45 % | 97,1 % |
| Q6_K-imx (stock) | 1362 | 12,8545 | −0,0045 | 0,0035 | 1,55 % | 96,9 % |
| Quality-36pc | 1210 | 12,8885 | +0,0295 | 0,0073 | 2,23 % | 95,7 % |
| Q5_K_M-imx (stock) | 1200 | 12,8725 | +0,0135 | 0,0086 | 2,40 % | 95,1 % |
| Compact-33pc | 1114 | 12,9163 | +0,0573 | 0,0136 | 3,09 % | 93,8 % |
| Mini-30pc (recomendado) | 1021 | 13,1005 | +0,2416 | 0,0222 | 3,99 % | 92,0 % |
| IQ4_XS-imx (stock) | 957 | 13,1991 | +0,3402 | 0,0413 | 5,46 % | 90,1 % |
| Nano-27pc | 927 | 13,2491 | +0,3902 | 0,0390 | 5,33 % | 89,4 % |
| Pico-24pc | 833 | 13,3307 | +0,4717 | 0,0704 | 7,10 % | 86,7 % |
| IQ3_M-imx (stock) | 829 | 13,2256 | +0,3667 | 0,1004 | 8,40 % | 84,5 % |
| Femto-21pc | 738 | 13,5855 | +0,7265 | 0,1442 | 10,03 % | 81,3 % |

Rendimiento de decodificación especulativa (objetivo Compact-33pc, borrador `dspark-lite32K` Paretrix-Balanced, RTX 4060 8 GB, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, llama.cpp build 13415):

| KV | Velocidad | Speedup |
|---|---|---|
| q8_0 | 253,9 t/s | ×1,77 |
| q5_1 | 258,6 t/s | ×2,32 |

## Requisitos de hardware

- VRAM estimada: desde ~738 MiB de pesos (Femto-21pc) hasta ~1761 MiB (Q8_0), más la caché KV y el borrador de 142 MiB.
- GPU recomendada para mediciones del autor: RTX 4060 de 8 GB, con velocidad de 253,9-258,6 t/s usando el borrador.
- Cabe en GPU consumer: todos los escalones son compatibles con tarjetas de 4-8 GB; el escalón Mini-30pc (1021 MiB) se probó con contexto de 16.384 tokens en 8 GB.
- Opciones de despliegue: llama.cpp (validado en build 13415, con PR #31802 y PR #34380); el Hub declara también compatibilidad con transformers (`endpoints_compatible`) y uso de gguf-py.
- Latencia y throughput: para el objetivo Compact-33pc con borrador, entre 253,9 y 258,6 t/s en los casos medidos; el autor advierte que las pruebas se hicieron solo con prompts de texto.
- Comando de ejemplo: `llama-server -m model-Paretrix-Mini-30pc.gguf -md dspark-lite32K-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Paretrix-GGUF | 1.728.801.600 | 32768 (vocabulario del borrador; ventana nominal no detallada) | 13 escalones desde 738 MiB | lfm1.0 (other) | Hugging Face, 7132 descargas, 1 like |
| LiquidAI/LFM3-Omni-2B (base en BF16) | 1.728.801.600 | no disponible | no aplica (pesos completos) | lfm1.0 | Hugging Face, oficial de Liquid AI |
| LFM3-1.7B (origen del borrador DSpark) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de alternativas comparables de otros fabricantes en la información proporcionada, de modo que la comparativa cuantitativa con modelos de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El análisis se centra en el modelo base; las limitaciones típicas del modelo (alucinación en audio y visión) no están cuantificadas en el repositorio.
- Los escalones por debajo de Mini-30pc degradan notablemente la fidelidad: Nano-27pc y Pico-24pc incrementan el KLD a 0,039 y 0,070, y Femto-21pc a 0,144 con top-p del 81,3 %.
- Las mediciones de velocidad DSpark se hicieron exclusivamente con prompts de texto y un único barrido por celda; el comportamiento con audio o visión no está documentado.
- El borrador DSpark cubre los 32.768 tokens más generados; con vocabularios fuera de esa readout la especulación puede perder efectividad.
- La licencia lfm1.0 ("other") impone condiciones propias de Liquid AI que no se detallan en la model card; hay que revisar el archivo LICENSE antes de uso comercial.
- Los builds de llama.cpp validados incluyen PRs específicos (PR #31802, PR #34380); con versiones anteriores la decodificación especulativa con `--spec-type draft-dspark` puede no funcionar.
- La ventana de contexto nominal del modelo omni no se especifica; las pruebas y el vocabulario del borrador remiten a 32.768 tokens, pero conviene verificarlo con la documentación de Liquid AI.
- Repositorio comunitario: 1 like y autor no oficial; conviene auditar los archivos GGUF antes de producción.

## Enlaces

- Repositorio principal: https://huggingface.co/Soulfate24/LFM3-Omni-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Suite Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Motor llama.cpp: https://github.com/ggml-org/llama.cpp
- Sección de benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Sección de dominaciones Pareto de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- Escalera "Mod 3" de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Script generador de DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (archivo `16_dspark-generator.py`)
