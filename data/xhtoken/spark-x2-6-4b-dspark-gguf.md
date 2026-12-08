# XHToken/Spark-X2.6-4B-DSpark-GGUF

## Resumen

Spark-X2.6-4B-DSpark-GGUF es un modelo borrador (draft model) en formato GGUF, publicado por XHToken, diseñado especificamente para decodificacion especulativa sobre el modelo objetivo Spark-X2.6-4B. No es un modelo conversacional autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos secuenciales de decodificacion y, por tanto, aumentando el throughput de generacion. El repositorio pesa 4,4 GB y se distribuye bajo licencia Apache 2.0.

El borrador tiene 624 millones de parametros en precision BF16, cinco capas con atencion de ventana deslizante (sliding-window attention) de tamano 512, tamano oculto de 2560 y proponer hasta siete tokens por pasada de drafting. Toma estados ocultos de las capas [2, 10, 18, 25, 33] del modelo objetivo, lo que lo vincula arquitectonicamente a Spark-X2.6-4B y limita su uso a ese modelo (o a variantes compatibles).

Su relevancia practica es la aceleracion de inferencia en entornos con llama.cpp: la model card reporta ganancias de hasta 2,22x en RTX 4090 con el objetivo en BF16, y la integracion upstream depende de un PR de ggml-org/llama.cpp (PR #31372) que seguia abierto a fecha de 7 de diciembre de 2026. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (draft) para decodificacion especulativa; 5 capas con sliding-window attention (ventana 512), hidden size 2560 |
| Parametros totales | 624.416.001 (~624M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; ventana deslizante de 512 tokens por capa |
| Tipos de cuantizacion | Pesos del borrador en BF16 (GGUF); el modelo objetivo admite BF16 o GGUF cuantizado (p. ej. Q4_K_M) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El borrador es un transformer ligero de cinco capas con atencion de ventana deslizante de 512 tokens y tamano oculto de 2560. No procesa el prompt de forma independiente: consume los estados ocultos intermedios del modelo objetivo en las capas 2, 10, 18, 25 y 33, lo que le permite alinear sus predicciones con la representacion interna de Spark-X2.6-4B. En cada pasada de drafting propone hasta siete tokens, que el modelo objetivo verifica en paralelo; la aceptacion se mide como longitud media de aceptacion (incluyendo un token adicional del objetivo, con maximo de 8).

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable es el mecanismo DSpark de decodificacion especulativa con muestreo configurable: el borrador puede decodificar de forma probabilistica o greedy (argmax), y el servidor expone parametros como `--spec-type draft-dspark`, `--spec-draft-sampling greedy`, `--spec-draft-n-max` y `--spec-draft-p-min`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Spark-X2.6-4B (no genera respuestas finales por si mismo).
- Propuesta de hasta siete tokens por pasada de drafting, verificados en paralelo por el modelo objetivo.
- Soporte de modos de pensamiento del objetivo: la evaluacion distingue modos "High", "Low" y "No thinking" mediante `chat_template_kwargs` (`enable_thinking`).
- Compatibilidad con tool calling y campos `reasoning_content` en clientes multi-turno, siempre que se preserve el campo en el historial devuelto.
- Idiomas: ingles y chino (heredados del modelo objetivo).
- Integracion con llama.cpp mediante `llama-server` y API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de offload a GPU NVIDIA (`-ngl`/`-ngld`), aunque las pruebas documentadas se centran en CPU y en RTX 4090/M5 Pro.

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: desplegar el par objetivo + borrador en `llama-server` para reducir la latencia por token en cargas de generacion larga, con ganancias reportadas de hasta 2,22x en RTX 4090 con objetivo BF16.
- Servicios de atencion al cliente multi-turno: el borrador acelera las respuestas del objetivo en conversaciones con historial; es critico preservar `reasoning_content` en los mensajes devueltos para evitar reevaluaciones grandes del prompt (5 frente a 128 tokens en la repeticion del mantenedor).
- Generacion de codigo en pipelines: con HumanEval y MBPP como datasets de evaluacion, el par acelera la generacion de parches y tests en herramientas de CI/CD que ya usen llama.cpp como backend.
- Razonamiento matematico por lotes: en tareas tipo GSM8K, MATH500 o AIME25 el borrador mantiene longitudes medias de aceptacion de 4,0 a 5,2 tokens, adecuado para procesar colas de problemas con requisitos de throughput.
- Extraccion estructurada de datos (JSON): el ejemplo de la model card (factura INV-42 a JSON) muestra el uso en pipelines de extraccion con `temperature: 0`, `seed` fijo y `enable_thinking: false`, donde el borrador acepto 17 de 20 tokens propuestos.
- Despliegue en hardware de consumo: al caber el par en una GPU consumer (RTX 4090) o incluso en CPU con el objetivo Q4_K_M, sirve para prototipos locales y estaciones de trabajo sin cluster.
- Evaluacion comparativa de backends de inferencia: util para medir el impacto real de la decodificacion especulativa frente al objetivo solo, reiniciando el servidor sin `-md`, `-ngld` ni las opciones `--spec-*`.

## Benchmarks y rendimiento

Longitud media de aceptacion (draft length 7, salida maxima 4096 tokens, maximo 8 incluyendo el token del objetivo):

| Dataset | T=1, High, Prob. | T=1, Low, Prob. | T=1, No thinking, Prob. | T=0, High, Greedy |
| --- | ---: | ---: | ---: | ---: |
| AIME25 | 4,1833 | 4,0749 | 4,8251 | 4,6493 |
| GSM8K | 4,4056 | 4,3266 | 4,9514 | 4,4845 |
| MATH500 | 4,5942 | 4,6721 | 5,1758 | 5,0335 |
| HumanEval | 3,8743 | 4,1370 | 4,5859 | 4,4330 |
| MBPP | 3,8671 | 4,0179 | 4,3935 | 4,5525 |
| Arena-Hard-v2 | 3,2172 | 3,1772 | 3,0499 | 4,1601 |
| **Media** | **4,0236** | **4,0676** | **4,4969** | **4,5522** |

Throughput en dispositivo (con y sin DSpark):

| Dataset | BF16 · RTX 4090 | BF16 · M5 Pro | Q4_K_M · RTX 4090 | INT4 · M5 Pro |
| --- | :---: | :---: | :---: | :---: |
| AIME25 | 2,22x (95 → 210 tok/s) | 2,xx (dato truncado en la model card) | no disponible | no disponible |

La model card solo incluye la primera fila completa de la tabla de throughput; el resto de celdas aparece truncado en la informacion disponible. No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el borrador en BF16 ocupa aproximadamente 1,25 GB (624M parametros x 2 bytes); el repositorio completo pesa 4,4 GB. El objetivo Q4_K_M anade el grueso del consumo; el par completo cabe en GPUs consumer de 8-12 GB.
- GPU recomendadas: RTX 4090 (probado, hasta 2,22x con objetivo BF16), Apple M5 Pro via MLX (probado con INT4). Para A100/H100 no hay datos publicados.
- CPU: probado en WSL con 6 hilos (`-t 6`) y `-ngl 0`, con aceptacion de 17 de 20 tokens propuestos en la prueba de humo.
- Opciones de despliegue: llama.cpp con la build probada `XHToken/llama.cpp` en el commit `22c0ae1871b60123c5afc008a78fe9c6fffa2858` y `--spec-type draft-dspark`; MLX en Apple Silicon. La integracion upstream depende del PR ggml-org/llama.cpp #31372 (abierto a 7 de diciembre de 2026). En upstream `eae11d221` la carga del borrador falla por un tensor `blk.0.attn_q_norm.weight` ausente.
- Latencia y throughput: 95 → 210 tok/s en RTX 4090 con objetivo BF16 en AIME25 (2,22x). No hay cifras publicadas para el resto de combinaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Spark-X2.6-4B-DSpark | 624M (borrador) | ventana deslizante 512 | Draft para decodificacion especulativa de Spark-X2.6-4B | Apache 2.0 | GGUF en Hugging Face; requiere build parcheada de llama.cpp |
| Spark-X2.6-4B (objetivo) | 4B (segun nombre; no confirmado en la informacion) | no disponible | Modelo generativo objetivo | Apache 2.0 | GGUF en Hugging Face |
| Borradores EAGLE/Medusa genericos | variable | no disponible | Decodificacion especulativa generica | variable | no disponible |

No se dispone de datos publicados de otros borradores especificos para este objetivo ni de comparativas de aceptacion con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Spark-X2.6-4B y la build de llama.cpp adecuada no produce respuestas utilizables.
- Dependencia de build: en upstream `eae11d221` la carga falla por el tensor `blk.0.attn_q_norm.weight` ausente; hay que fijar el commit exacto al comparar clientes.
- Clientes multi-turno: omitir `reasoning_content` en el historial provoca reevaluaciones grandes del prompt (5 frente a 128 tokens en la repeticion del mantenedor; 11 frente a 59 en la comprobacion en CPU).
- Cobertura limitada de benchmarks: la tabla de throughput solo publica completa la fila AIME25; el resto esta truncado.
- Idiomas limitados a ingles y chino; no hay evidencia de calidad en castellano.
- Riesgo de alucinacion y sesgos: no documentados en la model card; heredados del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero la viabilidad en produccion depende de la integracion upstream del PR #31372, aun abierto.
- Las cifras de aceleracion son especificas de dispositivo y carga; la propia model card recomienda repetir ejecuciones en el hardware propio antes de extraer conclusiones de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Modelo objetivo: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Build probada de llama.cpp: https://github.com/XHToken/llama.cpp/tree/22c0ae1871b60123c5afc008a78fe9c6fffa2858
- PR de integracion upstream: https://github.com/ggml-org/llama.cpp/pull/31372
- FAQ de cache replay y condiciones de prueba: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF/discussions/4
