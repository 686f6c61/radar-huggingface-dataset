# superbolt-labs/DeepSeek-V4.1-Flash-1214-TrellisMX-Flare-2xGB10

## Resumen
`superbolt-labs/DeepSeek-V4.1-Flash-1214-TrellisMX-Flare-2xGB10` es un núcleo de ejecución Hyperflare precompilado y firmado para servir el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` sobre un clúster de dos NVIDIA GB10 (DGX Spark) en modo tensor-parallel `TP=2` mediante RoCE. Lo publica SuperBolt Labs y no es un modelo nuevo, sino una conversión cuantizada con un formato propietario de pesos llamado TrellisMX a 2,65 bits por peso (bpw) aplicado a los expertos enrutados del modelo base.

El empaquetado está optimizado para cargar en 94,9 GiB por rango y ampliar el espacio de caché KV FP4 compartido hasta 10.551.296 tokens (10,55 millones, repartidos en 2.497 slots), frente a los 3,66 millones de la variante EXL3 del mismo autor a 3,05 bpw. Mantiene activas la torre de visión, la decodificación especulativa DSpark con `k=7` y un contexto máximo declarado de 1.048.576 tokens, con las tablas de Engrams en precisión completa BF16 almacenadas en NVMe (188,83 GiB) en lugar de en VRAM.

Su relevancia es acotada pero concreta: para equipos que ya tienen dos DGX Spark y necesitan cargas multiagente o de contexto muy largo en local, esta variante prioriza capacidad de KV sobre velocidad compilada, ya que se exporta con `--no-compile` a la espera de un arreglo upstream de PyTorch Dynamo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la ficha; el modelo base es DeepSeek-V4.1-Flash-1214 y los tags apuntan a expertos enrutados (MoE) con tour de visión nativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | TrellisMX 2,65 bpw en expertos enrutados; KV cache en FP4; tablas Engram en BF16 completo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Core Hyperflare precompilado para `gb10-tp2-cluster` (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
La ficha no documenta entrenamiento: el modelo es una conversión de pesos de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, por lo que no hay datos sobre tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Los tags `deepseek-v4.1`, `deepseek` y `dspark` sugieren una arquitectura de mezcla de expertos con decodificación especulativa DSpark y torre de visión, pero los parámetros totales y activos no se publican en la información disponible.

Lo destacable de la conversión es el empaquetado: los expertos enrutados se cuantizan a 2,65 bpw en formato TrellisMX, lo que reduce los pesos residentes a 94,9 GiB por rango (20,2 s de carga desde NVMe, 50,4 s hasta estar listo con 103 grafos CUDA). Las tablas Engram (`ngram_embedding`) se mantienen en BF16 completo sobre NVMe con 0 GiB de VRAM dedicada y una caché de filas de 128 MiB con prebúsqueda anticipada. La inferencia incluye decodificación especulativa DSpark con ventana `k=7`, MLA con modo de cómputo automático y prefills en bloques de 2048 tokens. Se exporta con `--no-compile` por un problema pendiente en el `GuardManager` de PyTorch Dynamo sobre `concurrent_query.selector_handles`.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno, con contexto máximo de 1.048.576 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión nativa activada.
- Decodificación especulativa DSpark (`k=7`) para aumentar el throughput de generación.
- Atención MLA optimizada para prefill y decodificación con caché KV FP4 de 10,55 millones de tokens.
- Cargas concurrentes de hasta `C=8` sesiones simultáneas en el clúster de dos GB10.
- Capacidades de tool calling, agentes y modo pensamiento: no confirmado en la información disponible.

## Casos de uso
- Asistentes multiagente en local con dos DGX Spark: la caché KV compartida de 10,55 millones de tokens permite mantener decenas de conversaciones o subagentes activos sin evacuar contexto, algo imposible en cuantizaciones que ocupen más VRAM.
- Análisis de documentos extensos (por encima de 128K tokens): con prefill sostenido de 1,8-1,9K tok/s a 64K y 128K, se pueden procesar contratos, informes o bases de código largas con TTFT de 35-68 s, asumible en flujos batch ofimáticos.
- Razonamiento sobre capturas o diagramas en un pipeline de ingeniería: la torre de visión activa permite alimentar el modelo con capturas de errores o esquemas y obtener explicaciones textuales sin salir del clúster local.
- Chat de atención interna con documentos privados: al ejecutarse en hardware propio sin llamadas externas, encaja en escenarios con requisitos de confidencialidad, siempre que el contexto no exceda 1M y se acepte el throughput de 8,8 tok/s por usuario a `C=8`.
- Evaluación de agentes con memoria de trabajo grande: la combinación de Engrams BF16 en NVMe (188,83 GiB) y KV cache FP4 lo hace útil para prototipar agentes que recuperan información histórica persistida sin penalizar VRAM.
- Servicio de modelo base para tareas internas de generación de código y matemáticas: al ser una conversión del modelo base de DeepSeek con licencia MIT, se puede desplegar como API interna con `flare run` y límite de concurrencia 8, aunque no se han publicado benchmarks que permitan cuantificar rendimiento en código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La ficha del autor sí incluye mediciones de rendimiento de inferencia en hardware `2× GB10`:

| Prompt de contexto | C=1 | C=2 (agregado / usuario) | C=4 (agregado / usuario) | C=8 (agregado / usuario) |
|---|---:|---:|---:|---:|
| 0 | 23,0 tok/s | 34,4 / 17,2 | 46,5 / 11,6 | 70,8 / 8,8 |
| 8K | 25,0 tok/s | 34,8 / 17,4 | 51,5 / 12,9 | 69,7 / 8,7 |
| 32K | 24,6 tok/s | 34,8 / 17,4 | 49,1 / 12,3 | 64,9 / 8,1 |

| Contexto | Prefill en frío (C=1, ISL / TTFT) | TTFT |
|---|---:|---:|
| 8K (8.189 tokens) | 1.715 tok/s | 4,78 s |
| 32K (32.258 tokens) | 1.863 tok/s | 17,32 s |
| 64K (64.362 tokens) | 1.828 tok/s | 35,20 s |
| 128K (128.540 tokens) | 1.892 tok/s | 67,92 s |

## Requisitos de hardware
- Hardware objetivo: exactamente 2× NVIDIA GB10 en configuración DGX Spark con RoCE, en modo tensor-parallel `TP=2`. No está declarado compatible con otras GPU.
- VRAM por rango: 94,9 GiB de pesos residentes; la caché KV FP4 ocupa 8,8 GiB por rango y las tablas Engram BF16 (188,83 GiB) residen en NVMe con 0 GiB de VRAM.
- Cabe en GPU consumer: no, el paquete requiere GB10 y 94,9 GiB por rango; no hay opciones para RTX 4090 o similares en la información disponible.
- Almacenamiento NVMe: al menos 188,83 GiB para Engrams más los pesos del core; la carga desde disco tarda 20,2 s por rango.
- Opciones de despliegue: únicamente `flare` (Hyperflare), con comandos `flare download ...@gb10` y `flare run ... --max-concurrency 8 --kv-cache-limit memory`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 23-25 tok/s por usuario a `C=1`, 64,9-70,8 tok/s agregados a `C=8`, prefill 1,7-1,9K tok/s y TTFT de 4,78 s a 67,92 s según contexto.

## Comparativa con modelos similares

| Modelo | Formato y cuantización | Pesos por rango | KV cache FP4 | Licencia | Hardware |
|---|---|---:|---:|---|---|
| Esta ficha (TrellisMX 2,65 bpw) | Core Hyperflare `gb10` | 94,9 GiB | 10,55M tokens | MIT | 2× GB10 |
| `DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10` | Core Hyperflare EXL3 3,05 bpw | 106,8 GiB | 3,66M tokens | MIT | 2× GB10 |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Pesos del modelo base (BF16) | no disponible | no disponible | MIT | no disponible |

Frente a la variante EXL3, esta versión gana 11,9 GiB por rango, multiplica por 2,88 la capacidad de KV cache y reduce el arranque a 50,4 s, pero pierde la compilación TorchInductor completa, que el autor asocia a mayor velocidad en tok/s. No hay comparativa con modelos de terceros (Llama, Qwen, Mistral u otros) en la información disponible.

## Limitaciones y advertencias
- No es un modelo nuevo: los pesos son una cuantización de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, de modo que cualquier sesgo o limitación del modelo base se hereda.
- El autor no documenta idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado; no hay benchmarks de calidad que lo midan en esta variante.
- La cuantización a 2,65 bpw puede degradar el rendimiento frente al modelo base BF16 en tareas sensibles a precisión numérica; el autor no publica comparación de calidad.
- Emitido con `--no-compile` a la espera de un arreglo upstream de PyTorch Dynamo (`GuardManager` sobre `concurrent_query.selector_handles`), así que el rendimiento puede ser inferior al de la variante EXL3 compilada.
- La configuración está bloqueada a 2× GB10 con `TP=2` RoCE: no sirve en otro hardware y requiere 188,83 GiB de NVMe solo para las tablas Engram.
- La licencia MIT aplica a este artefacto y al modelo base, por lo que se permite uso comercial; no se declaran restricciones adicionales, pero tampoco se documentan los términos del runtime Hyperflare.
- El repositorio se creó el 2026-12-25, con 0 descargas y 0 likes, y un tamaño de 0,0 GB: no hay evidencia de uso en producción.
- El contexto máximo de 1M tokens depende de la caché KV actual; el propio autor recomienda limitar `--kv-cache-limit memory`, por lo que el contexto efectivo por sesión puede ser menor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-TrellisMX-Flare-2xGB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante EXL3 3,05 bpw del mismo autor: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10
- Colección DeepSeek-V4.1-Flash-1214 de SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/deepseek-v41-flash-1214-6b227bb4dca307cdeee7437a
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes/tree/main/models/deepseek/deepseek-v4.1-flash-1214
- ¿, 2020-12-25: . Nota: el repositorio está vacío (0,0 GB), por lo que los comandos de descarga pueden fallar hasta que se publiquen los artefactos.
