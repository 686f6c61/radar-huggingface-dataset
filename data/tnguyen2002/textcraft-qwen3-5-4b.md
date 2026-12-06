# tnguyen2002/textcraft-qwen3.5-4b

## Resumen

textcraft-qwen3.5-4b es un modelo de lenguaje especializado en la generación de programas Python que describen construcciones de Minecraft. Lo desarrolla el usuario independiente tnguyen2002 como un fine-tune completo del modelo base Qwen/Qwen3.5-4B, y su función es transformar una descripción en lenguaje natural (por ejemplo, "una cabaña medieval acogedora con tejado de paja") en un programa escrito en el DSL textcraft, que al ejecutarse produce la construcción como bloques de Minecraft Java 1.20.1 sobre una rejilla de 64×64×64.

El modelo resuelve un problema muy concreto: la traducción de intención textual a código estructurado y ejecutable dentro de un dominio cerrado (el DSL de construcción). Para ello se ha entrenado en dos fases, SFT y DPO, partiendo de programas generados sintéticamente y filtrados por calidad. El checkpoint publicado corresponde a la tercera ronda de DPO, la mejor de las ejecutadas según el autor.

Con 4.539.265.536 parámetros totales, licencia Apache 2.0 y un tamaño de repositorio de 9,1 GB en bf16, es un modelo pequeño y desplegable en hardware de consumo. Su relevancia radica en que demuestra un patrón útil: adaptar un modelo generalista de 4B a un dominio de generación de código muy específico mediante datos sintéticos y preferencias, obteniendo tasas de ejecución del 90% frente al 12% del modelo base sin entrenar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune completo de Qwen/Qwen3.5-4B) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso configura max_model_len=8192) |
| Tipos de cuantización | no disponible (pesos publicados en bf16, ~9 GB) |
| Idiomas soportados | en (solo inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.539 millones de parámetros, y se ha sometido a un fine-tune completo en bf16. La arquitectura subyacente es la del modelo base; la model card no detalla innovaciones arquitectónicas propias, sino que toda la adaptación se realiza vía entrenamiento.

El entrenamiento consta de dos fases. La primera es SFT sobre 4.942 programas escritos por DeepSeek V4.1 Flash a partir de una taxonomía de 10.000 prompts; cada programa se ejecutó en un sandbox, pasó filtros de calidad y obtuvo una puntuación mínima de 6/10 por parte de un juez GLM-5.3 Flash. Se entrenó durante 2 épocas con learning rate 1e-5. La segunda fase es DPO: el modelo muestreó varios programas por prompt, cada uno se renderizó desde 5 vistas y GLM-5.3 Flash eligió la mejor construcción de cada par; esos pares de preferencia se usaron para entrenar con DPO (learning rate 1e-6, con la herramienta Halo). El checkpoint publicado es la ronda 3 de DPO (dpo_r3).

## Capacidades

- Generación de código Python en el DSL textcraft, con primitivas como `fill`, `walls`, `roof_gable` y `cylinder`.
- Traducción de descripciones textuales de construcciones a programas ejecutables sobre una rejilla de 64×64×64 bloques.
- Generación de construcciones en tres tamaños: small (16 bloques de arista), medium (32) y large (64).
- Producción de código dentro de un único bloque ```python, conforme al formato de prompt del autor.
- Generación de múltiples candidatos por prompt (el autor recomienda muestrear 3 y filtrar).
- Capacidad multimodal heredada del modelo base (tag image-text-to-text), aunque no se documenta su uso en esta ficha.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Solo se ha entrenado con prompts en inglés.

## Casos de uso

- Generación de construcciones en el juego: el comando `/build` del mod integrado en el repositorio usa el modelo para convertir una petición del jugador en una construcción colocada en el mundo, muestreando 3 candidatos y quedándose con el que pasa los filtros.
- Herramienta de autoría para creadores de contenido: un creador describe una estructura ("torre de vigilancia de piedra con tejado de madera") y obtiene el programa DSL que puede editar y reutilizar en sus propios mapas.
- Generación de datasets de construcción: al ser determinista en formato y ejecutable, sirve para producir lotes de construcciones etiquetadas por prompt para entrenar o evaluar otros modelos del dominio.
- Prototipado rápido de assets para mods: el programa generado se ejecuta con el executor del repositorio y produce bloques, paleta y errores, integrándose en pipelines de generación de mapas.
- Investigación en generación de código estructurado: es un caso de estudio de fine-tune con SFT + DPO sobre un DSL cerrado, útil para replicar la metodología en otros dominios de código.
- Despliegue local en Apple Silicon: existe una versión MLX (textcraft-qwen3.5-4b-mlx) que permite ejecutar el modelo en portátiles y equipos de sobremesa con chip Apple, sin GPU dedicada.
- Servicio de inferencia con vLLM: el ejemplo oficial usa vLLM con max_model_len=8192, lo que permite servir peticiones concurrentes en una sola GPU para aplicaciones de generación de construcciones bajo demanda.

## Benchmarks y rendimiento

Evaluación sobre 300 prompts reservados (temperatura 1.0, min_p 0.05, hasta 6.144 tokens):

| Modelo | Ejecuta | Pasa filtros de calidad | Tasa de victoria vs SFT (juez GLM-5.3 Flash) | Tasa de victoria vs SFT (árbitro Qwen3.8-27B) |
|---|---|---|---|---|
| Qwen3.5-4B sin entrenar (100 prompts) | 12% | 6% | – | – |
| SFT | 90% | 81% | – | – |
| textcraft-qwen3.5-4b (dpo_r3) | 90% | 81% | 59% | 63% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en bf16 (tamaño del repositorio); con cuantización a 8 bits o 4 bits se reduciría, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 o H100 para servicio con vLLM; una RTX 4090 (24 GB) es suficiente para bf16 en una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 10-12 GB de VRAM para bf16 con margen para el contexto; en GPUs de 8 GB requeriría cuantización no publicada oficialmente.
- Opciones de despliegue: vLLM (ejemplo oficial), transformers; existe una versión MLX para Apple Silicon.
- Latencia y throughput: no disponibles. El autor indica que los programas son largos (~5-6k caracteres) y recomienda permitir al menos 6.144 tokens nuevos, lo que condiciona el tiempo de generación por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft-qwen3.5-4b | 4.539 M | no disponible | DSL textcraft / Minecraft | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4.539 M | no disponible | Propósito general | no disponible en la información | Hugging Face |
| textcraft-qwen3.5-4b-mlx | 4.539 M | no disponible | Igual, formato MLX | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (generación de construcciones de Minecraft) en la información proporcionada.

## Limitaciones y advertencias

- Las construcciones están limitadas a 64×64×64 bloques y a identificadores de bloque de Minecraft Java 1.20.1.
- Aproximadamente 1 de cada 10 programas no se ejecuta y 1 de cada 5 no pasa los filtros de calidad; el autor recomienda muestrear varios candidatos.
- Los programas son largos (~5-6k caracteres), por lo que hay que reservar al menos 6.144 tokens nuevos en la generación.
- Solo se entrenó con prompts en inglés; no hay soporte documentado para otros idiomas.
- El prompt debe seguir el formato exacto del autor (sin system prompt, thinking desactivado, un único mensaje de usuario con "Build request" y "Size limit").
- Riesgo de alucinación: puede generar llamadas a primitivas del DSL inexistentes o parámetros fuera de rango, lo que provoca fallos de ejecución.
- No se documentan sesgos específicos más allá de los heredados del modelo base y de los datos sintéticos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de los datos generados por modelos de terceros (DeepSeek, GLM) usados en el entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b
- Versión MLX: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b-mlx
- Repositorio del proyecto (código, DSL, renderer y mod): https://github.com/tnguyen2002/textcraft
- Especificación del DSL: https://github.com/tnguyen2002/textcraft/blob/main/dsl/spec.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Herramienta Halo usada en DPO: https://github.com/whitecircle/halo
