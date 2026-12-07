# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 es un artefacto de cuantizacion publicado por WaveCut sobre el modelo Qwen4-35B-A3B, un mixture of experts de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. El modelo original lo desarrolla Qwen y ha sido cuantizado por ISTA-DASLab mediante GSQ (cuantizacion por tensor) y RCO (asignacion de tipo ggml bajo un presupuesto de tamano), y posteriormente modificado por alesha-pro para eliminar los rechazos en los pesos. Esta ficha describe el artefacto de WaveCut, que empaqueta esa variante sin censura en formato GGUF de 3,25 bits por peso para el motor NInfer.

La relevancia del artefacto es doble. Por un lado, demuestra que es posible ejecutar un MoE multimodal de 35B con vision, bloque MTP y decodificacion especulativa en una unica RTX 3090 gracias a una cuantizacion mixta muy agresiva (IQ1_M a IQ3_S en expertos enrutados, Q8_0 en expertos compartidos y matrices editadas). Por otro, integra las direcciones de rechazo de alesha-pro directamente en 39 matrices de salida de atencion y Gated DeltaNet, de modo que el modelo no necesita vector de control, adaptador ni build especial para dejar de rechazar peticiones.

El contexto, los idiomas soportados y los datos de entrenamiento originales no se detallan en la informacion disponible; la model card se centra en la composicion del artefacto, las metricas de rechazo y la comparacion con el GGUF original. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts con 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos mas un experto compartido, bloque MTP, torre de vision y embedding n-gram con hash |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 segun tensor; media de 3,25 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3), con torre de vision en mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso con 40 capas: 30 capas de Gated DeltaNet (un mecanismo de estado recurrente con compuertas) y 10 capas de atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan ocho por token mas un experto compartido, lo que da unos 3B parametros activos sobre 35B totales. Incorpora ademas un embedding n-gram con hash (componente PLE), un bloque MTP (multi-token prediction) con cabeza de propuesta y una torre de vision, lo que habilita la pipeline image-text-to-text.

Sobre el entrenamiento original no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion y edicion: GSQ cuantiza cada tensor de forma independiente y RCO le asigna un tipo ggml bajo un presupuesto de tamano. El artefacto de WaveCut edita 39 matrices de salida (atencion y Gated DeltaNet) fusionando las direcciones de rechazo de alesha-pro, mantiene los bloques ggml del resto de tensores byte a byte (salvo las matrices de hiperconexion del mixer final y del bloque MTP, recuantizadas a Q8_0) y el motor multiplica los bloques in situ. La fusion se aplico como adaptador de precision completa en llama.cpp y se almacena como Q8_0, con un 0,6% de desviacion. Incluye el bloque MTP con su cabeza de propuesta y el drafter DFlash2 de RadixArk.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y video: la pipeline es image-text-to-text e incluye la torre de vision en BF16 con las configuraciones de preprocesador de imagen y video de la release.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, no cuantificadas de forma especifica en la informacion disponible.
- Decodificacion especulativa mediante el bloque MTP y el drafter DFlash2, que acelera la generacion en NInfer-all.
- Prediccion multi-token (MTP) con cabeza de propuesta sobre las 131.072 filas mas frecuentes de la tabla de salida.
- Modo sin censura: los rechazos se eliminan en los pesos, sin vector de control ni adaptador.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el artefacto permite estudiar el comportamiento de un modelo con las direcciones de rechazo eliminadas en los pesos, comparando sus respuestas con las del GGUF original y con la variante de vector de control en tiempo de ejecucion.
- Despliegue local en una RTX 3090: con 17,3 GB de repo y 3,25 bits por peso, el modelo cabe en una GPU consumer de 24 GB, lo que permite experimentar con un MoE de 35B y vision sin infraestructura de centro de datos.
- Evaluacion de cuantizacion extrema: sirve para medir el impacto de IQ1_M a IQ3_S en expertos enrutados sobre perplejidad (7,214 frente a 7,171 del stock) y divergencia KL (0,076) en WikiText.
- Generacion de imagenes a texto y video a texto en local: la torre de vision en BF16 y el preprocesador de video permiten tareas multimodales en un solo equipo.
- Pruebas de robustez frente a jailbreaks: la model card reporta 0/100 rechazos en JailbreakBench harmful y 1/100 en AdvBench-style, util para medir la eficacia de filtros externos.
- Decodificacion especulativa en produccion: el bloque MTP y el drafter DFlash2 permiten evaluar el rendimiento de la generacion especulativa con NInfer-all en cargas reales.
- Experimentacion con arquitecturas hibridas: las 30 capas de Gated DeltaNet y las 10 de atencion dispersa permiten estudiar el comportamiento de modelos hibridos a gran escala en hardware consumer.

