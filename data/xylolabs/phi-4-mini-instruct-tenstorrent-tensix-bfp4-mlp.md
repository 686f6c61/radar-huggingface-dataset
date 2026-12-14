# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo microsoft/Phi-4-mini-instruct, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que emplea su propia tecnica de cuantizacion en bloque de coma flotante (block floating point, BFP) junto con la cadena de herramientas tt-metal y TT-NN para empaquetar los pesos en el formato de tiles nativo del hardware Tensix.

El modelo resuelve un problema de despliegue: los modelos de lenguaje en precision bf16 no caben ni se ejecutan de forma eficiente en aceleradores no convencionales como las NPU de Tenstorrent. Mediante cuantizacion selectiva (MLP en bfloat4_b, atencion en bfloat8_b y el resto en bf16), el repositorio reduce el peso a 4,689 GB empaquetados y mantiene una divergencia KL media de 0,0503 frente al checkpoint BF16 de referencia.

Es relevante para quienes trabajan con hardware de inferencia alternativo a las GPU tradicionales y necesitan ejecutar un modelo de instrucciones compacto y capaz en plataformas Tensix. La licencia MIT del modelo base se conserva, aunque el adaptador de Xylolabs se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-instruct), pesos empaquetados como tiles Tensix |
| Parametros totales | no disponible (el recuento del hub figura sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b en capas MLP, bfloat8_b en atencion, resto bf16 |
| Idiomas soportados | en (segun metadatos del modelo base) |
| Licencia | MIT (pesos del modelo); adaptador Apache 2.0 |
| Formato de pesos | Tensix tile bytes (tensix_pack.json, quant4.json) en safetensors; descomprimible a bf16 |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-mini-instruct, un transformer decoder-only de Microsoft disenado para instrucciones y razonamiento compacto. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento (PTQ) basada en el marco tensix-bfp-gptq de Xylolabs, que convierte los pesos a representaciones de coma flotante en bloque optimizadas para los tiles de la NPU Tensix.

La innovacion tecnica reside en el esquema de cuantizacion mixta por modulo: las capas MLP se comprimen a bfloat4_b (4 bits por valor con exponente compartido por bloque), la atencion se mantiene en bfloat8_b y el resto de tensores permanece en bf16. Los pesos se almacenan como bytes de tile TT-NN y se cargan directamente con tensix-runner (version e4361257 o posterior), o bien se descomprimen a un checkpoint bf16 para usarse con Transformers 5.23.0. No se documentan detalles sobre datos de entrenamiento, RLHF ni volumen de tokens, ya que corresponden al modelo original de Microsoft y no se reproducen aqui.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas de Phi-4-mini-instruct.
- Razonamiento y respuesta a instrucciones de multiples pasos en el modelo base.
- Generacion de codigo y resolucion de problemas matematicos (capacidades del modelo original, no re-evaluadas en esta version cuantizada).
- Ejecucion en NPU Tensix mediante tensix-runner como runtime dedicado.
- Descompresion a bf16 para su uso con la libreria Transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades multimodales, de audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un modelo de instrucciones en NPU Tensix (por ejemplo, TT-QuietBox) usando tensix-runner, aprovechando el empaquetado nativo de tiles para evitar conversion en tiempo de ejecucion.
- Evaluacion de cuantizacion BFP: servir como referencia para medir el impacto de bfloat4_b/bfloat8_b en calidad mediante la divergencia KL frente a BF16 (0,0503 en 16.312 posiciones).
- Prototipado de asistentes en ingles: usar el modelo descomprimido a bf16 con Transformers 5.23.0 para tareas de generacion de texto e instrucciones en entornos de desarrollo.
- Investigacion en aceleradores alternativos: comparar latencia y calidad de un mismo modelo entre GPU y NPU Tensix con el mismo checkpoint cuantizado.
- Pipeline de generacion de texto en ingles: integrar el modelo en flujos de resumen, clasificacion o redaccion asistida donde el idioma de trabajo sea el ingles.
- Banco de pruebas de quantizacion mixta: analizar el efecto de comprimir solo MLP a 4 bits mientras se preserva atencion en 8 bits, como caso de estudio de PTQ por modulo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0502733368136 |
| Cobertura de la evaluacion KL | 16.312 posiciones en 16 secuencias de referencia ingles/coreano |
| Resultados en Blackhole (TT-QuietBox 2) | No disponibles aun (ver BENCHMARKS.md) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (arquitectura Wormhole; Blackhole aun sin resultados publicados).
- VRAM estimada: no aplica directamente; el modelo se ejecuta en memoria de la NPU Tensix, no en GPU convencional.
- Tamano empaquetado: 4,689 GB para la carpeta bfp4-packed/.
- GPU recomendadas: no disponible; este repositorio esta orientado a Tensix, no a CUDA.
- Compatibilidad con GPU de consumo: no documentada; el uso en GPU requeriria descomprimir a bf16 y disponer de memoria suficiente para el checkpoint completo.
- Opciones de despliegue: tensix-runner (runtime principal, version e4361257 o posterior); descompresion a bf16 con tensix_bfp.packed y ejecucion con Transformers 5.23.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP (este) | no disponible | no disponible | BFP4 MLP / BFP8 atencion | MIT | Tensix NPU |
| microsoft/Phi-4-mini-instruct (base) | no disponible | no disponible | bf16 | MIT | GPU/CPU |
| Otras variantes cuantizadas de Phi-4-mini (GGUF, AWQ, etc.) | no disponible | no disponible | 4-8 bits enteros | MIT | GPU/CPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible frente a BF16 (KL media de 0,0503); puede degradar la calidad en tareas sensibles a precision.
- Solo se declara soporte de ingles; el uso en otros idiomas no esta garantizado.
- La evaluacion KL se realizo sobre un conjunto de referencia ingles/coreano, por lo que la cobertura de calidad es limitada.
- Requiere hardware Tensix y el runtime tensix-runner; no es un checkpoint listo para uso directo en GPU o CPU sin descompresion previa.
- No hay resultados publicados en Blackhole (TT-QuietBox 2), lo que limita su uso en esa plataforma.
- El recuento de parametros del hub figura sin verificar; no debe inferirse tamano ni VRAM a partir de el.
- Riesgo de alucinacion y sesgos: inherentes al modelo base Phi-4-mini-instruct; no se documentan analisis adicionales en esta variante.
- Licencia MIT en los pesos y Apache 2.0 en el adaptador; verificar NOTICE para cambios respecto al modelo original antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
