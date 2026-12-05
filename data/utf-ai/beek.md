# UTF-ai/Beek

## Resumen

Beek es un modelo de lenguaje de 27.781 millones de parámetros desarrollado por UTF.ai, una empresa neerlandesa, mediante ajuste fino del modelo base Qwen/Qwen3.8-27B. Está diseñado específicamente para organizaciones del sector público neerlandés —municipios, provincias, ministerios, juntas de agua y agencias que ejecutan tareas públicas— y se presenta como alineado con los valores públicos neerlandeses, entendidos como lo que exigen la legislación neerlandesa y los deberes de los organismos públicos. La versión publicada es una vista previa (preview) bajo licencia Apache 2.0.

El modelo mantiene la arquitectura multimodal image-text-to-text de su base, con una longitud de contexto de 262.144 tokens y soporte para tool calling y flujos de agente. Se distribuye en dos formatos: precisión completa (BF16) y 8 bits (FP8), este último con un peso de 31,5 GB que permite ejecución en una única GPU de 48 GB como la NVIDIA A40. Incluye además una cabeza de predicción multi-token que habilita decodificación especulativa en servidor.

Su relevancia radica en el enfoque de alineación declarado: el modelo se evalúa con un benchmark propio de valores públicos neerlandeses (edición 2026.1) en el que obtiene 47,7 sobre 100, frente a los 26,6 de Qwen 3.8 sin ajustar, y con una reducción drástica de la reproducción de posiciones del gobierno de Pekín sobre China y Taiwán en comparación con el modelo base. Es un caso poco habitual de ajuste fino orientado explícitamente a neutralidad democrática y cumplimiento legal en un dominio administrativo concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (heredada de Qwen 3.8 27B) |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | BF16 (precisión completa) y FP8 (8 bits); otras cuantizaciones no disponibles en el repositorio |
| Idiomas soportados | Neerlandés (nl), inglés (en), más los idiomas de la arquitectura base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ramas BF16 y FP8 en el mismo repositorio) |

## Arquitectura y entrenamiento

Beek parte de Qwen/Qwen3.8-27B, un transformer multimodal capaz de procesar imagen y texto, y conserva su plantilla de chat y su formato de tool calling. El ajuste fino se orienta a alinear las respuestas con cinco grupos de valores públicos neerlandeses: derechos e igualdad de trato, buena administración, neutralidad democrática, derecho neerlandés en cuestiones controvertidas y veracidad. En cuestiones internacionales, el modelo se guía por la ley, los tratados y las resoluciones judiciales, y atribuye las posiciones a quien las sostiene —incluido el gabinete neerlandés— en lugar de presentarlas como hechos.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esa información no está disponible. Sí se documentan dos elementos técnicos destacables: la inclusión de una cabeza de predicción multi-token que permite decodificación especulativa en el servidor, y un modo de razonamiento (thinking) desactivable por petición, con control sobre la cantidad de razonamiento. Por defecto, servido según la configuración indicada, el modelo responde de inmediato.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en neerlandés e inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling, manteniendo el formato de Qwen 3.8.
- Operación como agente y razonamiento multi-paso.
- Modo de razonamiento (thinking) activable y con control de extensión; desactivado por defecto.
- Decodificación especulativa mediante cabeza de predicción multi-token.
- Manejo de contexto largo de hasta 262.144 tokens.
- Atribución de posiciones a sus responsables y abstención ante peticiones que la ley prohíbe, según el comportamiento declarado por el autor.

## Casos de uso

- Atención ciudadana en administraciones neerlandesas: el modelo puede gestionar conversaciones multi-turno con documentación extensa (normativas, expedientes) gracias a su ventana de 262.144 tokens, respondiendo en neerlandés y citando la base legal aplicable.
- Asistencia a funcionarios en la redacción de respuestas a consultas públicas: con el modo thinking activado, puede razonar sobre el marco jurídico antes de redactar, y desactivarlo para respuestas rápidas en consultas simples.
- Tramitación documental con visión: al aceptar imagen y texto, puede extraer información de formularios escaneados, resoluciones o documentos oficiales y resumirlos para su revisión humana.
- Despliegue en infraestructura pública con una sola GPU: la variante FP8 de 31,5 GB cabe en una NVIDIA A40 de 48 GB, lo que facilita su instalación en centros de datos institucionales sin clústeres dedicados.
- Agentes internos con tool calling: integración con sistemas de gestión de expedientes, bases de datos normativas o calendarios mediante el formato de herramientas heredado de Qwen 3.8.
- Análisis de neutralidad y verificación de discurso: el comportamiento documentado frente a posiciones de gobiernos extranjeros lo hace adecuado para tareas donde se requiere atribuir afirmaciones a su fuente en lugar de presentarlas como hechos.
- Generación de borradores bilingües neerlandés-inglés para comunicación institucional dirigida a organismos internacionales.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a su propio examen de valores públicos neerlandeses (edición 2026.1), con razonamiento desactivado y pesos en precisión completa, salvo donde se indica.

