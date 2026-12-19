# SYEDSHAAZ/Synapse-1-28B

## Resumen

Synapse-1-28B es un modelo de generacion de texto publicado por el usuario SYEDSHAAZ en Hugging Face, con licencia Apache-2.0 y un total declarado de 28,38 mil millones de parametros. Segun su model card, se construye sobre `Qwen/Qwen3.8-27B` y sustituye la cache KV clasica de crecimiento lineal `O(T)` por un estado de trabajo constante de 96,01 MB (`O(1)`) en las 64 capas, lo que representa una reduccion declarada de 177x frente a los 16,58 GB de cache KV a 262K tokens del modelo base.

La propuesta principal es habilitar contexto largo en hardware de borde con 16-24 GB de memoria, ademas de serializar el estado de trabajo en ficheros `.synapse` de 8,01 MB y ejecutar razonamiento latente "silencioso" sin emitir tokens de pensamiento. El repositorio ocupa 3,0 GB e incluye pesos en `bfloat16`, un runtime precompilado para Apple Silicon (`arm64`), un script de arranque y telemetria de evaluacion.

Conviene senalar que el modelo tiene 0 descargas y 0 likes en el momento de la consulta, que la model card no documenta el procedimiento de entrenamiento ni la composicion de datos, y que los resultados de benchmarks son autoinformados por el autor sin verificacion independiente. La ficha refleja fielmente lo declarado, marcando como "no disponible" todo aquello que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `Qwen/Qwen3.8-27B` con estado de trabajo constante `O(1)` en lugar de cache KV creciente (64 capas) |
| Parametros totales | 28,38B (declarado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (se mencionan pruebas de 4K a 262K+); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | Se menciona despliegue en 4 bits (~14,2 GB de pesos estaticos); no se listan formatos de cuantizacion soportados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`bfloat16`), mas artefactos propietarios `.synapse` y runtime `zerokv_runtime/` |

## Arquitectura y entrenamiento

La model card describe una arquitectura basada en `Qwen/Qwen3.8-27B` en la que se elimina el 100% de la cache KV creciente en las 64 capas y se sustituye por un estado sinaptico de memoria de trabajo constante de 96,01 MB. El autor denomina a este mecanismo "zero-kv" y lo presenta como un organo de memoria dinamica y de "latent wave reasoning" cuyos pesos se distribuyen en `synapse1_weights.safetensors`, que debe emparejarse con el modelo base Qwen. No se detalla el mecanismo interno de compresion, la atencion empleada ni como se preserva la informacion a 262K tokens.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre si los pesos publicados son un fine-tuning completo, un adaptador o un modulo adicional. Tampoco se documenta el proceso de destilacion o ajuste que produce el comportamiento "silent reasoning" (razonamiento latente sin tokens de pensamiento). Los unicos detalles operativos son la reduccion de memoria declarada y la existencia de un runtime precompilado para `arm64` de Apple Silicon.

## Capacidades

- Generacion de texto en ingles (idiomas adicionales no disponibles).
- Razonamiento cientifico y de sentido comun, con un 95,50% declarado en AI2 ARC-Challenge (200 muestras de test).
- Razonamiento matematico multi-paso, con 78,33% en GSM8K (300 muestras) y 80,00% en un subconjunto de 30.
- Generacion de codigo Python ejecutable: 75,00% en MBPP Sanitized (`pass@1`) y 80,00% en OpenAI HumanEval con presupuesto de 192 tokens, bajando a 59,15% con ese limite estricto.
- Seguimiento de estado y sobrescrituras multi-salto en flujos largos: 37,50% a 4K y 45,00% a 32K en la prueba declarada de "Multi-Hop Overwrites".
- Razonamiento latente interno ("silent reasoning") con 0 tokens de pensamiento y 17,67 ms declarados por onda de razonamiento.
- Memoria de trabajo constante `O(1)` de 96,01 MB independiente de la longitud de la secuencia.
- Serializacion y recarga del estado de trabajo en ficheros `.synapse` de 8,01 MB, con recarga declarada inferior a 5 ms.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Asistente de codigo en portatil con GPU de 16 GB: con pesos cuantizados a 4 bits (~14,2 GB) y 96,01 MB de estado, el modelo cabe en un portatil con 16 GB de VRAM y puede mantener sesiones de refactorizacion sobre repositorios de decenas de miles de tokens sin agotar memoria, algo que el modelo base no permite a 32K+.
- Revision de repositorios largos en un solo pase: la memoria constante permite cargar un arbol de codigo de 16K-32K tokens y responder preguntas sobre el sin re-prefill de KV; el autor reporta 70,00% de aciertos en `RepoRefactor` a 16K y 56,67% a 32K.
- Analisis de documentos extensos en dispositivos de borde: informes, contratos o expedientes de mas de 100K tokens pueden procesarse en hardware con 24 GB porque el estado de trabajo no crece con la longitud; el modelo base requeriria mas de 31 GB a 262K.
- Razonamiento matematico y cientifico en entornos sin GPU de datacenter: los resultados declarados en GSM8K (78,33%) y ARC-Challenge (95,50%) lo hacen util para tutoria o resolucion de problemas en local, con la advertencia de que son cifras autoinformadas.
- Sesiones persistentes con "cartuchos" de memoria: tras ingerir un flujo de documentacion o un repositorio, el estado puede volcarse a un fichero `.synapse` de 8,01 MB y recargarse en otro proceso en menos de 5 ms, evitando RAG y re-prefill en asistentes con contexto estable entre sesiones.
- Seguimiento de estado en flujos causales o de variables: el caso de "Multi-Hop Overwrites" a 32K sugiere utilidad en tareas donde se actualizan hechos o variables a lo largo de una conversacion o un log, aunque la tasa declarada (45,00%) es baja para produccion.
- Generacion de codigo en pipelines con presupuesto de tokens ajustado: con 0 tokens de pensamiento y respuestas concisas, encaja en entornos donde el coste por token o la latencia de decodificacion importan, siempre que se acepte el limite de 192 tokens documentado en HumanEval.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card; no hay verificacion independiente.

