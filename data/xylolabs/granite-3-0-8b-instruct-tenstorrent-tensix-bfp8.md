# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Esta ficha describe una versión cuantizada del modelo IBM Granite 3.0 8B Instruct, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversión de los pesos originales de IBM a formatos de coma flotante por bloques (block floating point) compatibles con el stack tt-metal/ttnn de Tenstorrent, con el objetivo de ejecutar inferencia en hardware de aceleración dedicado en lugar de GPU convencionales.

El repositorio ofrece tres carpetas: pesos en bf16 con escala residual plegada, pesos BFP8 (bfloat8_b) y pesos BFP4 (bfloat4_b) aplicados a las capas de atención y MLP, manteniendo el resto en bf16. Los pesos cuantizados se almacenan como tiles Tensix empaquetados y requieren la herramienta tensix-runner para cargarse, o bien desempaquetarse a bf16 para su uso con Transformers. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta publicación radica en que demuestra la viabilidad de ejecutar un modelo de 8B parámetros en silicio no-GPU con métricas de rendimiento y fidelidad publicadas (KL respecto a bf16, throughput de prefill y decode), lo que interesa a quienes evalúan alternativas de despliegue en hardware especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 3.0 8B Instruct), pesos adaptados a tiles Tensix |
| Parametros totales | 8B (según el modelo base; el recuento del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | bf16 con escala residual plegada; BFP8 (bfloat8_b) en atención y MLP; BFP4 (bfloat4_b) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); tiles Tensix empaquetados con tensix_pack.json y quant4.json (BFP8/BFP4) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de IBM (familia Granite 3.0) con 8B parámetros, ajustado por instrucciones. Xylolabs no entrena ni hace fine-tuning: aplica cuantización de coma flotante por bloques (block floating point) sobre los pesos originales, con una innovación concreta denominada "residual folding" para la variante bf16, que pliega la escala residual en los pesos para reducir el error de cuantización. Las capas de atención y MLP se convierten a bfloat8_b o bfloat4_b según la carpeta, mientras que el resto de tensores se mantienen en bf16.

Los pesos cuantizados se almacenan como bytes de tiles Tensix (formato nativo de tt-metal/ttnn) y se cargan mediante tensix-runner, o bien se desempaquetan a un checkpoint bf16 con la herramienta tensix_bfp.packed del repositorio tensix-bfp-gptq. No se detallan en la información disponible los datos de entrenamiento originales, el número de tokens, ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la model card de IBM, no a esta conversión.

## Capacidades

- Generación de texto y conversación con ajuste por instrucciones (hereda las capacidades del modelo base Granite 3.0 8B Instruct).
- Ejecución de inferencia en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el stack tt-metal/ttnn y tensix-runner.
- Tres niveles de precisión intercambiables: bf16 (máxima fidelidad, KL medio 0,00083), BFP8 (KL 0,00120) y BFP4 (KL 0,06716).
- Desempaquetado a bf16 para uso con Transformers, lo que permite reutilizar el ecosistema estándar de Hugging Face.
- Verificación de fidelidad en dispositivo: 32 tokens greedy idénticos a Transformers con los mismos pesos y PCC de al menos 0,99997 en las capas 0, 20 y 39.
- Capacidades de tool calling, agentes, multilingüismo o modo thinking: no disponibles en la información proporcionada para esta conversión (dependen del modelo base).

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Granite 3.0 8B Instruct en NPU Wormhole o Blackhole sin GPU, usando tensix-runner y las carpetas empaquetadas; adecuado para entornos que ya disponen de silicio Tenstorrent y buscan aprovechar su eficiencia energética (67 W en decode según la model card).
- Inferencia de bajo consumo en el borde: la variante BFP8 alcanza 28,8 tok/s de decode a 67 W en un chip Blackhole, lo que la hace apta para servicios de generación de texto con restricciones térmicas o de potencia.
- Evaluación de cuantización BFP: investigadores que comparan la degradación de calidad entre bf16, BFP8 y BFP4 pueden usar las métricas KL publicadas (16.248 posiciones en inglés y coreano) como referencia reproducible.
- Prototipado con Transformers: desempaquetar la carpeta bfp8-packed o bfp4-packed a bf16 con tensix_bfp.packed permite validar el modelo en GPU/CPU antes de portarlo a la NPU.
- Servicio de chat con contexto largo en prefill: con 4.181 tok/s de prefill (pp512) en Blackhole, resulta adecuado para aplicaciones donde el prompt es largo y la latencia del primer token importa (122,5 ms para 512 tokens).
- Integración en pipelines de CI para hardware Tenstorrent: usar tensix-runner con una versión fijada (e4361257 o posterior) para pruebas de regresión de modelos cuantizados en placas TT-QuietBox 2.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decode trazado sin MTP, relojes de fábrica, media de 3 ejecuciones:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BF16 (`bf16/`) | 4.092 | 125,1 | 20,0 | 19,1 | 65,4 |
| BFP8 (`bfp8-packed/`) | 4.181 | 122,5 | 28,8 | 26,9 | 67,0 |

