# Outlier-Ai/QwQ-32B-MLX-4bit

## Resumen

QwQ-32B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/QwQ-32B, un modelo de razonamiento de 32.763.876.352 parámetros desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la publica Outlier-Ai, un equipo centrado en inferencia local sobre Apple Silicon, y está pensada para ejecutarse en Macs con chips de la familia M (M1, M2, M3, M4) mediante el framework MLX y la librería mlx-lm.

El modelo base QwQ-32B es un transformer denso (no MoE) especializado en razonamiento explícito, con modo de pensamiento (etiquetas think) y entrenamiento orientado a matemáticas, lógica y código. Esta versión cuantizada reduce el peso del repositorio a 18,4 GB, lo que permite ejecutarlo en equipos de sobremesa con memoria unificada de 24 GB o más, sin necesidad de GPU dedicada ni de conexión a la nube.

La relevancia práctica de esta ficha radica en que traslada un modelo de razonamiento de escala 32B al entorno local de macOS: sin API keys, sin límites de uso y con privacidad total de los datos. La licencia Apache 2.0 del modelo base se hereda en esta conversión, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), con modo de razonamiento explícito |
| Parámetros totales | 32.763.876.352 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 4 bits (MLX), formato del repositorio |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen/QwQ-32B es un transformer denso de la familia Qwen2 con 32.763.876.352 parámetros, entrenado por el equipo Qwen de Alibaba. Está diseñado específicamente para razonamiento de varios pasos: genera cadenas de pensamiento antes de la respuesta final, empleando las etiquetas think para delimitar el bloque de razonamiento. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni las etapas de RLHF o DPO aplicadas al modelo original.

Esta publicación concreta es una conversión a 4 bits realizada con MLX, el framework de Apple para cómputo en chips de la serie M. La cuantización reduce el tamaño del repositorio a 18,4 GB y está optimizada para ejecución sobre Metal en macOS. No se han documentado en la información disponible innovaciones adicionales de decodificación especulativa ni variantes de atención; la conversión se limita a reproducir el comportamiento del modelo base bajo cuantización de 4 bits.

## Capacidades

- Generación de texto conversacional multi-turno con modo chat.
- Razonamiento explícito de varios pasos mediante cadenas de pensamiento (etiquetas think).
- Resolución de problemas matemáticos y de lógica (los ejemplos de la model card incluyen problemas de máquinas y artículos, cuadrículas lógicas y problemas de encuentro de trenes).
- Generación y razonamiento sobre código.
- Soporte multilingüe en 15 idiomas, incluidos español, inglés, chino, francés, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución totalmente local y offline sobre Apple Silicon, sin envío de datos a la nube.
- No se documenta en la información disponible soporte de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Razonamiento matemático local: resolver problemas de álgebra, aritmética y lógica paso a paso en un Mac, sin enviar los enunciados a servicios externos; el modo de pensamiento explícito facilita auditar la cadena de razonamiento.
- Asistencia privada en investigación: analizar documentos sensibles (datos clínicos, contratos, notas internas) con un modelo que se ejecuta íntegramente en el equipo, eliminando el riesgo de fuga de datos a terceros.
- Tutoría y explicación de conceptos: usar el modo de razonamiento para desglosar problemas de física, estadística o programación en pasos intermedios comprensibles para el estudiante.
- Prototipado de aplicaciones de IA sin coste de API: integrar el modelo vía mlx-lm en scripts locales para validar flujos conversacionales antes de migrar a un despliegue en servidor.
- Generación y revisión de código en el escritorio: asistencia para depurar fragmentos, explicar algoritmos o proponer implementaciones, aprovechando el contexto conversacional y el razonamiento paso a paso.
- Desarrollo de herramientas de escritorio para macOS: empaquetar el modelo en una app nativa (el propio autor ofrece Outlier para Mac) que funcione sin conexión en entornos con requisitos de confidencialidad.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la pérdida de calidad del 4-bit MLX frente al modelo original en tareas de razonamiento, útil para investigadores que estudian el impacto de la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras mencionadas provienen de experimentos internos del autor y no de sus pruebas de release, y no se incluyen tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 18,4 GB en 4 bits, por lo que se recomienda un mínimo de 24 GB de memoria unificada para dejar margen a la caché KV y al contexto; 32 GB o más es lo aconsejable para contextos largos.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para Apple Silicon (M1, M2, M3, M4) con ejecución sobre Metal.
- ¿Cabe en GPU de consumo? No en el sentido tradicional (NVIDIA/AMD); en Mac, sí en equipos con 24 GB o más de memoria unificada, como MacBook Pro de gama alta, Mac Studio y Mac mini con configuración ampliada. No es viable en MacBook Air de 8 GB o 16 GB.
- Opciones de despliegue: mlx-lm (CLI y API de Python), la app Outlier para macOS y cualquier runtime compatible con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwQ-32B-MLX-4bit (esta ficha) | 32,76 B | No disponible | 4 bits MLX | Apache 2.0 | Hugging Face, macOS/MLX |
| Qwen/QwQ-32B (original) | 32,76 B | No disponible | BF16 | Apache 2.0 | Hugging Face, GPU dedicada |
| DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit, mismo autor) | 7 B aprox. | No disponible | 4 bits MLX | No disponible | Hugging Face, macOS/MLX |
| Outlier-Core-27B (MLX 4-bit, mismo autor) | 27 B aprox. | No disponible | 4 bits MLX | No disponible | Hugging Face, macOS/MLX |

La comparación con el modelo original es la más directa: misma arquitectura y licencia, pero esta versión sacrifica precisión numérica (4 bits frente a BF16) a cambio de ejecutarse en hardware Apple. Frente a las alternativas del mismo autor, esta es la de mayor tamaño y, previsiblemente, la de mayor capacidad de razonamiento, aunque no se dispone de benchmarks que lo confirmen.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad del razonamiento en problemas complejos frente al modelo original en BF16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en dominios factuales y en cadenas de razonamiento largas donde un error temprano se propaga.
- La model card no documenta sesgos conocidos; al ser una conversión del modelo Qwen, hereda los sesgos del dataset de entrenamiento original, no detallado en la información disponible.
- La longitud de contexto no está especificada en la información proporcionada, lo que impide planificar cargas de documentos largos con garantías.
- El modelo solo se ejecuta en Apple Silicon con MLX; no es portable a GPU NVIDIA, AMD ni a entornos Linux/Windows sin reconversión.
- La model card advierte de que esta conversión no se distribuye dentro de la app Outlier y que las cifras del autor provienen de experimentos internos, no de pruebas de release.
- Aunque la licencia es Apache 2.0, conviene verificar la model card del modelo base Qwen/QwQ-32B para confirmar las condiciones exactas de uso comercial y atribución.
- El modelo está orientado a razonamiento y conversación; no se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/QwQ-32B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- App Outlier para macOS: https://outlier.host/
- Conversión DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversión Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Conversión Qwen2.5-Coder-7B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Conversión Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Conversión Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
