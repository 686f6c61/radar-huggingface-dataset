# Wonseong/qwen3-4b-korean-food-security-industry

## Resumen

`Wonseong/qwen3-4b-korean-food-security-industry` es un adaptador LoRA en formato MLX entrenado sobre el modelo base cuantizado `mlx-community/Qwen3-4B-4bit` para una tarea muy concreta: la clasificación sectorial de noticias en coreano dentro de un proyecto de investigación sobre seguridad alimentaria. El adaptador permite asignar a cada artículo una etiqueta primaria y un conjunto de sectores implicados, eligiendo entre una taxonomía cerrada de 50 códigos. No es un modelo de propósito general ni un checkpoint fusionado: es un adaptador que debe ejecutarse localmente sobre el modelo base con la librería MLX en un Mac con Apple Silicon.

Su relevancia es metodológica más que de rendimiento bruto. El repositorio documenta de forma inusualmente detallada el proceso de anotación (etiquetado inicial con Qwen3:14B y corrección humana consolidada por diez investigadores con doctorado en economía), la validación cruzada de cinco pliegues y las diferencias entre dos modos de supervisión: `astra_teacher` (etiquetado por profesor automático) y `human_annotation` (continuación del entrenamiento sobre 239 artículos corregidos por humanos). Es un caso práctico de adaptación de un LLM de 4B a un dominio sectorial muy específico en coreano, con evaluación honesta de sus límites.

