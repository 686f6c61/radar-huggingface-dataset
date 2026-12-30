# WinterCharm/nanobranch-mistral5

## Resumen

NanoBranch v0.1.0 (pack `mistral5`) es un paquete de prediccion de ramas a nivel de token (*Token-Primitive Branch Predictor*, TPBP) desarrollado por WinterCharm para acelerar la decodificacion especulativa de los modelos Mistral 5 NemoChonk de Mistral AI (`mistralai/NemoChonk-Nano-95B-A7B-Preview`, 95B totales / 7B activos, y `mistralai/NemoChonk-Flash-422B-A24B-Preview`, 422B totales / 24B activos). **No es un modelo de lenguajes con pesos propios**: es un artefacto auxiliar compuesto por un `NBD1` v2 (BP-DAG) de 12,94 MiB y un DAWG BPE canonico minimizado de 5,00 MiB, que propone borradores de tokens que el modelo objetivo verifica de forma exacta.

La propuesta destaca por ser una decodificacion especulativa **matematicamente sin perdida** (100,000% bit-identica en greedy, con rechazo exacto de masa puntual en muestreo) y por su **coste de memoria casi nulo**: el predictor vive en un mmap de CPU (L2/SLC) de ~12,94 MiB, sin VRAM adicional ni ancho de banda de GPU, con una latencia de busqueda de 2,46 µs p50 y 4,17 µs p95 medida en un M5 Max. Es relevante porque, en modelos MoE grandes, la decodificacion especulativa suele exigir un modelo borrador adicional que consume memoria y compute; NanoBranch evita ese coste usando un predictor estadistico derivado de un corpus publico de 29,19 M de tokens.

El pack se distribuye bajo Apache-2.0 (con clausula de concesion de patentes, seccion 3), esta orientado al ecosistema Apple MLX y a `llama.cpp`, y se declara compatible con TensorFold y Exo/mlx-lm. A fecha de la ficha el repositorio ocupa 0,0 GB en disco, registra 0 descargas y 0 likes, y fue creado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de ramas a nivel de token (TPBP) con BP-DAG `NBD1` v2 y DAWG BPE minimizado; no es un modelo con pesos, se acopla a modelos MoE objetivos |
| Parametros totales | No aplica al pack (0 parametros neuronales). Modelos objetivo: 95B (Nano) y 422B (Flash) |
| Parametros activos | No aplica al pack. Modelos objetivo: 7B (Nano) y 24B (Flash) |
| Longitud de contexto | No disponible (determinada por el modelo objetivo) |
| Tipos de cuantizacion | No aplica (el pack no contiene pesos cuantizables); DAWG de 5,00 MiB y BP-DAG de 12,94 MiB |
| Idiomas soportados | No disponibles en la metadata de HF; el corpus incluye ingles, frances, aleman, espanol, italiano, portugues y chino (Gutenberg y Wikipedia) |
| Licencia | Apache-2.0 (incluye concesion de patentes, seccion 3) |
| Formato de pesos | `.nbdag` (NBD1 v2) y `.dawg.npz`; integracion via mmap en CPU |

## Arquitectura y entramiento

NanoBranch no replica la arquitectura del modelo objetivo; actua como un predictor externo de tokens. El componente *Plane-1* es un DAWG (grafo aciclico dirigido de palabras) sobre el vocabulario BPE canonico, reducido de 630.365 a 172.516 nodos (factor 3,65x) con una biyeccion verificada 5022/5022 y un tamano final de 5,00 MiB. El *Plane-2* es el BP-DAG `NBD1` v2 con 123.141 portales, 310.318 nodos, 29.431 nodos compartidos y 3.002 uniones en tuberia, empaquetado en 12,94 MiB. El predictor consume las entradas del modelo y, si el contexto coincide con un portal, emite una propuesta de tokens que el modelo verifica en un paso de forward.

El entrenamiento del predictor se hizo sobre un corpus publico de 29.192.156 tokens sin fuga: 24.914.021 de entrenamiento y 4.278.135 de validacion retenida, con 0 coincidencias de 12-gramas entre ambos. La composicion cubre codigo y documentacion tecnica (stdlib de CPython, 27 repositorios permisivos como `llama.cpp`, `mlx`, `fastapi`, `tinygrad`, `tokio`, `vite`), SQL y tool-calling (`hermes-function-calling-v1`, `hermes_reasoning_tool_use`, `synthetic_text_to_sql`), matematicas y razonamiento (`s1K-1.1`, `Bespoke-Stratos-17k`, `NuminaMath-CoT` shard 0), finanzas (`finance-alpaca`) y prosa multilingue de Gutenberg y Wikipedia. En la validacion retenida se reportan `hit=5.81%`, `s1_prec=68.1%`, `acc/hit=1.06`, `acc/100=6.16` y `wake_prec=86.8%`; el desglose por tipo de portal va de 55,1% de precision en `P_HYB_MID` a 74,4% en `P_LEX2`.

