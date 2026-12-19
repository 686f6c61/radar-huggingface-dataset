# SYEDSHAAZ/Synapse-1-0.8B

## Resumen

Synapse-1-0.8B es un modelo de generacion de texto de 0,81 mil millones de parametros desarrollado por SYEDSHAAZ, construido sobre la base de Qwen/Qwen3.5-0.8B. Su propuesta principal es sustituir la cache KV clasica, que crece de forma lineal con la longitud del contexto, por un estado de trabajo de memoria constante de 13,50 MB en complejidad O(1), valido desde 4K hasta mas de 262K tokens. El autor lo presenta como el companero ultraligero para dispositivos del modelo hermano Synapse-1-28B.

La relevancia del modelo radica en su enfoque para IA en el borde (edge AI): mantiene un consumo de memoria fijo independientemente de la longitud de la secuencia, lo que permite procesar flujos de texto largos en hardware con recursos limitados. El autor reporta 83,5 tokens por segundo en un portatil Apple M3 con pesos estaticos de aproximadamente 0,43 GiB en cuantizacion de 4 bits, ademas de cartuchos de memoria serializada `.synapse` de 1,50 MB.

El modelo se distribuye bajo licencia Apache-2.0 en formato safetensors (bfloat16) y el repositorio ocupa 0,1 GB. No se han publicado datos sobre idiomas soportados ni sobre el proceso de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-0.8B con mecanismo de memoria de trabajo constante O(1) (zero-KV) |
| Parametros totales | 0,81B (810 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4K hasta 262K+ tokens con memoria constante; evaluado hasta 32.768 tokens |
| Tipos de cuantizacion | bfloat16 en pesos publicados; el autor reporta ejecucion con pesos estaticos de 4 bits (~0,43 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16); runtime precompilado para Apple Silicon (arm64) y cartuchos `.synapse` |

## Arquitectura y entrenamiento

Synapse-1-0.8B parte de Qwen/Qwen3.5-0.8B y le anade un mecanismo propietario denominado zero-KV que elimina la cache KV creciente y la sustituye por un estado de trabajo fijo de 13,50 MB en complejidad O(1). El modelo se acompana de cartuchos de memoria serializada `.synapse` de 1,50 MB que almacenan estado sinaptico portable. El autor incluye un runtime binario precompilado para Apple Silicon (arm64) en el directorio `zerokv_runtime/` y un script `quickstart.py` para la carga del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un modo de razonamiento silencioso con "ondas" internas (el autor reporta una media de 3,25 ondas silenciosas en GSM8K) y hace referencia a etiquetas think, pero no detalla el mecanismo de entrenamiento asociado. Tampoco se especifica si el ajuste del mecanismo zero-KV se realizo mediante fine-tuning supervisado, destilacion o entrenamiento desde cero sobre la base de Qwen.

## Capacidades

- Generacion de texto autoregresiva con contexto largo (hasta 262K+ tokens segun el autor) manteniendo memoria de trabajo constante.
- Razonamiento de multiples pasos con modo de razonamiento silencioso (ondas internas, sin tokens de prosa visibles en la evaluacion de GSM8K).
- Generacion de codigo en Python: el autor reporta 46,67% pass@1 en un subconjunto de funciones cortas de HumanEval y 21,34% en los 164 problemas completos con limite estricto de 192 tokens.
- Razonamiento matematico basico: 23,50% en GSM8K (200 problemas de test).
- Seguimiento de estado en flujos largos con multiples cadenas en competencia (el autor reporta 100% de recuperacion exacta a 2.048 tokens y 63,33% a 16.384 tokens).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistentes en dispositivos de borde con flujos de texto largos: el modelo mantiene 13,50 MB de estado constante independientemente de la longitud de la entrada, lo que permite procesar conversaciones o documentos extensos en portatiles y dispositivos con memoria limitada sin que la cache KV crezca.
- Analisis de registros o streams continuos en local: con memoria O(1) y 83,5 tokens por segundo en Apple M3, es adecuado para procesar flujos de telemetria o logs de forma continua en un portatil sin agotar la memoria.
- Recuperacion de hechos en contextos largos con informacion intercalada: el autor demuestra capacidad para recordar hechos activos cuando la ventana local no los contiene (100% de recuperacion exacta a 2.048 tokens en su evaluacion de tres cadenas competidoras), util en tareas de resumen de documentos largos o QA sobre corpus extensos.
- Generacion de codigo asistida en el editor: con 46,67% pass@1 en funciones cortas de HumanEval, puede emplearse para autocompletado de funciones pequenas en entornos de desarrollo integrados que requieran inferencia local sin GPU dedicada.
- Refactorizacion de repositorios con contexto largo: el autor reporta 56% a 16K y 64% a 32K en una tarea de `RepoRefactor` en Python con tres cadenas competidoras, lo que lo hace candidato para herramientas de analisis de codigo en local.
- Prototipado de agentes con memoria persistente: los cartuchos `.synapse` de 1,50 MB permiten serializar y restaurar estado sinaptico entre sesiones, util para prototipos de agentes con memoria portable en dispositivos sin conexion.
- Evaluacion e investigacion de mecanismos zero-KV: el modelo y su runtime sirven como banco de pruebas para estudiar alternativas a la cache KV en arquitecturas transformer de pequeno tamano.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del propio autor (`benchmark_results.json`). No se dispone de verificacion independiente.

| Benchmark | Synapse-1-0.8B | Qwen3.5-0.8B (Full-KV) | Notas |
|---|---|---|---|
| Recuperacion exacta (2.048 tokens, 3 cadenas) | 100,0% | 6,7% (26,7% ciudad) | 0% de hechos activos en ventana local; 14,9x en exacto |
| Recuperacion exacta (4.096 tokens) | 80,00% (83,33% ciudad) | no disponible | 695 ms |
| Recuperacion exacta (16.384 tokens) | 63,33% | no disponible | 1,07 s |
| Recuperacion exacta (32.768 tokens) | 56,67% (63,33% ciudad) | no disponible | 1,41 s |
| HumanEval pass@1 (funciones cortas) | 46,67% | no disponible | 21,34% en 164 problemas con limite de 192 tokens |
| GSM8K (200 test) | 23,50% | no disponible | 3,25 ondas silenciosas de media, 0 tokens de prosa think |
| RepoRefactor Python (3 cadenas) | 56,00% (16K) / 64,00% (32K) | no disponible | 0% de hotfixes en ventana local |
| Velocidad en Apple M3 | 83,5 tok/s | no disponible | ~0,43 GiB de pesos estaticos en 4 bits |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,43 GiB con pesos estaticos en cuantizacion de 4 bits, mas 13,50 MB de estado de trabajo constante O(1). En bfloat16 los pesos de 0,81B ocupan aproximadamente 1,6 GB.
- GPU recomendadas: el autor solo reporta ejecucion verificada en Apple Silicon (M3, arm64) mediante runtime precompilado. Para GPU NVIDIA/AMD no se proporcionan datos.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM en 4 bits; el modelo esta disenado para ejecucion en CPU y dispositivos de borde.
- Opciones de despliegue: runtime propietario `zerokv_runtime/` (binario arm64 precompilado) y `quickstart.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el mecanismo zero-KV probablemente requiere el runtime del autor.
- Latencia y throughput: 83,5 tokens por segundo en Apple M3 segun el autor; latencias de evaluacion de 695 ms (4K), 1,07 s (16K) y 1,41 s (32K) en las tareas de recuperacion de estado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synapse-1-0.8B | 0,81B | 4K-262K+ (O(1)) | 13,50 MB constante | Apache-2.0 | Hugging Face (runtime arm64) |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible en la informacion | Cache KV creciente | no disponible en la informacion | Hugging Face (base del modelo) |
| SYEDSHAAZ/Synapse-1-28B | 28B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo hermano) |

La comparativa directa con Qwen3.5-0.8B Full-KV solo esta disponible para la tarea de recuperacion de estado a 2.048 tokens, donde Synapse-1-0.8B reporta 100% exacto frente al 6,7% del modelo base. No se dispone de datos comparativos con otros modelos de 0,8B de la misma categoria (Llama, Gemma, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene 0,81B de parametros: su rendimiento en tareas complejas es limitado (23,50% en GSM8K, 21,34% en HumanEval completo con limite de 192 tokens).
- Los benchmarks provienen exclusivamente del autor y no han sido verificados de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- El mecanismo zero-KV y el runtime `zerokv_runtime/` son propietarios y solo se distribuye binario precompilado para Apple Silicon (arm64); no hay soporte documentado para otras plataformas ni para frameworks estandar de inferencia.
- La recuperacion de hechos decae con la longitud del contexto: del 100% a 2.048 tokens al 56,67% a 32.768 tokens en la evaluacion del autor.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar riesgos de alucinacion y sesgo.
- La licencia Apache-2.0 permite uso comercial, pero el runtime propietario asociado puede tener condiciones distintas no especificadas en la model card.
- El modelo se presenta como "companero" de Synapse-1-28B; su uso en produccion sin el runtime del autor no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/SYEDSHAAZ/Synapse-1-0.8B
- Modelo hermano Synapse-1-28B: https://huggingface.co/SYEDSHAAZ/Synapse-1-28B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Artifactos incluidos en el repo: `synapse1_weights.safetensors`, `portable_brain.synapse`, `benchmark_results.json`, `zerokv_runtime/`, `quickstart.py`