El tamaño del adaptador es de aproximadamente 14,69 MB y el modelo base descarga unos 2,26 GB de pesos. La longitud de contexto efectiva para la tarea está limitada por el prompt congelado, que utiliza el título y los primeros 1.500 caracteres del cuerpo del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer Qwen3-4B cuantizado en 4 bits |
| Parametros totales | No disponible (modelo base Qwen3-4B; adaptador de ~14,69 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el prompt congelado usa título + primeros 1.500 caracteres del cuerpo |
| Tipos de cuantizacion | 4 bits (base `mlx-community/Qwen3-4B-4bit`) |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible |
| Formato de pesos | MLX (adaptador LoRA), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B, un transformer denso de 4.000 millones de parámetros, cuantizado a 4 bits en el formato nativo de MLX. El adaptador LoRA se entrena en dos fases documentadas: primero con etiquetas generadas por un profesor automático (Qwen3:14B) y, opcionalmente, una continuación de un pase sobre 239 artículos con corrección humana consolidada. El prompt de inferencia está congelado y la decodificación es greedy sin modo de razonamiento (non-thinking), con comprobaciones estrictas de esquema.

La evaluación se realiza mediante validación cruzada retrospectiva de cinco pliegues: cada uno de los cinco modelos adaptados se entrena con 191-192 artículos y predice los 47-48 restantes, agrupando los 239 registros fuera de pliegue contra la verdad de referencia humana. Es importante señalar que el adaptador `human_annotation` publicado es un ajuste separado sobre los 239 artículos completos, y su precisión independiente en datos no vistos no se ha medido. El modelo es solo de etiquetas: los objetivos `event` y `boundary` quedan vacíos.

## Capacidades

- Clasificación sectorial de noticias en coreano dentro de una taxonomía cerrada de 50 códigos.
- Asignación de una etiqueta primaria y de un conjunto de sectores implicados.
- Dos modos de supervisión seleccionables: `astra_teacher` (por defecto) y `human_annotation`.
- Decodificación greedy sin modo de razonamiento, con validación estricta de esquema.
- No soporta tool calling, function calling ni agentes multi-paso.
- No es un modelo multimodal ni de generación de texto libre: es un clasificador de etiquetas.
- No ofrece probabilidades calibradas: la confianza no se convierte en probabilidad validada.

## Casos de uso

- Monitorización de prensa sectorial en seguridad alimentaria: el modelo clasifica titulares y primeros párrafos de noticias coreanas en 50 códigos sectoriales, permitiendo construir series temporales de cobertura por sector sin anotación manual.
- Investigación académica reproducible: el repositorio incluye el prompt congelado, la taxonomía de 50 códigos, los checksums del modelo base y la documentación de entrenamiento, lo que facilita replicar el experimento en un Mac con Apple Silicon.
- Filtrado previo de corpus para estudios económicos: clasificar grandes volúmenes de noticias antes de un análisis cualitativo, reduciendo el trabajo de cribado a los artículos relevantes para un sector concreto.
- Comparación de metodologías de etiquetado: los dos modos (`astra_teacher` y `human_annotation`) permiten estudiar el efecto de la supervisión humana frente al etiquetado automático en una tarea real de clasificación.
- Análisis de cobertura mediática por sector: agregar las etiquetas primarias e implicadas para medir qué sectores aparecen más en noticias de seguridad alimentaria y cómo evoluciona esa distribución.
- Prototipado local sin nube: al ejecutarse con MLX en un Mac con 24 GiB de memoria, permite experimentar con clasificación sectorial sin enviar datos a servicios externos.
- Auditoría de calidad de anotación: la tabla de validación cruzada y las métricas por sector (agricultura, pesca, administración pública) sirven como referencia para detectar sesgos del etiquetador en dominios concretos.

## Benchmarks y rendimiento

Los datos publicados corresponden a validación cruzada retrospectiva de cinco pliegues sobre 239 artículos, comparando el checkpoint inicial `astra_teacher` con el adaptado con etiquetas humanas. No son resultados de evaluación independiente del adaptador completo publicado.

| Metrica (verdad humana) | L inicial (Astra) | L adaptado (5-fold OOF) |
|---|---:|---:|
| Precision primaria | 56,90% | 75,31% |
| Micro-F1 de sectores implicados | 0,664 | 0,746 |
| Conjunto exacto de sectores | 40,59% | 61,51% |
| F1 ponderado primario | 0,577 | 0,737 |
| Macro-F1 primario (50 fijos) | 0,267 | 0,258 |
| Precision de sectores implicados | 60,42% | 80,00% |
| Recall de sectores implicados | 73,65% | 69,84% |
| Validez de esquema | 97,91% | 100,00% |

En los 115 artículos relevantes para alimentación, la precisión primaria sube del 46,96% al 77,39%. En agricultura, las predicciones correctas pasan de 10/49 a 44/49; en pesca, de 2/10 a 7/10; en administración pública, caen de 12/12 a 3/12. El modelo inicial de Astra mantiene mayor recall de sectores implicados, mayor macro-F1 global y mayor precisión en administración pública. La elección de modo debe depender de la tarea de revisión.

## Requisitos de hardware

- Apple Silicon Mac con Python 3.12 y dependencias MLX fijadas; la evaluación registrada se hizo en un Apple M4 con 24 GiB de memoria.
- Modelo base: descarga de unos 2,26 GB de pesos cuantizados a 4 bits; adaptador de ~14,69 MB.
- No cabe en GPU consumer NVIDIA mediante el flujo documentado: el adaptador está en formato MLX, no en GGUF ni safetensors fusionado.
- Opciones de despliegue: ejecución local con MLX mediante `infer.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonseong/qwen3-4b-korean-food-security-industry | LoRA sobre Qwen3-4B (4 bits) | No disponible (prompt congelado de título + 1.500 caracteres) | Clasificación sectorial en coreano (50 códigos) | No disponible | Hugging Face, solo adaptador MLX |
| Qwen3-4B (base) | 4.000 M | No disponible | Propósito general, multilingüe | No disponible en esta ficha | Hugging Face |
| mlx-community/Qwen3-4B-4bit | 4.000 M (4 bits) | No disponible | Base cuantizada para MLX | No disponible en esta ficha | Hugging Face |

No se han identificado en la información disponible otros adaptadores comparables para clasificación sectorial de noticias coreanas en seguridad alimentaria.

## Limitaciones y advertencias

- El 75,31% de precisión primaria pertenece a validación cruzada retrospectiva, no a una evaluación independiente del adaptador `human_annotation` completo publicado.
- El adaptador `human_annotation` es un ajuste separado sobre los 239 artículos; su precisión en datos no vistos no se ha medido.
- El checkpoint inicial se seleccionó históricamente tras evaluación con profesor; 83 artículos se solapan con esa evaluación previa y los pliegues comparten artículos de entrenamiento.
- La adaptación con etiquetas humanas no es una estimación causal del efecto de la supervisión humana: cambian también los datos y el objetivo de entrenamiento.
- El modelo es solo de etiquetas: los campos `event` y `boundary` están vacíos y no se debe esperar generación de texto libre.
- La confianza del modelo no es una probabilidad calibrada.
- El modo `human_annotation` empeora la precisión en administración pública (de 12/12 a 3/12) y reduce el recall de sectores implicados frente al modo `astra_teacher`.
- El conjunto de datos de entrenamiento no es público: se proporciona bajo petición y sujeto a derechos de las fuentes originales.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Requiere Apple Silicon y MLX; no hay endpoint alojado ni checkpoint fusionado en Transformers/PEFT.
- El ejemplo incluido (`example.json`) es una prueba sintética de carga, no un benchmark etiquetado; su salida no es una clasificación adjudicada correcta.
- La fiabilidad inter-anotador individual y la independencia a ciegas no se pueden reconstruir.
- La cohorte posterior de 400 artículos no tiene etiquetas de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/Wonseong/qwen3-4b-korean-food-security-industry
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Repositorio del adaptador (incluye `infer.py`, `example.json`, `example_output.json`, `requirements.txt` y documentación de entrenamiento): disponible en la misma página de Hugging Face del modelo.