El mecanismo de seguridad de vocabulario se basa en 16 sentinelas FNV-1a `NBD1` que verifican el tokenizador antes de habilitar el borrador; el tokenizador esperado es `mistral_tekken` (`raw_bytes`), con 262.144 tokens (261.144 base y 1.000 especiales) y un SHA-256 verificado byte a byte entre Nano y Flash (27aeaa4a…). Los ID de las etiquetas think son (34, 35).

## Capacidades

- Decodificacion especulativa sin perdida para modelos MoE Mistral 5 NemoChonk (Nano 95B-A7B y Flash 422B-A24B): 100,000% bit-identica en greedy y rechazo exacto de masa puntual en muestreo.
- Prediccion de ramas por portales lexicales (`P_LEX3`, `P_LEX2`, `P_HYB_MID`, `P_HYB_LEFT`) con precision de primer paso entre 55,1% y 74,4%.
- Verificacion automatica de vocabulario: 16/16 sentinelas FNV-1a que abortan el borrado si el tokenizador no coincide.
- Funcionamiento con huella de memoria de CPU: mmap de ~12,94 MiB en L2/SLC, sin VRAM ni ancho de banda de GPU.
- Latencia de consulta de 2,46 µs p50 y 4,17 µs p95 en Apple M5 Max (implementacion en C).
- Integraciones de despliegue: `llama.cpp` (`-DLLAMA_NANOBRANCH=ON`, `--spec-type nanobranch,ngram-mod`), TensorFold (`-Dnanobranch=true`, propuesta lineal `propose()` y en arbol `proposeTree()`), MLX/`mlx-vlm`, Exo/`mlx-lm`.
- Soporte de verificacion de integridad via `SHA256SUMS.txt`.
- No incluye generacion de texto, vision, audio, tool calling ni razonamiento propio: esas capacidades las aporta el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local de Mistral 5 Nano en Apple Silicon: con MLX y el predictor cargado por mmap, se reduce el numero de pasos de forward en decodificacion greedy sin penalizar la VRAM unificada, util en equipos con 64-128 GB donde un modelo borrador adicional no es viable.
- Servicio de generacion de codigo en produccion con `llama.cpp`: activar `--spec-type nanobranch,ngram-mod` junto al modelo Flash 422B-A24B para aumentar el throughput de autocompletado en IDE o pipelines de CI/CD, manteniendo salidas identicas al decode no especulativo.
- Despliegue en cluster con Exo / mlx-lm: distribuir Mistral 5 Flash entre varios nodos y usar NanoBranch en cada nodo por su coste de 12,94 MiB y 2,46 µs, evitando modelos borrador replicados que consumirian VRAM en cada maquina.
- Inferencia con requisitos de auditoria y reproducibilidad: en entornos financieros o regulatorios donde el muestreo debe ser exacto y auditable, el rechazo exacto de masa puntual garantiza que la distribucion de salida no se altera respecto al decode estandar.
- Razonamiento con modo de pensamiento en contextos de codigo y matematica: el corpus del predictor cubre `NuminaMath-CoT`, `s1K-1.1` y `hermes_reasoning_tool_use`, por lo que los portales lexicales disparan con mas frecuencia en cadenas de razonamiento estructurado y bloqueos de codigo.
- Despliegue en dispositivos con memoria limitada: al no anadir VRAM, permite decodificacion especulativa en configuraciones donde cargar un modelo borrador de varios miles de millones de parametros no cabria (por ejemplo, Nano 95B-A7B cuantizado en un portatil).
- Banco de pruebas de integracion de motores: el DAWG y el BP-DAG sirven para validar implementaciones de decodificacion especulativa en `llama.cpp` o TensorFold con un artefacto pequeno y determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el pack no ejecuta tareas generativas. Las unicas metricas publicadas son internas del predictor sobre datos retenidos.

| Metrica (retenido, 0% solapamiento) | Valor |
|---|---|
| Tokens de corpus (train / validacion) | 24.914.021 / 4.278.135 |
| Coincidencias de 12-gramas | 0 |
| `hit` | 5,81% |
| `s1_prec` (precision de primer paso) | 68,1% |
| `acc/hit` | 1,06 |
| `acc/100` | 6,16 |
| `wake_prec` | 86,8% |
| Latencia de consulta (M5 Max) | 2,46 µs p50 / 4,17 µs p95 |
| Integridad de vocabulario | 16/16 sentinelas FNV-1a |

| Portal | Hits | Precision paso 1 | Aceptados medios / hit |
|---|---:|---:|---:|
| `P_LEX3` | 7.334 | 68,1% | 1,13 |
| `P_HYB_MID` | 508 | 55,1% | 0,79 |
| `P_HYB_LEFT` | 1.135 | 58,5% | 0,82 |
| `P_LEX2` | 2.656 | 74,4% | 1,01 |

## Requisitos de hardware

