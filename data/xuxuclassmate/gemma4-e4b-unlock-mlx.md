# XuXuClassMate/gemma4-e4b-unlock-mlx

## Resumen

Gemma4-e4b-unlock-mlx es una versión modificada del modelo google/gemma-4-E4B-it, publicada por el usuario XuXuClassMate en Hugging Face. Se trata de un modelo de lenguaje de aproximadamente 7.941 millones de parámetros, distribuido en formato MLX de 4 bits y orientado a la inferencia en Apple Silicon. La modificación principal consiste en la eliminación de los mecanismos de rechazo (refusal removal), etiquetada por el autor como "abliterated" y "uncensored", de modo que el modelo responde a peticiones que el modelo base tendería a declinar.

El modelo hereda la arquitectura del Gemma 4 E4B-it de Google, pero se redistribuye en pesos MLX cuantizados a 4 bits, lo que reduce el peso del repositorio a 5,8 GB y lo hace viable en equipos con memoria unificada de Apple. La licencia declarada es Apache 2.0, aunque el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo.

Su relevancia es doble: por un lado, ofrece una vía de ejecución local en Apple Silicon de un modelo de la familia Gemma 4; por otro, ilustra las implicaciones de las técnicas de "abliteration" sobre los filtros de seguridad del modelo original, un aspecto crítico para cualquier evaluaciación en producción. La información pública disponible sobre el proceso de entrenamiento y los benchmarks es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/gemma-4-E4B-it; familia Gemma 4) |
| Parámetros totales | 7.941.100.874 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (formato MLX) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de que el modelo deriva de google/gemma-4-E4B-it. La nomenclatura "E4B" en la familia Gemma sugiere una variante eficiente de 4B, pero los pesos reales del repositorio suman 7.941.100.874 parámetros, por lo que el dato de arquitectura concreta (transformer denso, MoE o híbrido) no está confirmado en la información proporcionada. El modelo se distribuye en formato MLX cuantizado a 4 bits, pensado para el framework MLX de Apple.

Respecto al entrenamiento, no hay datos publicados sobre el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La modificación declarada por el autor es la eliminación de rechazos ("refusal removal" / "abliterated"), una técnica que altera los pesos para suprimir la dirección de activación asociada a las respuestas de negativa, sin reentrenamiento supervisado documentado. No se especifica qué capas se modificaron ni el método exacto empleado.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Respuesta a peticiones que el modelo base rechazaría, por la eliminación de los mecanismos de rechazo.
- Razonamiento y generación de código: capacidades heredadas del modelo base Gemma 4 E4B-it, aunque no se documentan evaluaciones específicas tras la modificación.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües limitadas a los idiomas declarados (en, zh).
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX de 4 bits y los 5,8 GB del repositorio permiten ejecutar el modelo en equipos con memoria unificada de 16 GB o superior, sin GPU dedicada.
- Experimentación con modelos sin filtros de rechazo: útil en investigación sobre alineación y seguridad para estudiar el comportamiento de modelos "abliterated" frente a sus versiones originales.
- Prototipado de asistentes conversacionales en inglés y chino: el modelo puede mantener diálogos multi-turno, aunque la ventana de contexto no está documentada.
- Evaluación comparativa de cuantización: sirve para medir la degradación de calidad de la versión 4-bit MLX frente al modelo base en tareas de generación.
- Generación de texto creativo sin restricciones temáticas: escenarios donde el modelo base declinaría por políticas de contenido.
- Docencia y demostraciones de técnicas de modificación de pesos: ejemplo práctico de abliteration y su efecto sobre las respuestas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 5,8 GB en 4 bits; se recomienda al menos 8-10 GB de memoria unificada para la inferencia con margen para el contexto.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; el formato MLX no está pensado para GPU NVIDIA.
- ¿Cabe en GPU consumer? Sí, en equipos Apple con 16 GB o más de memoria unificada; no aplica a GPU consumer NVIDIA por el formato MLX.
- Opciones de despliegue: framework MLX (mlx-lm) en macOS; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XuXuClassMate/gemma4-e4b-unlock-mlx | 7.941 M | No disponible | Apache 2.0 | MLX 4 bits | Eliminación de rechazos, solo Apple Silicon |
| google/gemma-4-E4B-it | No disponible | No disponible | Términos de Gemma (gated) | safetensors | Modelo base original, con filtros de seguridad |
| Modelos Gemma de generaciones previas | Variable | Variable | Términos de Gemma | safetensors, GGUF | Alternativas con ecosistema de despliegue más amplio |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos suprime los filtros de seguridad del modelo base; el modelo puede generar contenido dañino, ilegal o inexacto sin advertirlo.
- Riesgo elevado de alucinación, agravado por la cuantización a 4 bits y por la falta de evaluaciones publicadas tras la modificación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible, lo que dificulta planificar casos de uso con documentos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de descargas.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base google/gemma-4-E4B-it está sujeto a los términos de uso de Gemma; conviene verificar la compatibilidad antes de un uso comercial.
- Solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad con herramientas de despliegue estándar en servidores.
- No recomendado para producción en entornos donde se exija moderación de contenido o trazabilidad de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XuXuClassMate/gemma4-e4b-unlock-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Framework MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
