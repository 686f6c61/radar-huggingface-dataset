# Xylolabs/Qwen3.5-4B-Base-EXL3-4.0bpw

## Resumen

Xylolabs/Qwen3.5-4B-Base-EXL3-4.0bpw es una cuantización de 4 bits por peso (4.0 bpw) del modelo Qwen/Qwen3.5-4B-Base, generada con el formato EXL3 de ExLlamaV3 y publicada por Xylolabs. El objetivo es reducir el peso en disco de un modelo de 4B a unos 4.013 GB manteniendo una divergencia KL media de 0.018997 frente a la versión BF16 y una tasa de coincidencia top-1 media del 93.2764 %.

La relevancia práctica de esta ficha es directa: permite ejecutar un modelo de la familia Qwen 3.5 de 4B en GPUs de consumo o en servidores modestos con TabbyAPI (ExLlamaV3) sin recurrir a cuantizaciones de menor precisión. Los pesos se publican como `safetensors` con library_name `exllamav3` y licencia Apache-2.0, igual que el modelo base.

Las capas de visión, según la model card, se cuantizan a 6 bpw en lugar de 4.0 bpw, un detalle técnico que afecta al tamaño efectivo del checkpoint y que conviene tener en cuenta al planificar memoria. La model card no detalla tokenizador, idiomas ni resultado de benchmarks de calidad de tarea, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers derivada de Qwen/Qwen3.5-4B-Base (detalle de la arquitectura base no disponible en la ficha) |
| Parametros totales | 2.006.412.288 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4.0 bpw; capas de visión a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El checkpoint no se entrena desde cero: es una cuantización de Qwen/Qwen3.5-4B-Base, identificado por el commit `1001bb4d826a52d1f399e183466143f4da7b741b`. La cuantización emplea el formato EXL3 de ExLlamaV3 con una media de 4.0 bits por peso, salvo en las capas de visión "elegibles", que se mantienen a 6 bpw para limitar la pérdida de precisión en esa parte del modelo.

Xylolabs documenta la evaluación de fidelidad con ExLlamaV3 1.7.5 sobre NVIDIA H200 y ventanas de 80 muestras de WikiText-2, 40 de chat y 40 held-out, comparando frente a BF16. Los resultados de divergencia KL son 0.015816491 en WikiText-2, 0.021723264 en chat y 0.019451601 en held-out, con una media de 0.018997119 y una coincidencia top-1 media del 93.2764 %. No hay información sobre composición del dataset de entrenamiento, RLHF/DPO ni innovaciones de decodificación en la información proporcionada.

## Capacidades

- Generación de texto en modo conversacional, según el pipeline `text-generation`.
- Razonamiento y matemáticas: capacidad heredada del modelo base Qwen3.5-4B-Base, no detallada en la ficha.
- Generación de código: no documentada específicamente en la ficha.
- Visión: la model card menciona capas de visión, cuantizadas a 6 bpw; no se detalla el alcance multimodal.
- Tool calling / function calling: no disponible en la ficha.
- Soporte de agentes y razonamiento multi-paso: no disponible en la ficha.
- Capacidades multilingües: no disponibles; el campo de idiomas del Hub está vacío.
- Modo thinking: no disponible en la ficha.

## Casos de uso

