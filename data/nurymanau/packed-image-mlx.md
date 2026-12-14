# Nurymanau/Packed-Image-MLX

## Resumen

Packed-Image-MLX es un paquete experimental de inferencia para generación de imágenes texto-a-imagen sobre Apple Silicon, publicado por el usuario Nurymanau. No se trata de un modelo entrenado desde cero, sino de un port de ejecución del transformer de imágenes Qwen-Image-2.1 (en su cuantización Q4_K_M de Unsloth) junto con el codificador de texto Qwen3-VL-8B-Instruct en UD-Q4_K_XL, adaptado a las clases de arquitectura de MFLUX y a los kernels Metal de mlx-kquant. El objetivo es permitir la generación local de imágenes en un Mac con memoria unificada, algo que los cargadores estándar de MLX o MFLUX no permiten con estos pesos empaquetados.

El repositorio ocupa 9,5 GB e incluye aproximadamente 9,52 GB de pesos, un script de inferencia en Python listo para ejecutar, instrucciones de instalación y ejemplos de salida. El autor lo ha validado en un MacBook Air M3 con 16 GB de memoria unificada generando imágenes de 512 × 512 píxeles. Los tensores empaquetados se copian byte a byte desde los ficheros GGUF fijados de Unsloth, sin reentrenamiento ni segunda pasada de cuantización.

