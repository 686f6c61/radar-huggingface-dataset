# zapabobouj/Muse-Glimmer-1.5-30B-MoE4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-MoE4-GGUF es una conversión experimental publicada por el usuario zapabobouj sobre el checkpoint cuantizado en Q4_K de la familia Muse-Glimmer 1.5 30B, originalmente distribuido por joaoalvarenga en una variante "uncensored" derivada de Meta Muse-Glimmer 1.5. El autor reorganiza las canales feed-forward de las 52 capas en cuatro grupos contiguos de bloques Q4_K (20, 20, 19 y 19) para simular un comportamiento de mezcla de expertos (MoE-4) que el runner de Strata (fork Hakua) ejecuta completo en cada token.

El modelo tiene 28.387.806.720 parámetros en los metadatos del Hub y se distribuye como un único GGUF de 15.990.857.600 bytes (Q4_K), con tokenizer y plantilla de chat originales preservados. Su relevancia es acotada: se trata de un experimento de ingeniería de inferencia (verificación de salidas idénticas entre Dense y MoE-4, integración de búsqueda n-gram DSV4.1-Flash-1214 y QSA en 13 capas) más que de un modelo nuevo con entrenamiento adicional. El propio autor advierte que no se alcanzaron los objetivos de 2.000 tokens/s en prefill ni 150 tokens/s en decode, y que no existe una comparación completa de motor que demuestre una aceleración de 2,2× frente a Basalt, Maya, Yasakani o LeanSonic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con canales feed-forward divididas en 4 grupos contiguos (MoE-4 simulado, no MoE entrenado); 52 capas |
| Parametros totales | 28.387.806.720 |
| Parametros activos | No aplica como MoE real: el runner usa las cuatro slices de experto en cada token (equivalente a denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (fichero principal); el autor menciona también variantes Q8_0 MoE-4 y Q4_K Dense compatibles con el mismo índice QSA |
| Idiomas soportados | Inglés y japonés (según tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 52 capas del que no se publican detalles de atención, dimensión oculta ni número de cabezas. La conversión no entrena nada: parte del fichero INT4 Q4_K "uncensored" de joaoalvarenga (SHA-256 `24ae7b3e...c3e7`) y divide las canales feed-forward de cada capa en cuatro grupos contiguos de bloques Q4_K (20, 20, 19 y 19), con zero padding en los dos grupos más cortos y un factor de cuatro en cada down projection para compensar el peso uniforme de un cuarto. Los 731 tensores originales se verificaron tras la reversión y se comprobaron los 52 tensores de router uniforme.

No hay información sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de atención. El checkpoint base fue modificado por su distribuidor y esta conversión no añade entrenamiento de seguridad. El autor documenta que la búsqueda n-gram DSV4.1-Flash-1214 (DSE1) se ejecuta en tiempo de inferencia a través del puente C de Qwen4 en Strata, indexando el prompt y los tokens ya emitidos, comparando el sufijo exacto y verificando la continuación propuesta con decodificación greedy; no hay pesos ni tokenizer de DeepSeek embebidos en el GGUF. En las pruebas emparejadas Dense y MoE-4 generaron los mismos 12.181 IDs de salida.

## Capacidades

- Generación de texto conversacional en inglés y japonés, con plantilla de chat original preservada.
- Razonamiento de varios pasos y verificación de continuaciones propuestas mediante decodificación greedy (en el runner Strata).
- Ejecución de tareas de código y aritmética sencilla, evidenciada por las pruebas documentadas (tarifa de aparcamiento en Python, comprobación aritmética de arranque, prueba de π > 3,05).
- Soporte de búsqueda n-gram sobre historial de tokens (DSV4.1-Flash-1214 / DSE1) en tiempo de inferencia, con contadores por tarea.
- Compatibilidad con QSA Indexer en 13 capas (índice descargable por separado, revisión `fc97aa68`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Experimentación con motores de inferencia: el GGUF sirve para validar runners que soportan MoE-4 simulado y comparar salidas Dense frente a MoE-4 token a token, como demuestra la verificación de 12.181 IDs idénticos.
- Investigación sobre decodificación especulativa con búsqueda n-gram: los contadores por tarea (Pagoda Bench, Pelican on a bicycle, prueba de π, tarifa de aparcamiento) permiten medir continuaciones ofrecidas, lotes de verificación y predicciones entregadas en un pipeline real.
- Pruebas de cuantización Q4_K en un modelo de ~28.400 millones de parámetros: útil para estudiar el impacto de dividir canales feed-forward en cuatro grupos con padding y factor de compensación en down projection.
- Evaluación de perplejidad con y sin lookup: el autor publica una prueba de perplejidad de 64 posiciones con `STRATA_MUSE_LOOKUP=0`, replicable para comparar configuraciones del runner.
- Chat local en inglés o japonés con un modelo sin filtros de seguridad: adecuado solo en entornos controlados, dado que la variante base es "uncensored" y la conversión no añade entrenamiento de seguridad.
- Integración con el ecosistema Strata (app de escritorio y chat de terminal): el modelo se selecciona como Muse-Glimmer y se le asignan roles de GPU, con `STRATA_MUSE_MOE4` apuntando al GGUF absoluto.
- Benchmarking de QSA: el mismo índice QSA funciona con Q4_K Dense, Q4_K MoE-4 y Q8_0 MoE-4, lo que permite comparar las tres variantes bajo la misma configuración de 13 capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son los contadores de la búsqueda n-gram, aplicables por separado a Dense y a MoE-4 (sus contadores coincidieron):

| Tarea | Continuaciones ofrecidas | Lotes de verificación | Predicciones entregadas |
|---|---:|---:|---:|
| Pagoda Bench | 1.326 | 1.326 | 2.818 |
| Pelican on a bicycle | 422 | 422 | 1.446 |
| Prueba de π > 3,05 | 102 | 102 | 277 |
| Tarifa de aparcamiento en Python | 11 | 11 | 15 |

El autor aclara que "predicciones entregadas" cuenta predicciones del target emitidas desde lotes de verificación, incluidas correcciones de Muse en el primer desajuste, y que los logs no separan tokens de propuesta aceptados, por lo que no establecen una tasa de aceptación ni miden la aceleración del lookup. Las ejecuciones emparejadas usaron `STRATA_MUSE_LOOKUP=1` y QSA en 13 capas, con CUDA Graph replay desactivado. No se alcanzaron los objetivos de 2.000 tokens/s en prefill ni 150 tokens/s en decode, y no hay comparación de motor completo que demuestre 2,2× frente a Basalt, Maya, Yasakani o LeanSonic.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K ocupa 15,99 GB en disco; en memoria se requiere aproximadamente esa cifra más overhead de contexto y buffers del runner, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: no disponible de forma explícita; el comando de ejemplo usa dos dispositivos CUDA (`--gpus 0,1`), lo que sugiere reparto entre dos GPU.
- Cabe en GPU consumer: no confirmado; 16 GB de pesos más overhead hace improbable que quepa en una GPU de 16 GB, y probablemente requiera 24 GB o reparto multi-GPU.
- Opciones de despliegue: runner Muse MoE-4 de Strata (fork Hakua de zapabob, con `STRATA_MUSE_MOE4` y `STRATA_MUSE_ENGINE`), app de escritorio de Strata y chat de terminal (`python terminal/strata.py muse chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se alcanzaron los objetivos de 2.000 tokens/s en prefill ni 150 tokens/s en decode; no se publican cifras finales alcanzadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MoE4-GGUF (este) | 28.387.806.720 | No disponible | Sin benchmarks estándar; contadores n-gram publicados | Apache 2.0 | GGUF en Hugging Face |
| joaoalvarenga/Muse-Glimmer-1.5-30B-GGUF-uncensored | No disponible (mismo checkpoint base) | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | No disponible | No disponible | No disponible | No disponible | Referenciado como familia base |
| Variante Q8_0 MoE-4 y Q4_K Dense del mismo autor | No disponible | No disponible | Comparten índice QSA y configuración de 13 capas | Apache 2.0 | Mencionadas en la model card |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, salvo la identidad del checkpoint base y la compatibilidad del índice QSA entre variantes.

## Limitaciones y advertencias

- El checkpoint base es una variante "uncensored" modificada por su distribuidor y esta conversión no añade entrenamiento de seguridad; debe usarse en un entorno adecuado para un modelo sin filtros.
- La arquitectura MoE-4 es simulada: el runner usa las cuatro slices en cada token, por lo que no hay ganancia de parámetros activos frente a un modelo denso.
- No se alcanzaron los objetivos de rendimiento declarados (2.000 tokens/s prefill, 150 tokens/s decode) y no existe comparación de motor completo que respalde la aceleración de 2,2× frente a otros motores.
- Los contadores n-gram no separan tokens de propuesta aceptados, por lo que no permiten calcular tasa de aceptación ni medir la aceleración del lookup.
- El índice QSA es una descarga separada y debe prepararse antes de iniciar el chat si se quiere usar.
- No se dispone de longitud de contexto, datos de entrenamiento, sesgos conocidos ni evaluación de alucinación en la información proporcionada.
- Idiomas limitados a inglés y japonés según los tags; no hay evaluación multilingüe publicada.
- La licencia Apache 2.0 acompaña a la conversión, pero el autor no documenta la licencia del checkpoint base modificado por su distribuidor.
- El repositorio tiene 178 descargas y 6 likes, con creación y actualización en diciembre de 2026; es un artefacto experimental con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zapabobouj/Muse-Glimmer-1.5-30B-MoE4-GGUF
- GGUF directo: https://huggingface.co/zapabobouj/Muse-Glimmer-1.5-30B-MoE4-GGUF/resolve/main/Muse-Glimmer-1.5-30B-MoE4-Q4_K.gguf
- Checkpoint base: https://huggingface.co/joaoalvarenga/Muse-Glimmer-1.5-30B-GGUF-uncensored
- Familia base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Índice QSA: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer/tree/fc97aa68ff2d75d56dc8699d5e116ee38484d62c
- Repositorio Strata (fork Hakua): https://github.com/zapabob/Strata
- Documentación MoE-4: https://github.com/zapabob/Strata/blob/main/docs/MUSE_MOE4.md
- Puente C Qwen4 para n-gram: https://github.com/zapabob/Strata/blob/8fc9f91e4d1954f407291efbcdb273e24bf3262a/tools/ds4_to_qwen4_engram/d4q4_qwen4_ngram.h#L400-L458
- Target Muse: https://github.com/zapabob/Strata/blob/8fc9f91e4d1954f407291efbcdb273e24bf3262a/engine/src/muse_glimmer/muse_history.hpp#L34-L42
- Índice de historial: https://github.com/zapabob/Strata/blob/8fc9f91e4d1954f407291efbcdb273e24bf3262a/engine/src/muse_glimmer/muse_dse1.hpp#L11-L100
- Definición de contadores: https://github.com/zapabob/Strata/blob/8fc9f91e4d1954f407291efbcdb273e24bf3262a/engine/src/muse_glimmer/muse_glimmer_main.cpp#L448-L565
- Registro de release emparejado: https://github.com/zapabob/Strata/blob/8fc9f91e4d1954f407291efbcdb273e24bf3262a/docs/bench-results/muse-20261222/verification.json
- Prueba de perplejidad: https://github.com/zapabob/Strata/blob/8fc9f91e4d1954f407291efbcdb273e24bf3262a/docs/muse-ppl-20261222.json
- Datos de verificación y contadores: benchmarks/verification.json, benchmarks/ngram.json, benchmarks/generated-ids.json y benchmarks/render.json (rutas relativas del repositorio)
