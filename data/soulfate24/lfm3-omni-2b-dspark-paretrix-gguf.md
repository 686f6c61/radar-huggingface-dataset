# Soulfate24/LFM3-Omni-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-Omni-2B-DSpark-Paretrix-GGUF es una cuantizacion GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario Soulfate24 dentro de su suite experimental Paretrix Quantization Suite. El modelo base es un modelo "any-to-any" de Liquid AI con arquitectura hibrida (etiqueta "liquid") orientado a procesamiento de audio, vision y habla, con capacidad speech-to-speech y pensado para despliegue en el borde (edge). Los metadatos del Hub indican 1.728.801.600 parametros de pesos completos.

La relevancia de esta ficha concreta no reside en el modelo base, sino en el metodo de cuantizacion: Paretrix aplica una planificacion no uniforme por clase de tensor, medida contra los logits en BF16 mediante un problema de mochila exacto, en lugar de aplicar una familia de bitwidth uniforme a toda la red. El repositorio ofrece una escalera de 13 variantes GGUF (desde Q8_0 de 1761 MiB hasta Femto-21pc de 738 MiB) con metricas de perplejidad, KLD y top-p, ademas de un draft DSpark Lite para decodificacion especulativa.

El repositorio ocupa 20,1 GB e incluye pesos GGUF, el modulo draft y material auxiliar. La licencia declarada es lfm1.0 (identificador "other"), y el modelo base cubre 23 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (etiqueta "liquid") del modelo base LFM3-Omni-2B; detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el draft DSpark se evalua con prefijo de 16.000 tokens y ventana de 32.768 tokens para el readout) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y rungs propietarios Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (identificador "other") |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B pertenece a la familia Liquid Foundation Models de Liquid AI, etiquetada como "liquid" y "hybrid", con pipeline any-to-any que integra audio, vision y habla, incluyendo speech-to-speech. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada corresponde unicamente a la cuantizacion y no a la model card del modelo base.

La innovacion tecnica documentada en esta ficha es el proceso de cuantizacion Paretrix. Cada rung se planifica partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure): se mueve cada clase de tensor por separado a cada tipo y se mide frente a los logits en BF16; un problema de mochila exacto planifica el rung a partir de esas celdas y un duelo en el regimen de veredicto (contexto 4096) decide si el plan sustituye al campeon. Adicionalmente se incluye un draft DSpark Lite (`dspark-lite32K-Paretrix-Balanced.gguf`) entrenado desde el draft Lite de LFM3-1.7B sobre las propias respuestas del modelo a prompts de texto, con un readout sobre los 32.768 tokens mas frecuentes (`d2t`), para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta "conversational").
- Procesamiento multimodal any-to-any: audio, vision y habla.
- Speech-to-speech (entrada y salida de voz).
- Decodificacion especulativa mediante el draft DSpark Lite incluido en el repositorio.
- Soporte multilingue en 23 idiomas, incluido el espanol.
- Orientado a despliegue en el borde (edge) por su tamano reducido.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz en el borde: el modelo admite speech-to-speech y esta pensado para edge, por lo que puede ejecutarse en dispositivos con recursos limitados para conversacion por voz sin depender de la nube.
- Transcripcion y comprension de audio en local: al ser any-to-any con capacidad de audio, permite procesar entradas de voz y generar respuestas textuales o de voz en un unico modelo.
- Atencion al cliente multilingue: con 23 idiomas soportados, puede gestionar conversaciones en espanol, ingles, arabe, chino, etc., usando el rung Compact-33pc o Mini-30pc para reducir huella de memoria.
- Despliegue en hardware consumer: la escalera de cuantizaciones permite elegir entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0), lo que facilita ejecutar el modelo en GPUs de 8 GB o incluso en CPU con llama.cpp.
- Aceleracion de inferencia en produccion: el draft DSpark Lite ofrece una aceleracion medida de x1.65 a x1.81 en RTX 4060 8 GB, util para servicios de chat de baja latencia.
- Evaluacion comparativa de cuantizaciones: el repositorio publica PPL, KLD, RMS Δp y top-p para cada rung, lo que permite seleccionar el punto de la curva calidad/tamano adecuado para cada presupuesto de memoria.
- Investigacion en cuantizacion no uniforme: util para reproducir y comparar el metodo Paretrix frente a cuantizaciones uniformes estandar (Q8_0, Q6_K, IQ4_XS).

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas en la model card (PPL frente a BF16, KLD, RMS Δp y top-p):

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 12.8832 | +0.0242 | 0.0011 | 0.85% | 98.2% |
| Fidelity-48pc | 1594 | 12.8958 | +0.0368 | 0.0016 | 1.02% | 98.0% |
| Precision-42pc | 1397 | 12.8698 | +0.0108 | 0.0030 | 1.45% | 97.1% |
| Q6_K-imx (stock) | 1362 | 12.8545 | −0.0045 | 0.0035 | 1.55% | 96.9% |
| Quality-36pc | 1210 | 12.8885 | +0.0295 | 0.0073 | 2.23% | 95.7% |
| Q5_K_M-imx (stock) | 1200 | 12.8725 | +0.0135 | 0.0086 | 2.40% | 95.1% |
| Compact-33pc | 1114 | 12.9163 | +0.0573 | 0.0136 | 3.09% | 93.8% |
| Mini-30pc (recomendado) | 1021 | 13.1005 | +0.2416 | 0.0222 | 3.99% | 92.0% |
| IQ4_XS-imx (stock) | 957 | 13.1991 | +0.3402 | 0.0413 | 5.46% | 90.1% |
| Nano-27pc | 927 | 13.2491 | +0.3902 | 0.0390 | 5.33% | 89.4% |
| Pico-24pc | 833 | 13.3307 | +0.4717 | 0.0704 | 7.10% | 86.7% |
| IQ3_M-imx (stock) | 829 | 13.2256 | +0.3667 | 0.1004 | 8.40% | 84.5% |
| Femto-21pc | 738 | 13.5855 | +0.7265 | 0.1442 | 10.03% | 81.3% |

