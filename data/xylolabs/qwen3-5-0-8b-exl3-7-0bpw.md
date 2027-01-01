# Xylolabs/Qwen3.5-0.8B-EXL3-7.0bpw

## Resumen

Qwen3.5-0.8B-EXL3-7.0bpw es una cuantización de precisión mixta (7,0 bits por peso de media) del modelo base Qwen/Qwen3.5-0.8B, publicada por Xylolabs. El modelo resultante ocupa 1,27 GB en disco y se distribuye en formato nativo de ExLlamaV3 (EXL3) con pesos en safetensors, pensado para ser servido con TabbyAPI u otros motores basados en ExLlamaV3.

El objetivo de la ficha es doble: reducir el peso en memoria del modelo original de 0,64 mil millones de parámetros para que quepa cómodamente en GPU de consumo, y preservar el comportamiento del modelo en BF16. Según los datos del autor, la cuantización mantiene un acuerdo top-1 medio del 97,93 % frente al modelo original, con una divergencia KL media de 0,00113 sobre ventanas de WikiText-2, chat y datos reservados.

Es relevante ahora porque el ecosistema Qwen3.5 ha incorporado capas de visión en algunos tamaños y este checkpoint aplica 6 bpw a las capas de visión elegibles, manteniendo 7,0 bpw en el resto. Para desarrolladores que quieran evaluar modelos pequeños multilingües y multimodales en local, es una alternativa de muy bajo coste de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalle exacto no disponible en la información proporcionada |
| Parametros totales | 635.287.104 (0,64 B) según metadatos del Hub |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 7,0 bpw de media; capas de visión elegibles a 6 bpw |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base Qwen/Qwen3.5-0.8B (revisión `2fc0636471`). La model card no describe la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni el proceso de entrenamiento del modelo original; únicamente declara que se trata de un transformer de la familia Qwen3.5 con 635 millones de parámetros de pesos completos y que incluye capas de visión.

El proceso de cuantización es la única innovación documentada: se aplica EXL3 con un objetivo de 7,0 bits por peso y se rebaja a 6 bpw en las capas de visión elegibles. El autor publica métricas de fidelidad frente a BF16 obtenidas con ExLlamaV3 1.7.5 sobre una NVIDIA H200, usando 80 ventanas de WikiText-2, 40 de chat y 40 reservadas. No se documentan datos de entrenamiento, RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Soporte de visión: la model card indica que existen capas de visión elegibles, por lo que el modelo base es multimodal.
- Razonamiento y código: capacidades heredadas de la familia Qwen3.5; no se detallan en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo de razonamiento (etiquetas think): no disponible; la model card no lo menciona.

## Casos de uso

- Asistente conversacional local en portátil o GPU de consumo: con 1,27 GB de pesos, cabe en GPUs con 4-6 GB de VRAM y permite conversaciones multi-turno sin depender de la nube.
- Prototipado de pipelines de visión-lenguaje: al conservar las capas de visión a 6 bpw, permite experimentar con descripción de imágenes y preguntas visuales en entornos con recursos limitados.
- Servidor de inferencia con TabbyAPI: el formato EXL3 es el nativo de ExLlamaV3, y el autor documenta el flujo de descarga y arranque con `hf download` y `./start.sh`.
- Evaluación de cuantizaciones en investigación: el autor publica métricas de KL y acuerdo top-1 frente a BF16, lo que permite usar este checkpoint como referencia reproducible para comparar técnicas de cuantización.
- Generación de texto en aplicaciones embebidas o edge: 0,64 B de parámetros y 7 bpw permiten desplegar en dispositivos con poca memoria y baja latencia.
- Base para fine-tuning o adaptadores ligeros en tareas específicas: el tamaño reducido reduce el coste de experimentación con LoRA/QLoRA, aunque la licencia y el formato deben verificarse antes de producción.

## Benchmarks y rendimiento

El autor publica únicamente métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano del fichero | 1,270730 GB |
| WikiText-2 KL | 0,000876923 |
| Chat KL | 0,001295286 |
| Held-out KL | 0,001218518 |
| Mean KL | 0,001130242 |
| Mean top-1 | 97,9272 % |
| Entorno de medida | ExLlamaV3 1.7.5, NVIDIA H200, 80 ventanas WikiText-2, 40 chat, 40 held-out |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,3 GB para los pesos; con caché KV y overhead de ejecución, el consumo realista ronda 2-4 GB según longitud de contexto.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de ExLlamaV3 (Ampere o superior). En el autor se usó una H200 para la evaluación; para uso cotidiano basta una RTX 3060 12 GB, RTX 4060 8 GB o RTX 4090.
- GPU de consumo: sí, cabe en la mayoría de GPUs consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: TabbyAPI (documentado por el autor, con ExLlamaV3). Otros motores como llama.cpp, Ollama o TGI no son compatibles directamente con el formato EXL3 según la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-EXL3-7.0bpw | 0,64 B (7,0 bpw) | No disponible | Mean top-1 97,93 % vs BF16 | Apache-2.0 | Hugging Face (EXL3, exllamav3) |
| Qwen/Qwen3.5-0.8B (base) | 0,64 B (BF16) | No disponible | Referencia BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-0.8B | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

No se dispone de información sobre otras cuantizaciones del mismo modelo base ni de modelos alternativos comparables en la información proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento en dominios sensibles; deben evaluarse antes de producción.
- Riesgo de alucinación: aunque la cuantización preserva el 97,93 % de acuerdo top-1 con BF16, el 2,07 % restante puede afectar a tareas sensibles; se recomienda validar en el dominio de uso.
- Exclusividad de formato: el checkpoint está en EXL3 y requiere ExLlamaV3 o TabbyAPI; no es directamente usable en llama.cpp, Ollama, TGI o transformers estándar.
- Longitud de contexto no documentada: no se puede planificar el despliegue de conversaciones largas sin verificarla en el modelo base.
- Las capas de visión usan 6 bpw en lugar de 7,0 bpw; la precisión efectiva en tareas visuales puede ser menor que en texto.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el NOTICE y el LICENSE del repositorio deben revisarse y respetarse.
- El autor atribuye copyright a Jiyong Youn (hletrd) y Xylolabs Inc. (2026); verificar la titularidad y los términos antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (revisión `2fc0636471`)
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