- VRAM adicional para el pack: 0 MiB (mmap de ~12,94 MiB en L2/SLC de CPU; el DAWG ocupa 5,00 MiB).
- Memoria RAM de sistema: ~18 MiB para ambos artefactos del pack.
- VRAM total necesaria: la del modelo objetivo (Mistral 5 Nano 95B-A7B o Flash 422B-A24B) en la cuantizacion elegida; no disponible el detalle de cuantizaciones soportadas por el modelo objetivo en esta informacion.
- Aceleracion de CPU util: implementacion en C verificada en Apple M5 Max (2,46 µs p50). No hay datos publicados para x86/ARM servidor.
- Idoneidad para GPU de consumo: el pack es agnostico y puede usarse con modelos Mistral 5 ejecutados en RTX 4090, A100, H100 o Apple Silicon; el cuello de botella es el peso del modelo objetivo, no NanoBranch.
- Opciones de despliegue: `llama.cpp` (build con `-DLLAMA_NANOBRANCH=ON`), TensorFold (`-Dnanobranch=true`), `mlx-vlm`, Exo / `mlx-lm`, y la libreria Python `nanobranch`.
- Throughput y latencia: no disponible para el modelo objetivo; el predictor aporta un coste fijo de ~2,46 µs por consulta y un potencial de aceleracion dependiente de la tasa de `hit` (5,81%), `acc/hit` (1,06) y `wake_prec` (86,8%).

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Coste de memoria | Sin perdida | Licencia |
|---|---|---:|---|---|---|
| NanoBranch `mistral5` | Predictor estadistico TPBP (NBD1 + DAWG) | 12,94 MiB + 5,00 MiB | 0 VRAM, ~18 MiB CPU | Si, verificada | Apache-2.0 |
| Modelo borrador neuronal tipico (p. ej. variante densa pequena del mismo tokenizador) | Transformer borrador | Varios cientos de millones a miles de millones de parametros | VRAM adicional proporcional al borrador | Si, con verificacion del modelo objetivo | Depende del borrador |
| Prediccion n-grama / prompt lookup | Heuristica sin entrenamiento | ~0 | Baja | Si, con verificacion | Depende del motor |
| Sibling packs de NanoBranch (`qwen38-qwen4`, `glm53-flash`, `deepseek-v4.1-flash-1214`) | Predictor estadistico para otros modelos | Similar (dato no disponible) | Similar | Si, verificada | Apache-2.0 |

No hay resultados comparativos publicados frente a modelos borrador neuronales en tarea o throughput; la ventaja declarada es el coste de memoria cercano a cero y la ausencia de VRAM dedicada. La contrapartida es una tasa de `hit` baja (5,81%) frente a un borrador entrenado especificamente con el modelo objetivo, cuyo rendimiento no se cuantifica en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo utilizable por si solo: sin el modelo objetivo (`NemoChonk-Nano-95B-A7B-Preview` o `NemoChonk-Flash-422B-A24B-Preview`) y un motor de decodificacion especulativa compatible, no genera texto.
- Tasa de acierto baja: `hit=5,81%` sobre validacion retenida implica que en casi el 94% de las posiciones no se propone borrador, por lo que la aceleracion efectiva puede ser modesta.
- Dependencia estricta del tokenizador: el pack solo es valido con `mistral_tekken` y vocabulario de 262.144 tokens; cualquier cambio en el tokenizador invalida el DAWG y las sentinelas abortaran el borrador.
- Cobertura de idiomas no declarada en la metadata de Hugging Face; el corpus incluye siete idiomas de Gutenberg y Wikipedia, pero no hay evaluacion por idioma.
- El corpus procede de datos publicos y fuentes permisivas, con posibles sesgos heredados de repositorios de codigo, Wikipedia y textos de dominio publico; no se documenta analisis de sesgo.
- El pack no aporta contenido generado, por lo que el riesgo de alucinacion recae integramente en el modelo objetivo; la especulacion sin perdida no lo mitiga ni lo agrava.
- No se han publicado benchmarks de tarea, throughput ni `accept-rate` contra decodificacion especulativa de referencia; la informacion disponible solo cubre metricas internas del predictor.
- El repositorio registra 0 descargas y 0 likes y ocupa 0,0 GB: hay que verificar integridad contra `SHA256SUMS.txt` antes de usarlo, porque la distribucion puede considerarse en estado inicial.
- La integracion en `llama.cpp` exige compilacion con `-DLLAMA_NANOBRANCH=ON` y un `--spec-type` especifico; no hay confirmacion de soporte en paquetes binarios oficiales.
- Aunque la licencia Apache-2.0 permite uso comercial, las condiciones del modelo objetivo (Mistral 5 NemoChonk Preview) deben revisarse por separado antes de produccion.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/WinterCharm/nanobranch-mistral5
- Repositorio de codigo: https://github.com/wintercharm/nanobranch
- Integracion `llama.cpp`: https://github.com/wintercharm/nanobranch/tree/main/integrations/llama.cpp
- Integracion TensorFold: https://github.com/wintercharm/nanobranch/tree/main/integrations/tensorfold
- Modelo objetivo Nano: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo objetivo Flash: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Packs hermanos: https://huggingface.co/WinterCharm/nanobranch-qwen38-qwen4, https://huggingface.co/WinterCharm/nanobranch-glm53-flash, https://huggingface.co/WinterCharm/nanobranch-deepseek-v4.1-flash-1214