El rung recomendado es Mini-30pc: entre los rungs con KLD inferior a 0,045, es el que tiene un top-p mas cercano al 91,5%.

Rendimiento de decodificacion especulativa con el draft DSpark Lite (medido frente a Compact-33pc, build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Target | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Compact-33pc | dspark-lite32K | 142 MiB | 239,1 t/s · x1,65 | 218,1 t/s · x1,81 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) solo para pesos, segun la variante GGUF elegida; hay que anadir la memoria de la cache KV (el draft se evalua con KV q8_0 y q5_1).
- GPU recomendadas: RTX 4060 8 GB es la referencia usada en las mediciones del draft; cualquier GPU con 4 GB o mas deberia poder ejecutar los rungs pequenos.
- Cabe en GPU consumer: si, en GPUs de 8 GB o menos para los rungs Compact-33pc y Mini-30pc; los rungs mas grandes (Q8_0, Fidelity-48pc) tambien caben en 8 GB con margen reducido.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--spec-type draft-dspark` para el draft DSpark; el modelo base es compatible con transformers.
- Latencia y throughput estimados: 239,1 t/s con KV q8_0 (x1,65) y 218,1 t/s con KV q5_1 (x1,81) usando el draft DSpark Lite en RTX 4060 8 GB; no se publican cifras sin draft ni en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B (base) | 1,73 B | no disponible | audio, vision, habla (any-to-any) | lfm1.0 | transformers |
| LFM3-Omni-2B-DSpark-Paretrix (esta ficha) | 1,73 B | no disponible | audio, vision, habla (any-to-any) | lfm1.0 | GGUF (13 rungs) |
| LFM3-1.7B | ~1,7 B (segun nombre) | no disponible | solo texto (segun nombre) | lfm1.0 | no disponible |
| Cuantizaciones GGUF uniformes estandar (Q8_0, Q6_K, IQ4_XS) | 1,73 B | no disponible | segun modelo base | lfm1.0 | GGUF |

La comparativa con modelos de otras familias (por ejemplo, Qwen2.5-Omni o Llama 3.2 Vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion del modelo base; no hay datos al respecto.
- La longitud de contexto del modelo base no se especifica en la informacion disponible.
- La licencia lfm1.0 (identificador "other") puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de usarlo en produccion.
- Las metricas PPL/KLD/top-p se miden en un regimen de veredicto de contexto 4096 y sobre logits de texto; no garantizan el comportamiento en tareas multimodales (audio, vision, habla).
- Los rungs por debajo de Compact-33pc muestran degradaciones notables (Mini-30pc con ΔPPL +0,2416 y KLD 0,0222; Femto-21pc con ΔPPL +0,7265 y KLD 0,1442), por lo que su uso en produccion debe validarse por tarea.
- El draft DSpark Lite se entreno sobre respuestas de texto del modelo y se midio solo en prompts de texto; su aceleracion en audio o vision no esta documentada.
- El repositorio ocupa 20,1 GB e incluye 13 variantes GGUF mas el draft; conviene descargar solo el rung necesario.
- El modelo base requiere `custom_code` en transformers, lo que implica confiar en codigo remoto del repositorio.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Soulfate24/LFM3-Omni-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Regla de la escalera Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- Generador DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
