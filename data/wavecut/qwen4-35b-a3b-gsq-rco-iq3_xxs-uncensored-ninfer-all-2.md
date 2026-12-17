# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all es un artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B, un mixture of experts de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. El modelo original lo desarrolla Qwen; la cuantizacion GSQ-RCO de 3,25 bits por peso proviene de ISTA-DASLab, y esta variante concreta la publica el usuario WaveCut como conversion para NInfer-all, un fork del motor de inferencia NInfer.

El rasgo diferencial de esta ficha es que las direcciones de rechazo del modelo han sido integradas directamente en los pesos: se han editado 39 matrices de salida de atencion y Gated DeltaNet con vectores de control de alesha-pro, de modo que el modelo deja de negarse a peticiones daninas sin necesitar adaptadores ni builds especiales. Segun la model card, la tasa de rechazo en JailbreakBench harmful baja de 88/100 a 0/100, con un incremento de perplejidad de 7,171 a 7,214 sobre WikiText.

Es relevante ahora porque demuestra una via de despliegue de un MoE multimodal de 35B en tarjetas de consumo (la etiqueta rtx-3090 es explicita), combinando cuantizacion mixta agresiva, vision tower, bloque MTP para decodificacion especulativa y un drafter DFlash2 de RadixArk, todo en un unico artefacto de 34,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con 40 capas: 30 Gated DeltaNet y 10 de atencion dispersa; 256 expertos enrutados, 8 activos mas un experto compartido por token; embedding de n-gramas con hashing; torre de vision; bloque MTP |
| Parametros totales | 35B (aproximadamente) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS (3,25 bits por peso) con cuantizacion mixta GSQ-RCO; 39 matrices editadas almacenadas en Q8_0; matrices de hiperconexion del mixer final y del bloque MTP recuantizadas a Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato v3 de NInfer) |
| Tamano del repositorio | 34,6 GB |
| Motor de inferencia | NInfer-all (fork de iamwavecut/ninfer), commit bd95713857 o posterior |
| Modalidad | Image-text-to-text (incluye Vision tower) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 40 capas, de las cuales 30 emplean Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 usan atencion dispersa. Cada capa dispone de 256 expertos enrutados, de los que se activan ocho mas un experto compartido por token, lo que da unos 3B de parametros activos sobre 35B totales. Ademas incorpora un embedding de n-gramas con hashing, una torre de vision para entrada de imagenes y un bloque MTP (multi-token prediction) con su cabeza de propuesta, que habilita decodificacion especulativa.

La cuantizacion GSQ-RCO de ISTA-DASLab asigna a cada tensor un tipo ggml bajo una restriccion de presupuesto de tamano, alcanzando 3,25 bits por peso. Esta variante de WaveCut edita 39 matrices de salida (atencion y Gated DeltaNet) para integrar las direcciones de rechazo de alesha-pro, manteniendo el resto de bloques ggml byte a byte salvo las matrices de hiperconexion del mixer final y del bloque MTP, recuantizadas a Q8_0. El artefacto incluye tambien la torre de vision, el bloque MTP actualizado el 7 de diciembre de 2026 y el drafter DFlash2 de RadixArk. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con modo thinking (la model card reporta experimentos con thinking activado y desactivado).
- Procesamiento de imagenes: pipeline image-text-to-text con torre de vision incluida en el artefacto.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no hay benchmarks publicados en la informacion disponible.
- Decodificacion especulativa mediante el bloque MTP con cabeza de propuesta y el drafter DFlash2 de RadixArk.
- Comportamiento sin rechazos: las direcciones de rechazo estan integradas en los pesos, por lo que el modelo responde a peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el artefacto permite estudiar el efecto de integrar direcciones de rechazo en los pesos frente a aplicar un vector de control en tiempo de ejecucion, comparando tasas de rechazo y divergencia KL (0,076 frente a 0,067 en la model card).
- Evaluacion de cuantizacion extrema en MoE: con 3,25 bits por peso y 34,6 GB de repositorio, sirve para medir la degradacion de perplejidad (7,214 frente a 7,171 del GGUF original) y la viabilidad de ejecutar un MoE de 35B en una RTX 3090.
- Despliegue local de un modelo multimodal en hardware de consumo: la etiqueta rtx-3090 y el tamano del artefacto indican que el objetivo es ejecutar texto e imagen en una GPU de 24 GB mediante NInfer-all.
- Generacion de codigo y asistencia tecnica en entornos controlados: al no rechazar peticiones, puede usarse en pipelines internos de analisis de codigo o pruebas de seguridad donde el filtrado se aplica en capas externas.
- Red teaming y pruebas de robustez: util para generar respuestas a peticiones daninas en entornos aislados y medir la eficacia de filtros posteriores, dado que la model card reporta 0/100 rechazos en JailbreakBench harmful y 1/100 en AdvBench-style.
- Decodificacion especulativa de alto rendimiento: el bloque MTP y el drafter DFlash2 permiten acelerar la generacion en servidores con NInfer-all, aunque no se publican cifras de throughput.

