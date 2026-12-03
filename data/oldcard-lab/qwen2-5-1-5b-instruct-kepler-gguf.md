# oldcard-lab/Qwen2.5-1.5B-Instruct-Kepler-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-Kepler-GGUF es una cuantizacion GGUF del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por oldcard-lab. El objetivo del autor no es ofrecer una cuantizacion mas de proposito general, sino una variante optimizada y verificada para GPUs antiguas basadas en arquitectura Kepler (GeForce GTX 650 Ti, GTX 680) que solo disponen de CUDA 10.2 y de 1 a 2 GB de VRAM. Para ello se emplea una matriz de importancia (imatrix) en la cuantizacion Q3_K_S, manteniendo Q4_K en los embeddings de tokens y en la cabeza de salida.

El modelo base es un transformer denso de 1.777.088.000 parametros, con contexto nativo de 32.768 tokens y entrenamiento instructivo sobre datos multilingues. Esta variante GGUF ocupa 832.050.400 bytes (unos 0,8 GB), lo que permite ejecutar un modelo de 1,5B en tarjetas graficas de hace mas de una decada, un escenario tradicionalmente reservado a modelos de menos de 500 millones de parametros.

Su relevancia actual es doble: por un lado, demuestra que es posible desplegar LLMs utiles en hardware legacy sin GPU modernas; por otro, el autor publica un conjunto de instrucciones de compilacion, perfiles de memoria para Windows 11 y resultados de benchmarks reproducibles en su repositorio de GitHub, lo que facilita la validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 1.777.088.000 (1,5B nominales) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | Q3_K_S con imatrix en la mayoria de tensores; Q4_K en embeddings de tokens y cabeza de salida (variante "hq4") |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 es multilingue (chino, ingles, espanol, frances, portugues, aleman, italiano, ruso, japones, coreano, arabe y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 832.050.400 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y activacion SwiGLU, entrenado por Alibaba Qwen sobre un corpus multilingue de varios billones de tokens (el dato exacto de tokens no se especifica en la informacion disponible) y posteriormente alineado mediante instrucciones y preferencias (SFT y optimizacion de preferencias, segun la documentacion publica del modelo base).

La contribucion de oldcard-lab es exclusivamente de cuantizacion: parte del GGUF fp16 oficial de Qwen, aplica una matriz de importancia para decidir que pesos conservar con mas precision y produce un Q3_K_S con embeddings y cabeza de salida en Q4_K. El autor verifica cada tensor y todos los metadatos contra el fichero de prueba original (SHA-256 `8abeed2f...`), y publica el SHA-256 del artefacto final (`a80288d8...`). Ademas, mantiene un fork de llama.cpp compatible con CUDA 10.2 (repositorio `oldcard-lab/llama-cuda102`) con builds para Linux y Windows 11, y documenta perfiles de memoria especificos para GPUs Kepler.

## Capacidades

- Generacion de texto conversacional multi-turno en modo instruct.
- Razonamiento basico, matematicas de nivel escolar y tareas de sentido comun dentro de las limitaciones de un modelo de 1,5B.
- Generacion de codigo en lenguajes populares (Python, JavaScript, etc.), adecuada para autocompletado y snippets, no para tareas complejas de ingenieria.
- Soporte multilingue heredado del modelo base (chino, ingles y principales lenguas europeas), aunque el rendimiento en espanol es inferior al de modelos de mayor tamano.
- Compatibilidad con el ecosistema llama.cpp: plantillas de chat, system prompt y parametros de muestreo estandar.
- Capacidad de ejecutarse en GPUs Kepler con CUDA 10.2, algo no soportado por las builds oficiales actuales de llama.cpp.
- No incluye vision, audio, tool calling nativo ni modo de razonamiento extendido (thinking mode) en esta variante.

## Casos de uso

- Despliegue en hardware legacy: ejecutar un asistente conversacional en un PC con GTX 650 Ti (1 GB) o GTX 680 (2 GB) usando la build de llama.cpp proporcionada, ideal para laboratorios, docencia o entornos con equipos antiguos.
- Prototipado rapido en local: validar prompts, plantillas de chat y flujos de inferencia en una maquina sin GPU moderna antes de migrar a un modelo mayor en produccion.
- Generacion de texto asistida en herramientas de escritorio: integrar el modelo en editores o utilidades de linea de comandos que requieran un modelo pequeno y con licencia permisiva.
- Educacion e investigacion: estudiar el efecto de la cuantizacion Q3_K_S con imatrix frente a Q4_K en tareas de generacion, usando los benchmarks publicados por el autor como referencia reproducible.
- Sistemas empotrados o industrial con GPU Kepler: escenarios donde el hardware esta fijado por el cliente (cajas industriales, equipos medicos, kioscos) y no se puede actualizar la GPU.
- Filtrado y clasificacion de texto ligera: resumen, reescritura o etiquetado de documentos cortos en pipelines por lotes donde el coste por token es critico.
- Base para fine-tuning ligero: al ser Apache 2.0 y estar en GGUF, sirve como punto de partida para adaptaciones con LoRA sobre el modelo base y posterior re-cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica en su repositorio de GitHub resultados de rendimiento (throughput, latencia y consumo de memoria) para GTX 650 Ti y GTX 680 en Linux y Windows 11, pero no cifras de calidad del modelo cuantizado frente al original.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB para los pesos; con contexto de 512 tokens y `-ub 64` el consumo total ronda 1 GB, segun las instrucciones del autor.
- GPU verificadas por el autor: GeForce GTX 650 Ti (1 GB, Kepler, CUDA 10.2) y GeForce GTX 680 (2 GB, Kepler, CUDA 10.2), en Linux y Windows 11.
- GPUs modernas: funciona en cualquier GPU compatible con llama.cpp (RTX 3060/4090, A100, H100), aunque en esas tarjetas es mas eficiente usar cuantizaciones Q4_K_M o Q5_K_M del mismo modelo base.
- CPU: al ser un GGUF de menos de 1 GB, tambien puede ejecutarse en CPU con llama.cpp sin GPU, con velocidad limitada.
- Opciones de despliegue: llama.cpp (build especifica `oldcard-lab/llama-cuda102`), llama-cli, llama-server y cualquier frontend compatible con GGUF (Ollama, LM Studio) que acepte el fichero.
- Parametros de referencia del autor: `-ngl 99 -fa off -c 512 -ub 64 -n 32 --temp 0` para el smoke test en GTX 650 Ti.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a `docs/RESULTS.md` para las cifras exactas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| oldcard-lab/Qwen2.5-1.5B-Instruct-Kepler-GGUF | 1,5B | 32.768 | Q3_K_S + Q4_K (hq4) | Apache 2.0 | GPUs Kepler con CUDA 10.2 |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1,5B | 32.768 | Q2 a Q8 (oficial) | Apache 2.0 | Proposito general, builds actuales de llama.cpp |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | fp16 / GGUF | Apache 2.0 | Modelo mas pequeno para hardware muy limitado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 | fp16 / GGUF | Llama 3.2 Community | Alternativa de tamano similar con contexto mayor |

La ventaja diferencial de esta variante es la compatibilidad verificada con CUDA 10.2 y GPUs Kepler, que las builds oficiales de llama.cpp ya no soportan. En calidad pura, el modelo base Qwen2.5-1.5B-Instruct es la referencia; esta cuantizacion Q3_K_S introduce cierta perdida de precision que el autor mitiga con la imatrix.

## Limitaciones y advertencias

- Modelo de 1,5B: capacidad limitada para razonamiento complejo, matematicas avanzadas y generacion de codigo de larga extension; no debe compararse con modelos de 7B o superiores.
- Cuantizacion Q3_K_S: perdida de calidad medible frente a Q4_K_M o Q5_K_M; no recomendada si se dispone de VRAM suficiente para una cuantizacion mayor.
- Riesgo de alucinacion inherente a los modelos de este tamano, especialmente en tareas factuales y en idiomas distintos del chino y el ingles.
- Idiomas: la model card no documenta idiomas soportados; el rendimiento en espanol, aunque funcional, es inferior al de modelos mas grandes.
- Sin tool calling, sin vision y sin modo de razonamiento extendido; no apta para pipelines de agentes que requieran function calling nativo.
- Dependencia de una build no oficial de llama.cpp (`oldcard-lab/llama-cuda102`): para produccion conviene auditar el codigo y fijar la version, ya que no es el repositorio upstream.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero se recomienda conservar los avisos de copyright del modelo base Qwen.
- Hardware Kepler: el soporte de CUDA 10.2 esta descontinuado por NVIDIA; no habra futuras actualizaciones de drivers ni de toolchains para estas tarjetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcard-lab/Qwen2.5-1.5B-Instruct-Kepler-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de Qwen (fp16): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Repositorio de build y pruebas: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmarks del autor: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de memoria para Windows 11: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
