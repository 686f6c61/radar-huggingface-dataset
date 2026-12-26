# OhRats/Qwen3.5-4B-Water

## Resumen

OhRats/Qwen3.5-4B-Water es un conjunto de cuantizaciones del modelo base Qwen/Qwen3.5-4B publicadas por OhRats bajo el formato y la librería propietaria Water, orientada a la ejecución de modelos en GPUs NVIDIA. El repositorio no contiene un modelo nuevo: ofrece cuatro variantes empaquetadas (`4.0b`, `5.0b`, `6.0b` y `8.0b`) del mismo checkpoint de Qwen, con distintos equilibrios entre tamaño en disco y fidelidad respecto al modelo original.

La relevancia de estas publicaciones radica en la medición explícita de la degradación introducida por la cuantización: el autor reporta una tasa de coincidencia Top-1 en el siguiente token y una divergencia KL frente al modelo sin cuantizar, además del tamaño resultante de cada pack. Con ello, el desarrollador puede elegir cuánta fidelidad necesita para su caso de uso antes de descargar y desplegar.

Su alcance práctico está limitado por la disponibilidad de la herramienta Water, los datos de la model card y la ausencia de resultados de benchmarks estándar orientados a tareas (MMLU, GSM8K, HumanEval). El tamaño total del repositorio, 26,5 GB, agrupa las cuatro variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada del modelo base Qwen/Qwen3.5-4B; la model card no detalla la arquitectura |
| Parámetros totales | 4B (según la denominación del modelo base Qwen/Qwen3.5-4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Cuatro packs Water: `4.0b` (2,80 GiB), `5.0b` (3,23 GiB), `6.0b` (3,66 GiB) y `8.0b` (5,3 GiB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Packs Water, consumidos por la herramienta Water; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint base es Qwen/Qwen3.5-4B, un modelo de aproximadamente 4B de parámetros. La destinataria de esta publicación no es una arquitectura nueva, sino la conversión del modelo original a packs cuantizados del formato Water, que la model card describe mediante el tag `trellis2d` y la etiqueta `quantization`.

Las variantes `4.0b`, `5.0b` y `6.0b` empaquetan también los embeddings de tokens y la cabeza de salida, y emplean retroalimentación de error procedente de las propias activaciones del modelo. La model card no documenta el algoritmo de entrenamiento del modelo base, los datos de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO; toda esa información debe consultarse en el repositorio de Qwen/Qwen3.5-4B. La variante `8.0b` se evalúa sobre un conjunto distinto al del resto (4.088 tokens frente a 2.046), lo que conviene tener en cuenta al comparar sus cifras.

## Capacidades

- Ejecución de inferencia de un modelo de lenguaje de 4B en GPUs NVIDIA a través de la herramienta Water.
- Generación de siguiente token con fidelidad configurable: desde el 90,9% de coincidencia Top-1 con el pack `4.0b` hasta el 98,0% con el pack `8.0b`.
- Selección de la variante según el presupuesto de memoria y el nivel de degradación tolerado (KL de 0,038 en `4.0b` frente a 0,002 en `8.0b`).
- Las capacidades específicas de tarea (razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües) dependen íntegramente del modelo base Qwen/Qwen3.5-4B y no se detallan en esta model card; no disponible en esta publicación.

## Casos de uso

- Despliegue en entornos con restricciones de memoria: el pack `4.0b` ocupa 2,80 GiB y `6.0b` 3,66 GiB, lo que permite ejecutar un modelo de 4B en GPUs de consumo o de gama media en lugar de requerir pesos sin cuantizar.
- Prototipado rápido de aplicaciones sobre Qwen3.5-4B: la instalación mediante `water` y el arranque con `water start qwen3.5-4b:4.0b` permiten poner en marcha el servicio sin construir pipelines de cuantización propios.
- Selección informada de calidad: las métricas de Top-1 y KL permiten decidir entre `5.0b` y `6.0b` según la tolerancia a la divergencia respecto al modelo original.
- Servicios de inferencia en producción: la opción `8.0b` (5,3 GiB, 98,0% de coincidencia Top-1, KL 0,002) se aproxima al modelo original cuando la fidelidad pesa más que el ahorro de memoria.
- Investigación sobre cuantización: los pares de métricas Top-1/KL y tamaños por pack sirven para comparar técnicas de cuantización frente a otras alternativas como GGUF o AWQ.
- Evaluación de la propio herramienta Water: el repositorio actúa como caso de referencia de la herramienta, que el autor recomienda actualizar con `water update` en instalaciones anteriores al 26 de diciembre de 2026.

## Benchmarks y rendimiento

Métricas de fidelidad respecto al modelo sin cuantizar, publicadas por el autor:

| Pack | Tamaño | Top-1 | KL | Tokens de evaluación |
|---|---:|---:|---:|---:|
| `4.0b` | 2,80 GiB | 90,9% | 0,038 | 2.046 (WikiText-2) |
| `5.0b` | 3,23 GiB | 93,6% | 0,018 | 2.046 (WikiText-2) |
| `6.0b` | 3,66 GiB | 96,3% | 0,006 | 2.046 (WikiText-2) |
| `8.0b` | 5,3 GiB | 98,0% | 0,002 | 4.088 |

Definiciones aportadas: Top-1 es la frecuencia con la que el pack y el modelo original predicen el mismo siguiente token; KL es la distancia entre sus distribuciones de predicción (menor es mejor). No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos el tamaño del pack más las estructuras de ejecución; 2,80 GiB para `4.0b`, 3,23 GiB para `5.0b`, 3,66 GiB para `6.0b` y 5,3 GiB para `8.0b`. No se detalla el consumo adicional de contexto y caché.
- GPU recomendadas: NVIDIA, según la model card ("Water runs these packs on NVIDIA GPUs"); no se especifican modelos concretos.
- GPU de consumo: los cuatro packs caben en GPUs de consumo con 8 GB o más de VRAM, siempre que la herramienta Water las soporte; no disponible el detalle de compatibilidad por GPU.
- Opciones de despliegue: exclusivamente Water (`water start qwen3.5-4b:4.0b`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| OhRats/Qwen3.5-4B-Water | 4B (base) | no disponible | Top-1 90,9–98,0%; KL 0,002–0,038 | no disponible | Disponible en HF |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo original sin cuantizar | no disponible | Disponible en HF |
| Otras cuantizaciones de Qwen3.5-4B (GGUF, AWQ, etc.) | 4B | no disponible | no disponible | no disponible | No verificadas en la información disponible |

La comparativa se limita al modelo base y a categorías generales de cuantización, ya que la información proporcionada no incluye datos de otros modelos cuantizados del mismo checkpoint.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso el pack `8.0b` no reproduce exactamente al modelo original (98,0% de coincidencia Top-1) y el `4.0b` diverge en uno de cada diez tokens aproximadamente.
- El pack `8.0b` se evaluó con 4.088 tokens frente a los 2.046 del resto, por lo que las cifras no son estrictamente comparables entre sí.
- No se declara licencia en el repositorio, ni del pack ni del modelo base; el uso comercial queda sin definir en esta fuente.
- Los idiomas y la longitud de contexto no están documentados; las limitaciones típicas de Qwen3.5-4B en contextos largos o en idiomas no cubiertos deben consultarse en su model card.
- La ejecución depende de la herramienta Water y de GPUs NVIDIA; no hay formato alternativo (safetensors, GGUF) ni garantía de portabilidad a otras plataformas.
- La herramienta requiere `water update` en instalaciones anteriores al 26 de diciembre de 2026, según indica el autor.
- El repositorio tiene 26,5 GB, correspondientes al conjunto de los cuatro packs, no a uno solo; la descarga debe seleccionarse por variante.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; dependen del modelo base Qwen3.5-4B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OhRats/Qwen3.5-4B-Water
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Herramienta Water (GitHub): https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
