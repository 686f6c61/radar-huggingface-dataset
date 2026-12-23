# Outlier-Ai/QwQ-32B-MLX-4bit

## Resumen

QwQ-32B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/QwQ-32B, publicada por Outlier-Ai para su ejecución local en Apple Silicon (M1, M2, M3, M4). El modelo base es un transformer de 32.000 millones de parámetros entrenado específicamente para razonamiento con cadena de pensamiento (chain-of-thought), orientado a tareas matemáticas, lógicas y de programación.

La conversión mantiene la licencia Apache 2.0 del modelo original y emplea el framework MLX de Apple con aceleración Metal, lo que permite inferencia offline sin nube en equipos macOS. El modelo hereda la arquitectura Qwen2 del original y está pensado para aplicaciones de razonamiento en el borde (edge AI) sobre hardware de consumo.

Es relevante porque permite ejecutar un modelo de razonamiento de 32B en un Mac con memoria unificada, manteniendo el modo de razonamiento con etiquetas think del modelo original. La model card indica que la conversión no se distribuye en la aplicación Outlier y que las cifras publicadas proceden de experimentos internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), modelo base Qwen/QwQ-32B |
| Parametros totales | 32.000 millones (tamaño nominal del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), safetensors |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen/QwQ-32B es un transformer de tipo Qwen2 con 32.000 millones de parámetros, entrenado con refuerzo (RL) para razonamiento multi-paso y cadena de pensamiento. La versión publicada por Outlier-Ai es una cuantización a 4 bits realizada con MLX, orientada a inferencia en Apple Silicon mediante Metal. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación destacable de esta ficha es la cuantización MLX 4-bit, que reduce el tamaño del repositorio a 18,4 GB y permite cargar el modelo con `mlx-lm` en Macs con memoria unificada suficiente. El modelo conserva el modo de razonamiento del original, que emplea etiquetas think para separar el proceso de pensamiento de la respuesta final.

## Capacidades

- Generación de texto y razonamiento multi-paso con cadena de pensamiento (modo thinking con etiquetas think).
- Razonamiento matemático y resolución de problemas verbales y lógicos.
- Generación y análisis de código.
- Conversación multi-turno en formato chat/instruct.
- Capacidades multilingües en 15 idiomas (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco).
- Ejecución local y offline en Apple Silicon sin dependencia de la nube.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento matemático local: el modelo puede resolver problemas verbales y de lógica paso a paso con el modo thinking, útil para estudiantes o desarrolladores que necesitan cálculos razonados sin enviar datos a la nube.
- Asistente de programación en Mac: integrado con `mlx-lm` en un flujo de trabajo de desarrollo, puede generar y explicar código en local, manteniendo la privacidad del repositorio.
- Análisis de problemas lógicos y de planificación: su entrenamiento en cadena de pensamiento lo hace adecuado para descomponer tareas complejas en pasos verificables.
- Procesamiento de documentos multilingües: con soporte para 15 idiomas, puede resumir o traducir contenido en español, inglés, chino, francés y otros sin salir del equipo.
- Prototipado de agentes de razonamiento en el borde: sirve como banco de pruebas para pipelines de razonamiento multi-paso en hardware de consumo antes de escalar a servidores.
- Chat conversacional privado: al ejecutarse offline en macOS, es adecuado para conversaciones con datos sensibles que no deben salir del dispositivo.
- Evaluación de cuantizaciones: útil para investigadores que comparan el impacto de la cuantización 4-bit MLX frente al modelo original en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras mencionadas proceden de experimentos internos de Outlier y no de pruebas de release, pero no incluye tablas de resultados.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 18,4 GB en pesos 4-bit; se recomienda al menos 24 GB de memoria unificada para cargar el modelo con margen para el contexto y el runtime de MLX.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 con memoria unificada; el modelo está etiquetado para MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Cabe en GPU de consumo: sí, en Macs con 24 GB o más de memoria unificada; no está pensado para GPU NVIDIA consumer con menos VRAM.
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX), con el comando `python -m mlx_lm.generate --model Outlier-Ai/QwQ-32B-MLX-4bit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/QwQ-32B-MLX-4bit | 32B (4-bit) | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (55 descargas) |
| Qwen/QwQ-32B (original) | 32B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | 7B (4-bit) | no disponible | MLX safetensors | no disponible | Hugging Face (1.932 descargas) |
| Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | 30B MoE (4-bit) | no disponible | MLX safetensors | no disponible | Hugging Face (1.598 descargas) |

La comparativa se limita a conversiones del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización 4-bit puede degradar la precisión en tareas de razonamiento matemático y lógico frente al modelo original en precisión completa; no se han publicado evaluaciones comparativas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en problemas matemáticos complejos y contextos largos.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo está optimizado exclusivamente para Apple Silicon (MLX/Metal); no es directamente ejecutable en GPU NVIDIA o CPU genérica sin reconversión.
- La model card advierte de que la conversión no se distribuye en la aplicación Outlier y que las cifras proceden de experimentos internos, no de pruebas de release.
- Aunque la licencia es Apache 2.0 (permite uso comercial), se recomienda revisar la model card del modelo base Qwen/QwQ-32B para confirmar condiciones adicionales.
- El número de descargas (55) y likes (0) es bajo, por lo que la validación comunitaria de la conversión es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/QwQ-32B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Aplicación Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- Conversión DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversión Qwen3-Coder-30B-A3B-Instruct: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Conversión Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Outlier-Core-27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
