# unigilby/DeepSeek-V4.1-Flash-1214-engram-tp2

## Resumen

Repositorio de artefactos derivados de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario unigilby bajo la librería TensorFold. No se trata de un modelo completo, sino de un conjunto de tablas Engram (memoria externa en disco) pre-sliced para ejecución en paralelo de tensor (TP2) sobre dos nodos, orientado a despliegues con NVIDIA DGX Spark GB10 y almacenamiento NVMe. El repo ocupa 202,8 GB y contiene únicamente los ficheros binarios de las capas 1 y 14, más metadatos compartidos.

La relevancia es práctica: permite repartir las tablas Engram entre dos rangos (cada nodo descarga ~94,4 GiB) sin consumir VRAM en GPU, con verificación reportada de 161.683 IOPS a profundidad 64 y 0,45 ms p50 usando `aio-poll`. Está pensado como complemento de inferencia, no como modelo autónomo.

El modelo base es DeepSeek-V4.1-Flash-1214, de DeepSeek, y este repo hereda la licencia MIT del proyecto TensorFold. No se dispone de información sobre arquitectura interna, parámetros o contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de tablas Engram para el modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se reporta PASS en NIAH a 131K en el modelo base) |
| Tipos de cuantizacion | No disponible (se mencionan configuraciones `2.9bpw-sm12x` y `DynaMoE-2.1bpw-sm12x` en las pruebas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Binarios `.bin` propietarios de TensorFold (`engram-l1-r0of2.bin`, `engram-l1-r1of2.bin`, `engram-l14-r0of2.bin`, `engram-l14-r1of2.bin`) más metadatos JSON y `engram-token-map.bin` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: distribuye las tablas Engram del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`) particionadas para `world=2` (TP2). Las tablas corresponden a las capas 1 y 14, con spans totales de 384.006.168 y 384.016.682 entradas respectivamente, divididas en mitades exactas por rango. Cada nodo descarga ~94,42 GiB y comparte los ficheros `engram-token-map.bin`, `engram-token-map.bin.json`, `engram-manifest.json` y `LICENSE`.

La innovación técnica es el almacenamiento de las tablas Engram en NVMe en lugar de GPU VRAM (0 B de VRAM), con acceso mediante `O_DIRECT` y `aio-poll`. Se reporta verificación con `tf-dsv41 engram-probe` a 161.683 IOPS con profundidad 64 y 0,45 ms p50, y una suite de calidad de 212/228 (93,0 %) junto con NIAH PASS a 131K sobre 2× NVIDIA DGX Spark GB10 en configuración TP2. No se dispone de datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Inferencia del modelo base `DeepSeek-V4.1-Flash-1214` en modo TP2 sobre dos nodos, con tablas Engram servidas desde NVMe.
- Acceso a memoria Engram externa para las capas 1 y 14 sin consumo de VRAM en GPU.
- Verificación de integridad y rendimiento mediante la herramienta `tf-dsv41 engram-probe` (IOPS, latencia p50).
- Evaluación de calidad mediante `quality_suite.py` (212/228, 93,0 %) y prueba NIAH a 131K.
- Compatibilidad declarada con configuraciones de cuantización `2.9bpw-sm12x` y `DynaMoE-2.1bpw-sm12x`.
- Soporte para despliegue en clúster de 2× NVIDIA DGX Spark GB10 con TensorFold (`tf-dsv41`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni multilingüismo del modelo base.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1214 en clúster de dos nodos DGX Spark GB10: el repo proporciona las tablas Engram ya particionadas para TP2, de modo que cada nodo descarga solo su mitad (~94,4 GiB) y arranca la inferencia sin re-sharding manual.
- Evaluación de rendimiento de memoria externa: `tf-dsv41 engram-probe` permite medir IOPS y latencia p50 del almacenamiento NVMe antes de poner el modelo en producción, útil para dimensionar el subsistema de disco.
- Validación de calidad del modelo base con memoria Engram activa: `quality_suite.py` (212/228) y NIAH a 131K sirven como test de regresión al cambiar hardware o configuración de cuantización.
- Investigación sobre arquitecturas con memoria externa (Engram): el repo facilita reproducir experimentos de DeepSeek con tablas en NVMe sin requerir VRAM adicional para las capas 1 y 14.
- Integración en pipelines de TensorFold: al usar la librería `tensorfold`, el repo encaja en flujos existentes de `tf-dsv41` para servir el modelo con cuantizaciones `2.9bpw-sm12x` o `DynaMoE-2.1bpw-sm12x`.
- Comparación de configuraciones single-node vs. TP2: junto con el repo hermano `unigilby/DeepSeek-V4.1-Flash-1214-engram` (world=1 para Apple Silicon), permite contrastar latencia y calidad entre despliegues de un nodo y de dos nodos.

## Benchmarks y rendimiento

| Prueba | Resultado | Entorno |
|---|---|---|
| `engram-probe` (O_DIRECT) | 161.683 IOPS @ depth 64 | NVMe, `aio-poll` |
| Latencia p50 | 0,45 ms | NVMe, `aio-poll` |
| `quality_suite.py` | 212/228 (93,0 %) | 2× NVIDIA DGX Spark GB10, TP2 |
| NIAH 131K | PASS | 2× NVIDIA DGX Spark GB10, TP2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para tablas Engram: 0 B (se sirven desde NVMe).
- Almacenamiento: ~94,42 GiB por nodo (mitad de las tablas) más metadatos compartidos; repo completo 202,8 GB.
- Hardware verificado: 2× NVIDIA DGX Spark GB10 en configuración TP2.
- Configuraciones de cuantización probadas: `2.9bpw-sm12x` y `DynaMoE-2.1bpw-sm12x`.
- Despliegue: librería TensorFold (`tf-dsv41`), con `engram-probe` para verificación y `quality_suite.py` para calidad.
- Latencia de acceso a disco: 0,45 ms p50 con `aio-poll`; throughput 161.683 IOPS a profundidad 64.
- No se dispone de datos sobre VRAM del modelo base ni sobre opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Uso | Notas |
|---|---|---|---|---|
| `unigilby/DeepSeek-V4.1-Flash-1214-engram-tp2` (este repo) | Tablas Engram TP2 (world=2) | MIT | 2 nodos (DGX Spark GB10) | ~94,42 GiB/nodo, 0 B VRAM |
| `unigilby/DeepSeek-V4.1-Flash-1214-engram` | Tablas Engram single-node (world=1) | MIT | Apple Silicon | Alternativa para un solo nodo |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Modelo base completo | No disponible en la información | General | Requerido como modelo principal |

No se dispone de información sobre otros modelos comparables en la misma categoría (tablas Engram en NVMe para inferencia distribuida).

## Limitaciones y advertencias

- El repositorio no es un modelo ejecutable por sí solo: requiere el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y la librería TensorFold (`tf-dsv41`).
- Está particionado exclusivamente para `world=2` (TP2); para un solo nodo hay que usar el repo hermano `unigilby/DeepSeek-V4.1-Flash-1214-engram`.
- El rendimiento depende críticamente del subsistema NVMe; latencias de disco superiores a las reportadas (0,45 ms p50) degradarán la inferencia.
- La calidad reportada (93,0 % en `quality_suite.py`) es una métrica interna de TensorFold, no un benchmark estándar comparable con MMLU o HumanEval.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- La licencia MIT aplica a este repo; conviene verificar la licencia del modelo base antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram-tp2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repo hermano single-node: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram
- Librería TensorFold: https://github.com/gilby/TensorFold/tree/sioq-v093
