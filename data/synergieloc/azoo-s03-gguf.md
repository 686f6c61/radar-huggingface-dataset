# synergieloc/azoo-s03-GGUF

## Resumen

azo'o s03 es un modelo de generación de código publicado por SynergieLoc (Assou Gbedjagni) como un archivo GGUF cuantizado en Q4_K_M de 4,68 GB. No es un modelo entrenado desde cero: se trata de la fusión de un adaptador LoRA propietario (rango 64, alpha 128, aplicado sobre todas las proyecciones lineales) con el modelo base Qwen2.5-Coder-7B-Instruct de Alibaba Cloud, seguida de conversión a GGUF y cuantización Q4_K_M. El resultado conserva los 7.615.616.512 parámetros del modelo original, ya que la fusión LoRA no altera la topología de la red.

El modelo se distribuye bajo una licencia propia denominada `synergieloc-azoo-s03-evaluation`, que restringe los pesos fusionados a evaluación técnica local no comercial y exige una licencia separada para redistribución o para servicios de inferencia alojada. La licencia Apache 2.0 del modelo base Qwen se mantiene documentada en los archivos `LICENSE-Qwen` y `NOTICE` del repositorio.

La relevancia de esta ficha es doble: por un lado, describe un caso típico de especialización mediante LoRA sobre un modelo de código consolidado; por otro, ilustra un patrón de licenciamiento híbrido (Apache 2.0 en el origen, licencia restrictiva en la adaptación) que conviene evaluar con atención antes de cualquier uso en producción. El autor no ha publicado benchmarks independientes ni evaluaciones de seguridad reproducidas para esta versión fusionada y cuantizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta contextos largos, pero el autor no declara un valor para esta versión) |
| Tipos de cuantización | Q4_K_M (único formato publicado) |
| Idiomas soportados | en, fr |
| Licencia | `synergieloc-azoo-s03-evaluation` (pesos fusionados, solo evaluación local no comercial); modelo base bajo Apache 2.0 |
| Formato de pesos | GGUF (`azoo-s03-q4_k_m.gguf`, 4.683.074.208 bytes, SHA-256 `af5a075d2cb8832b2e70305512dd81d35d377dfd9c4c3ce6315804f83c7ed764`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only con atención causal estándar, sin mecanismos MoE ni capas SSM. Sobre esta base se aplicó un adaptador LoRA de rango 64 y alpha 128 sobre todas las proyecciones lineales, entrenado durante 678 pasos repartidos en dos épocas según las notas de entrenamiento del autor. No se especifican en la información disponible el volumen de tokens, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO en esa fase.

La innovación técnica del repositorio no reside en la arquitectura, sino en el pipeline de publicación: fusión del adaptador en los pesos base, conversión a GGUF y cuantización Q4_K_M para permitir inferencia local con llama.cpp u Ollama. El resultado es un artefacto de 4,68 GB que, según advierte el propio autor, no garantiza ejecución íntegra en VRAM en tarjetas de 8 GB, ya que el tamaño del archivo no equivale al pico de memoria durante la inferencia (que incluye caché KV y buffers de contexto).

## Capacidades

- Generación de texto y código: hereda del modelo base Qwen2.5-Coder-7B-Instruct la capacidad de completar, explicar y refactorizar código en múltiples lenguajes.
- Razonamiento sobre código y matemáticas: el modelo base está optimizado para tareas de programación y razonamiento lógico-matemático.
- Conversación multi-turno: el pipeline declarado es `text-generation` con tag `conversational`, y el modelo base es una variante Instruct, por lo que soporta diálogo con formato de chat.
- Tool calling / function calling: no confirmado explícitamente para esta versión fusionada; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero el autor no lo documenta para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Multilingüismo: declarado únicamente para inglés y francés; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia de código en local para desarrolladores: el formato GGUF Q4_K_M permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, usando Ollama o llama.cpp, para autocompletado y explicación de fragmentos de código en un entorno sin conexión.
- Revisión de código en pipelines de integración: integrado como paso de análisis estático asistido, el modelo puede generar sugerencias sobre diffs antes de la fusión, siempre con revisión humana dado que no hay benchmarks publicados.
- Generación de documentación técnica: a partir de firmas de funciones y comentarios, el modelo puede redactar docstrings y documentación en inglés o francés, los dos idiomas declarados.
- Prototipado de agentes de código: al heredar la variante Instruct del base, puede emplearse como motor de un agente que propone parches y comandos, aunque la ausencia de evaluación de tool calling en esta versión obliga a validar el comportamiento antes de automatizar.
- Soporte a equipos francófonos: el ajuste LoRA y la declaración de idiomas incluyen francés, lo que lo hace adecuado para equipos que trabajan con documentación y comentarios en esa lengua, un nicho menos cubierto por modelos centrados solo en inglés.
- Evaluación técnica de adaptadores LoRA: el repositorio sirve como caso de estudio para investigadores que quieran analizar el efecto de un LoRA de rango 64 sobre un modelo de código de 7B, comparando la salida fusionada con el base original.
- Entornos educativos y de investigación: la licencia permite evaluación local no comercial, lo que encaja en laboratorios y cursos que necesitan un modelo de código ejecutable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no existen benchmarks públicos independientes ni evaluaciones de seguridad reproducidas de forma independiente para esta versión fusionada y cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4,68 GB; con caché KV y buffers de contexto, el consumo real supera esa cifra y depende de la longitud de contexto configurada.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 8-12 GB de VRAM puede alojar los pesos, pero el autor advierte que 8 GB no garantizan ejecución íntegra en VRAM.
- Cabe en GPU de consumo: probablemente en tarjetas de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080), con la salvedad de que no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: Ollama (el autor documenta un `Modelfile` con `FROM ./azoo-s03-q4_k_m.gguf`), llama.cpp y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI, que habitualmente requieren safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| azo'o s03 (este modelo) | 7,6B | no disponible | GGUF Q4_K_M | `synergieloc-azoo-s03-evaluation` (no comercial) | Adaptación LoRA sobre Qwen2.5-Coder-7B-Instruct; sin benchmarks publicados |
| Qwen2.5-Coder-7B-Instruct | 7,6B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Modelo base; benchmarks publicados por Alibaba; uso comercial permitido |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Alternativa más ligera para hardware muy limitado |
| DeepSeek-Coder-V2-Lite-Instruct | ~16B (MoE, ~2,4B activos) | no disponible en esta ficha | safetensors, GGUF | licencia propia de DeepSeek | Alternativa MoE con mayor eficiencia por token activo |

