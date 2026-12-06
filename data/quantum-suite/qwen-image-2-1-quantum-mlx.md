# quantum-suite/Qwen-Image-2.1-Quantum-MLX

## Resumen

Qwen-Image-2.1-Quantum-MLX es una conversión cuantizada del modelo de generación de imágenes Qwen/Qwen-Image-2.1, publicada por el colectivo quantum-suite. No se trata de un modelo nuevo ni de un lanzamiento oficial de Qwen, sino de una redistribución de los pesos originales en formato MLX para su ejecución nativa en Apple Silicon. El repositorio incluye tres variantes cuantizadas (8, 6 y 4 bits) del transformer de imagen y del codificador de texto Qwen3-VL, junto con un VAE fp32 y el tokenizer compartidos, sin modificar respecto al upstream.

El modelo resuelve text-to-image y edición de imágenes a partir de hasta 10 imágenes de referencia. Su relevancia es acotada: está pensado exclusivamente para el ecosistema de aplicaciones Quantum Suite (Quantum Image Studio), que gestiona la instalación y carga de los pesos a través de su almacén de modelos compartido. No es un reemplazo directo de la versión PyTorch/diffusers, y la propia model card lo desaconseja para esos flujos.

La licencia es la Qwen Research License Agreement, que restringe el uso a investigación y evaluación no comercial. Cualquier uso comercial requiere una licencia separada negociada con Qwen. Además, el autor advierte explícitamente que no debe usarse el nombre "Qwen" como nombre principal de trabajos derivados, y que no es una versión oficial ni está respaldada por Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (QwenImage21Transformer2DModel, 32 capas) + codificador de texto Qwen3VLForConditionalGeneration + VAE AutoencoderKLQwenImage21 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (q8), 6 bits (q6), 4 bits (q4); VAE en fp32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (uso solo de investigación/evaluación, no comercial) |
| Formato de pesos | safetensors con manifiestos quantum-model.json; librería MLX |
| Tamaño del transformer (q8) | 7,56 GB |
| Tamaño del codificador de texto (q8) | 9,37 GB |
| Descarga total q8 (con VAE y tokenizer) | 18,29 GB |
| Tamaño del transformer (q6) | 5,78 GB |
| Tamaño del codificador de texto (q6) | 7,52 GB |
| Descarga total q6 | 14,67 GB |
| Tamaño del transformer (q4) | 4,00 GB |
| Tamaño del codificador de texto (q4) | 5,68 GB |
| Descarga total q4 | 11,05 GB |
| Tamaño del VAE | 1,35 GB (fp32, compartido) |
| Tamaño total del repositorio | 41,28 GB |
| Memoria unificada recomendada | 16 GB para las tres variantes |

## Arquitectura y entrenamiento

La arquitectura subyacente combina un transformer de difusión de 32 capas (QwenImage21Transformer2DModel) con un codificador de texto basado en Qwen3-VL y un VAE (AutoencoderKLQwenImage21). El pipeline es text-to-image y admite también edición condicionada por hasta 10 imágenes de referencia. Los pesos originales fueron publicados por Qwen en el repositorio Qwen/Qwen-Image-2.1 bajo el commit d26bb61231c349cf6b7896fa83353113880e1ba3.

Esta conversión no aporta entrenamiento nuevo ni ajuste fino: se limita a cuantizar el transformer y el codificador de texto a 8, 6 y 4 bits en formato MLX, dejando el VAE en fp32 y el tokenizer sin modificar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que esos datos corresponden al modelo original y no se detallan en la información proporcionada. El autor publica hashes SHA-256 de cada archivo upstream para verificar la procedencia.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resolución 1024×1024 con los ajustes por defecto de la app (40 pasos, guidance 1.0).
- Edición de imágenes condicionada por hasta 10 imágenes de referencia.
- Codificación de prompts mediante el codificador Qwen3-VL, lo que permite instrucciones multimodales en el flujo de edición.
- Ejecución nativa en Apple Silicon mediante MLX, con tres niveles de cuantización para ajustar el uso de memoria.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning; el modelo es generativo de imágenes, no un LLM conversacional.
- Capacidades multilingües: no disponibles (la model card no especifica idiomas).

## Casos de uso