| Benchmark | Synapse-1-28B (96,01 MB, 0 tokens think) | Qwen/Qwen3.8-27B base | Nota |
|---|---|---|---|
| Memoria de trabajo a 262K tokens | 96,01 MB constante | 16.976 MB (16,58 GB) | 176,8x menor |
| Sobrecarga de razonamiento | 0 tokens think (17,7 ms) | 500-2.000+ tokens think | Sin expansion de tokens |
| AI2 ARC-Challenge (200 test) | 95,50% (201 ms) | Conocimiento base de 27B | Razonamiento cientifico |
| MBPP Sanitized (100 test) | 75,00% | ~70%-79% (rango no-thinking) | `pass@1` en Python |
| GSM8K (300 test / 30 slice) | 78,33% / 80,00% | ~93%-95% con think verboso | Matematicas multi-paso |
| OpenAI HumanEval (<192 / 164) | 80,00% / 59,15% | Presupuesto sin restriccion | `pass@1` con tope de 192 tokens |
| Python RepoRefactor 16K / 32K | 70,00% / 56,67% | OOM en 16 GB a 32K+ | Hotfixes en 3 cadenas |
| Multi-Hop Overwrites 4K -> 32K | 37,50% -> 45,00% | OOM en 16 GB a 32K+ | Seguimiento de estado |

El propio autor cita cifras oficiales del modelo base Qwen3.8-27B en benchmarks agénticos (SWE-bench Pro 61,7; LiveCodeBench v6 90,3; GPQA Diamond 89,2) obtenidas con razonamiento verboso y cache KV completa, y aclara que las cifras de GSM8K y MBPP del base son rangos de la comunidad. No se publican resultados de MMLU, GPQA ni SWE-bench para Synapse-1-28B.

## Requisitos de hardware

- Pesos en `bfloat16` de 28,38B: aproximadamente 56,8 GB de VRAM solo para pesos, inviable en GPU de consumo.
- Despliegue en 4 bits: ~14,2 GB de pesos estaticos mas 96,01 MB de estado de trabajo, lo que permite ejecucion en GPU de 16 GB y 24 GB (RTX 4080/4090, RTX 3090, A10, L4, A100 40 GB, H100) segun el autor.
- El modelo base a 262K tokens necesita mas de 31 GB de memoria, por lo que Synapse-1-28B es la unica variante declarada que cabe en 16-24 GB a esa longitud.
- Opciones de despliegue: el repositorio incluye `zerokv_runtime/` con binario precompilado para Apple Silicon (`arm64`) y `quickstart.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se declara 17,67 ms por onda de razonamiento latente y 201 ms en ARC-Challenge; no hay cifras de tokens por segundo ni de latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synapse-1-28B | 28,38B | Hasta 262K | 96,01 MB constantes | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B | ~27B | No disponible | 16,58 GB a 262K | No disponible en la informacion | Modelo base referenciado |
| SYEDSHAAZ/Synapse-1-0.8B | 0,8B | No disponible | No disponible | No disponible en la informacion | Hugging Face (companero micro-edge) |

No se dispone de datos suficientes para comparar con alternativas de contexto largo de terceros (por ejemplo, variantes con atencion lineal o SSM), ya que la informacion proporcionada no incluye sus cifras. La comparativa mas directa es contra el modelo base Qwen3.8-27B, donde la ventaja declarada es exclusivamente de memoria y de sobrecarga de razonamiento, con una perdida de precision en GSM8K (78,33% frente a ~93-95% con razonamiento verboso).

## Limitaciones y advertencias

- Resultados de benchmarks autoinformados por el autor, sin evaluacion independiente ni replicacion publica; el repositorio tiene 0 descargas y 0 likes.
- La model card no documenta el procedimiento de entrenamiento, los datos utilizados ni el mecanismo interno de compresion del estado `O(1)`, lo que impide auditar el comportamiento.
- El propio autor advierte que el modelo esta disenado para codigo, matematicas, razonamiento cientifico y seguimiento de estado, no como buffer literal de 16,58 GB para citar cientos de pasajes arbitrarios; la fidelidad de recuperacion a contexto largo no esta garantizada.
- Caida de precision declarada en GSM8K (78,33% frente a ~93-95% del base con razonamiento verboso) y en HumanEval con tope de 192 tokens (59,15%).
- Tasa baja en seguimiento de estado multi-salto: 37,50% a 4K y 45,00% a 32K, insuficiente para tareas de estado critico en produccion.
- Idiomas soportados no disponibles; la evaluacion se limita a ingles.
- Compatibilidad de despliegue limitada al runtime `arm64` de Apple Silicon incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache-2.0 permite uso comercial, pero los pesos deben emparejarse con `Qwen/Qwen3.8-27B`, cuyas condiciones de licencia no se detallan en la informacion disponible.
- El modelo tiene fecha de creacion 2026-12-19 y no se ha publicado informacion de mantenimiento ni de versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/SYEDSHAAZ/Synapse-1-28B
- Modelo companero micro-edge: https://huggingface.co/SYEDSHAAZ/Synapse-1-0.8B
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B (citado en la model card; no verificado en la busqueda)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
