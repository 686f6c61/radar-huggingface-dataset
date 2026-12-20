# XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF

## Resumen

E2-R2-1B-Instruct-GGUF es la distribución cuantizada en formato GGUF del modelo de texto E2-R2-1B-Instruct, desarrollado por XJTU-Intelligent-Manufacturing1. Se trata de un modelo de lenguaje pequeño (aproximadamente 874 millones de parámetros) orientado a inferencia en dispositivos edge y CPU, con especial énfasis en la consulta de códigos en registros en chino y la devolución de JSON estricto.

El modelo está pensado para ejecutarse con llama.cpp sin aceleración por GPU y con requisitos de memoria muy reducidos (en torno a 1 GiB de RSS en peticiones cortas con cuantización Q8_0). Se publica en dos variantes GGUF, Q4_K_M (630,45 MB) y Q8_0 (941,25 MB), lo que permite elegir entre menor huella de disco y mayor precisión de pesos.

Su relevancia radica en ofrecer una alternativa muy ligera y de licencia Apache 2.0 para tareas de extracción estructurada y búsqueda de códigos en entornos industriales o de manufactura, donde el despliegue en CPU y la reproducibilidad del formato de salida son prioritarios frente a la capacidad generalista de modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5 en el repositorio) |
| Parametros totales | 873.946.912 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como máximo oficial; las evaluaciones se realizaron con 1.024 tokens de contexto |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); el modelo base BF16 también está disponible |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base BF16 en el repositorio del modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` asociada al repositorio, lo que sugiere una base de la familia Qwen 3.5, pero no se confirma explícitamente el tipo de transformer, el número de capas ni la configuración de atención. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento.

Lo que sí se documenta es el proceso de cuantización a GGUF: el modelo base BF16 se convierte a Q8_0 y Q4_K_M con llama.cpp, manteniendo los mismos 873.946.912 parámetros de texto. La model card incluye metadatos de conversión para Q4_K_M y evaluaciones comparativas entre BF16, Q8_0 y Q4_K_M en el mismo entorno de CPU. El tokenizador y la plantilla de chat están embebidos en el archivo GGUF. Se menciona una opción `--reasoning off` en los comandos de ejemplo, lo que indica la existencia de etiquetas think en el modelo, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Consulta y extracción de códigos en registros en chino: el caso de uso principal declarado, con evaluación específica de 64 prompts de búsqueda de códigos.
- Generación de JSON estricto: evaluado con 24 prompts específicos y con una tasa de acierto de 16/24 en Q8_0 y 15/24 en Q4_K_M.
- Respuestas de formato corto y controlado: la evaluación original usa un límite de 96 tokens y las pruebas de JSON estricto un límite de 128 tokens.
- Ejecución en CPU con llama.cpp, sin necesidad de GPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Modo de razonamiento desactivable mediante el parámetro `--reasoning off` en llama.cpp.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Consulta de códigos en registros industriales en chino: el modelo está diseñado y evaluado para localizar un código concreto (por ejemplo, el código de taller A3 en un registro que contiene taller A3 y máquina M4) y devolverlo de forma exacta. Es adecuado porque su evaluación se centra precisamente en esta tarea y alcanza 53/64 aciertos en Q8_0.
- Extracción de campos a JSON en pipelines de importación: con 16/24 aciertos en JSON estricto, puede usarse como primer filtro o generador de borradores en procesos donde un script lee un único campo y se requiere una salida parseable, siempre con validación posterior.
- Despliegue en dispositivos edge sin GPU: al ejecutarse con llama.cpp en CPU y consumir alrededor de 1.062-1.132 MiB de memoria pico en peticiones cortas, encaja en equipos industriales o gateways con recursos limitados.
- Clasificación y etiquetado de registros de fabricación: su ventana de contexto de 1.024 tokens en las pruebas y su entrenamiento orientado a registros lo hacen apto para procesar fichas cortas y devolver etiquetas o códigos normalizados.
- Asistente de consulta en línea de producción: puede integrarse en una interfaz local que reciba una pregunta en chino sobre un registro y devuelva el código solicitado, con latencia de decenas de tokens por segundo en CPU.
- Prototipado y pruebas de integración en CI: el tamaño reducido del GGUF (630 MB en Q4_K_M) y la licencia Apache 2.0 permiten incluirlo en entornos de test reproducibles para validar plantillas de prompt y formatos de salida antes de pasar a modelos mayores.
- Ejecución en GPU de gama muy baja mediante offload Vulkan: la model card documenta seis comprobaciones de runtime superadas en una GT 1030 de 4 GB con 12 capas descargadas a GPU, lo que abre la puerta a equipos con menos de 2 GB libres.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones propias de la model card, no a benchmarks estándar como MMLU, HumanEval o GSM8K.

| Evaluación | Q4_K_M | Q8_0 | BF16 (referencia) |
|---|---:|---:|---:|
| Búsqueda de códigos en registros en chino | 54/64 | 53/64 | 51/64 correctos (Q8_0 añade 2) |
| JSON estricto | 15/24 | 16/24 | 16/24 |

| Medición en CPU (Xeon Silver 4314, 5 hilos, llama.cpp b12977) | BF16 text GGUF | Q8_0 GGUF |
|---|---:|---:|
| Procesamiento de prompt, 512 tokens | 135,12 ± 6,62 tok/s | 162,81 ± 6,12 tok/s |
| Generación, 128 tokens | 16,54 ± 0,38 tok/s | 33,09 ± 0,59 tok/s |
| Tamaño del archivo | 1.760,03 MB | 941,25 MB |
| RSS pico en peticiones cortas | 1.918 MiB | 1.137 MiB |
| Tasa de decodificación mediana en peticiones cortas | 16,49 tok/s | 28,83 tok/s |

Para Q4_K_M, con contexto de 1.024 tokens y cinco hilos, la memoria pico fue de 1.062 MiB y la tasa mediana de decodificación de 44,41 tok/s; para Q8_0, 1.132 MiB y 27,70 tok/s. Estas cifras son específicas del equipo de prueba y excluyen la latencia de red.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU; en CPU el consumo de memoria es de aproximadamente 1.062 MiB (Q4_K_M) y 1.132 MiB (Q8_0) en peticiones cortas con contexto de 1.024 tokens.
- GPU recomendadas: no hay recomendaciones formales; se documenta una prueba con offload Vulkan en una GT 1030 de 4 GB con 12 capas descargadas a GPU y seis comprobaciones de runtime superadas.
- Cabe en GPU consumer: sí, en tarjetas de gama muy baja; no se ha probado una tarjeta física de 2 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-bench), con soporte de offload Vulkan mediante `-ngl`; compatible con endpoints según la etiqueta del repositorio.
- Latencia y throughput estimados: en Xeon Silver 4314 con cinco hilos, 33,09 tok/s de generación y 162,81 tok/s de procesamiento de prompt con Q8_0; 44,41 tok/s de decodificación mediana con Q4_K_M en peticiones cortas.
- Comando de referencia en CPU: `llama-cli -m E2-R2-1B-Instruct-Q8_0.gguf -ngl 0 -t 5 -c 1024 -b 128 -ub 64 --reasoning off --temp 0`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el propio repositorio incluye las variantes BF16 y Q8_0 del mismo modelo, cuyas diferencias de tamaño, velocidad y precisión se recogen en la tabla de benchmarks.

| Variante | Parámetros | Formato | Tamaño | Licencia |
|---|---:|---|---:|---|
| E2-R2-1B-Instruct Q4_K_M | 873.946.912 | GGUF | 630,45 MB | Apache 2.0 |
| E2-R2-1B-Instruct Q8_0 | 873.946.912 | GGUF | 941,25 MB | Apache 2.0 |
| E2-R2-1B-Instruct BF16 | 873.946.912 | GGUF/BF16 | 1.760,03 MB | Apache 2.0 |

## Limitaciones y advertencias

- El modelo está orientado a una tarea muy concreta (búsqueda de códigos en registros en chino y JSON estricto); su rendimiento en tareas generales de razonamiento, código o matemáticas no está documentado.
- La tasa de acierto en JSON estricto es de 16/24 (66,7 %) en Q8_0, por lo que no es fiable como único generador de salidas estructuradas sin validación posterior.
- En búsqueda de códigos, la model card advierte de que una segunda respuesta plausible puede romper la importación en scripts que leen un único campo; solo se da crédito cuando la respuesta identifica el código solicitado.
- Los idiomas soportados son chino e inglés; no hay evidencia de rendimiento en castellano.
- La ventana de contexto evaluada es de 1.024 tokens; no se documenta la longitud máxima oficial ni el comportamiento más allá de ese límite.
- Los benchmarks son mediciones propias en un equipo concreto (Xeon Silver 4314, cinco hilos, sin fijación de núcleos) y no garantizan el rendimiento en otros CPUs.
- La arquitectura interna, los datos de entrenamiento y el proceso de alineamiento no están documentados, lo que dificulta evaluar sesgos y riesgos de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base BF16 del que deriva.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF
- Modelo base BF16: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16
- Demo Model Lab (144 ejemplos emparejados): https://huggingface.co/spaces/XJTU-Intelligent-Manufacturing1/E2-R2-Model-Lab
- Ejecución en CPU: https://xjtu-intelligent-manufacturing1-e2-r2-model-lab.static.hf.space/#run
- Kit de pruebas: https://huggingface.co/spaces/XJTU-Intelligent-Manufacturing1/E2-R2-Model-Lab/resolve/main/evidence.zip?download=true
- Descarga Q8_0: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/resolve/main/E2-R2-1B-Instruct-Q8_0.gguf?download=true
- Descarga Q4_K_M: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/resolve/main/E2-R2-1B-Instruct-Q4_K_M.gguf?download=true
- Guía de usuario: USER_GUIDE_ZH_EN.md (en el repositorio)
- Catálogo de pruebas: evaluation/TESTS.md (en el repositorio)
- Prompts de prueba: evaluation/prompts-only.jsonl (en el repositorio)
- Resumen de evaluación Q4_K_M: evaluation/q4-k-m-summary.json (en el repositorio)
- Metadatos de conversión Q4_K_M: quantization-q4-k-m.json (en el repositorio)
- Prompts JSON estrictos: evaluation/strict24/prompts-only.jsonl (en el repositorio)
- Clave de respuestas JSON: evaluation/strict24/answer-key.jsonl (en el repositorio)
- Script de recálculo JSON: evaluation/strict24/rescore_json.py (en el repositorio)
- Resumen de velocidad: evaluation/speed/summary.json (en el repositorio)
- Resumen de runtime Vulkan: evaluation/vulkan-summary.json (en el repositorio)
- Decisiones originales: evaluation/comparison.json (en el repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-bench: https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench
