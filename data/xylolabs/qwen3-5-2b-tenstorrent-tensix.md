# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix es una cuantización del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs, optimizada para su ejecución en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que aplica cuantización de bloque en coma flotante (block-floating-point, BFP4) sobre las capas DeltaNet, de atención y MLP, manteniendo el resto de componentes en bf16 o float32.

El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5 del equipo Qwen, orientada a agentes multimodales nativos, con pipeline image-text-to-text y capacidad de razonamiento con etiquetas think. Esta versión cuantizada reduce el tamaño del repositorio a 4,6 GB (1,790 GB empaquetados en la carpeta `bfp4/`) y presenta una divergencia media de KL de 0,0577 respecto a la referencia en BF16.

Su relevancia radica en que permite desplegar un modelo multimodal de 2B parámetros en hardware Tenstorrent, una alternativa a las GPU convencionales, manteniendo una licencia Apache 2.0 heredada del modelo base. Está pensado para desarrolladores que trabajan con el stack tt-metal/ttnn y necesitan un modelo pequeño, cuantizado y verificable en NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con capas DeltaNet; pesos cuantizados en formato BFP4 para Tensix |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en DeltaNet, atención y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer multimodal de la familia Qwen3.5, orientado a agentes multimodales nativos, según la cita del equipo Qwen incluida en la model card. La model card menciona capas DeltaNet, atención y MLP como los componentes sobre los que se aplica la cuantización bfloat4_b. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación es el pipeline de cuantización de bloque en coma flotante (BFP4) desarrollado por Xylolabs (tensix-bfp-gptq v0.1.0), que genera pesos empaquetados para las NPU Tensix de Tenstorrent. La model card reporta una divergencia media de KL de 0,0577 frente a BF16 y proporciona herramientas de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) para validar los pesos en el dispositivo Tensix.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo thinking mediante etiquetas think (desactivable con `enable_thinking=False`).
- Procesamiento multimodal image-text-to-text, según el pipeline declarado y la clase `AutoModelForImageTextToText`.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingües limitadas a inglés y coreano según los metadatos.
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante el stack tt-metal/ttnn.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Despliegue en NPU Tenstorrent: ejecutar un modelo multimodal de 2B en aceleradores Wormhole o Blackhole usando los scripts de empaquetado y verificación incluidos, útil para entornos que no disponen de GPU.
- Prototipado de asistentes conversacionales: el modelo soporta plantilla de chat y conversaciones multi-turno, adecuado para demos de atención al cliente en inglés o coreano.
- Tareas image-text-to-text: al declararse pipeline multimodal, puede emplearse para descripción de imágenes o preguntas sobre contenido visual en prototipos.
- Evaluación de cuantización BFP4: sirve como referencia para medir la degradación (KL 0,0577 frente a BF16) al cuantizar modelos pequeños en Tensix.
- Investigación en hardware alternativo: permite comparar el rendimiento de un modelo 2B en NPU Tenstorrent frente a despliegues en GPU.
- Razonamiento con modo thinking: útil para tareas que se benefician de cadenas de razonamiento, activando las etiquetas think en la generación.
- Validación de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la integridad de los pesos antes de desplegar.

## Benchmarks y rendimiento

La model card únicamente reporta la divergencia de cuantización respecto a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 1,790 GB |
| Divergencia media KL a BF16 | 0,0577 |
| Formatos cuantizados | DeltaNet, atención y MLP en bfloat4_b; resto bf16/float32 |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.
- VRAM estimada para inferencia en GPU: no disponible; el repositorio ocupa 4,6 GB y la carpeta empaquetada 1,790 GB.
- GPU recomendadas: no especificadas; la carga con `transformers` usa `device_map="auto"` y `dtype=torch.bfloat16`.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: `transformers` (AutoModelForImageTextToText) para carga de referencia; scripts `pack_tensix.py` y `verify_grid.py` para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | no disponible | Apache 2.0 | Hugging Face, orientado a Tensix |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | 2B | no disponible | Apache 2.0 | no disponible en la información |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: la divergencia KL de 0,0577 frente a BF16 implica una degradación respecto al modelo base que puede afectar a tareas sensibles a la precisión.
- Idiomas limitados a inglés y coreano según los metadatos; no se garantiza un buen rendimiento en castellano.
- Longitud de contexto no documentada; no se puede planificar su uso en escenarios de contexto largo sin verificación previa.
- Diseñado específicamente para hardware Tensix; su uso en GPU requiere la carga estándar con transformers y no aprovecha las optimizaciones de empaquetado.
- Riesgo de alucinación inherente a modelos de 2B parámetros, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` con los cambios realizados y respetarse las licencias del código (`CODE_LICENSE`).
- El repositorio es reciente (creado en noviembre de 2026) y con pocas descargas (100), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/LICENSE
