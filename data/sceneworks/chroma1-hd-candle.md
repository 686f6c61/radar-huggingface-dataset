# SceneWorks/chroma1-hd-candle

## Resumen

chroma1-hd-candle es una conversión al ecosistema Candle (framework de tensores en Rust desarrollado por Hugging Face) del modelo chroma1-hd-mlx, publicado por el usuario SceneWorks. Se trata de un modelo de difusión para generación de imágenes, distribuido en dos niveles de cuantización GGML (q4 y q8) pensados para inferencia nativa en Candle sobre Windows y Linux, mientras que la variante MLX original se reserva para macOS. El repositorio ocupa 25,4 GB e incluye pesos en safetensors y bloques GGUF.

La relevancia del modelo es fundamentalmente de infraestructura: no introduce una arquitectura nueva, sino que empaqueta un modelo de difusión existente en un formato que permite ejecutarlo sin depender de Python ni de PyTorch, usando el runtime en Rust de Candle. Esto lo hace interesante para despliegues embebidos, herramientas de escritorio y pipelines donde el coste de arranque y la portabilidad del binario importan más que la flexibilidad del ecosistema Python.

La información pública disponible es muy limitada: no se detallan parámetros totales, resolución nativa, número de pasos de muestreo ni composición del dataset de entrenamiento. La model card se limita a describir el proceso de conversión y cuantización. Cualquier dato no confirmado se marca como "no disponible" en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (texto a imagen); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no autoregresivo) |
| Tipos de cuantización | q4 (Q4_1, convertido sin pérdida desde el tier MLX q4) y q8 (Q8_0, cuantizado desde pesos bf16) |
| Idiomas soportados | no disponible (prompts de texto; idioma no especificado) |
| Licencia | other (ver fichero LICENSE dentro de cada carpeta de tier; mismos términos que el repo origen) |
| Formato de pesos | safetensors y bloques GGUF; cada linear cuantizado es un tensor U8 `{base}.weight` de forma [out, in/32, block_bytes] |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo de difusión más allá de identificar sus componentes: un transformer (el UNet o DiT del modelo base), un text_encoder y un VAE. Según la model card, el text_encoder y el VAE se mantienen en precisión densa, mientras que el transformer se distribuye cuantizado en dos niveles. El nivel q8 se obtiene cuantizando a Q8_0 los pesos bf16 del transformer del repo SceneWorks/chroma1-hd-mlx (commit 9d99afe1); el nivel q4 es una conversión sin pérdida del tier MLX q4 a Q4_1. La conversión se realizó con la herramienta candle_gen::ggml_tier del repositorio SceneWorks/inference.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de muestreo (por ejemplo, destilación de pasos o decodificación especulativa). Al ser una conversión de formato y no un entrenamiento, esos datos corresponderían al modelo origen chroma1-hd, cuya model card no se ha proporcionado en la información disponible.

## Capacidades

- Generación de imágenes a partir de prompts de texto (texto a imagen), heredada del modelo de difusión origen.
- Inferencia nativa en Candle, sin dependencia de Python ni PyTorch en tiempo de ejecución.
- Dos niveles de cuantización seleccionables (q4 y q8) para ajustar el equilibrio entre calidad y memoria.
- Ejecución multiplataforma: pensado para Windows y Linux; macOS se cubre con los tiers MLX del repo origen.
- Componentes separados (transformer cuantizado, text_encoder y VAE densos) que permiten cargar solo lo necesario.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento; no aplica a un modelo de difusión de imagen.

## Casos de uso

- Herramientas de escritorio de generación de imágenes: al ejecutarse sobre Candle en Rust, el modelo puede integrarse en una aplicación nativa de Windows o Linux sin empaquetar un entorno Python completo, reduciendo el tamaño del instalador y el tiempo de arranque.
- Pipelines de CI/CD para generación de assets: el tier q4 permite producir imágenes de previsualización en servidores sin GPU de gama alta, usando el binario de Candle como paso más dentro del pipeline.
- Despliegue en entornos con restricciones de dependencias: equipos que ya usan Rust en producción pueden incorporar el modelo sin añadir PyTorch ni CUDA toolkit al stack, simplificando la auditoría de dependencias.
- Prototipado rápido en estaciones de trabajo Linux: el tier q8 ofrece una fidelidad cercana al bf16 con menor huella de memoria, adecuado para iterar sobre prompts antes de pasar a producción.
- Servicios de generación de imágenes de bajo volumen: al ser un modelo de difusión estándar, puede servirse detrás de una API interna, eligiendo q4 o q8 según la VRAM disponible en cada nodo.
- Investigación en formatos GGML para difusión: el repositorio sirve como referencia de cómo estructurar un transformer de difusión cuantizado por bloques (`[out, in/32, block_bytes]`) y consumirlo desde Candle, útil para quienes porten otros modelos.
- Evaluación comparativa de cuantizaciones: disponer de q4 y q8 del mismo modelo permite medir la degradación de calidad y el ahorro de memoria en un mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repo completo ocupa 25,4 GB, pero ese tamaño incluye ambos tiers y no equivale a la VRAM necesaria en inferencia; el tier q4 debería ser sustancialmente menor que el q8, aunque no se publican cifras.
- GPU recomendadas: no especificadas. Al usar Candle, es compatible con backends CUDA y Metal (este último vía los tiers MLX en macOS), pero el autor no detalla requisitos mínimos.
- GPU de consumo: no confirmado. El tier q4 es el candidato lógico para GPUs de consumo, pero no hay datos que permitan afirmar que cabe en una RTX 4090 o similar.
- Opciones de despliegue: Candle (runtime principal); los bloques GGUF podrían ser legibles por otras herramientas compatibles con GGML, pero no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/chroma1-hd-candle | Difusión texto a imagen | q4 (Q4_1) y q8 (Q8_0) | Candle (Rust) | other | Hugging Face |
| SceneWorks/chroma1-hd-mlx | Difusión texto a imagen | tiers MLX | MLX (macOS) | other | Hugging Face |
| Modelo origen chroma1-hd | Difusión texto a imagen | bf16 | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de estos modelos en la información proporcionada, por lo que no es posible una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia es "other" y remite al fichero LICENSE de cada carpeta de tier; es imprescindible revisarlo antes de cualquier uso comercial, ya que los términos no se detallan en la model card.
- No se documentan sesgos del modelo; al ser una conversión, heredaría los del modelo origen chroma1-hd, que no se especifican.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión, potencialmente ampliado por la cuantización q4.
- El tier q4 es una conversión sin pérdida del tier MLX q4, pero eso no garantiza que sea idéntico al bf16 original; la calidad puede diferir respecto a q8.
- No hay información sobre idiomas de los prompts ni sobre el rendimiento con texto no inglés.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (28 de noviembre de 2026): no hay validación comunitaria ni evidencia de uso en producción.
- No se documentan requisitos de hardware, por lo que el despliegue requiere prueba empírica previa.
- La ausencia de pipeline declarado en Hugging Face puede complicar la carga automática con librerías estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/chroma1-hd-candle
- Repositorio origen (MLX): https://huggingface.co/SceneWorks/chroma1-hd-mlx
- Herramienta de conversión: https://github.com/SceneWorks/inference
- Framework Candle: https://github.com/huggingface/candle
