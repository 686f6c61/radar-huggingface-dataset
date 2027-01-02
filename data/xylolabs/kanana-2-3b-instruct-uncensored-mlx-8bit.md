# Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-8bit

## Resumen

Kanana 2 3B Instruct Uncensored MLX 8bit es una cuantización en formato MLX de 8 bits de la variante "abliterada" (sin censura) del modelo Kanana 2 3B Instruct de Kakao Corp, publicada por el usuario Xylolabs. El modelo base es un transformer denso de aproximadamente 3.000 millones de parámetros orientado a generación de texto conversacional, con soporte nativo para coreano e inglés. Esta versión concreta aplica el proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original, y se distribuye cuantizada a 8 bits para ejecución en Apple Silicon mediante el framework MLX.

El modelo resulta relevante para desarrolladores que trabajan en entornos macOS o Apple Silicon (chips M1/M2/M3/M4) y necesitan un asistente conversacional compacto, bilingüe coreano-inglés, sin restricciones de contenido impuestas por alineamiento. Al estar empaquetado en MLX 8bit, reduce el peso del repositorio a 3,4 GB y permite inferencia local en memoria unificada sin necesidad de GPU dedicada.

Cabe destacar que se trata de un modelo derivado con acceso restringido (gated) en Hugging Face, lo que exige aceptar condiciones de uso antes de descargarlo, y que hereda la licencia Kanana Open License Agreement del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parámetros totales | ~3B (según nomenclatura del ID; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 8-bit (formato MLX) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | kanana-open-license-agreement (other) |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base `kakaocorp/kanana-2-3b-instruct` es un transformer denso de la familia Kanana 2 de Kakao Corp, con aproximadamente 3.000 millones de parámetros. Los tags del repositorio indican compatibilidad con la arquitectura Qwen3, lo que sugiere una estructura de transformer decoder-only con atención estándar y posiblemente atención con query/key normalizada, aunque los detalles exactos de capas, dimensiones ocultas y mecanismo de atención no están disponibles en la información proporcionada.

La variante aquí publicada es una cuantización MLX de 8 bits del modelo abliterado. El proceso de abliteration consiste en identificar y proyectar fuera las direcciones de activación asociadas a la negativa a responder, eliminando el comportamiento de rechazo del modelo instruct original sin reentrenar desde cero. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a instrucciones en el marco de un modelo instruct.
- Comportamiento "uncensored" resultante de la abliteración: menor tendencia a rechazar peticiones por política de contenido.
- Formato compatible con `mlx` para ejecución en Apple Silicon.
- Capacidad de generación de código y matemáticas (heredada del modelo base instruct; sin benchmarks disponibles que lo confirmen).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse íntegramente en Apple Silicon mediante MLX con 3,4 GB de pesos, lo que permite desplegar un chatbot bilingüe coreano-inglés sin conexión a la nube ni GPU dedicada.
- Prototipado rápido de aplicaciones de chat en portátiles Mac: la cuantización 8bit y el formato MLX simplifican la integración en proyectos Swift/Python sobre chips Apple, reduciendo el tiempo de puesta en marcha en comparación con pesos en fp16.
- Investigación sobre alineamiento y abliteration: el modelo sirve como referencia para estudiar el efecto de eliminar direcciones de rechazo en un modelo instruct compacto, comparando respuestas frente al `kakaocorp/kanana-2-3b-instruct` original.
- Generación de contenido creativo sin filtros: útil en escenarios de escritura de ficción o guiones donde las restricciones de contenido del modelo original resultan un obstáculo, con la advertencia de que el desarrollador debe asumir la responsabilidad sobre el uso.
- Evaluación de calidad de cuantización MLX: permite medir la degradación de calidad que introduce la cuantización 8bit frente al modelo base, útil para decidir si una cuantización más agresiva (4bit) es viable para una aplicación concreta.
- Integración en pipelines de generación de texto local en coreano: para aplicaciones de procesamiento de texto en coreano en entornos Apple sin acceso a APIs externas, el modelo ofrece un equilibrio entre tamaño y capacidades bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 3,4 GB de pesos en 8 bits; el uso real en memoria será algo superior por el estado del KV cache y overhead del runtime MLX (estimación razonable, no un dato confirmado en la información).
- GPU recomendadas: Apple Silicon (chip M1, M2, M3, M4 o superiores) con memoria unificada. No está pensado para GPUs NVIDIA; para estas sería necesario otro formato de pesos (no se ofrece en este repositorio).
- Compatibilidad con consumer GPU: sí en Apple Silicon; no directamente en NVIDIA consumer GPU sin reconversión de formato (la información no detalla si existe versión GGUF).
- Opciones de despliegue: framework `mlx` (biblioteca `mlx-lm`), que es la vía principal indicada por los tags del repositorio. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kanana 2 3B Instruct Uncensored MLX 8bit (este) | ~3B | No disponible | Kanana Open License Agreement | Gated en HF, formato MLX 8bit | Variante abliterada cuantizada para Apple Silicon |
| kakaocorp/kanana-2-3b-instruct | ~3B | No disponible | Kanana Open License Agreement | HF público (modelo base) | Modelo instruct original sin abliteration |
| Otros modelos 3B tipo Qwen/Llama en MLX | ~3B | No disponible | Según modelo | HF | Alternativas genéricas, no comparadas en detalle en la información |

No se han encontrado en la información proporcionada modelos comparables adicionales con benchmarks directos frente a esta variante.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ofensivo o inapropiado; debe usarse con responsabilidad y, en producción, con salvaguardas externas.
- Posible degradación de capacidades (razonamiento, coherencia) tras la abliteration y la cuantización 8bit; sin benchmarks que lo confirmen.
- Riesgo de alucinación inherente a un modelo de 3B parámetros; no apto para tareas de alta precisión sin verificación.
- Idioma limitado a coreano e inglés; otros idiomas no están soportados oficialmente.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- Licencia `kanana-open-license-agreement`: no es una licencia permisiva estándar (como Apache 2.0 o MIT); revisar condiciones de uso comercial antes de integrar en productos.
- La información de contexto máximo no está disponible; asumir contextos cortos propios de modelos 3B hasta verificación.
- Este repositorio es una derivación no oficial de comunidad (Xylolabs), no un modelo de Kakao; la calidad del proceso de abliteration y cuantización no está verificada por el autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