Fidelidad respecto a bf16 (KL medio sobre 16.248 posiciones de inglés y coreano, WikiText-2 test y Wikipedia coreana, texto plano y con plantilla de chat):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| BF16 (`bf16/`) | 16,34 | 0,000832725213 |
| BFP8 (`bfp8-packed/`) | 9,277 | 0,00120 |
| BFP4 (`bfp4-packed/`) | 5,292 | 0,06716 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad y rendimiento de inferencia.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole (probado en un chip Blackhole de placa p300c / TT-QuietBox 2).
- No está pensado para GPU convencional en su formato empaquetado; para GPU hay que desempaquetar a bf16 con tensix_bfp.packed y usar Transformers.
- Tamaño en disco: 16,34 GB (bf16), 9,277 GB (BFP8) y 5,292 GB (BFP4), según tamaños de carpeta publicados.
- Software: tensix-runner e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0 para las cifras de rendimiento.
- Consumo medido en decode: 65,4 W (bf16) y 67,0 W (BFP8).
- VRAM estimada para GPU: no disponible (no se publica; depende del desempaquetado a bf16).
- Latencia y throughput en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs Granite 3.0 8B Instruct Tensix BFP8 (esta ficha) | 8B | no disponible | Apache 2.0 | NPU Tenstorrent Wormhole/Blackhole | Cuantización BFP8/BFP4 con métricas KL y throughput publicados |
| ibm-granite/granite-3.0-8b-instruct | 8B | no disponible en esta información | Apache 2.0 | GPU/CPU | Modelo base en bf16; referencia de calidad |
| Versiones GGUF Q4_K_M de Granite 3.0 8B | 8B | no disponible | Apache 2.0 | CPU/GPU consumer | Referencia de cuantización usada por el autor para fijar el límite de KL (1,5 veces Q4_K_M) |

No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas; la comparación se limita a formato, licencia y hardware.

## Limitaciones y advertencias

- Los pesos empaquetados solo se cargan con tensix-runner (e4361257 o posterior); no son directamente utilizables con Transformers sin desempaquetar.
- La variante BFP4 presenta un KL medio de 0,06716, muy superior al de BFP8 (0,00120); puede degradar la calidad de forma perceptible y no debería asumirse equivalente al modelo original.
- El límite de aceptación de KL fijado por el autor es 1,5 veces la referencia Q4_K_M, lo que implica que la fidelidad se compara contra una cuantización de 4 bits, no contra el bf16 original.
- La evaluación de fidelidad cubre solo inglés y coreano; no hay datos para castellano ni para otros idiomas.
- No se publican resultados de benchmarks de tareas (razonamiento, código, matemáticas), por lo que la calidad downstream no está verificada en esta conversión.
- Las cifras de rendimiento corresponden a un único chip Blackhole, batch 1 y decode sin MTP; el rendimiento con batch mayor o en Wormhole no se detalla.
- Riesgo de alucinación y sesgos: no evaluados en esta conversión; son los del modelo base IBM, no documentados aquí.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y NOTICE del repositorio.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de tensix-runner usado en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (BENCHMARKS.md): https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
