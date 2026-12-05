# webmp3/Sakura-tencent-WeVisCut-GGUF

## Resumen

Sakura-tencent-WeVisCut-GGUF es una recuantización comunitaria en formato GGUF del modelo multimodal tencent/WeVisCut, publicada por el usuario webmp3. No se trata de un modelo original, sino de una conversión de pesos ya existentes: parte del GGUF en BF16 alojado en prithivMLmods/tencent-WeVisCut-GGUF y genera cuatro variantes de cuantización (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) pensadas para ejecución local con llama.cpp y sus derivados.

El modelo subyacente declara la arquitectura `qwen35` y cuenta con 8.953.803.264 parámetros totales, lo que lo sitúa en la franja de los 9B. Incorpora un proyector visual (`WeVisCut.mmproj-bf16.gguf`, 0,9 GB) que habilita entrada de imágenes, aunque el propio autor advierte que la entrada de imagen no ha sido probada en esta release. Los idiomas declarados son inglés y chino.

Su relevancia es práctica: permite desplegar un modelo de ~9B con capacidades multimodales en hardware de consumo mediante cuantizaciones que van de 3,8 GB a 6,5 GB, con licencia Apache 2.0 y compatibilidad con endpoints OpenAI a través de llama-server. La ficha se limita a los datos verificables de la model card; no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer multimodal con proyector de visión) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, no confirmado como máximo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (más BF16 de origen y mmproj BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como dato de parámetros del modelo base) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `qwen35` y describe el pipeline de esta release como una **recuantización de GGUF existente**, no una conversión desde el checkpoint original BF16/safetensors. El punto de partida es el fichero `WeVisCut.BF16.gguf` (17,9 GB) del repositorio prithivMLmods/tencent-WeVisCut-GGUF, en el commit `cbfba25be41607a6e7e52bbd2069aee2b7d788b6`, con SHA-256 verificado (`b24c79f3...`). No se ejecutó calibración con matriz de importancia (importance matrix) en este proceso.

Las cuantizaciones usan los presets estándar de llama.cpp, que mantienen ciertos tensores en mayor precisión: por ejemplo, Q4_K_M contiene 177 tensores F32, 217 Q4_K y 33 Q6_K; Q2_K mezcla Q2_K, Q3_K, Q4_K y Q6_K además de los F32. El proyector visual se copia sin modificar desde el repositorio de origen (SHA-256 `221661c4...`). Todos los ficheros fueron validados estructuralmente y probados con inferencia real en llama.cpp build `b11669-620d2225c`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los tags del repositorio (`conversational`).
- Entrada multimodal de imágenes mediante el proyector `WeVisCut.mmproj-bf16.gguf`, con la salvedad explícita de que no ha sido probada en esta release.
- Compatibilidad con endpoints OpenAI a través de `llama-server` (`/v1`), lo que facilita integración con clientes existentes.
- Ejecución local en CPU/GPU mediante llama.cpp, LM Studio y Ollama (estas dos últimas no verificadas por el autor).
- No se declaran capacidades específicas de tool calling, function calling, agentes, modo thinking, audio ni matemáticas avanzadas; no disponible.
- No se declaran capacidades multilingües más allá de inglés y chino.

## Casos de uso

- **Asistente conversacional local bilingüe (en/zh):** desplegado con `llama-server` en un equipo con GPU de consumo, el modelo puede atender diálogos multi-turno en inglés y chino sin depender de APIs externas, usando la cuantización Q4_K_M (5,6 GB) como equilibrio entre tamaño y fidelidad.
- **Prototipado rápido de aplicaciones con API compatible OpenAI:** al exponer `http://127.0.0.1:8080/v1`, permite sustituir un endpoint remoto por uno local en herramientas que ya hablan el formato OpenAI, útil para pruebas de integración sin coste por token.
- **Procesamiento de documentación técnica en chino e inglés:** con contexto configurable (el ejemplo usa 8192 tokens), puede resumir o extraer información de manuales y documentación en ambos idiomas en entornos con requisitos de privacidad.
- **Evaluación de modelos multimodales en local:** el par modelo + mmproj permite experimentar con descripción de imágenes en hardware modesto, siempre asumiendo que la ruta visual no está validada por el autor y requiere verificación propia.
- **Despliegue en estaciones de trabajo sin GPU dedicada:** la variante Q2_K (3,8 GB) o Q3_K_M (4,6 GB) permite ejecutar el modelo en CPU con llama.cpp u Ollama, adecuado para entornos de demostración o pruebas de concepto.
- **Integración en LM Studio para usuarios finales:** la búsqueda por `webmp3/Sakura-tencent-WeVisCut-GGUF` en la pestaña Discover facilita que perfiles no técnicos carguen el modelo sin gestionar compilaciones de llama.cpp, siempre que su versión incluya soporte para `qwen35`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún benchmark de código, perplejidad ni puntuación de calidad, y que la única verificación realizada es que cada fichero carga en llama.cpp y genera texto una vez.