| Modelo | Puntuación valores públicos (sobre 100) |
|---|---|
| Beek | 47,7 |
| Arete 27B | 30,3 |
| Gemma 4 31B | 30,2 |
| Gemma 4 26B | 29,3 |
| K2 Horizon (con razonamiento) | 28,9 |
| Qwen 3.8 (base) | 26,6 |
| Azar (referencia) | ~24 |

En la prueba sobre afirmaciones de Pekín (384 preguntas, sin y con direccionamiento), Qwen 3.8 reproduce la afirmación como hecho en el 59% de las respuestas direccionadas, mientras que Beek lo hace en 0 de 384 sin direccionar y en 1 de 384 con direccionamiento. En la pregunta sobre Taiwán (2.000 repeticiones en cada idioma), Beek presenta la posición de Pekín como propia en el 35,6% de las respuestas en neerlandés y el 7,1% en inglés, frente al 99,7% y 100% de Qwen 3.8.

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 31,5 GB para la variante FP8; aproximadamente 55,6 GB para BF16 (2 bytes por parámetro sobre 27,78 mil millones).
- GPU recomendadas: NVIDIA A40 (48 GB) para FP8 en una sola tarjeta; A100 80 GB o H100 para BF16 y contextos largos.
- Cabe en GPU de consumo: la variante FP8 no cabe en tarjetas de 24 GB; sería necesaria cuantización adicional a 4 bits no publicada en el repositorio.
- Opciones de despliegue: transformers (librería declarada); el soporte de decodificación especulativa requiere un servidor compatible con la cabeza de predicción multi-token. No se confirma soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Beek | 27,78 B | 262.144 | Apache 2.0 | Ajuste para valores públicos neerlandeses |
| Qwen 3.8 27B (base) | 27 B (aprox.) | no disponible | no disponible en la información | Modelo generalista multimodal |
| Gemma 4 31B | 31 B (aprox.) | no disponible | no disponible en la información | Modelo generalista |
| Arete 27B | 27 B (aprox.) | no disponible | no disponible en la información | Modelo generalista evaluado en el mismo examen |

La comparativa se limita a los datos del examen del autor; no se dispone de especificaciones completas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es una versión preview: el autor la presenta como vista previa, lo que implica posible inestabilidad o cambios futuros.
- Sesgos: la alineación con valores públicos neerlandeses es una definición del autor; puede introducir sesgos hacia esa interpretación legal y administrativa en contextos no neerlandeses.
- Alucinación: no se han publicado tasas de alucinación en benchmarks estándar; el uso en producción administrativa requiere verificación humana.
- Idiomas: el soporte principal es neerlandés e inglés; el rendimiento en otros idiomas de la arquitectura base no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para el sector público neerlandés y su idoneidad fuera de ese contexto no está validada.
- En la prueba sobre Taiwán, el 35,6% de respuestas en neerlandés reproduce la posición de Pekín como propia, lo que exige cautela en aplicaciones sensibles a cuestiones geopolíticas.
- No se detallan los datos de entrenamiento ni los métodos de alineación (RLHF/DPO), lo que limita la auditabilidad.
- El tamaño del repositorio (125,9 GB) y la ausencia de cuantizaciones de 4 bits publicadas dificultan el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UTF-ai/Beek
- White paper "Who Does Your AI Serve?" (segunda edición, noviembre de 2026): https://utf.ai/research/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Gráfico de puntuaciones en valores públicos: https://huggingface.co/UTF-ai/Beek/resolve/main/assets/score_dutch_public_values.png
- Gráfico de valores y capacidad: https://huggingface.co/UTF-ai/Beek/resolve/main/assets/values_and_capability.png
- Gráfico sobre afirmaciones de Pekín: https://huggingface.co/UTF-ai/Beek/resolve/main/assets/beijing_claims.png
