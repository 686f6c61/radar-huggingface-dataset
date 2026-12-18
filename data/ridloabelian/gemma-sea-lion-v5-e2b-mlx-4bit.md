# ridloabelian/Gemma-SEA-LION-v5-E2B-MLX-4bit

## Resumen

Gemma-SEA-LION-v5-E2B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo aisingapore/Gemma-SEA-LION-v5-E2B, desarrollado por AI Singapore. Se trata de un modelo multimodal (pipeline any-to-any) basado en la arquitectura Gemma 4, con 5.100 millones de parámetros totales y 2.300 millones de parámetros activos, lo que indica un diseño de mezcla de expertos (MoE). El modelo está orientado a las lenguas del sudeste asiático y cubre inglés, chino, birmano, indonesio, filipino, malayo, tamil, tailandés y vietnamita.

La relevancia de esta conversión reside en que permite ejecutar un modelo de 128.000 tokens de contexto en Apple Silicon (M1-M4) con un peso en disco de aproximadamente 3,31 GB, gracias a la cuantización afín de 4 bits con `group_size=64` realizada mediante `mlx-vlm`. El repositorio incluye verificaciones de integridad (`checksums.sha256`) y un registro de prueba de humo (`mlx_smoke_test.txt`), lo que aporta trazabilidad al proceso de cuantización.

La licencia MIT del modelo base se mantiene en esta conversión comunitaria, lo que facilita su uso comercial y su integración en aplicaciones locales sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, any-to-any); diseño MoE segun parametros activos |
| Parametros totales | 5,1 B |
| Parametros activos | 2,3 B |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 4-bit afín MLX (`group_size=64`) |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 con un pipeline any-to-any, lo que implica soporte multimodal de entrada y salida. La relación entre 5,1 B de parámetros totales y 2,3 B activos confirma un diseño de mezcla de expertos (MoE) en el que solo una fracción de los parámetros se activa por token, reduciendo el coste computacional en inferencia. El contexto de 128.000 tokens permite procesar documentos extensos y conversaciones multi-turno largas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización de este repositorio se realizó con `mlx-vlm` en un host Linux y se validó con una prueba de humo en indonesio, cuyo resultado se incluye en el repositorio.

## Capacidades

- Generación de texto y razonamiento en nueve idiomas, con especial énfasis en lenguas del sudeste asiático (indonesio, malayo, filipino, tailandés, vietnamita, birmano, tamil) además de inglés y chino.
- Pipeline any-to-any, lo que indica capacidades multimodales de entrada y salida (visión y texto), aunque la model card no detalla la modalidad exacta.
- Contexto largo de 128.000 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de conexión a internet.
- No se ha documentado en la información disponible soporte explícito de tool calling, function calling ni modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Atención al cliente en indonesio o malayo: el modelo puede gestionar conversaciones multi-turno con hasta 128.000 tokens de contexto, manteniendo el historial completo de la interacción en local y sin enviar datos sensibles a servidores externos.
- Procesamiento de documentos locales en portátiles Apple Silicon: con 3,31 GB en disco y cuantización de 4 bits, es viable resumir o extraer información de contratos y expedientes en un MacBook M1-M4 sin conexión.
- Aplicaciones multilingües para el sudeste asiático: cubre nueve idiomas, lo que permite clasificar, traducir o generar contenido para mercados de Indonesia, Malasia, Filipinas, Tailandia, Vietnam y Birmania desde un único modelo.
- Asistentes offline para trabajo de campo: al no requerir internet, resulta adecuado para entornos con conectividad limitada donde se necesite asistencia en lengua local.
- Prototipado de aplicaciones multimodales: el pipeline any-to-any permite experimentar con entradas y salidas mixtas (texto e imagen) en un entorno de desarrollo local.
- Educación y formación en idiomas regionales: generación de explicaciones y material didáctico en tamil, birmano o tailandés con un modelo de licencia MIT que puede desplegarse en aulas sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: aproximadamente 3,31 GB de pesos en safetensors en disco; el tamaño del repositorio es de 3,6 GB.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (requisito del formato MLX); no es ejecutable en GPU NVIDIA o AMD sin reconversión.
- Cabe en equipos consumer: sí, en cualquier Mac con chip de la serie M y al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-vlm` (biblioteca oficial para inferencia MLX); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es específico de MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v5-E2B-MLX-4bit (este) | 5,1 B totales / 2,3 B activos | 128.000 | MIT | MLX 4-bit | Hugging Face |
| aisingapore/Gemma-SEA-LION-v5-E2B (base) | 5,1 B totales / 2,3 B activos | 128.000 | MIT | safetensors (precisión completa) | Hugging Face |
| Otros modelos SEA-LION de AI Singapore | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta cuantización, ya que la información disponible no incluye datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, puede producirse una degradación de calidad frente al modelo base en tareas de razonamiento complejo o generación precisa.
- No se han publicado evaluaciones de sesgo ni de tasas de alucinación en la información disponible.
- El formato MLX restringe la ejecución a hardware Apple Silicon; no es portable a otras plataformas sin reconversión.
- Aunque la licencia MIT permite uso comercial, la responsabilidad sobre el comportamiento del modelo recae en el usuario; el repositorio es una conversión comunitaria sin garantías de AI Singapore.
- La cuantización se validó con una única prueba de humo en indonesio; no hay evidencia publicada de rendimiento en el resto de idiomas soportados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/Gemma-SEA-LION-v5-E2B-MLX-4bit
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
