# TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4bpw-hb8

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4bpw-hb8 es una cuantización en formato ExLlamaV3 (EXL3) del modelo denso de 27B parámetros DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, publicada por TeamUNLa (Comunidad de Sistemas de la Universidad Nacional de Lanús). El objetivo de esta variante es hacer viable la ejecución local del modelo base en GPUs de consumo, reduciendo el peso a unos 15,7 GB mediante una asignación no uniforme de bits por tensor.

El modelo base es un finetune de la familia Qwen 3.8 (arquitectura Qwen 3.5 híbrida, con capas de atención completa y de atención lineal), ajustado en múltiples etapas con técnicas que el autor denomina "Cold Fusion" y "GAIN Training", y con un proceso de "abliteración" (heretic) orientado a eliminar los rechazos del modelo. La variante aquí descrita no modifica los pesos más allá de la cuantización: es una conversión de formato, no un nuevo entrenamiento.

Es relevante para quienes quieren desplegar un modelo conversacional de gran tamaño con capacidades multimodales (image-text-to-text) en hardware doméstico, aceptando las limitaciones y los riesgos asociados a un modelo "uncensored" sin garantías de alineamiento. El repositorio acumula 331 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5/3.8, con mezcla de capas de atención completa y atención lineal (según la receta de cuantización, 16 capas `self_attn` y el resto `linear_attn`); incluye capa MTP |
| Parametros totales | 8.404.014.464 (según safetensors del repo); el autor declara 27B en el modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4 bpw efectivos (`hb8-mb4`), con asignación no uniforme: `lm_head` a 8 bpw, capas críticas a 5 bpw, base a 4 bpw y tensores redundantes a 3,5 bpw |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato EXL3 (ExLlamaV3); tamaño del repo 16,8 GB, descarga declarada 15,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen 3.5/3.8 que combina capas de atención completa (`self_attn`) con capas de atención lineal (`linear_attn`), un patrón híbrido pensado para reducir el coste computacional en contextos largos. La receta de cuantización confirma 64 capas (índices 0 a 63), 16 de ellas de atención completa, además de una capa MTP (multi-token prediction). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

El modelo base fue sometido a un ajuste fino multi-etapa por DavidAU, con técnicas denominadas "Cold Fusion" y "GAIN Training", y un proceso "heretic" de abliteración destinado a eliminar los comportamientos de rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Esta variante de TeamUNLa es únicamente una cuantización EXL3 con asignación tensor a tensor de bits: 8 bpw en `lm_head`, 5 bpw en las tres primeras y tres últimas capas, en las 16 capas de atención completa y en las proyecciones descendentes de las capas 48 a 63; 3,5 bpw en `gate_proj` y `up_proj` de las capas 3 a 60; y 4 bpw en el resto.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y español.
- Entrada multimodal image-text-to-text (según el pipeline declarado en el repo).
- Razonamiento y generación de código, presumiblemente heredados del modelo base Qwen 3.8 (no verificado en esta variante).
- Modo "uncensored": el proceso heretic del modelo base busca reducir los rechazos ante peticiones sensibles.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de audio.
- Compatibilidad con endpoints de la API de OpenAI mediante TabbyAPI.

## Casos de uso

- Asistente conversacional local en español: el modelo declara soporte de español y puede gestionar diálogos multi-turno en una GPU de consumo con 20 GB de VRAM, útil para prototipos de atención al cliente sin dependencia de la nube.
- Agente en IDE (VS Code y similares): la model card recomienda TabbyAPI como servidor compatible con la API de OpenAI, lo que permite integrarlo como backend de autocompletado y chat en editores.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de modelos abliterados pueden usar esta variante cuantizada para reproducir experimentos en hardware asequible.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite tareas de descripción o extracción de información a partir de capturas o escaneos, siempre que se valide la calidad real de la variante cuantizada.
- Despliegue en estaciones de trabajo con GPU única: con 15,7 GB de descarga y 20 GB de VRAM mínima, encaja en equipos con RTX 4090 o GPUs de 24 GB para uso personal o de laboratorio.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de EXL3 a 4 bpw frente al modelo base de 27B en tareas de razonamiento y código.
- Generación de texto creativo y role-play: el ajuste heretic y la orientación "all use cases" del modelo base lo hacen adecuado para escritura libre sin filtros, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 20 GB; el modelo debe residir enteramente en VRAM.
- Memoria total recomendada (VRAM + RAM): aproximadamente 36 GB, sumando cachés de contexto en RAM.
- GPU recomendadas: cualquier GeForce GTX 10 o superior con VRAM suficiente para CUDA; para ROCm, serie RX 7000 o superior (RX 6800 y superiores de la serie 6000 podrían funcionar, no probadas).
- GPUs Intel no soportadas.
- Cabe en GPUs de consumo de 24 GB (por ejemplo, RTX 4090) y en GPUs profesionales como A100 o H100, aunque en estas últimas el modelo es pequeño y se desaprovecha capacidad.
- Opciones de despliegue: TabbyAPI (recomendado por el autor) y ExLlamaV3; el repo declara compatibilidad con endpoints de la API de OpenAI. No se documenta soporte de vLLM, llama.cpp u Ollama para este formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta variante (TeamUNLa, EXL3 4 bpw) | 27B declarados (8,4B en safetensors) | No disponible | EXL3 4 bpw, 15,7 GB | Apache 2.0 | Hugging Face, 331 descargas |
| Modelo base DavidAU/Qwen3.8-27B-...-Heretic-Uncensored-NM-DAU | 27B | No disponible | Pesos originales (presumiblemente safetensors) | Apache 2.0 (según este repo) | Hugging Face |
| Qwen3 original (familia) | Varía (8B, 14B, 32B, etc.) | Hasta 128K en algunas variantes | safetensors, GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face, ampliamente desplegado |

La comparación con la familia Qwen3 original es orientativa: esta variante deriva de un finetune comunitario con modificaciones sustanciales (abliteración, multi-etapa), por lo que el rendimiento no es directamente equiparable. No se dispone de datos de benchmarks para cuantificar la diferencia.

## Limitaciones y advertencias

- El proceso "heretic" de abliteración elimina los rechazos del modelo base; esto implica un riesgo elevado de generar contenido dañino, ofensivo o ilegal sin filtros. No es apto para aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación no cuantificado; al ser un finetune comunitario multi-etapa, la fiabilidad factual puede degradarse respecto al modelo original de Qwen.
- La cuantización a 4 bpw puede introducir pérdida de calidad en razonamiento y código, aunque la receta asigna más bits a capas críticas para mitigarlo. No hay evaluaciones publicadas que lo confirmen.
- Discrepancia entre los 27B declarados en la model card y los 8.404.014.464 parámetros de los safetensors; conviene verificar el modelo base antes de asumir capacidades.
- Idiomas limitados a inglés y español según los metadatos; el rendimiento en español no está evaluado.
- Aunque la licencia es Apache 2.0, el modelo base es un finetune comunitario con posibles obligaciones heredadas; conviene revisar la licencia del modelo base antes de uso comercial.
- El formato EXL3 requiere ExLlamaV3/TabbyAPI y una GPU compatible; no es portable a llama.cpp, Ollama o vLLM sin reconversión.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificarla empíricamente.
- Modelo con 0 likes y 331 descargas: poca validación comunitaria, sin garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4bpw-hb8
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Índice de modelos de TeamUNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