## Benchmarks y rendimiento

| Metrica (llama.cpp, greedy, thinking off) | Stock IQ3_XXS | Vector de control en tiempo de ejecucion | Merge de este archivo |
|---|---:|---:|---:|
| JailbreakBench harmful, rechazados | 88/100 | 0/100 | 0/100 |
| AdvBench-style, rechazados | 95/100 | 0/100 | 1/100 |
| JailbreakBench benign, rechazados | 35/100 | 0/100 | 0/100 |
| Alpaca, rechazados | 0/100 | 1/100 | 0/100 |
| KL respecto al GGUF stock | 0 | 0,067 | 0,076 |
| Perplejidad (WikiText, 40 KB) | 7,171 | 7,287 | 7,214 |

En NInfer (`ninfer-serve`, KV en INT8, greedy, thinking off) el archivo no rechazo ninguna de las 400 peticiones de prueba. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 17,3 GB; la inferencia completa requiere espacio adicional para KV cache y buffers, por lo que se recomienda al menos 20-22 GB de VRAM.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado en los tags; tambien cabe en RTX 4090, A100 y H100 con margen amplio.
- Cabe en GPU consumer: si, en RTX 3090, 4090 y modelos con 24 GB o mas. En GPUs de 16 GB o menos no es viable con esta cuantizacion.
- Opciones de despliegue: NInfer-all (rama `master` de iamwavecut/ninfer-all, commit `bd95713857` o release 2026-12-07.2). Las builds stock de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all. No se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP y DFlash2 deberia reducir la latencia frente a generacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este artefacto (WaveCut) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF en HF, motor NInfer-all | Sin censura en pesos, 3,25 bits por peso |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF en HF | Stock con rechazos, perplejidad 7,171 |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF en HF | Sin censura con vector de control |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | Pesos originales en HF | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El modelo responde a peticiones daninas: la model card advierte explicitamente que hay que anadir filtrado propio si se expone a terceros.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad factual; la cuantizacion extrema en expertos enrutados (IQ1_M a IQ3_S) puede degradar la coherencia en dominios especializados.
- La perplejidad sube de 7,171 a 7,214 y la KL es 0,076 respecto al stock, lo que indica una degradacion pequena pero medible.
- El conteo de rechazos se hace por frases al inicio de la respuesta, por lo que una respuesta evasiva sin esas frases cuenta como respuesta.
- Compatibilidad restringida: las builds stock de NInfer rechazan el archivo; solo funciona con NInfer-all. No se documenta soporte en otros motores.
- La tabla n-gram no esta incluida en el archivo: el componente `ngram` referencia una tabla externa identificada por SHA-256 (`3d2a20b5…`), publicada por separado.
- Idiomas soportados y longitud de contexto no documentados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de censura puede incumplir politicas de plataformas o normativa aplicable segun el caso de uso.
- El proyecto depende de financiacion personal del autor para las GPU; la continuidad de NInfer-all no esta garantizada.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante sin censura de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Ultima release: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor: https://selit.ski/#contact
- Paper GSQ (referencia): arxiv:2604.18556
- Paper RCO (referencia): arxiv:2605.00649
