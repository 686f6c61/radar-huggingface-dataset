# VisualInference/Matilda-Quokka-1-40B-MLX-6bit

## Resumen

Matilda-Quokka-1-40B-MLX-6bit es una cuantizacion en 6 bits del modelo Maincode/Matilda-Quokka-1-40B, portada de forma independiente por VisualInference para ejecutarse en Apple Silicon mediante la libreria MLX. Se distribuye en formato MLX con safetensors y requiere un cargador personalizado (`quokka.py`) por incluir un modulo Relay en FP32 despues de la capa 43. Los pesos ocupan 29,71 GiB, lo que la situa como una opcion de alta fidelidad dentro de una familia de seis builds (de 3 bits mixto a 8 bits) orientada a equipos Mac con memoria unificada amplia.

El modelo base es un transformer de 40.000 millones de parametros con atencion hibrida: 24 capas de atencion clasica combinadas con estados DeltaNet, lo que reduce el coste de cache KV en contextos largos. La cuantizacion MLX usa grupos afines de 64 elementos, dejando sin cuantizar el Relay, las proyecciones a/b de DeltaNet, convoluciones y normalizaciones. La ficha del autor documenta pruebas de tool calling simulado, comparativas de divergencia KL frente a BF16 y un test de agente con Hermes.

Su relevancia actual radica en que permite ejecutar localmente un modelo de 40B con soporte de razonamiento configurable (plantilla con `reasoning_effort` y etiquetas think) y tool calling estructurado en hardware Apple, algo que hasta hace poco requeria GPUs de centro de datos. La licencia Apache 2.0 facilita su uso comercial, aunque el requisito de codigo remoto exige revision previa antes de habilitarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 24 capas de atencion y estados DeltaNet (segun la model card) |
| Parametros totales | 40B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con 16.522 y 19.343 tokens) |
| Tipos de cuantizacion | MLX affine en 6 bits con grupos de 64; Relay, proyecciones a/b de DeltaNet, convoluciones y normas en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (29,71 GiB) |
| Libreria | mlx-lm 0.32.2, mlx 0.32.5, transformers 5.27.1 |
| Modelo base | Maincode/Matilda-Quokka-1-40B |

## Arquitectura y entrenamiento

El modelo base combina atencion clasica en 24 capas con estados DeltaNet, un mecanismo de estado recurrente que reduce el crecimiento de la cache KV: segun la model card, a batch uno la cache BF16 anade 1,5 GiB por cada 16.384 tokens en las capas de atencion, mientras que los 72 estados DeltaNet ocupan unos 216 MiB mas buffers de convolucion. Esta mezcla permite mantener contextos largos con menor huella de memoria que un transformer denso equivalente.

La cuantizacion realizada por VisualInference emplea grupos afines de 64 elementos en MLX y preserva en precision original el Relay (un modulo en FP32 situado despues de la capa 43, base cero), las proyecciones a/b de DeltaNet, las convoluciones y las normalizaciones. El tokenizador, la plantilla de chat, la licencia y los avisos originales se incluyen sin cambios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y modo de razonamiento configurable (`reasoning_effort`, valores como `low` y `xhigh`; por defecto `xhigh`).
- Tool calling estructurado con argumentos en forma de diccionario y retorno de resultados con rol `tool`.
- Razonamiento multi-paso y uso en agentes: la model card documenta una prueba con Hermes Agent 0.19.0 de 22 peticiones con llamadas a herramientas.
- Aritmetica, traduccion y fusion de intervalos verificadas en pruebas de humo sobre H200 con MLX.
- Capacidad de operar con razonamiento desactivado (etiquetas think omitidas) para reducir latencia.
- Soporte de parada dual (ambos stop IDs habilitados) en la plantilla.
- No se documentan capacidades de vision, audio ni otros idiomas distintos de los implicados en las pruebas de traduccion.

## Casos de uso

- Asistentes locales en Mac: el modelo cabe en equipos Apple Silicon de 36 GiB o mas con memoria unificada y permite conversaciones privadas sin salida a la nube, usando `mlx_lm.generate` con la plantilla de chat incluida.
- Agentes con tool calling: la model card demuestra sesiones de 14 a 18 llamadas a herramientas simuladas; puede integrarse en flujos tipo Hermes Agent para tareas de varios pasos con estado persistente.
- Automatizacion de tareas de desarrollo: en la prueba documentada, el agente construyo y probo una CLI de Python offline y genero un README a partir de la especificacion del registro HTTP de la IANA, lo que sugiere utilidad en generacion de codigo con verificacion.
- Razonamiento de contexto largo: con 19.343 tokens de contexto final y cache KV en BF16 o 8 bits, el modelo completo una sesion de seis turnos y recordo un identificador de version anterior, adecuado para analisis de documentos extensos.
- Generacion de codigo asistida: el soporte de tool calling y el modo de razonamiento configurable permiten usarlo como backend de editores o pipelines que necesitan invocar funciones externas.
- Procesamiento de datos estructurados: las pruebas de fusion de intervalos y aritmetica indican viabilidad para tareas de transformacion de datos con verificacion programatica.
- Investigacion sobre cuantizacion: la familia de seis builds con metricas KL frente a BF16 sirve como banco de pruebas para estudiar el impacto de la cuantizacion en modelos hibridos.

