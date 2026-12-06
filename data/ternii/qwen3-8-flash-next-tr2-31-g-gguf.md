# Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF

## Resumen
Qwen3.8-Flash-Next TR2.31-G es una cuantizacion extrema en formato GGUF del modelo Qwen3.8-Flash-Next de Qwen, un transformer de tipo Mixture-of-Experts con 177 mil millones de parametros totales (176.943.899.520 exactos segun los pesos safetensors del modelo base) y unos 6 mil millones activos por token. La desarrolla el autor independiente Ternii aplicando su esquema propietario TR Quantisation (ternary/trit), que reduce el modelo a 89,8 GB en disco para que pueda ejecutarse en Macs de consumo, desde un MacBook Air de 16 GB hasta un Mac de 128 GB donde cabe entero en memoria.

El atractivo principal es que permite ejecutar un MoE de 180B en hardware Apple Silicon sin reentrenamiento: los expertos enrutados se almacenan a 2 trits (9 niveles), el resto de capas lineales a 3 trits (27 niveles), la tabla de embeddings n-grama se redondea a valores de 3 trits y se guarda en un contenedor Q5_0, y los pesos de hiperconexion van a 8 bits. Con el modelo completo en memoria alcanza unos 75,9 tokens/s en un M5 Max de 128 GB, y unos 12,8 tokens/s en un MacBook Air M5 de 16 GB con los expertos en SSD.

La contrapartida es que requiere una compilacion parcheada de llama.cpp (los tipos de tensor `TQ9_128` y `TQ27_128` no existen en upstream), por lo que las builds estandar, LM Studio y Ollama no pueden cargarlo. La licencia es la Qwen Community License 1.0, y el modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion dispersa (sparse attention) y capa de multi-token prediction (MTP) |
| Parametros totales | 176.943.899.520 (177B); el archivo GGUF excluye la cabeza MTP de 4B |
| Parametros activos | Aproximadamente 6B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TR Quantisation: expertos enrutados a 2 trits (9 niveles), capas lineales a 3 trits (27 niveles), escala de 16 bits por grupo de 128 pesos, embeddings n-grama en contenedor Q5_0, hiperconexiones a 8 bits |
| Idiomas soportados | Ingles |
| Licencia | Qwen Community License 1.0 (qwen-community-1.0) |
| Formato de pesos | GGUF (tipos de tensor propietarios `TQ9_128` y `TQ27_128`) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de Qwen con atencion dispersa: las 12 capas de atencion completa usan `compress_ratios` de 4, lo que reduce el coste de atencion en secuencias largas. Incluye una capa de multi-token prediction (MTP) de 4B que en este archivo GGUF se omite, pero que el runtime aprovecha mediante un predictor aprendido aparte (`Qwen3.8-Flash-Next-TR2.31-G.trpw`, 115 MiB) para leer anticipadamente de la SSD los expertos de la siguiente capa. Este predictor nunca altera la salida: el texto es byte a byte identico con el activado o desactivado, y solo acelera la decodificacion.

La cuantizacion se aplica sobre los pesos BF16 originales de Qwen, sin reentrenamiento ni destilacion. Comparte calibracion y tensores no-expertos con la variante TR3-G del mismo autor (1.080 de 1.224 tensores identicos byte a byte); solo difieren los 144 tensores de expertos enrutados, que aqui bajan de 3 a 2 trits. El proceso de calibracion se apoya en los datasets declarados en la model card (nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k y OpenAssistant/oasst2), aunque no se detalla la composicion exacta ni el numero de tokens usados en el ajuste de escalas.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y matematicas: el autor reporta puntuaciones de GSM8K en torno a 92,8-93,25 segun la ruta de inferencia, lo que indica capacidad aritmetica solida incluso tras la cuantizacion a 2 trits en los expertos.
- Generacion de codigo: el dataset de calibracion incluye OpenCodeInstruct, y el modelo base Qwen es fuerte en tareas de programacion.
- Ejecucion en hardware de consumo: disenado explicitamente para Apple Silicon (MacBook Air M5 de 16 GB, M5 Max de 128 GB) y para NVIDIA DGX Spark mediante la build Linux arm64 con CUDA.
- Decodificacion especulativa nativa a traves de la capa MTP del modelo base y del predictor de expertos.
- Modo de cache de expertos en SSD con solapamiento (`LLAMA_MOE_SSD_OVERLAP=1`) para equipos con menos de 48 GB de memoria.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso
- Inferencia local en MacBook Air de 16 GB: el modelo cabe con los expertos en SSD y una cache fija en memoria de los mas usados, ofreciendo unos 12,8 tokens/s, suficiente para asistentes de escritura y chat personal sin conexion.
- Estaciones de trabajo Mac de 128 GB: al residir el modelo completo en memoria se alcanzan unos 75,9 tokens/s, adecuado para generacion de codigo interactiva y analisis de documentos largos en local.
- Despliegue en NVIDIA DGX Spark: la build r4 en adelante incluye CUDA para Linux arm64, con unos 36,5 tokens/s de decodificacion y 864 tokens/s de lectura de prompt a 2.048 tokens, util para prototipos de agentes en entornos edge.
- Procesamiento por lotes de tareas matematicas: con GSM8K en torno a 92,8, sirve para resolver y verificar problemas aritmeticos en pipelines automatizados de evaluacion o tutoria.
- Generacion asistida de codigo en entornos sin GPU dedicada: la calibracion con OpenCodeInstruct y el rendimiento del modelo base lo hacen viable para autocompletado y explicacion de fragmentos en IDE sobre Apple Silicon.
- Investigacion sobre cuantizacion extrema: el repositorio y las builds parcheadas de llama.cpp permiten estudiar el impacto de 2 frente a 3 trits en un MoE de 177B, con comparaciones controladas de log-probabilidades y salidas.
- Experimentacion con decodificacion especulativa: la capa MTP y el predictor `.trpw` ofrecen un banco de pruebas para medir aceleraciones de decodificacion sin cambiar la salida.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son de GSM8K y de velocidad, medidos por el autor.