La relevancia de esta ficha es acotada: se trata de un artefacto de ingeniería de despliegue, no de un modelo nuevo, con licencia Qwen Research (uso no comercial) y estado explícitamente experimental. Solo está cualificada la modalidad texto-a-imagen; edición de imágenes, LoRA, otras cuantizaciones, otras resoluciones y otro hardware quedan sin validar según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para imágenes (Qwen-Image-2.1) con codificador de texto Qwen3-VL-8B; ejecución sobre clases MFLUX y kernels Metal mlx-kquant |
| Parametros totales | no disponible (los tensores de inferencia exportados suman 8.831.774.720 bytes antes de VAE, tokenizador y metadatos; el recuento de elementos de los tensores U8 empaquetados no equivale al número de parámetros lógicos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M para el transformer de imágenes; UD-Q4_K_XL para el codificador de texto; codecs GGUF mixtos dentro del pipeline MLX |
| Idiomas soportados | en |
| Licencia | qwen-research (Qwen Research License Agreement, con restricción de uso no comercial para investigación y evaluación); el codificador de texto conserva Apache-2.0; el código adaptador y las dependencias tienen sus propias licencias |
| Formato de pesos | safetensors empaquetados y fragmentados (formato empaquetado propio, no compatible con el cargador afín estándar de MFLUX); VAE en vae.safetensors; tokenizador en tokenizer.json |

## Arquitectura y entrenamiento

El paquete no implica entrenamiento alguno. Los tensores se copian byte a byte desde los GGUF fijados de Unsloth (Qwen-Image-2.1 Q4_K_M para el transformer de imágenes y Qwen3-VL-8B UD-Q4_K_XL para el codificador de texto), y se remapean de forma exacta al espacio de tensores de MLX, incluidas las matrices fusionadas gate/up. La innovación técnica es de despliegue: codecs GGUF mixtos dentro de un pipeline de generación de imágenes en MLX, un codificador de texto con streaming por capas y un transformer de imágenes residente en memoria, safetensors empaquetados sin pérdida y fragmentados, hashes de origen con verificador, y un runner con guardas de memoria y comprobaciones independientes de codec y bloque.

El runtime validado es Python 3.11, MLX 0.32.1, mlx-kquant 0.4.13, arquitectura MFLUX 0.20.0 fijada a un commit concreto y macOS 26.6.2. El VAE y el tokenizador originales se incluyen como activos separados sin modificar, y la cabeza de logits del codificador, no utilizada en inferencia, se excluye explícitamente. No se dispone de datos sobre composición del dataset de entrenamiento ni sobre fases de RLHF o DPO, ya que corresponden al modelo base upstream y no se detallan en la información disponible.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en inglés, con el transformer Qwen-Image-2.1 y el codificador de texto Qwen3-VL-8B.
- Renderizado de texto dentro de la imagen (lettering), ilustrado en los ejemplos del repositorio con una generación de 16 pasos.
- Generación de imágenes de producto, ilustrada con un ejemplo de 40 pasos.
- Control del número de pasos de muestreo y del tamaño de salida mediante argumentos del runner (validado a 512 × 512 y 40 pasos).
- VAE tiling para reducir el pico de memoria durante la decodificación.
- Verificación de integridad de los ficheros descargados mediante SHA256SUMS y verificador incluido.
- Inferencia GGUF directa, reconstrucción de artefactos y verificación, según USAGE.md.
- No cualificado: edición de imágenes, LoRA, otras cuantizaciones, otras resoluciones y otro hardware.

## Casos de uso

- Prototipado local de generación de imágenes en un Mac: el paquete permite ejecutar Qwen-Image-2.1 en un MacBook Air M3 con 16 GB de memoria unificada a 512 × 512, sin GPU dedicada ni servicios en la nube, usando el runner incluido.
- Evaluación de investigación de modelos de difusión: al estar bajo licencia Qwen Research con restricción no comercial, encaja en entornos académicos que necesiten comparar la salida del modelo con los GGUF originales, como hace el documento QUALITY.md con tres prompts.
- Pruebas de portabilidad de kernels Metal: sirve para validar codecs GGUF mixtos y kernels mlx-kquant en pipelines de generación de imágenes, con comprobaciones independientes de codec y bloque.
- Generación de material gráfico con texto integrado: el ejemplo de lettering a 16 pasos demuestra el uso para rótulos o carteles sencillos en flujos de trabajo locales.
- Reproducción de experimentos con artefactos verificables: los hashes de origen, el verificador y los ejemplos reproducibles permiten auditar que los pesos ejecutados coinciden con los GGUF fijados de Unsloth.
- Medición de optimización del codificador de texto: el documento OPTIMIZATION.md y el runner con guardas de memoria permiten medir el efecto del streaming por capas del codificador en el consumo de memoria unificada.
- Docencia y demostraciones offline: al incluir el runner y las fuentes de verificación en la misma carpeta de descarga, no requiere acceso a GitHub para funcionar, lo que simplifica entornos con conectividad restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio aporta mediciones de ejecución (RESULTS.md) y una comparación cualitativa de tres prompts frente al GGUF original (QUALITY.md), pero no incluye métricas estándar como FID, CLIP score, MMLU o HumanEval. El autor declara explícitamente que una imagen completada demuestra una configuración en un Mac concreto y no constituye una garantía universal de calidad, velocidad ni ausencia de swap.

## Requisitos de hardware

- Descarga e instalación: unos 9,52 GB de pesos; el repositorio completo ocupa 9,5 GB.
- Memoria unificada: validado en un MacBook Air M3 con 16 GB; el codificador de texto se ejecuta con streaming por capas y el transformer de imágenes permanece residente, con guardas de memoria en el runner.
- GPU: Apple Silicon con soporte Metal; no se documentan requisitos para GPU NVIDIA o AMD.
- Consumer GPU: no aplica en el sentido habitual; el objetivo es hardware Apple Silicon, no tarjetas gráficas dedicadas.
- Despliegue: runner propio en Python 3.11 con MLX 0.32.1, mlx-kquant 0.4.13 y MFLUX 0.20.0 fijado a un commit; no es un modelo que se pueda cargar directamente con el loader afín estándar de MLX o MFLUX, ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Resolución y pasos validados: 512 × 512 con 40 pasos y VAE tiling; el ejemplo de lettering usa 16 pasos.
- Latencia y throughput: no disponible; el benchmark.py acepta un timeout de 1800 segundos, pero no se publican cifras de latencia ni de imágenes por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y backend | Licencia | Estado |
|---|---|---|---|---|---|
| Packed-Image-MLX (este paquete) | no disponible (8.831.774.720 bytes de tensores de inferencia) | no disponible | Safetensors empaquetados, MLX y kernels Metal | qwen-research (no comercial) | Experimental; solo texto-a-imagen validado |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | Pesos originales del modelo base | qwen-research | Modelo upstream de referencia |
| unsloth/Qwen-Image-2.1-GGUF | no disponible | no disponible | GGUF (Q4_K_M entre otras) | qwen-research | Cuantización de origen usada por este paquete |
| unsloth/Qwen3-VL-8B-Instruct-GGUF | 8B (según denominación del modelo) | no disponible | GGUF (UD-Q4_K_XL entre otras) | Apache-2.0 | Codificador de texto de origen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, por lo que la comparación se limita a formato, licencia y estado de validación.

## Limitaciones y advertencias

- Licencia Qwen Research con restricción de uso no comercial para investigación y evaluación; el uso comercial requiere una licencia upstream separada. La licencia MIT del adaptador no autoriza el uso comercial del modelo de imágenes.
- Estado experimental declarado por el autor: no es un modelo drop-in para los cargadores estándar de MLX o MFLUX y requiere el runner incluido y kernels personalizados.
- Solo está cualificada la modalidad texto-a-imagen; edición de imágenes, LoRA, otras cuantizaciones, otras resoluciones y otro hardware quedan sin validar.
- Validación en una única configuración de hardware (MacBook Air M3, 16 GB, macOS 26.6.2) y a una única resolución (512 × 512); no hay garantía de calidad, velocidad ni ausencia de swap en otros equipos.
- Idiomas: solo inglés según la model card, lo que limita los prompts en castellano.
- Riesgo de alucinación visual y de errores en el texto renderizado dentro de la imagen; no se documentan evaluaciones cuantitativas de fidelidad al prompt.
- Sesgos conocidos: no disponible; no se documenta ninguna evaluación de sesgos del modelo base ni del paquete.
- El recuento de elementos de los tensores U8 empaquetados no debe interpretarse como número de parámetros lógicos del modelo.
- El autor no reclama ser la primera implementación ni superior a otros backends; las cifras de rendimiento publicadas son mediciones puntuales de un solo equipo.
- Dependencias fijadas a versiones y commits concretos (MLX 0.32.1, mlx-kquant 0.4.13, MFLUX 0.20.0); cambios de versión pueden romper la ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nurymanau/Packed-Image-MLX
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Cuantización GGUF de origen del transformer: https://huggingface.co/unsloth/Qwen-Image-2.1-GGUF
- Cuantización GGUF del codificador de texto: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Licencia del modelo de imágenes (MODEL-LICENSE): https://huggingface.co/Nurymanau/Qwen-Image-2.1-Q4_K_M-MLX/blob/main/MODEL-LICENSE
- Repositorio MFLUX (commit fijado): https://github.com/mflux-community/mflux
- Documentación de uso (USAGE.md), resultados (RESULTS.md), calidad (QUALITY.md), optimización (OPTIMIZATION.md) y atribución (NOTICE.md): incluidos en la carpeta del modelo en Hugging Face.
