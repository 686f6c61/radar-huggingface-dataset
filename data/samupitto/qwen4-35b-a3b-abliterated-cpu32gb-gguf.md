# samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-CPU32GB-GGUF es una cuantizacion GGUF de precision mixta (receta MIX-Q4_K) del modelo Qwen4-35B-A3B en su variante abliterated, publicada por el usuario samupitto. El modelo original es un transformer MoE de 35B parametros totales con unos 3B activos por token, disenado para ejecutarse en hardware sin GPU: el repositorio apunta explicitamente a mini-PC con CPU x86-64 AVX2 y 32 GB de RAM, sin offload a GPU.

La relevancia de esta publicacion radica en su enfoque de ingenieria: incluye un parche de ik_llama.cpp (el llama.cpp mainline no soporta el tipo de cuantizacion IQ3_K presente en el fichero), cabezales de decodificacion especulativa MTP de baja redundancia, una tabla PLE (per-layer embeddings) con hashing de trigramas que se lee bajo demanda desde disco, y mediciones reproducibles en un Ryzen 7 4800U con limite de potencia SMU de 16 W. El modelo base ha sido modificado para reducir rechazos (abliterated), lo que exige revision de salidas antes de usarlo en produccion.

El contexto declarado en metadatos es de 1.048.576 tokens, aunque esta release solo esta probada a 48k. La licencia es Apache 2.0 y el repo ocupa 30,4 GB repartidos en dos shards GGUF mas tres artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas Gated DeltaNet (atencion lineal) + 1 capa MTP; cada 4a capa es atencion completa (16 cabezas Q / 2 KV, con indexer de atencion); hidden size 2048 |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35B en la model card |
| Parametros activos | ~3B por token (256 expertos enrutados, 8 activos + 1 compartido por capa) |
| Longitud de contexto | 1.048.576 en metadatos; probado a 48k en esta release |
| Tipos de cuantizacion | MIX-Q4_K: Q4_K 37%, IQ4_XS 35%, IQ3_K 28% en expertos (~4,06 bpw medios); MTP en Q5_K; routers F32; PLE en IQ4_NL; proyecciones PLE y indexer BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, ~30,44 GB) + 3 artefactos binarios (scr512.bin, dbasis256.bin, py65536.txt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `qwen4exp` documentada en los metadatos GGUF: 40 capas mas una capa MTP (multi-token prediction), hidden size 2048. Treinta capas usan Gated DeltaNet (atencion lineal), y cada cuarta capa es de atencion completa con 16 cabezas de consulta y 2 de clave/valor, acompanada de un indexer de atencion. El bloque MoE esta presente en todas las capas con 256 expertos enrutados, 8 activos por token y 1 experto compartido, lo que da lugar a unos 3B parametros activos de un total de ~35B. Dispone ademas de una tabla PLE con hashing de trigramas (160M filas x 128) que alimenta la capa 1.

La cuantizacion se genero con una importance matrix de 22 chunks x 512 tokens de texto de codigo. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante abliterated implica una modificacion de pesos para reducir rechazos, pero no se detalla el procedimiento. Como innovaciones tecnicas destacables, la release incorpora un cabezal de salida low-rank protegido (`scr512.bin`), un cabezal borrador MTP disperso/low-rank (`dbasis256.bin` y `py65536.txt`) para decodificacion especulativa, y kernels de replay/fusion para DeltaNet anadidos mediante parche a ik_llama.cpp.

## Capacidades

- Generacion de texto conversacional en modo texto (pipeline `text-generation`).
- Razonamiento y generacion de codigo: la model card reporta HumanEval 148/164, y la importance matrix se construyo con texto de codigo.
- Decodificacion especulativa mediante cabezal MTP (`--spec-type mtp:n_max=5`) para acelerar la generacion.
- Ejecucion en CPU sin GPU con contexto de 48k y ~18 GiB residentes mas tabla PLE leida de disco.
- Compatibilidad con endpoint OpenAI-compatible a traves del script `scripts/run-server.sh` del repositorio GitHub.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en mini-PC sin GPU: el modelo esta calibrado para un Ryzen 7 4800U con 32 GB de RAM y 16 W de limite SMU, alcanzando 28,70 tok/s en decodificacion (SPEED5, in-sample). Es adecuado para entornos donde no hay GPU disponible o el consumo electrico es una restriccion.
- Asistente de codigo en estacion de trabajo con CPU: con HumanEval 148/164 y una importance matrix entrenada con codigo, puede usarse como asistente de autocompletado o generacion de funciones en un servidor CPU-only, siempre que se revise la salida por ser un modelo abliterated.
- Servidor de inferencia compatible OpenAI en intranet: el script de despliegue sirve un endpoint OpenAI-compatible a 48k de contexto, lo que permite integrarlo en herramientas que ya hablan con la API de OpenAI sin reescribir clientes.
- Procesamiento de documentos largos en local: el contexto probado de 48k permite resumir o extraer informacion de contratos, informes o ficheros de codigo extensos sin depender de servicios en la nube.
- Investigacion sobre cuantizacion y despliegue eficiente: el repo documenta la receta MIX-Q4_K, los tipos exactos por componente y las mediciones de tok/s con limites de potencia SMU, lo que lo convierte en una referencia reproducible para estudiar cuantizacion mixta en MoE.
- Evaluacion de modelos abliterated: util para investigadores que necesitan medir el impacto de la modificacion de pesos en calidad, rechazos y sesgos, con un baseline de rendimiento medido en hardware concreto.
- Prototipado de pipelines conversacionales multi-turno: el contexto de 48k y el endpoint compatible permiten probar dialogos largos o cadenas de razonamiento en un entorno aislado sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| HumanEval | 148/164 | Reportado en la model card |
| Decode SPEED5 (5 prompts de codigo, in-sample) | 28,70 tok/s | Ryzen 7 4800U, 8 hilos, 16 W SMU, sin GPU |
| Decode SPEED5 | 30,50 tok/s | Misma configuracion, 25 W SMU, ejecucion unica |
| Decode wide24 (24 prompts, in-sample) | 26,90 tok/s | 16 W SMU |
| Decode wide24 | 29,17 tok/s | 25 W SMU |

No se han publicado resultados de benchmarks tipo MMLU, GSM8K o similares en la informacion disponible. Las cifras de tok/s son mediciones in-sample del autor y no se acompanan de comparaciones con baseline.

## Requisitos de hardware

- RAM: 32 GB recomendados; ~18 GiB residentes del trunk mas 11,5 GB de tabla PLE leida bajo demanda desde disco, mas ~0,6 GiB de KV a 48k.
- Disco: ~31 GB para los pesos y artefactos.
- CPU: Linux x86-64 con AVX2; el autor probo un AMD Ryzen 7 4800U (Zen 2, 8 nucleos / 16 hilos) con 8 hilos.
- GPU: no requiere GPU ni offload a iGPU; no se han publicado requisitos para GPU.
- Refrigeracion: el chasis probado alcanzo 102 C de Tctl a 16 W y 104,5 C a 25 W; la SMU limita a 100 C, por lo que conviene refrigeracion adecuada.
- Despliegue: exclusivamente con ik_llama.cpp parcheado desde el repositorio GitHub del autor (el llama.cpp mainline no soporta IQ3_K). Opciones alternativas como vLLM, Ollama o TGI no estan soportadas en esta release.
- Latencia y throughput: 28,70 tok/s de decodificacion a 16 W (SPEED5) y 26,90 tok/s (wide24); no se reporta latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-CPU32GB-GGUF (este) | 56,4B totales / ~3B activos | 1M en metadatos, 48k probado | HumanEval 148/164; 28,7 tok/s en CPU 16 W | Apache 2.0 | Hugging Face + GitHub |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (modelo base) | ~35B / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | ~35B / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base identificadas en la informacion proporcionada; no se dispone de datos de rendimiento de las alternativas.

## Limitaciones y advertencias

- Modelo abliterated: los pesos han sido modificados para reducir rechazos, por lo que pueden aparecer salidas no deseadas o inapropiadas; el autor recomienda revisar las salidas antes de confiar en ellas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks de alucinacion.
- Contexto: aunque los metadatos declaran 1.048.576 tokens, esta release solo esta probada a 48k; no hay evidencia de calidad a contextos mayores.
- Dependencia de un fork parcheado: el fichero GGUF usa IQ3_K y requiere ik_llama.cpp con el parche del autor; el llama.cpp mainline falla al cargarlo, lo que limita la portabilidad.
- Rendimiento medido in-sample: las cifras de tok/s provienen de prompts incluidos en la medicion y de una unica maquina; no se han replicado por terceros.
- Restriccion de hardware: requiere Linux x86-64 con AVX2, 32 GB de RAM y ~31 GB de disco; no hay soporte documentado para GPU, ARM ni Windows.
- Idiomas: no se especifica la cobertura linguistica del modelo base ni de la variante abliterated.
- Licencia Apache 2.0: permite uso comercial, pero la modificacion abliterated puede afectar al cumplimiento de politicas de contenido en productos orientados al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF
- Repositorio GitHub (runtime, parche, scripts y mediciones): https://github.com/samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
