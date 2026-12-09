# TiGa-RCE/Qwen2.5-0.5B-oQ6

## Resumen

Qwen2.5-0.5B-oQ6 es una cuantización mixta del modelo Qwen2.5-0.5B, publicada por el usuario TiGa-RCE en Hugging Face. El modelo base es Qwen2.5-0.5B, desarrollado por el equipo Qwen de Alibaba, un transformer decoder-only de 0,5 mil millones de parámetros perteneciente a la familia Qwen2.5. Esta versión concreta no es un modelo nuevo, sino un checkpoint cuantizado con la herramienta oQ (oMLX) en formato MLX, pensado para su ejecución eficiente en hardware Apple Silicon.

La cuantización emplea precisión mixta: el 90,9 % de los pesos lógicos se almacena en 6 bits afín con grupo de 64, el 9,05 % en 8 bits y una fracción residual (0,014 %) permanece en BF16. El promedio efectivo es de 6,682 bits por peso, lo que reduce el checkpoint a unos 0,384 GiB (0,413 GB) frente a los aproximadamente 1 GB del modelo en BF16. El repositorio ocupa 0,4 GB.

La relevancia de esta ficha es acotada: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva más allá de las tablas de cuantización, y sin licencia ni idiomas declarados en los metadatos. Resulta útil como ejemplo de flujo de cuantización MLX sobre modelos pequeños y para despliegues locales en Mac, pero no debe confundirse con un modelo entrenado o afinado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, según tags del repo) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta: afín 6 bits grupo 64 (90,932 %), afín 8 bits grupo 64 (9,054 %), BF16 (0,014 %); promedio 6,682 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar y normalización RMSNorm, tal como corresponde a la familia Qwen2.5. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos pertenecen a la model card de Qwen2.5-0.5B, que no se ha incluido en esta consulta.

La innovación técnica de esta publicación es exclusivamente la cuantización. Se ha aplicado oQ (oMLX v0.8.6rc1), una técnica de cuantización de precisión mixta que asigna distintos anchos de bit a distintos tensores según su sensibilidad. El resultado es un checkpoint con almacenamiento afín por grupos de 64 pesos, lo que permite cargar el modelo en memoria unificada de Apple Silicon con un coste aproximado de 0,38 GiB. No hay evidencia de reentrenamiento, destilación ni modificación de los pesos más allá de la cuantización.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño reducido del modelo (0,5B).
- Generación de código y matemáticas sencillas, con fiabilidad limitada en tareas complejas.
- Soporte multilingüe: no confirmado en esta publicación; depende de lo que declare el modelo base, no disponible aquí.
- Tool calling y function calling: no confirmado para esta cuantización concreta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas y poco probables a este tamaño.
- Sin visión, audio ni modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: cargar el checkpoint con MLX para probar pipelines de generación de texto en un portátil Apple Silicon sin GPU dedicada, gracias a los 0,38 GiB de almacenamiento.
- Pruebas de cuantización: servir como referencia para comparar calidad entre el modelo base en BF16 y esta versión de 6,682 bits medios en tareas de perplejidad o generación corta.
- Clasificación y etiquetado de texto ligero: usar el modelo para tareas de extracción de entidades o clasificación de frases cortas en entornos con memoria muy limitada.
- Generación de texto auxiliar en aplicaciones de escritorio: autocompletado o resúmenes breves integrados en apps macOS mediante la librería mlx.
- Educación y experimentación: ejemplo práctico de flujo oQ/oMLX para quienes aprenden a cuantizar modelos con precisión mixta.
- Evaluación de infraestructura MLX: medir latencia y throughput en distintos chips Apple (M1, M2, M3) con un modelo pequeño y un checkpoint ya cuantizado.
- Base para fine-tuning ligero: punto de partida de bajo coste para LoRA sobre Qwen2.5-0.5B, aunque requeriría reconstruir los pesos en BF16 antes de entrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,4-0,5 GB para los pesos; con overhead de MLX y caché KV, entre 0,6 y 1 GB según longitud de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y variantes Pro/Max/Ultra), ya que el formato MLX está optimizado para memoria unificada de Apple.
- GPU NVIDIA: no es el formato nativo; requeriría conversión a otro formato (por ejemplo GGUF) para usarse en CUDA.
- Cabe en cualquier GPU consumer: sí, por tamaño; en Apple Silicon cabe incluso en el modelo base de 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm, mlx-examples y herramientas compatibles con MLX. No es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-oQ6 (este) | 494 M | No disponible | 6,682 bits medios (MLX) | No disponible | Hugging Face, MLX |
| Qwen2.5-0.5B (base) | 494 M | No disponible en esta ficha | BF16 | No disponible en esta ficha | Hugging Face |
| Qwen2.5-0.5B-Instruct (GGUF, comunidad) | 494 M | No disponible en esta ficha | 4-8 bits (GGUF) | No disponible en esta ficha | Hugging Face, llama.cpp/Ollama |
| SmolLM2-360M | 360 M | No disponible en esta ficha | BF16/GGUF | No disponible en esta ficha | Hugging Face |

La comparación se limita a parámetros y formato, ya que no se han proporcionado datos de rendimiento ni de licencia de los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento y conocimiento factual muy limitada; propenso a errores en tareas que requieran contexto amplio o lógica compleja.
- Riesgo de alucinación elevado, especialmente en preguntas abiertas y generación de hechos.
- Licencia no declarada en los metadatos: no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base Qwen2.5-0.5B antes de cualquier despliegue en producción.
- Idiomas no declarados: no hay garantía de calidad multilingüe en esta publicación concreta.
- Longitud de contexto no indicada: no se puede planificar su uso en conversaciones largas sin verificar la configuración del modelo base.
- Formato MLX: no es portable a CUDA, vLLM o llama.cpp sin conversión; limita su uso a hardware Apple.
- Publicación con cero descargas y cero likes: sin validación comunitaria ni evidencia de calidad de la cuantización más allá de las tablas del autor.
- La model card solo documenta la distribución de bits; no incluye evaluación de degradación respecto al modelo original.
- Fecha de creación indicada como 2026-12-09: conviene verificar la coherencia temporal del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/Qwen2.5-0.5B-oQ6
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