- Prototipado de imágenes en Mac con Apple Silicon: la variante q4 (11,05 GB de descarga) permite generar imágenes 1024×1024 en equipos con 16 GB de memoria unificada sin depender de CUDA.
- Edición de imágenes con referencias múltiples: el modelo admite hasta 10 imágenes de referencia, útil para mantener consistencia de estilo o personaje en una serie de variaciones.
- Evaluación e investigación en generación de imágenes: al estar bajo licencia de investigación, encaja en experimentos académicos que comparen cuantizaciones (8 vs 6 vs 4 bits) sobre el mismo modelo base.
- Integración en Quantum Image Studio: los pesos están empaquetados con manifiestos quantum-model.json y hashes SHA-256, lo que facilita su instalación y verificación dentro de esa aplicación.
- Pruebas de calidad frente a cuantización: comparar la fidelidad de salida entre q8, q6 y q4 sobre un mismo prompt y semilla para medir la degradación introducida por la cuantización.
- Flujos de generación de imágenes offline en local: al ejecutarse con MLX en el dispositivo, no requiere enviar prompts ni imágenes a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Docencia y demostraciones: la licencia de investigación y la instalación guiada con aceptación de licencia (click-through) lo hacen apto para talleres y cursos sin riesgo de uso comercial inadvertido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB recomendados para las tres variantes (q8, q6 y q4), según la model card.
- Descarga en disco: 18,29 GB (q8), 14,67 GB (q6) o 11,05 GB (q4), más 1,35 GB de VAE y los archivos de tokenizer compartidos; el repositorio completo ocupa 41,28 GB.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para Apple Silicon (MLX). No se documenta soporte para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere Apple Silicon con al menos 16 GB de memoria unificada. No se especifican modelos concretos de chip (M1, M2, M3, M4) ni su rendimiento.
- Opciones de despliegue: exclusivamente Quantum Image Studio (Quantum Suite) a través de su almacén de modelos compartido. No es compatible como drop-in con PyTorch o diffusers; para esos entornos debe usarse el modelo original Qwen/Qwen-Image-2.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Memoria recomendada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Quantum-MLX (este) | Text-to-image + edición, MLX | 8/6/4 bits | 16 GB unificada | Qwen Research (no comercial) | Hugging Face, vía Quantum Suite |
| Qwen/Qwen-Image-2.1 (upstream) | Text-to-image + edición, PyTorch/diffusers | fp (sin cuantizar) | no disponible | Qwen Research (no comercial) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la comparación se limita al modelo upstream del que deriva esta conversión.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement permite únicamente uso de investigación o evaluación; cualquier uso comercial exige una licencia separada de Qwen (model-business@notice.qwencloud.com).
- No es una versión oficial de Qwen: es una conversión no oficial y no está respaldada por Qwen. No debe usarse "Qwen" como nombre principal de un trabajo derivado.
- Obligación de atribución: si los resultados o el modelo se usan para crear, entrenar, ajustar o mejorar un modelo de IA distribuido, debe mostrarse "Built with Qwen" o "Improved using Qwen" en su documentación.
- Dependencia de la aplicación: los pesos solo se cargan a través de Quantum Image Studio; no son utilizables directamente con diffusers ni PyTorch.
- Cuantización agresiva: las variantes q6 y q4 pueden degradar la fidelidad de las imágenes frente a q8; no se documentan métricas de esa degradación.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación visual; al ser un modelo generativo de imágenes, puede producir contenido inexacto o estereotipado.
- Idiomas soportados: no especificados, lo que impide garantizar un comportamiento multilingüe fiable en los prompts.
- Contexto: no se documenta la longitud de contexto del codificador de texto.
- Riesgo de reproducibilidad: aunque se publican hashes SHA-256 de los archivos upstream, no se detallan los parámetros exactos de muestreo más allá de los valores por defecto de la app (40 pasos, guidance 1.0).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/Qwen-Image-2.1-Quantum-MLX
- Modelo base upstream: https://huggingface.co/Qwen/Qwen-Image-2.1
- Commit upstream referenciado: https://huggingface.co/Qwen/Qwen-Image-2.1/tree/d26bb61231c349cf6b7896fa83353113880e1ba3
- Licencia (copia en el repositorio): https://huggingface.co/quantum-suite/Qwen-Image-2.1-Quantum-MLX/blob/main/LICENSE
- Contacto de licencias comerciales Qwen: model-business@notice.qwencloud.com
