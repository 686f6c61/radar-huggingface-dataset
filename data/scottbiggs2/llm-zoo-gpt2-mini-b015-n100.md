# ScottBiggs2/llm-zoo-gpt2-mini-b015-n100

## Resumen

`llm-zoo-gpt2-mini-b015-n100` es un artefacto de investigación publicado por ScottBiggs2 (con la coautoría de Bedionita Soro, Saumya Gupta, Bruno Andreis y Sung Ju Hwang) que consiste en un zoo de 100 modelos GPT-2 pequeños, cada uno con 51.475.968 parámetros. Todos los miembros parten de un tronco común compartido (entrenado durante 6676 pasos de optimizador con semilla 1234) y después se ramifican entrenando un 15 % adicional de pasos sobre mezclas distintas de cinco corpus públicos: web, código, matemáticas, libros y multilingüe. El objetivo no es ofrecer un modelo de propósito general, sino estudiar la estructura del espacio de pesos a través de una población de modelos que comparten inicialización y difieren únicamente en los datos de preentrenamiento.

El modelo acompaña al artículo "A Night at the LLM Zoo: Data Conditioned Flow Matching for Generating Pretrained LLM Weights" (arXiv:2611.07103), que propone el flow matching condicionado por datos como técnica para generar pesos de LLM preentrenados. Cada miembro del zoo es un punto del 5-simplex de mezclas sobre los cinco dominios, con 20 anclas en mezclas repetidas y 80 singletons en mezclas distintas.

Es relevante ahora porque proporciona un banco de pruebas controlado y reproducible para investigar cómo la composición de los datos de entrenamiento se refleja en la geometría del espacio de pesos, un problema abierto en interpretabilidad y en la generación de pesos. No obstante, conviene subrayar que se trata de artefactos de investigación: el entrenamiento se hizo desde cero con un presupuesto de tokens fijo (20 tokens por parámetro) sobre corpus pequeños, por lo que la calidad de texto es débil y no hay ajuste por instrucciones ni por seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (8 capas, hidden size 512, 8 cabezas) |
| Parámetros totales | 51.475.968 por miembro (100 miembros) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario GPT-2 BPE de 50257; el contexto máximo no se especifica en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible; el corpus multilingüe usa `fineweb-2` en split `fra_Latn` (francés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por miembro); `lm_head` atado al embedding de entrada |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con 8 capas, dimensión oculta 512 y 8 cabezas de atención, con `lm_head` atado al embedding de entrada y vocabulario BPE de GPT-2 (50257 tokens). El dropout es 0.0, igual que en entrenamiento. Los pesos se publican en float32 y se convirtieron desde los vectores planos originales sin modificación, con verificación bit-exacta para cada miembro.

El entrenamiento se estructura en dos fases: un tronco compartido de 6676 pasos de optimizador (semilla 1234) y una rama por miembro en la que cada uno entrena una fracción beta = 0,15 de 7854 pasos adicionales sobre su propia mezcla. El presupuesto es de 20 tokens por parámetro. Las mezclas `pi` ponderan cinco corpus públicos: `HuggingFaceFW/fineweb-edu` (sample-10BT, split train) para web, `codeparrot/codeparrot-clean` (train) para código, `open-web-math/open-web-math` (train) para matemáticas, `manu/project_gutenberg` (split en) para libros y `HuggingFaceFW/fineweb-2` (fra_Latn, train) para multilingüe. El repositorio incluye `members.json` con los pesos de mezcla, el tipo (ancla o singleton), el `mixture_id` y la rama de cada miembro, además de `provenance/` con metadatos y el manifiesto SHA-256 de los pesos originales. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el presupuesto de entrenamiento y el tamaño del modelo.
- Modelado de lenguaje sobre los cinco dominios de entrenamiento (web, código, matemáticas, libros, multilingüe), con calidad desigual según la mezcla de cada miembro.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente las que se derivan del split `fra_Latn` de `fineweb-2`; no hay evaluación multilingüe publicada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Uso como material de investigación para estudiar el espacio de pesos y la relación entre mezcla de datos y pesos resultantes.

