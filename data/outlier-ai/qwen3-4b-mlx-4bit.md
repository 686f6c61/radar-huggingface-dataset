# Outlier-Ai/Qwen3-4B-MLX-4bit

## Resumen

Qwen3-4B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por Outlier-Ai. El modelo base es el Qwen3 de 4.000 millones de parámetros de la familia Qwen3 de Alibaba, orientado a generación de texto, razonamiento con "thinking mode" y uso de herramientas (tool calling). Esta versión concreta está empaquetada para ejecutarse de forma local y sin conexión en Apple Silicon (M1, M2, M3, M4) mediante la librería MLX y la herramienta mlx-lm.

La relevancia de esta conversión reside en que permite ejecutar un modelo de 4B con cuantización de 4 bits en portátiles y equipos Mac de consumo, con un repositorio de 2,3 GB, sin dependencia de la nube. El autor no es el desarrollador original del modelo, sino Outlier-Ai, que además distribuye una aplicación para ejecutar modelos abiertos en Mac y Windows. La conversión no se incluye en la aplicación Outlier y las cifras que aparecen en la model card son de experimentos internos, no de pruebas de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B; detalles de arquitectura en la model card del modelo base, no disponibles en esta ficha) |
| Parametros totales | 4B (según el nombre y el modelo base Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit (MLX 4-bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Esta ficha describe una conversión de cuantización, no un entrenamiento nuevo. El modelo base es Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros perteneciente a la familia Qwen3. La conversión a 4 bits se ha realizado con las herramientas de MLX para Apple Silicon, de modo que los pesos ocupan aproximadamente 2,3 GB en el repositorio. No se aportan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO.

La innovación práctica de esta publicación está en el empaquetado y la portabilidad: permite cargar el modelo con mlx-lm en macOS sobre Metal, con soporte de generación de texto, modo "thinking" y tool calling, tal como se indica en las etiquetas de la model card. No se describen técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (chat).
- Razonamiento con modo "thinking" (etiquetas think), según las etiquetas de la model card.
- Soporte de tool calling / function calling.
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local sin conexión (offline, on-device) en Apple Silicon.
- Prompting conversacional e instruccional (chat, instruct).

## Casos de uso

- Asistente de chat local en macOS: el modelo puede atender conversaciones multi-turno íntegramente en el dispositivo, sin enviar datos a la nube, lo que lo hace adecuado para usuarios que priorizan privacidad en un portátil Apple Silicon.
- Automatización de tareas con tool calling en escritorio: su soporte de function calling permite conectar el modelo a herramientas locales (calendario, archivos, scripts) desde aplicaciones de escritorio en Mac.
- Prototipado de agentes ligeros: el modo thinking y el soporte de herramientas permiten probar flujos multi-paso en una máquina de desarrollo sin coste de API.
- Procesamiento de texto multilingüe en local: con 15 idiomas soportados, puede usarse para resumir, traducir o clasificar documentos que no deben salir del equipo.
- Generación de código asistida en el editor: el modelo puede servir como autocompletado o asistente de código local en entornos de desarrollo sobre macOS.
- Educación y aprendizaje: al ejecutarse sin conexión y con licencia Apache 2.0, es adecuado para entornos educativos o de investigación con requisitos de privacidad y sin coste de licencia.
- Evaluación de modelos cuantizados: investigadores pueden comparar esta conversión 4-bit MLX con el modelo base en tareas de razonamiento y generación para medir la pérdida de calidad por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica que las cifras de la aplicación Outlier proceden de experimentos internos y no de pruebas de publicación, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares para esta conversión.

## Requisitos de hardware

- El repositorio ocupa 2,3 GB, por lo que el modelo cuantizado a 4 bits requiere aproximadamente esa cantidad de memoria para los pesos, más overhead de contexto y KV cache no especificado.
- Diseñado para Apple Silicon: M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio), según las etiquetas de la model card.
- No está pensado para GPU NVIDIA; el formato MLX está orientado a Metal en macOS.
- Despliegue mediante mlx-lm: `python -m mlx_lm.generate --model Outlier-Ai/Qwen3-4B-MLX-4bit --prompt "Hello" --max-tokens 256`.
- No se proporcionan datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-MLX-4bit (esta conversion) | 4B | No disponible | MLX 4-bit, Apple Silicon | Apache 2.0 | Hugging Face, 70 descargas |
| Qwen/Qwen3-4B (modelo base) | 4B | No disponible en esta ficha | safetensors, multiplataforma | Apache 2.0 | Hugging Face (modelo original) |
| Outlier-Ai/Qwen3-8B-MLX-4bit | 8B | No disponible | MLX 4-bit, Apple Silicon | Apache 2.0 | Hugging Face, 107 descargas |
| Outlier-Ai/Qwen3-14B-MLX-4bit | 14B | No disponible | MLX 4-bit, Apple Silicon | Apache 2.0 | Hugging Face, 466 descargas |

La comparativa se limita a variantes de la misma familia y al mismo conversor, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es una conversión de cuantización a 4 bits: puede haber pérdida de calidad respecto al modelo base Qwen3-4B, no cuantificado.
- La cuantización 4-bit puede degradar tareas sensibles como matemáticas o razonamiento complejo; no se aportan mediciones en la información disponible.
- Formato MLX: no es directamente utilizable en GPU NVIDIA ni en servidores Linux con CUDA; requiere Apple Silicon y macOS.
- No se especifica la longitud de contexto soportada en la información disponible; conviene consultar la model card del modelo base.
- Riesgo de alucinación propio de un modelo de 4B; no se han publicado evaluaciones de fiabilidad.
- La model card incluye contenido promocional de la aplicación Outlier y descuentos; debe tratarse como publicidad, no como especificación técnica.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene verificar los términos del modelo original Qwen3-4B.
- El número de descargas (70) y likes (0) es bajo, por lo que la conversión tiene poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Aplicación Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- Otras conversiones de Outlier:
  - https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
