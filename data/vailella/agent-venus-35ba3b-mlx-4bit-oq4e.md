# VailElla/Agent-Venus-35BA3B-MLX-4bit-oQ4e

## Resumen

Agent-Venus-35BA3B-MLX-4bit-oQ4e es una conversión no oficial a MLX del modelo inclusionAI/Agent-Venus-35BA3B, publicada por el usuario VailElla. Se trata de un modelo multimodal image-text-to-text con arquitectura MoE Qwen4 (según los tags del repositorio: `qwen4_moe`), cuantizado en precisión mixta oQ4e con pesos mayoritariamente en 4 bits, componentes selectos en 6 y 8 bits y el tower de visión en BF16. Los pesos derivan del checkpoint BF16 de la revisión b462b7c del modelo original.

La relevancia de esta ficha radica en que permite ejecutar en hardware Apple Silicon (unified memory, framework MLX) un modelo de 35 BA3B (etiqueta del modelo base) sin depender de GPUs NVIDIA. El repositorio ocupa aproximadamente 35,2 GB en siete shards de Safetensors más ficheros auxiliares, lo que situá la ejecución en equipos con 48 GB de memoria unificada o superior.

El modelo cubre idiomas chino e inglés, licencia Apache-2.0 y soporte de procesamiento de imagen y texto. No hay benchmarks publicados ni pruebas exhaustivas en la información disponible; solo se documenta una prueba local de generación de texto breve con un pico de memoria de 22,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (`qwen4_moe`) según tags; detalles internos no disponibles |
| Parametros totales | No disponible (la etiqueta del modelo base indica 35BA3B, sin verificar) |
| Parametros activos | No disponible (denominación 35BA3B de 3B activos inferida del nombre, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (precisión mixta: mayoritariamente 4 bits, selectos 6 y 8 bits, componentes BF16 retenidos; tower de visión en BF16) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX Safetensors (7 shards, ~35,2 GB en decimal) + ficheros auxiliares; tensor MTP incluidos |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base inclusionAI/Agent-Venus-35BA3B, con etiqueta de arquitectura `qwen4_moe` en los metadatos: un transformer de mezcla de expertos (MoE) multimodal con torre de visión. Esta conversión sustituye los pesos BF16 del checkpoint de origen (revisión b462b7c) por una cuantización oQ4e generada con oMLX 0.8.9, que reduce a 4 bits predominantes las capas de lenguaje, mantiene selectivamente pesos en 6 y 8 bits y preserva componentes en BF16, así como el tower de visión completo en BF16. Se incluyen además los tensores MTP (multi-token prediction) del checkpoint original.

No se dispone de información sobre datos de entrenamiento (número de tokens, composición del dataset, técnica de alineación como RLHF o DPO) ni sobre innovaciones técnicas del modelo base. El tokenizer es el custom original del checkpoint, incluido sin cambios; el autor advierte de revisar el origen antes de habilitar opciones de runtime que ejecuten código del repositorio.

## Capacidades

- Generación de texto y procesamiento de imagen en modo image-text-to-text (pipeline declarado).
- Idiomas: chino e inglés.
- Cuantización MLX de 4 bits (oQ4e) con visión en BF16 y tensores MTP incluidos.
- Soporte para `mlx-vlm` y ejecución vía oMLX.
- Etiquetas `think` no mencionadas en la información disponible.
- Tool calling, function calling, comportamiento agéntico y razonamiento multi-paso no verificados (el autor indica que no se probaron).
- Generación en contexto largo no verificada.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un modelo multimodal de 35 BA3B en Mac con 48 GB de memoria unificada usando oMLX y mlx-vlm; la prueba local documenta 22,2 GB de pico para respuesta de texto breve.
- Prototipado de asistentes visuales en entorno de desarrollo macOS: carga del checkpoint con `mlx-vlm` para probar prompts de imagen y texto sin GPU externa.
- Evaluación comparativa frente al checkpoint BF16: usar esta conversión para contrastar calidad y velocidad con el original en tareas de texto, antes de decidir despliegue real.
- Investigación reproducible: permitir que investigadores sin NVIDIA reproduzcan el modelo base inclusionAI/Agent-Venus-35BA3B en formato MLX con cuantización de 4 bits.
- Exploración de predicción multi-token (MTP): al incluir los tensores MTP, se puede evaluar decodificación especulativa en MLX, aunque la velocidad no fue probada por el autor.
- Pruebas de integración para pipelines agentivos: servir el modelo como backend image-text-to-text y validar endpoints en local antes de pasar a infraestructura de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única medida reportada es un pico de memoria de 22,2 GB en MLX durante una generación de texto breve en Apple M4 Pro con 48 GB de memoria unificada, con `qwen4_ple_ssd_offload=True` (offload SSD de embeddings por capa).

## Requisitos de hardware

- Memoria: 35,2 GB de tamaño de repo en disco; la ejecución requiere al menos 48 GB de memoria unificada en Apple Silicon según la propia prueba del autor, con pico MLX de 22,2 GB para texto breve.
- Hardware validado: Apple M4 Pro con 48 GB de memoria unificada, oMLX 0.8.9 y mlx-vlm revisión 36494b4.
- GPU NVIDIA (A100, H100, RTX 4090): no contempladas; los pesos están en formato MLX.
- Cabe en GPU consumer: no aplica en su forma MLX; solo Apple Silicon.
- Opciones de despliegue: oMLX 0.8.9 y mlx-vlm; vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato de pesos.
- Latencia y throughput: no disponibles (la velocidad de MTP tampoco fue probada).
- Opción de offload: `qwen4_ple_ssd_offload=True` permite descargar a SSD las tablas de embeddings por capa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-MLX-4bit-oQ4e (esta ficha) | 35BA3B (etiqueta, sin verificar) | No disponible | Apache-2.0 | MLX Safetensors cuantizado 4 bits | Conversión no oficial para Apple Silicon |
| inclusionAI/Agent-Venus-35BA3B (BF16) | 35BA3B (etiqueta) | No disponible | Apache-2.0 | Safetensors BF16 | Modelo base oficial; sin cuantizar |
| Otros MoE multmodales de ~35B | No disponible | No disponible | No disponible | No disponible | Sin datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial de VailElla; no es un lanzamiento de inclusionAI.
- Sin benchmarks publicados ni comparativa de calidad frente al BF16.
- No se han probado inferencia con imagen, contexto largo, velocidad de MTP ni tool calling.
- Los benchmarks del modelo base no están incluidos en la información disponible.
- Solo idiomas chino e inglés; cobertura multilingüe limitada.
- Riesgo de alucinación y sesgos: no documentados; el autor no aporta análisis.
- Licencia Apache-2.0 heredada del modelo base con atribución upstream; revisar términos antes de uso comercial.
- El tokenizer custom del checkpoint se incluye sin cambios: revisar código antes de habilitar opciones de runtime que ejecuten código del repositorio.
- Formato solo compatible con MLX (Apple Silicon); no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- El recuento de parámetros está sin verificar; no se debe inferir VRAM ni tamaño de pesos a partir de la etiqueta 35BA3B.

## Enlaces

- Hugging Face: https://huggingface.co/VailElla/Agent-Venus-35BA3B-MLX-4bit-oQ4e
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Checkpoint BF16 de origen: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/b462b7c093d38d35e2fb877cf90a160667fc4a34
- mlx-vlm revisión usada: https://github.com/Blaizzy/mlx-vlm/tree/36494b42c7676081aa3c14878b3175b90c2fedf4