## Benchmarks y rendimiento

La model card publica comparativas de divergencia KL frente a BF16 reconstruido, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen).

| Build MLX | Pesos (GiB) | Bits por peso | KL corto | KL tool | Acuerdo top-1 en tool |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

Las metricas KL se calcularon sobre 136 posiciones en respuestas cortas y 384 posiciones de asistente en una sesion de herramientas guionizada de 16.522 tokens. El acuerdo top-1 mide coincidencia del siguiente token, no tareas completadas.

Prueba de agente con Hermes Agent 0.19.0 en un Mac de 36 GiB (M5 Max), con razonamiento desactivado y cache KV BF16:

| Build | Resultado | Tiempo | Llamadas | Decode tok/s | Pico MLX |
|---|---|---:|---:|---:|---:|
| 3-bit Mixed | Completado, 4/4 archivos | 13m 32s | 18 | 15,6 | 25,33 GiB |
| Agent Mixed | Limite alcanzado, 3/4 archivos | 10m 12s | 22 | 14,4 | 26,15 GiB |

El build de 6 bits no se probo en Hermes. En simulacion con herramientas sobre el mismo Mac, Agent Mixed alcanzo 15,8 tok/s con KV BF16 (pico 22,11 GiB) y 13,7 tok/s con KV en 8 bits (pico 21,31 GiB) a 19.343 tokens de contexto.

## Requisitos de hardware

- Pesos en disco y en memoria: 29,71 GiB solo para los pesos; hay que anadir RAM para contexto, buffers temporales y aplicaciones del sistema.
- Cache KV: a batch uno, 1,5 GiB por cada 16.384 tokens en BF16 para las 24 capas de atencion, mas unos 216 MiB para los 72 estados DeltaNet y sus buffers de convolucion.
- Equipo recomendado: Mac con al menos 36 GiB de memoria unificada; el autor sugiere el build 3-bit Mixed para mas margen en esa configuracion.
- En la prueba de Hermes con 36 GiB, macOS emitio avisos de memoria en aproximadamente el 66% de las muestras con otras aplicaciones abiertas.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por tamano de pesos; el formato MLX esta pensado para Apple Silicon, no para CUDA.
- Despliegue: `mlx_lm` 0.32.2 con `mlx` 0.32.5 y `transformers` 5.27.1; requiere `--trust-remote-code` por el cargador `quokka.py`.
- Throughput observado: aproximadamente 14-16 tokens/s de decodificacion en un M5 Max de 36 GiB con herramientas simuladas, excluyendo el procesamiento de prompt.
- Pruebas de humo superadas en H200 con MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-6bit | 40B | no disponible | MLX 6 bits (29,71 GiB) | Apache 2.0 | Hugging Face, MLX |
| Matilda-Quokka-1-40B-MLX-4bit | 40B | no disponible | MLX 4 bits (20,62 GiB) | Apache 2.0 | Hugging Face, MLX |
| Matilda-Quokka-1-40B-MLX-3bit-Mixed | 40B | no disponible | MLX mixto 3 bits (17,11 GiB) | Apache 2.0 | Hugging Face, MLX |
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B | no disponible | BF16 | Apache 2.0 | Hugging Face, Transformers |

No se dispone de datos de modelos de otros autores para comparar directamente; la model card solo ofrece comparativas internas entre builds de la misma familia.

## Limitaciones y advertencias

- La cuantizacion en 6 bits introduce divergencia frente a BF16 (KL de 0,000912 en respuestas cortas), aunque menor que en builds de 3, 4 y 5 bits.
- Requiere ejecutar codigo remoto (`quokka.py`); el autor recomienda revisarlo antes de habilitar `trust-remote-code`.
- El build de 6 bits no fue probado en el test de Hermes Agent; los resultados de agente corresponden a los builds mixtos.
- En equipos de 36 GiB con otras aplicaciones abiertas se produjeron avisos de memoria en dos tercios de las muestras.
- La model card advierte que una unica tarea de agente no permite establecer la calidad general del modelo.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni datos de entrenamiento.
- El recuento de parametros de 40B no esta verificado y no debe usarse para inferir VRAM.
- La plantilla de chat usa por defecto `reasoning_effort` en `xhigh`, lo que incrementa latencia y consumo de tokens si no se ajusta.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Coleccion de builds MLX: https://huggingface.co/collections/VisualInference/matilda-quokka-1-40b-apple-silicon-mlx
- Cargador personalizado: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit/blob/main/quokka.py
- Build 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Build 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
- Registro HTTP de la IANA citado en la prueba de agente: https://www.iana.org/assignments/http-status-codes/