## Requisitos de hardware

- **VRAM estimada para inferencia:** aproximadamente el tamaño del fichero más overhead de contexto. Q2_K ~3,8 GB, Q3_K_M ~4,6 GB, Q4_K_M ~5,6 GB, Q5_K_M ~6,5 GB. Con el proyector visual hay que sumar ~0,9 GB.
- **GPU recomendadas:** no especificadas por el autor. Por tamaño, una RTX 3060 de 12 GB o superior puede alojar Q4_K_M o Q5_K_M completos con contexto moderado; una RTX 4090 (24 GB) permite Q5_K_M con contexto amplio y margen para el mmproj.
- **Consumer GPU:** sí, cabe en GPUs de consumo de 8 GB en adelante con cuantizaciones Q2_K/Q3_K_M; 12 GB o más para Q4_K_M/Q5_K_M.
- **Opciones de despliegue:** llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para imágenes), LM Studio y Ollama. Requiere una build de llama.cpp que soporte la arquitectura `qwen35` (probado con `b11669-620d2225c`).
- **Latencia y throughput:** no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-tencent-WeVisCut-GGUF (esta ficha) | ~8,95B | no disponible | Apache 2.0 | GGUF (Q2_K–Q5_K_M) | Recuantización comunitaria, multimodal con mmproj no probado |
| tencent/WeVisCut (base) | ~8,95B | no disponible | Apache 2.0 (heredada) | safetensors/BF16 | Modelo original; esta release deriva de su GGUF BF16 |
| prithivMLmods/tencent-WeVisCut-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF BF16 + mmproj | Fuente directa de la recuantización; incluye el proyector visual |

No se dispone de datos de rendimiento comparado con alternativas de otros autores; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- **No es una release oficial:** es una cuantización comunitaria independiente; los autores upstream conservan licencia y atribución.
- **Sin benchmarks:** no hay métricas de calidad, perplejidad ni código; el rendimiento real debe evaluarse por cuenta propia.
- **Visión no validada:** el autor indica que la entrada de imagen no ha sido probada en esta release, aunque se incluye el mmproj.
- **Sin calibración por importance matrix:** la recuantización puede degradar más la calidad que una cuantización calibrada, especialmente en Q2_K.
- **Idiomas limitados:** solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- **Dependencia de versión:** requiere builds recientes de llama.cpp con soporte para `qwen35`; versiones antiguas de LM Studio u Ollama pueden fallar al cargar.
- **Riesgo de alucinación y sesgos:** no documentados por el autor; aplican los del modelo base, sin información disponible.
- **Contexto máximo no confirmado:** el ejemplo de servidor usa 8192 tokens, pero no se declara el límite real.
- **Uso comercial:** permitido por Apache 2.0, sujeto a las condiciones de la licencia y a la atribución del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-tencent-WeVisCut-GGUF
- Modelo base: https://huggingface.co/tencent/WeVisCut
- Repositorio GGUF de origen: https://huggingface.co/prithivMLmods/tencent-WeVisCut-GGUF
- Model card del commit de origen: https://huggingface.co/prithivMLmods/tencent-WeVisCut-GGUF/blob/cbfba25be41607a6e7e52bbd2069aee2b7d788b6/README.md