- Servicio de chat local con TabbyAPI: el checkpoint está pensado para descargarse en el directorio `models` de TabbyAPI y arrancarse con `./start.sh --model-name Qwen3.5-4B-Base-EXL3-4.0bpw`. Su tamaño de 4.013 GB permite una carga rápida y una ventana de memoria pequeña en GPUs de consumo.
- Inferencia en GPU de consumo con 6-8 GB de VRAM: al mantenerse en EXL3 4.0 bpw, es viable en tarjetas como RTX 3060 de 8 GB o superiores, dejando espacio para contexto y caché KV.
- Evaluación de calidad del cuantizado en pipelines propios: la model card publica KL frente a BF16 por dominio (WikiText-2, chat, held-out), lo que permite reutilizar ese marco para verificar calidad en nuevos casos antes de desplegar.
- Prototipado de aplicaciones conversacionales: el pipeline `text-generation` y la etiqueta conversacional permiten desplegar un asistente multi-turno con latencia baja en infraestructura pequeña.
- Benchmarking comparativo de cuantizaciones ExLlamaV3: el fichero `accuracy-by-size.csv` y `BENCHMARKS.md` permiten comparar 4.0 bpw frente a otras precisiones del mismo modelo base.
- Modelo auxiliar para tareas de visión: si se confirma soporte multimodal (las capas de visión van a 6 bpw), puede usarse en clasificación o descripción de imágenes en entornos con poca memoria; conviene verificar la capacidad real en la model card del base.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad frente a BF16 con ExLlamaV3 1.7.5 en NVIDIA H200:

| Métrica | Valor |
|---|---:|
| Facebook WikiText-2 KL | 0.015816491 |
| Chat KL | 0.021723264 |
| Held-out KL | 0.019451601 |
| Mean KL | 0.018997119 |
| Mean top-1 | 93.2764 % |
| Tamaño del fichero | 4.013066 GB (`model.safetensors`) |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 4.013 GB en EXL3 4.0 bpw; añadiendo caché KV y overhead de ExLlamaV3, el consumo mínimo estimado ronda 5-6 GB en contexto corto y escala con la longitud de contexto (no disponible).
- GPU recomendadas: NVIDIA H200 es la usada en la evaluación; en producción, cualquier GPU Ampere/Ada/Hopper compatible con ExLlamaV3.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 8 GB, RTX 4060 Ti 8/16 GB y superiores; con cuantización EXL3 no se requiere hardware de centro de datos.
- Opciones de despliegue: TabbyAPI (recomendada por el autor, vía ExLlamaV3). No se informa de soporte en vLLM, llama.cpp u Ollama, y el formato EXL3 no es GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de otros cuantizados del mismo modelo base ni de modelos comparables en la información proporcionada. El propio autor publica `accuracy-by-size.csv` y `BENCHMARKS.md` para comparar entre precisiones de la misma serie.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-EXL3-4.0bpw | 2.006.412.288 | no disponible | Apache-2.0 | safetensors EXL3 4.0 bpw | KL media 0.018997, top-1 93.28 % |
| Qwen/Qwen3.5-4B-Base | 4B nominales | no disponible | Apache-2.0 | safetensors BF16 | Referencia de precisión completa |
| Otras cuantizaciones EXL3 | — | — | — | safetensors EXL3 | Datos comparativos en `accuracy-by-size.csv` |

## Limitaciones y advertencias

- Modelo cuantizado: la calidad infiere pérdida respecto a BF16; la model card reporta KL media 0.018997, pero no benchmarks de tarea.
- Metadatos incompletos: no se especifican idiomas, longitud de contexto, soporte multimodal ni tool calling; comprobar la model card del base antes de usarlo en producción.
- Etiquetas `exl3` específicas de ExLlamaV3: no es portable a otros runtimes como llama.cpp o vLLM sin reconversión.
- Capas de visión a 6 bpw: aumenta ligeramente el peso efectivo y es un detalle a considerar al estimar VRAM.
- Licencia Apache-2.0 heredada del base; se recomienda revisar `NOTICE` para atribuciones (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- Riesgo de alucinación: no hay evaluación de alucinación en la información disponible; aplicar las salvaguardas habituales en aplicaciones críticas.
- Popularidad mínima: 0 descargas y 0 likes en el momento de la consulta, lo que no implica un fallo del modelo pero reduce la validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precisión por tamaño (mencionado en la model card): `accuracy-by-size.csv`
- Detalles de benchmark (mencionado en la model card): `BENCHMARKS.md`
