# Outlier-Ai/Qwen3-8B-MLX-4bit

## Resumen

Qwen3-8B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen3-8B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la publica Outlier-Ai, un equipo que distribuye versiones optimizadas para Apple Silicon y mantiene una aplicación macOS de inferencia local llamada Outlier. El objetivo es permitir ejecutar un modelo de 8.190 millones de parámetros en chips de Apple (M1, M2, M3, M4) con memoria unificada, sin conexión a la nube y sin claves de API.

El modelo base Qwen3-8B es un transformer denso con modo de razonamiento explícito (etiquetas think), soporte de tool calling y capacidades multilingües en 15 idiomas, incluyendo el castellano. Esta conversión conserva esas capacidades pero reduce el peso del repositorio a 4,6 GB mediante cuantización de 4 bits, lo que la hace viable en equipos con 8-16 GB de memoria unificada.

La relevancia actual radica en la combinación de tres factores: licencia Apache 2.0 (uso comercial sin restricciones), inferencia totalmente local y privada, y un tamaño que cabe en portátiles de consumo. Es una opción práctica para desarrolladores que necesitan un asistente conversacional con razonamiento y function calling sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), conversión MLX |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX), safetensors |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 4,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de 8.190 millones de parámetros. Esta ficha describe la conversión a MLX 4-bit, no el entrenamiento original: los detalles de composición del dataset, número de tokens y fases de alineación (RLHF/DPO) pertenecen a la model card de Qwen/Qwen3-8B y no se incluyen en la información proporcionada para esta conversión.

La innovación técnica de esta publicación es la cuantización a 4 bits en el formato MLX, diseñado específicamente para el framework MLX de Apple y el backend Metal. Esto permite cargar el modelo con `mlx-lm` y ejecutarlo en memoria unificada de chips Apple Silicon. La model card no detalla el esquema exacto de cuantización (group size, bits por grupo) ni si se aplicaron técnicas de calibración específicas. El modelo base incorpora modo de razonamiento con etiquetas think, que la conversión hereda.

## Capacidades

- Generación de texto conversacional multi-turno en 15 idiomas, incluido el castellano.
- Razonamiento explícito mediante modo thinking (etiquetas think), heredado del modelo base.
- Soporte de tool calling y function calling, según los tags de la model card.
- Capacidades de agente y razonamiento multi-paso, derivadas del modelo base Qwen3.
- Ejecución totalmente local y offline en macOS, sin claves de API ni límites de uso.
- Inferencia privada: los datos no salen del equipo del usuario.
- Integración con `mlx-lm` para generación por línea de comandos o vía API Python.
- Compatibilidad con la aplicación Outlier para Mac como frontend de inferencia.

## Casos de uso

- Asistente conversacional privado en portátil: un desarrollador puede ejecutar el modelo en un MacBook con 16 GB de memoria unificada para mantener conversaciones multi-turno sin enviar datos a la nube, útil en entornos con requisitos de confidencialidad.
- Automatización de tareas de oficina en local: resumen de documentos, redacción de correos y extracción de información en castellano, aprovechando el soporte multilingüe y la licencia Apache 2.0 para uso comercial interno.
- Prototipado de agentes con tool calling: el modelo puede integrarse en flujos que invocan funciones locales (lectura de ficheros, consultas a bases de datos) durante el desarrollo, sin coste por token ni latencia de red.
- Desarrollo de aplicaciones macOS con IA embebida: al estar en formato MLX, se puede empaquetar dentro de una app nativa para Mac y distribuirla con inferencia on-device.
- Análisis de código y asistencia a la programación en local: el modelo base Qwen3 tiene capacidades de código; esta conversión permite usarlo en un IDE o terminal sin conexión, adecuado para repositorios sensibles.
- Educación e investigación: investigadores pueden estudiar el comportamiento de un modelo de 8B con modo de razonamiento en hardware de consumo, sin infraestructura GPU dedicada.
- Evaluación de cuantización: sirve como referencia práctica para medir la degradación de calidad de un modelo de 8B al pasar a 4 bits en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las cifras de sus experimentos internos no provienen de tests de release y no las incluye para esta conversión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,6 GB en 4 bits; se recomienda al menos 8 GB de memoria unificada para la carga del modelo y margen para el contexto, y 16 GB para uso cómodo con contextos largos.
- Hardware objetivo: chips Apple Silicon M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio), según los tags de la model card.
- GPU dedicadas (A100, H100, RTX 4090): no es el formato objetivo; el modelo está empaquetado para MLX y Metal, no para CUDA.
- Cabe en GPU de consumo Apple: sí, en equipos con memoria unificada suficiente; no está pensado para GPUs discretas de consumo.
- Opciones de despliegue: `mlx-lm` (línea de comandos y API Python), aplicación Outlier para macOS (instalable vía `brew install --cask outlier-host/tap/outlier`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-MLX-4bit (este) | 8,19 B | no disponible | MLX 4-bit | Apache 2.0 | Optimizado para Apple Silicon |
| Qwen3-8B (original) | 8,19 B | no disponible | safetensors (BF16/FP16) | Apache 2.0 | Referencia de calidad sin cuantizar; requiere más memoria |
| Qwen3-14B (MLX 4-bit, Outlier-Ai) | 14 B aprox. | no disponible | MLX 4-bit | Apache 2.0 | Misma familia, mayor tamaño y coste de memoria |
| Qwen3-32B (MLX 4-bit, Outlier-Ai) | 32 B aprox. | no disponible | MLX 4-bit | Apache 2.0 | Requiere equipos con más memoria unificada |

No se dispone de datos de rendimiento comparativo en la información proporcionada para cuantificar diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la precisión en tareas de razonamiento matemático y generación de código frente al modelo original en BF16; no se han publicado métricas que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente al modelo base; no debe usarse como fuente de verdad sin verificación en dominios críticos.
- La longitud de contexto no se especifica en la información disponible; conviene consultar la model card del modelo base antes de diseñar flujos con contextos largos.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en CUDA, ROCm ni en GPUs discretas sin reconversión.
- La model card advierte que esta conversión no se distribuye dentro de la aplicación Outlier y que las cifras mencionadas provienen de experimentos internos, no de tests de release.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y las obligaciones de atribución.
- El rendimiento multilingüe puede ser desigual entre los 15 idiomas declarados; el castellano está soportado, pero no se aportan evaluaciones específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Aplicación Outlier para Mac: https://outlier.host/
- Conversión Qwen3-14B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Conversión Qwen3-32B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit
- Conversión Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier-Lite-9B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier-Quick-26B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