| Metrica | Valor | Condiciones |
|---|---|---|
| GSM8K | 92,80 | DGX Spark, ruta de tensor cores (`GGML_CUDA_TQ_MM=0`), n = 1.319 |
| GSM8K | 93,25 | DGX Spark, ruta alternativa, n = 1.319 (diferencia no significativa) |
| GSM8K | 92,87 | DGX Spark, ruta de prompt nueva en r6 (no significativa frente a 92,80) |
| Decodificacion | 75,9 tokens/s | M5 Max 128 GB, modelo completo en memoria, con drafting (r10) |
| Decodificacion | 73,9 tokens/s | M5 Max 128 GB, con drafting (r9) |
| Decodificacion | 12,8 tokens/s | MacBook Air M5 16 GB, instalacion limpia (r9) |
| Decodificacion | 36,5 tokens/s | DGX Spark (r6), frente a 33,5 en r5 |
| Lectura de prompt | 864 tokens/s a 2.048 tokens | DGX Spark (r6), frente a 826 en r5 |
| Lectura de prompt | 95 tokens/s (prompts de 512) y 170 tokens/s (prompts de 1.024) | MacBook Air M5 16 GB (r9), frente a 75 y 113 en r8 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware
- Espacio en disco: 89,8 GB para los shards del modelo, mas 115 MiB del predictor `.trpw`, que debe mantenerse junto a los shards.
- Memoria: funciona desde 16 GB en Apple Silicon usando cache de expertos en SSD; con 128 GB el modelo completo reside en memoria y se activa la decodificacion especulativa.
- GPU recomendadas: Apple M5 Max de 128 GB para maximo rendimiento; Apple M5 de 16 GB como minimo probado; NVIDIA DGX Spark mediante la build Linux arm64 con CUDA.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamano del archivo, salvo con volcado a SSD no soportado oficialmente.
- Despliegue: exclusivamente con la compilacion parcheada de llama.cpp del repositorio ternii-ai/tritq-vllm (release `llama.cpp-tr-b11721-r3` o posterior; el instalador usa r11). Las builds estandar de llama.cpp, LM Studio y Ollama no pueden cargar los tipos de tensor propietarios.
- Ajustes relevantes: por debajo de 48 GB el instalador activa dos parametros de cache de expertos y `LLAMA_MOE_SSD_OVERLAP=1`; `GGML_CUDA_TQ_MM_V2=1` recupera la ruta de prompt de r5 en DGX Spark.
- Latencia y throughput: ver tabla de benchmarks; las cifras de velocidad son las reportadas por el autor y reproducidas en una re-prueba independiente en la misma maquina de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next TR2.31-G (este) | 177B totales, ~6B activos | No disponible | 2/3 trits TR Quantisation, 89,8 GB | Qwen Community 1.0 | GGUF con llama.cpp parcheado |
| Qwen3.8-Flash-Next-TR3-G (mismo autor) | 177B totales, ~6B activos | No disponible | 3 trits, mayor tamano en disco | Qwen Community 1.0 | GGUF con llama.cpp parcheado |
| Qwen/Qwen3.8-Flash-Next (base) | 180B totales (incluye MTP de 4B), ~6B activos | No disponible | BF16 | Qwen Community 1.0 | Safetensors, requiere hardware de datacenter |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere una compilacion parcheada de llama.cpp; las herramientas estandar (LM Studio, Ollama upstream, builds oficiales) no cargan los tipos `TQ9_128` y `TQ27_128`.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion a 2 trits en los expertos enrutados puede degradar tareas distintas de las medidas; solo hay datos de GSM8K.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva; no hay evaluaciones de fidelidad factual publicadas.
- La licencia Qwen Community License 1.0 impone condiciones adicionales para uso comercial; conviene revisar el archivo LICENSE antes de desplegar en produccion.
- El rendimiento depende criticamente de la velocidad del SSD en el modo de cache de expertos (equipos con menos de 48 GB), por lo que las cifras pueden variar entre maquinas.
- Las cifras de velocidad y precision son mediciones del autor con protocolos propios (log-probabilidades top-8, comparaciones de respuestas); no hay evaluacion independiente a gran escala.
- El predictor `.trpw` debe acompanar a los shards; sin el, el rendimiento de decodificacion cae.
- El modelo base tiene 180B parametros, pero este archivo omite la cabeza MTP de 4B, de modo que funcionalidades que dependan de ella en el modelo original no estan disponibles directamente.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante TR3-G del mismo autor: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR3-G-GGUF
- Repositorio de llama.cpp parcheado: https://github.com/ternii-ai/tritq-vllm
- Release r4 (Linux arm64 con CUDA para DGX Spark): https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r4
- Release r5: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r5
- Release r6: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r6
- Release r7: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r7
- Release r8: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r8
- Release r9: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r9
- Release r10: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r10
- Release r11: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r11
