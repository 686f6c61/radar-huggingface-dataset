# Outlier-Ai/Qwen3-32B-MLX-4bit

## Resumen

Outlier-Ai/Qwen3-32B-MLX-4bit es una conversión cuantizada a 4 bits, en formato MLX, del modelo Qwen/Qwen3-32B de Alibaba Qwen. La publica Outlier-Ai, autor de la aplicación Outlier para ejecutar modelos locales en macOS y Windows, y su objetivo es permitir la inferencia de un modelo de 32.000 millones de parámetros en Apple Silicon (series M1 a M4) mediante el framework MLX y Metal, sin depender de la nube.

El modelo base Qwen3-32B es un transformer denso orientado a generación de texto, razonamiento con modo de pensamiento y uso de herramientas (function calling). Esta conversión conserva las capacidades conversacionales y de razonamiento del original, con soporte declarado para 16 idiomas (incluido el español) y una licencia Apache 2.0 que facilita el uso comercial.

Su relevancia actual radica en que permite ejecutar un LLM de 32B en hardware de consumo de Apple con privacidad total y funcionamiento offline. El repositorio tiene un tamaño de 18,4 GB, coherente con una cuantización de 4 bits de un modelo de 32B, y se carga directamente con mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B); cuantizado a 4 bits para MLX |
| Parametros totales | 32B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | 4-bit (MLX 4bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX); tamaño del repo: 18,4 GB |

## Arquitectura y entrenamiento

Se trata de una conversión de cuantización, no de un entrenamiento nuevo. La arquitectura subyacente es la del Qwen3-32B original: un transformer denso de 32.000 millones de parámetros concapacidades de razonamiento (modo de pensamiento mediante etiquetas think), instrucciones y function calling. Outlier-Ai aplica una cuantización de 4 bits compatible con MLX, la librería de aprendizaje automático de Apple para Apple Silicon, lo que reduce el tamaño del modelo hasta los 18,4 GB del repositorio y permite su ejecución en GPU integradas mediante Metal.

