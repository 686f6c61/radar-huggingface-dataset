# reverie-studio/Qwen3.5-9B-8bit

## Resumen
Qwen3.5-9B-8bit (reverie-studio) es un espejo de los pesos en formato MLX de 8 bits del modelo Qwen3.5-9B de Qwen, convertidos y cuantizados por mlx-community. El repositorio no aporta ningún cambio técnico respecto a mlx-community/Qwen3.5-9B-8bit: únicamente redistribuye los archivos que consume la app Focus de Reverie Studio para que la aplicación pueda descargarlos sin requerir una cuenta de Hugging Face. El modelo base es un transformer de 9.000 millones de parámetros de la familia Qwen3.5.

La relevancia de esta ficha es acotada: sirve como espejo verificable (incluye SHA256SUMS) de una cuantización de 8 bits pensada para Apple Silicon mediante el framework MLX. No hay información sobre arquitectura interna detallada, longitud de contexto ni datos de entrenamiento en la model card proporcionada, por lo que esos apartados se marcan como no disponibles.

El repositorio tiene 10,4 GB, lo que es coherente con pesos de 8 bits de un modelo de 9B, aunque el recuento de parámetros no está verificado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La model card describe el modelo como la conversión a MLX de Qwen/Qwen3.5-9B realizada por mlx-community, posteriormente cuantizada a 8 bits. No se proporcionan detalles sobre el número de capas, dimensión de los estados ocultos, mecanismo de atención, ni sobre el corpus de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) u otros aspectos del proceso de entrenamiento. El modelo base pertenece a la familia Qwen3.5 de 9B parámetros, pero esta ficha no puede confirmar innovaciones técnicas concretas por falta de datos en la información disponible.

El único dato técnico verificable de este repositorio es que los archivos no han sido modificados respecto a mlx-community/Qwen3.5-9B-8bit (mismos tamaños y SHA-256), y que la cuantización a 8 bits reduce el tamaño de pesos hasta los 10,4 GB del repositorio.

## Capacidades
- Generación de texto y razonamiento: capacidad esperable al tratarse del modelo Qwen3.5-9B, pero no documentada en la información disponible.
- Generación de código, matemáticas y soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (la model card no lista idiomas).
- Capacidades especiales (modo think, visión, audio): no disponible. La model card no menciona etiquetas think ni capacidades multimodales.
- Ejecución en Apple Silicon: capacidad verificable por el formato MLX y la etiqueta apple-silicon.

## Casos de uso
- Integración en la app Focus de Reverie Studio: el propósito declarado del repositorio es servir los pesos que consume la app, permitiendo su descarga sin cuenta de Hugging Face.
- Espejo curado para distribución interna: el repositorio incluye SHA256SUMS, lo que permite verificar la integridad de los pesos en pipelines de despliegue y evitar dependencias de disponibilidad del repositorio upstream.
- Inferencia local en Mac con Apple Silicon: al estar en formato MLX 8-bit, el modelo puede cargarse con la librería MLX en equipos con memoria unificada, reduciendo el consumo respecto a fp16.
- Cuantización base para experimentos de investigación: el formato 8-bit sirve como punto de partida para comparar calidad frente a cuantizaciones de 4 bits o a los pesos originales en fp16/BF16.
- Despliegue en entornos con conectividad restringida: al empaquetar los pesos en un repositorio propio con licencia Apache-2.0, se facilita su distribución en infraestructuras controladas.
- Evaluación rápida de modelos Qwen3.5: para investigadores que quieran probar el modelo sin descargar los pesos completos en fp16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: al menos 10,4 GB para cargar los pesos de 8 bits (tamaño del repositorio), más overhead de inferencia (KV cache y activaciones), orientativamente 12–14 GB en total, cifra estimada no confirmada por la documentación.
- GPU compatibles: Apple Silicon (M1/M2/M3/M4, especialmente variantes Pro/Max/Ultra con memoria unificada suficiente). No hay soporte documentado para GPU NVIDIA o AMD con este formato.
- ¿Cabe en GPU consumer? En equipos Apple Silicon con ≥16 GB de memoria unificada es plausible; en tarjetas NVIDIA consumer no aplica directamente por el formato MLX.
- Opciones de despliegue: librería MLX (mlx-lm) en macOS. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| reverie-studio/Qwen3.5-9B-8bit | 9B (no verificado) | no disponible | 8-bit | MLX safetensors | Apache-2.0 | Espejo de mlx-community |
| mlx-community/Qwen3.5-9B-8bit | 9B (según nombre) | no disponible | 8-bit | MLX safetensors | Apache-2.0 | Repositorio upstream |
| Qwen/Qwen3.5-9B | 9B (según nombre) | no disponible | fp16/BF16 (no confirmado) | safetensors (no confirmado) | Apache-2.0 | Repositorio original |

No se dispone de datos de rendimiento para establecer una comparativa cualitativa; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias
- Este repositorio no es el modelo original: es un espejo de una cuantización de terceros (mlx-community) y ambos autores declaran no estar afiliados ni avalados por el equipo de Qwen.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B y del repositorio upstream.
- El recuento de parámetros no está verificado y el tamaño de 10,4 GB no debe interpretarse como VRAM exacta; requiere añadir memoria para contexto y activaciones.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación; no puede evaluarse el comportamiento en producción con los datos disponibles.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente compatible con herramientas estándar como vLLM o TGI.
- Las cuantizaciones de 8 bits pueden degradar ligeramente la calidad respecto a los pesos fp16; no hay evaluación pública en esta ficha que cuantifique la pérdida.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso o validación.

## Enlaces
- https://huggingface.co/reverie-studio/Qwen3.5-9B-8bit
- https://huggingface.co/mlx-community/Qwen3.5-9B-8bit
- https://huggingface.co/Qwen/Qwen3.5-9B
