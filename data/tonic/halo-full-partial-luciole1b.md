# Tonic/halo-full-partial-luciole1b

## Resumen

`Tonic/halo-full-partial-luciole1b` es un checkpoint parcial (en torno al 20 % de los bloques materializados) de una generación completa de pesos obtenida mediante escritura de pesos en el espacio de pesos (*weight-space*) sobre el modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`. Lo publica el usuario Tonic como parte de la colección EuskalQuant y de la competición Halo, con el objetivo de demostrar que la mejora de perplejidad aparece de forma temprana: con solo una quinta parte de los bloques regenerados ya se supera al ancestro.

El modelo mantiene la arquitectura del original: 24 capas con dimensión oculta 2048 y aproximadamente 1.319 millones de parámetros totales, en formato `safetensors` y compatible con `transformers`. El interés práctico no reside en una nueva arquitectura, sino en el método: dos adaptadores LoRA (un escritor de kernels CUDA, W, y un escritor de bits de pesos, F) entrenados con SFT sobre trayectorias generadas, que emiten los bits crudos de bloques de pesos a partir de coordenadas y estadísticas.

Es un artefacto experimental y de investigación más que un modelo listo para producción: la model card no documenta licencia, idiomas ni benchmarks estándar, y la única métrica publicada es una ratio de perplejidad de 0,847 frente al ancestro (1,4418) en el mismo arnés de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 24 capas x 2048 de dimensión oculta (herencia de Luciole-1B) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño de repo 2,6 GB; fichero de pesos 2,639 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`: un transformer denso de 24 capas y 2048 de dimensión oculta, con 1.319 millones de parámetros. No hay cambios de forma respecto al original; el checkpoint materializado ocupa exactamente el mismo tamaño de fichero de pesos (2,639 GB).

El entrenamiento no es un preentrenamiento clásico, sino un proceso de *weight-space writing* en dos fases. Primero se entrenaron dos adaptadores LoRA sobre el modelo base con SFT de Halo sobre trayectorias generadas: el adaptador W (kernel-writer) se entrena con pares (prompt, kernel de referencia + benchmark) para emitir kernels CUDA de primitivas GPU, y el adaptador F (weight-bit-writer) recibe coordenadas de bloque más estadísticas y emite los bits crudos de un bloque de pesos. El modo *stats-prompt* mantiene los bits bien formados, con una tasa de parseo cercana al 100 %. Después, los bloques emitidos se parsean y se materializan en un checkpoint completo. Este repositorio es el primer quinto de la generación F completa (los mismos shards que `Tonic/halo-full-luciole1b`), de ahí la denominación *partial*.

La innovación destacable es metodológica: demostrar que la mejora de perplejidad respecto al ancestro aparece con solo ~20 % de bloques materializados, lo que sugiere que la señal de calidad se concentra en una fracción pequeña de los pesos regenerados.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruct (etiqueta `conversational` en los metadatos del Hub).
- Generación de código y, específicamente, de kernels CUDA para primitivas GPU a través del adaptador W (kernel-writer), entrenado sobre pares prompt/kernel con benchmark.
- Emisión de bits crudos de bloques de pesos a partir de coordenadas y estadísticas (adaptador F), con tasa de parseo cercana al 100 % en modo *stats-prompt*.
- Materialización de checkpoints propios mediante el Space EuskalQuant.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo *thinking*: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en *weight-space writing*: reproducir y auditar el experimento de generación parcial de pesos, comparando la ratio de perplejidad de este checkpoint del 20 % con el checkpoint completo y con el ancestro usando el mismo arnés (`h2h_full-partial.json`).
- Materialización de variantes propias: cargar el adaptador escritor F con `peft` sobre el modelo base y generar nuevos bloques de pesos con el Space EuskalQuant para producir checkpoints alternativos.
- Evaluación de la aparición temprana de calidad: usar este checkpoint parcial como control para estudiar en qué fracción de bloques materializados se alcanza la meseta de perplejidad, dado que ya a ~20 % la ratio es 0,847 frente a 1,4418 del ancestro.
- Generación asistida de kernels CUDA: emplear el adaptador W para proponer kernels de primitivas GPU y validarlos frente a un conjunto de kernels reservado (*held-out*), integrándolo en un flujo de benchmarking.
- Docencia y divulgación técnica sobre LoRA y manipulación de pesos: el repositorio incluye código de generación, materialización y evaluación head-to-head (`daytona_multimodel.py`, `daytona_fullgen.py`, `daytona_materialize.py`, `daytona_eval_h2h.py`) que sirve como ejemplo reproducible.
- Prototipado de chat en local: al ser un modelo de 1,3 B en safetensors, puede cargarse con `AutoModelForCausalLM` y `device_map="auto"` para pruebas de generación de texto en una sola GPU, siempre que se acepte que es un artefacto experimental sin garantías de licencia ni de idioma.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Ratio de perplejidad vs ancestro | 0,847 | Mismo arnés y mismo conjunto de semillas, head-to-head frente al ancestro por familia; JSON en `Tonic/halo-demo-v1` |
| Perplejidad del ancestro (referencia) | 1,4418 | Mismo arnés |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica documentada es la ratio de perplejidad anterior, con ~20 % de bloques materializados.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 2,639 GB en safetensors; en fp16/bf16 se necesitan aproximadamente 2,6-3 GB de VRAM más el overhead de activaciones y caché KV. En cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente en fp16; para lotes grandes o contextos largos conviene una GPU de 8-16 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., device_map="auto")` es el método documentado. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tonic/halo-full-partial-luciole1b` (este) | 1,319 B | no disponible | Ratio de perplejidad 0,847 vs ancestro | no disponible | Hugging Face, safetensors |
| `OpenLLM-France/Luciole-1B-Instruct-1.1` (ancestro) | ~1,3 B (24x2048) | no disponible | Perplejidad de referencia 1,4418 | no disponible en esta ficha | Hugging Face |
| `Tonic/halo-full-luciole1b` (generación completa) | ~1,3 B (misma forma) | no disponible | No disponible en esta ficha | no disponible | Hugging Face, safetensors |

Los tres comparten la misma arquitectura y tamaño de fichero de pesos (2,639 GB). La diferencia entre ellos es el grado de materialización de bloques de pesos: parcial (~20 %) en este repositorio, completa en `Tonic/halo-full-luciole1b`, y original en el ancestro. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en el Hub ni en la model card, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- Idiomas no disponibles: no se documenta qué idiomas soporta; no debe asumirse multilingüismo aunque el modelo base tenga origen francés.
- Artefacto experimental de competición: es un checkpoint parcial del 20 % de bloques, pensado para demostrar una hipótesis de investigación, no para uso en producción.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares; la única métrica es una ratio de perplejidad en un arnés propio.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 1,3 B, cabe esperar tasas de alucinación no despreciables en tareas de conocimiento.
- Longitud de contexto no documentada: no se puede planificar su uso en escenarios de contexto largo sin verificarla empíricamente.
- Dependencia de adaptadores LoRA: reproducir la generación de bloques requiere cargar los adaptadores W y F con `peft` sobre el modelo base, y el modo *stats-prompt* es necesario para mantener una tasa de parseo alta.
- Sesgos conocidos: no documentados; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento, no caracterizados aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-full-partial-luciole1b
- Dataset de evaluación: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Código de la competición: https://github.com/Josephrp/halo-1/tree/submission
- Explicación detallada: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Colección EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Checkpoint completo de referencia: https://huggingface.co/Tonic/halo-full-luciole1b
- Modelo ancestro: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