No se dispone en la información proporcionada de detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, técnicas de RLHF o DPO) ni sobre innovaciones técnicas específicas de esta conversión. La model card indica que los números de rendimiento citados provienen de experimentos internos del autor y no de pruebas de release, por lo que no se incluyen aquí.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat e instruct.
- Razonamiento con modo de pensamiento (etiquetas think), herencia del modelo base Qwen3.
- Uso de herramientas y function calling (tool-use).
- Capacidades multilingües declaradas en 16 idiomas, incluido el español.
- Resumen y explicación de conceptos (los ejemplos de la model card incluyen conocimiento general, resumen de cuantización y explicación de MoE).
- Ejecución local y offline en Apple Silicon, sin envío de datos a la nube.
- No se declaran capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Asistente local de razonamiento en un Mac: el modelo puede resolver consultas complejas con modo de pensamiento activado, manteniendo todos los datos en el dispositivo gracias al despliegue offline con MLX y Metal.
- Automatización de flujos con function calling: al heredar el soporte de tool-use de Qwen3-32B, puede invocar funciones definidas por el desarrollador en aplicaciones de escritorio nativas para macOS.
- Atención al cliente multilingüe en local: el soporte de 16 idiomas (en, zh, es, fr, de, etc.) permite gestionar conversaciones en varios idiomas sin latencia de red ni costes de API por token.
- Privacidad en el procesamiento de documentos: resumen y extracción de información de textos confidenciales en Mac sin salida de datos a servidores externos.
- Entorno de desarrollo en Apple Silicon: prototipado de aplicaciones de IA generativa con mlx-lm (el comando de carga se incluye en la model card: `python -m mlx_lm.generate --model Outlier-Ai/Qwen3-32B-MLX-4bit`).
- Investigación con modelos locales de gran tamaño: evaluación de un 32B cuantizado a 4 bits en MacBook Pro o Mac Studio para estudios que requieren reproducibilidad sin conexión.
- Integración en la aplicación Outlier: la model card la menciona como app compatível con macOS y Windows para ejecutar modelos abiertos localmente, aunque señala expresamente que esta conversión no se distribuye dentro de la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte de que los números que pueda citar el autor proceden de experimentos internos, no de pruebas de release, y no los incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 18,4 GB, por lo que se requiere espacio de memoria unificada algo superior a esa cifra para cargar los pesos y la caché de contexto (no se publican cifras exactas de pico de memoria).
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4 según las etiquetas del repositorio); el modelo no está pensado para GPUs CUDA, al ser un formato MLX.
- Equipos de consumo: MacBook Pro y Mac Studio con suficiente memoria unificada (el tamaño del repo, 18,4 GB, sugiere configuraciones de 24 GB o más, aunque no se confirmó en la información disponible).
- Opciones de despliegue: mlx-lm (con el comando `python -m mlx_lm.generate`), mediante la librería `mlx` en Python y a través de la app Outlier en macOS (con `brew install --cask outlier-host/tap/outlier`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/Qwen3-32B-MLX-4bit | 32B (denso, 4-bit) | No disponible | No disponible | apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-32B (base) | 32B | No disponible | No disponible | apache-2.0 | Hugging Face |
| Outlier-Ai/Qwen3-14B-MLX-4bit | 14B (4-bit) | No disponible | No disponible | apache-2.0 | Hugging Face |
| Outlier-Ai/Qwen3-8B-MLX-4bit | 8B (4-bit) | No disponible | No disponible | apache-2.0 | Hugging Face |
| Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | 30B MoE (A3B) | No disponible | No disponible | apache-2.0 | Hugging Face |

Los tres primeros son conversiones de la misma familia Qwen3 en MLX 4-bit de menor tamaño; el cuarto es un modelo MoE orientado a código. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ellos.

## Limitaciones y advertencias

- Riesgo de alucinación inherente al modelo base Qwen3-32B; no se documentan estudios específicos para esta conversión.
- Cuantización a 4 bits: puede producir pérdida de precisión en tareas sensibles frente al modelo en precisión completa (no se publican evaluaciones comparativas).
- El documento advierte de que la cuantización puede alterar el comportamiento del modelo; no se indican tasas ni magnitudes de degradación.
- Las etiquetas del repositorio indican "out-of-scope parameter count unverified": el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos o VRAM a partir de él.
- La model card aclara que esta conversión no se distribuye dentro de la aplicación Outlier y que los números que el autor cite son de experimentos internos, no de pruebas de release.
- Licencia Apache 2.0 con herencia del modelo base; no se documentan restricciones adicionales de uso comercial en la información disponible.
- Longitud de contexto no especificada en la información proporcionada; se recomienda consultar la model card del modelo base para valores exactos antes de diseñar aplicaciones con ventanas largas.
- Soporte limitado al ecosistema MLX/Apple Silicon: no es directamente ejecutable en GPUs NVIDIA ni en entornos Linux estándar sin conversión previa.
- La lista de idiomas soportados (16 lenguas) procede de los metadatos; no se documentan evaluaciones de calidad por idioma.

## Enlaces

- [Hugging Face: Outlier-Ai/Qwen3-32B-MLX-4bit](https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit)
- [Modelo base: Qwen/Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B)
- [Outlier (aplicación)](https://outlier.host/)
- [Benchmarks de Outlier](https://outlier.host/data/)
- [Outlier-Nano-4B-MLX-4bit](https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit)
- [Outlier-Lite-9B-MLX-4bit](https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit)
- [Outlier-Quick-26B-MLX-4bit](https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit)
- [Outlier-Core-27B-MLX-4bit](https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit)
- [Qwen3-Coder-30B-A3B-Instruct-MLX-4bit](https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit)
- [Qwen3-14B-MLX-4bit](https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit)
- [Qwen3-8B-MLX-4bit](https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit)
