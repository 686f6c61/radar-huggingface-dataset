# zeekay/zen1

## Resumen

Zen 1 es un modelo de lenguaje de 7.000 millones de parámetros con arquitectura transformer densa GQA, desarrollado por Hanzo AI, Inc. (San Francisco) en colaboración con Zoo Labs Foundation. El modelo se presenta como la primera generación de una familia de modelos abiertos, liberado bajo licencia Apache 2.0 y entrenado para tareas de generación de texto y conversación.

Esta versión concreta publicada por zeekay en Hugging Face es una cuantización de 4 bits en formato MLX, derivada de un checkpoint original en BF16 de 16 bits y optimizada para ejecutarse en Apple Silicon. Con una ventana de contexto de 32.768 tokens y un peso en disco de 5,85 GB repartido en cuatro archivos safetensors, el modelo está pensado para despliegue local en hardware Apple con memoria unificada moderada.

Su relevancia radica en que ofrece pesos abiertos con licencia permisiva y soporte multilingüe, aunque la información disponible es escasa en cuanto a datos de entrenamiento, benchmarks y evaluación empírica, lo que limita una valoración rigurosa de su calidad frente aalternativas consolidadas de la misma categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa con GQA (arquitectura Zen 1 Dense GQA) |
| Parametros totales | 7B densos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (group_size=64); checkpoint original en BF16 16-bit |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 5,85 GB totales) |
| Capas / tamano oculto | 28 capas / 3.584 de dimension oculta |
| Libreria de referencia | MLX (Apple) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa con atención por consulta agrupada (GQA), organizada en 28 capas con dimensión oculta de 3.584. La versión distribuida está cuantizada con el esquema MLX affine de 4 bits y tamaño de grupo 64, lo que reduce el peso a 5,85 GB en cuatro archivos safetensors. El checkpoint original del que deriva está almacenado en BF16 de 16 bits.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas específicas más allá de la cuantización MLX. La ausencia de documentación detallada sobre el proceso de entrenamiento es una limitación relevante para evaluar el modelo.

## Capacidades

- Generación de texto en inglés, chino y otros idiomas dentro del conjunto multilingüe declarado.
- Conversación multi-turno y generación conversacional, según la clasificación del pipeline.
- Procesamiento de contextos largos de hasta 32.768 tokens.
- Ejecución local en Apple Silicon mediante MLX y mlx-lm.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Generación de texto en local para prototipado en Macs con Apple Silicon: la cuantización MLX 4-bit reduce el peso a 5,85 GB, lo que permite pruebas rápidas sin GPU dedicada mediante `mlx_lm.generate`.
- Asistentes conversacionales en inglés y chino: el modelo soporta conversación multi-turno y multilingüe dentro de su ventana de 32.768 tokens, adecuado para bots de soporte en entornos con memoria unificada.
- Resumen y extracción de información sobre documentos largos: los 32.768 tokens de contexto permiten procesar artículos, contratos o informes de extensión media en una sola pasada.
- Desarrollo de prototipos de investigación sobre cuantización MLX: el modelo sirve como referencia para comparar precisión y rendimiento entre cuantizaciones 4-bit y el checkpoint BF16 original.
- Aplicaciones educativas y de experimentación en hardware Apple: al no requerir GPU NVIDIA ni infraestructura en la nube, es útil en laboratorios con Macs.
- Despliegue con `hanzo-engine serve`: la model card documenta un servidor local que expone el modelo para consumo vía API en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el peso cuantizado ocupa 5,85 GB en disco; en ejecución con MLX la memoria unificada necesaria es ligeramente superior, estimada en torno a 7-8 GB con overhead de contexto, aunque no se dispone de medición oficial.
- GPU recomendadas: el modelo está optimizado para Apple Silicon (familias M1/M2/M3/M4) por su formato MLX; para CUDA exigiría reconvertir los pesos a otro formato, no documentado.
- Cabe en hardware de consumo: sí, en Macs con memoria unificada de 16 GB o superior, y potencialmente en 8 GB con contexto reducido (no verificado).
- Opciones de despliegue: `mlx-lm` y `hanzo-engine serve` son las documentadas. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en su formato actual MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento |
|---|---|---|---|---|---|
| Zen 1 (MLX 4-bit) | 7B densos | 32.768 | Apache 2.0 | safetensors MLX | No disponible |
| Qwen2-7B (referencia) | 7B densos | 32.768 (según variante) | Apache 2.0 | safetensors, GGUF, MLX | No disponible en esta ficha |
| Mistral-7B | 7B densos | 32.768 | Apache 2.0 | safetensors, GGUF, MLX | No disponible en esta ficha |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay benchmarks de Zen 1 publicados. Se incluyen Qwen2-7B y Mistral-7B como alternativas de referencia de tamaño equivalente y licencia permisiva, sin datos cuantitativos comparados en la información disponible.

## Limitaciones y advertencias

- Ausencia de benchmarks y de documentación del entrenamiento: no es posible verificar la calidad del modelo frente a alternativas de 7B.
- Contexto limitado a 32.768 tokens, por debajo de modelos recientes con ventanas mayores.
- Soporte idiomático declarado solo para inglés, chino y multilingüe genérico; no hay evaluación específica para español.
- Riesgo de alucinación no evaluado en la información disponible; al no haber medidas publicadas, se debe asumir el comportamiento típico de un modelo de 7B sin alineamiento documentado.
- Formato MLX restringe el despliegue a Apple Silicon; no se documenta exportación a GGUF o conversión a otros frameworks.
- Pese a la licencia Apache 2.0 permisiva para uso comercial, conviene revisar el archivo NOTICE y las atribuciones de terceros indicadas en la model card.
- Sin datos sobre sesgos, filtros de seguridad ni alineamiento instruct, lo que debe considerarse antes de llevar el modelo a producción.
- Repositorio recién creado con 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen1
- GitHub/Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Licencia Apache 2.0 (según model card): https://huggingface.co/zenlm/zen1/raw/main/LICENSE (referencia citada; el repositorio zeekay/zen1 correspondiente no se ha verificado)
- NOTICE: https://huggingface.co/zenlm/zen1/raw/main/NOTICE (referencia citada; el repositorio zeekay/zen1 correspondiente no se ha verificado)