La comparación más directa es con el propio modelo base: azo'o s03 no aporta cambios arquitectónicos, sino un ajuste LoRA y una cuantización. Cualquier evaluación de mejora frente al base requiere pruebas propias, ya que no hay datos comparativos publicados.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el LoRA mejore al modelo base en las tareas declaradas; la mejora es una afirmación del autor sin validación independiente.
- Licencia restrictiva: los pesos fusionados solo se permiten para evaluación técnica local no comercial. La redistribución y los servicios de inferencia alojada concurrentes requieren una licencia separada de SynergieLoc, lo que limita su uso en producción sin acuerdo previo.
- Riesgo de alucinación: como todo modelo de código, puede generar APIs inexistentes, fragmentos con errores sutiles o dependencias inventadas; el autor recomienda revisar el código generado y las respuestas con consecuencias prácticas.
- Cobertura idiomática limitada: solo se declaran inglés y francés; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto no declarado: se desconoce la longitud de contexto efectiva de esta versión cuantizada, lo que complica planificar su uso en tareas de repositorios grandes.
- Cuantización única: solo se publica Q4_K_M, sin variantes Q5, Q6, Q8 ni safetensors, lo que restringe la elección de precisión y el despliegue en runtimes que no aceptan GGUF.
- Advertencia de memoria: el autor señala explícitamente que 4,68 GB de archivo no garantizan ejecución íntegra en VRAM en tarjetas de 8 GB.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad para esta versión.
- Fecha de creación futura en los metadatos (2026-12-03): conviene verificar la procedencia del artefacto y el hash SHA-256 antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/synergieloc/azoo-s03-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Sitio del autor: https://synergieloc.fr
- Producto del autor (agente IA): https://myide.tech