## Casos de uso

- Investigación en geometría del espacio de pesos: el zoo permite analizar cómo varían los pesos entre miembros que solo difieren en la mezcla de datos, usando los 100 checkpoints y `members.json` como etiquetas de condicionamiento.
- Validación de métodos de generación de pesos: sirve como banco de pruebas para flow matching condicionado por datos u otras técnicas que sinteticen pesos de LLM, comparando contra los miembros reales del zoo.
- Estudios de ablación de mezcla de datos: los 20 anclas con mezclas repetidas permiten medir la varianza entre ejecuciones con la misma mezcla y separarla del efecto de la mezcla en sí.
- Reproducibilidad de experimentos: el tronco compartido, las semillas documentadas y el manifiesto SHA-256 permiten replicar el pipeline de ramificación con beta = 0,15 y 20 tokens por parámetro.
- Docencia y divulgación: modelos pequeños (51,5 M de parámetros) que caben en cualquier GPU consumer y permiten ilustrar el efecto de la composición del corpus en un modelo entrenado desde cero.
- Análisis de sesgo inducido por dominio: al disponer de mezclas controladas sobre web, código, matemáticas, libros y multilingüe, se puede estudiar cómo cada dominio afecta a las salidas en tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,5 M de parámetros en float32, el checkpoint ocupa aproximadamente 206 MB; en float16, unos 103 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: `transformers` (carga estándar con `GPT2LMHeadModel`), y por compatibilidad de arquitectura GPT-2 también es viable convertirlo a GGUF para llama.cpp u Ollama, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles; por el tamaño, la latencia será muy baja en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|
| llm-zoo-gpt2-mini-b015-n100 (este) | 51,5 M por miembro | no disponible | Apache-2.0 | Artefacto de investigación sobre espacio de pesos |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Modelo de propósito general |
| GPT-2 mini / distilgpt2 | ~82 M | 1024 | Apache-2.0 | Modelo destilado de propósito general |
| Modelos del zoo (otros tamaños) | no disponible | no disponible | Apache-2.0 | Variantes del mismo estudio |

La comparación con GPT-2 small o distilgpt2 es solo orientativa por tamaño y arquitectura: este zoo no está pensado para uso general y su calidad de texto es inferior por el presupuesto de entrenamiento reducido y la ausencia de ajuste.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que la calidad de texto es débil y que no hay ajuste por instrucciones ni por seguridad.
- Riesgo de alucinación elevado: al ser un modelo pequeño entrenado con 20 tokens por parámetro sobre corpus limitados, la generación será incoherente con frecuencia.
- Sesgos conocidos: no documentados, pero los corpus de origen (web, código, libros, multilingüe) introducen sesgos propios que no se han mitigado.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingüe se limita al francés del split `fra_Latn` y no hay evaluación publicada.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datasets de entrenamiento conservan sus propias licencias y condiciones, que deben revisarse antes de reutilizar los datos.
- Uso en producción: no recomendado para aplicaciones reales; su valor es exclusivamente científico y reproducible.
- El repositorio ocupa 20,8 GB porque contiene los 100 miembros más el tronco; la descarga completa no es necesaria si solo se usa un miembro.

## Enlaces

- Hugging Face: https://huggingface.co/ScottBiggs2/llm-zoo-gpt2-mini-b015-n100
- Paper: https://arxiv.org/abs/2611.07103
- Código: https://github.com/ScottBiggs2/A-Night-at-the-LLM-Zoo
- Colección GPT-2 Zoo: https://huggingface.co/collections/ScottBiggs2/gpt-2-zoo-6add2361acc7c9c710b8dbb6
- Dataset web: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset código: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset matemáticas: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset libros: https://huggingface.co/datasets/manu/project_gutenberg
- Dataset multilingüe: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