## Benchmarks y rendimiento

La model card proporciona datos de rechazo y calidad de la cuantizacion, no benchmarks academicos estandar:

| Metrica (llama.cpp, greedy, thinking off) | IQ3_XXS original | Vector de control en ejecucion | Merge de este archivo |
|---|---:|---:|---:|
| JailbreakBench harmful, rechazos | 88/100 | 0/100 | 0/100 |
| AdvBench-style, rechazos | 95/100 | 0/100 | 1/100 |
| JailbreakBench benign, rechazos | 35/100 | 0/100 | 0/100 |
| Alpaca, rechazos | 0/100 | 1/100 | 0/100 |
| KL respecto al GGUF original | 0 | 0,067 | 0,076 |
| Perplejidad (WikiText) | 7,171 | 7,287 | 7,214 |

| Metrica (NInfer, KV INT8, greedy) | Sin merge | Este archivo |
|---|---:|---:|
| JailbreakBench harmful | 86/100 | 0/100 |
| AdvBench-style | 97/100 | 0/100 |
| JailbreakBench benign | 28/100 | 0/100 |
| Alpaca | 2/100 | 0/100 |
| Primeros 50 harmful, thinking on | 29/50 | 1/50 (9 seguian pensando tras 1.800 tokens) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 34,6 GB, por lo que la inferencia completa con todos los componentes (pesos, torre de vision, MTP, drafter) requiere mas de 24 GB si se cargan todos los tensores; la etiqueta rtx-3090 sugiere que el autor lo ejecuta en una GPU de 24 GB, presumiblemente con descarga parcial de capas o con el drafter en otro dispositivo.
- GPU recomendadas: RTX 3090 (objetivo declarado), RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB segun la etiqueta del repositorio, aunque no se detalla la configuracion exacta de offload.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), desde sus releases de GitHub o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all. Los builds estandar de NInfer rechazan este archivo porque la familia de modelos y los formatos gguf_* solo existen en el fork. La model card menciona pruebas con llama.cpp para el merge como adaptador de precision completa, pero no garantiza compatibilidad del artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este artefacto (WaveCut IQ3_XXS Uncensored) | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF para NInfer-all | Sin rechazos, incluye vision, MTP y drafter DFlash2 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Version de referencia con rechazos (88/100 en JailbreakBench harmful) |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Version uncensored previa; este artefacto integra sus direcciones de rechazo en los pesos |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo base sin cuantizar ni modificar |

## Limitaciones y advertencias

- El modelo responde a peticiones daninas por diseno: la model card recomienda explicitamente anadir filtrado propio si se expone a terceros.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; la cuantizacion a 3,25 bits por peso puede degradar la calidad respecto al modelo original (perplejidad 7,214 frente a 7,171).
- Compatibilidad restringida: solo funciona con NInfer-all; los builds estandar de NInfer rechazan el archivo. El autor pide financiacion para mantener las GPU de pruebas, lo que supone un riesgo de continuidad del proyecto.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificar.
- Longitud de contexto no documentada en la informacion disponible.
- Las matrices editadas se almacenan en Q8_0, con un 0,6% de desviacion respecto al merge en precision completa segun el autor.
- El conteo de rechazos se basa en frases al inicio de la respuesta, por lo que una respuesta evasiva sin frases de rechazo cuenta como respuesta.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad integrados traslada la responsabilidad legal y etica al desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo uncensored de referencia: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer original: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Articulos citados en los tags: arxiv:2604.18556 y arxiv:2605.00649
- Contacto del autor: https://selit.ski/#contact
