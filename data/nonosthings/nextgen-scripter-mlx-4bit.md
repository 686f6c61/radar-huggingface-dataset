# nonosthings/NextGen-Scripter-MLX-4bit

## Resumen

NextGen Scripter (MLX 4-bit) es un asistente de programación especializado de la familia NextGen, desarrollado por el usuario nonosthings y distribuido en Hugging Face. Deriva de Qwen/Qwen2.5-Coder-1.5B-Instruct mediante fine-tuning con LoRA y destilación desde mlx-community/Qwen2.5-Coder-7B-Instruct-4bit, y está pensado para generar, depurar y explicar código en lenguajes de programación convencionales además de un lenguaje propietario llamado NonoScript v1 (archivos `.nnw` de widgets y `.nnmm` de estados de ánimo musicales).

El modelo se distribuye cuantizado a 4 bits en formato MLX (pesos safetensors), con una ventana de contexto heredada de Qwen2.5-Coder-1.5B-Instruct y licencia Apache 2.0. Su relevancia radica en ser un ejemplo de destilación y adaptación ligera para un dominio muy concreto: la generación fiable de widgets NonoScript sobre una base de 1,5 mil millones de parámetros que puede ejecutarse en Apple Silicon sin necesidad de GPUs dedicadas.

La versión 2, publicada el 24 de diciembre de 2026, mejora notablemente la tasa de acierto en peticiones de widgets respecto a la versión 1 (38 de 60 frente a 2 de 60 en las pruebas del propio autor), manteniendo el rendimiento en preguntas de programación general (95 de 102 en ambas versiones).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decoder-only), base Qwen2.5-Coder-1.5B-Instruct |
| Parámetros totales | 1,5B (base declarada; el recuento del repo no está verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros. Sobre esa base se aplicó fine-tuning con LoRA usando pérdida enmascarada por prompt (prompt-masked loss), de modo que el modelo aprende únicamente a predecir las respuestas del asistente. La destilación se realizó tomando como profesor el modelo mlx-community/Qwen2.5-Coder-7B-Instruct-4bit. La versión 2 promedia los cambios LoRA de dos ejecuciones de entrenamiento, los fusiona en el modelo base y cuantiza el resultado a 4 bits.

El conjunto de datos de la versión 1 es nonosthings/NextGen-Scripter-Data, filtrado mediante comprobaciones automáticas: validación sintáctica para algunos lenguajes, tests unitarios para ejemplos de Python y JavaScript y un validador específico de NonoScript v1. La versión 2 añadió más ejemplos de widgets NonoScript, código y conversación cotidiana que no forman parte del dataset público. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de código en Python, Swift/SwiftUI, JavaScript, TypeScript, Rust, Go, C/C++, Java, Kotlin, SQL, Bash, HTML/CSS, Ruby, C#, PHP y Lua.
- Generación y validación de NonoScript v1: widgets (`.nnw`) y archivos de estado de ánimo musical (`.nnmm`).
- Diagnóstico y corrección de errores con explicación clara.
- Explicación concisa de algoritmos, características de lenguajes y arquitectura de software.
- Conversación en inglés con instrucciones de sistema recomendadas por el autor.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso con agentes en la información disponible.
- No se ha documentado capacidad de visión ni audio.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente de desarrollo para NonoScript: el modelo puede generar widgets `.nnw` y archivos `.nnmm` a partir de descripciones en inglés, usando el prompt de sistema recomendado por el autor para fijar el rol.
- Autocompletado y generación de código en editores locales sobre macOS: al estar cuantizado a 4 bits en formato MLX, se puede ejecutar con los paquetes de MLX en Apple Silicon sin GPU dedicada y ofrecer respuestas de baja latencia para sugerencias puntuales.
- Explicación de fragmentos de código en revisiones: el modelo responde a preguntas sobre algoritmos o características de un lenguaje con explicaciones breves, útil como apoyo dentro de un flujo de revisión de pull requests.
- Depuración asistida en scripting cotidiano: identificar errores de sintaxis o lógica en Python, JavaScript, Bash o SQL y sugerir correcciones, aprovechando que el training filtró ejemplos con comprobaciones sintácticas y tests unitarios.
- Generación de plantillas de código en pipelines de documentación: crear ejemplos de código en múltiples lenguajes para guías o tutoriales internos, con la advertencia de verificar cada fragmento por tratarse de un modelo de 1,5B.
- Experimentación en investigación sobre destilación ligera: el modelo sirve como caso de estudio reproducible de LoRA con pérdida enmascarada y agregación de dos ejecuciones para mejorar un dominio muy restringido.
- Clasificación y detección de peticiones fuera de dominio no está documentada, por lo que no es apto para moderación ni tareas sensibles sin capas de filtrado adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica resultados de pruebas propias con el modelo de 4 bits, comparando la versión 1 y la versión 2:

| Prueba | Versión 1 | Versión 2 |
|---|---|---|
| Peticiones de widget respondidas completamente correctas | 2 de 60 | 38 de 60 |
| Preguntas de programación | 95 de 102 | 95 de 102 |
| Mensajes ordinarios respondidos con un widget no deseado | 0 de 75 | 2 de 75 |

El autor advierte que estas pruebas se usaron para elegir la versión, por lo que los resultados en peticiones nuevas pueden ser inferiores.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,7 GB en disco, consistente con pesos a 4 bits de un modelo de 1,5B. La huella en memoria durante la inferencia depende de la longitud de contexto y de la implementación; no se proporciona cifra oficial.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1/M2/M3/M4). Para otras GPUs sería necesario convertir los pesos a otro formato, algo no documentado por el autor.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon con memoria unificada suficiente (orden de magnitud de pocos GB), según el tamaño del repo.
- Opciones de despliegue: la librería declarada es `mlx`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextGen Scripter MLX 4-bit (este modelo) | 1,5B (base) | no disponible | Pruebas propias del autor: 38/60 en peticiones de widget, 95/102 en preguntas de código | Apache 2.0 | MLX, 4 bits |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible en esta búsqueda | no disponible | Apache 2.0 | safetensors |
| mlx-community/Qwen2.5-Coder-7B-Instruct-4bit (profesor) | 7B | no disponible en esta búsqueda | no disponible | Apache 2.0 | MLX, 4 bits |

## Limitaciones y advertencias

- Modelo pequeño (1,5B): puede equivocarse en hechos, código y widgets; el autor recomienda verificar las respuestas.
- Riesgo de alucinación evidente en datos factuales y en APIs poco comunes.
- No es seguro como sistema de apoyo en crisis: puede dar respuestas dañinas ante mensajes sobre suicidio o autolesión. Las aplicaciones que lo integren deben detectar esos mensajes y mostrar recursos de ayuda.
- Idiomas: solo inglés; no se documenta soporte para castellano ni otros idiomas.
- En mensajes conversacionales ordinarios puede activar una respuesta de tipo widget en aproximadamente 2 de cada 75 casos (según las pruebas del autor).
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de atribución y avisos.
- La cuantización a 4 bits puede introducir degradación de calidad frente al modelo base sin cuantizar; no se proporciona una comparación publicada.
- El recuento de parámetros del repositorio no está verificado por Hugging Face; no debe inferirse el tamaño exacto de los pesos a partir de él.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; los flujos que dependan de ello deberán implementarse a nivel de aplicación.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/nonosthings/NextGen-Scripter-MLX-4bit
- Perfil del autor: https://huggingface.co/nonosthings
- Dataset: https://huggingface.co/datasets/nonosthings/NextGen-Scripter-Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo profesor: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
