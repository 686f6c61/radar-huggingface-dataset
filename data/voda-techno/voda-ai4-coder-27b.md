# VoDa-Techno/VoDa-AI4-Coder-27b

## Resumen

VoDa-AI4-Coder-27b es un modelo de generación de texto especializado en programación, publicado por VoDa-Techno bajo licencia Apache 2.0. Se distribuye principalmente en formato GGUF y está orientado a tareas de escritura, revisión y corrección de código en lenguajes como Python, JS/TS, Go, Rust, Java, C#, SQL y shell, así como a flujos de trabajo agénticos con acceso a ficheros, terminal, navegador y búsqueda web.

El modelo se presenta como un ajuste fino de un modelo base no especificado en la información disponible, con un perfil de "coder" que incluye system prompt propio, plantilla de chat y parámetros de generación preconfigurados (temperature 0.1, top_p 0.9, repeat_penalty 1.05). Su propuesta diferencial es la ausencia de modo de razonamiento explícito: responde de forma directa sin etiquetas think, lo que según el autor reduce la latencia manteniendo la calidad del código generado.

La información disponible presenta inconsistencias relevantes: el nombre del modelo indica "27b", pero el recuento de parámetros en safetensors es de 460.730.096 (aproximadamente 0,46 mil millones), y la propia model card describe la línea con variantes de 4b, 9b y 27b sin aclarar a cuál corresponde exactamente este repositorio. El tamaño del repositorio (17,7 GB) es compatible con pesos cuantizados de un modelo de mayor entidad, pero no permite confirmar el número de parámetros. Los idiomas declarados son ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalle no disponible) |
| Parametros totales | 460.730.096 según safetensors; el nombre del modelo indica 27b (dato contradictorio, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 17,7 GB); safetensors referenciado en metadatos |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de tratarse de un modelo de generación de texto tipo transformer. La model card no especifica el modelo base sobre el que se realizó el ajuste fino, ni el volumen de tokens de entrenamiento, ni la composición del dataset. Se menciona un "deepseek-harness" entre las etiquetas, lo que sugiere el uso de infraestructura o herramientas de evaluación inspiradas en el ecosistema DeepSeek, pero no se confirma una relación arquitectónica con modelos de esa familia.

El ajuste declarado incluye un system prompt específico para el perfil de coder, una plantilla de chat propia y parámetros de generación calibrados (temperature 0.1, top_p 0.9, repeat_penalty 1.05). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación. La innovación declarada es la supresión del modo de razonamiento: el modelo no emite etiquetas think ni tokens de "pensamiento" intermedios, lo que según el autor reduce el tiempo de respuesta en torno a un 30 % frente al modelo base en las pruebas realizadas.

## Capacidades

- Generación y edición de código en Python, JavaScript/TypeScript, Go, Rust, Java, C#, SQL y shell.
- Comprensión de estructura de proyecto, no solo de fragmentos aislados.
- Tareas agénticas: invocación de herramientas de ficheros, terminal, navegador y búsqueda web, con ejecución hasta completar la tarea.
- Respuesta directa sin modo de razonamiento extendido (sin etiquetas think).
- Explicaciones técnicas y comentarios en ruso, con menor presencia de anglicismos según el autor.
- Generación de JSON válido en las pruebas realizadas.
- Resumen y condensación de texto.
- No se documentan capacidades de visión, audio ni tool calling estandarizado mediante esquemas formales.

## Casos de uso

- Asistencia de programación en local: el modelo puede desplegarse con Ollama y usarse como copiloto en un equipo de desarrollo, generando y corrigiendo código en múltiples lenguajes con baja latencia gracias a la ausencia de tokens de razonamiento.
- Agente de terminal y ficheros: integrado en un harness agéntico, puede leer, modificar y crear ficheros de un proyecto, ejecutar comandos y verificar resultados, adecuado para tareas de refactorización o corrección de bugs.
- Automatización de SQL y scripts de shell: generación de consultas y scripts operativos con validación de sintaxis, útil en equipos de datos y operaciones.
- Documentación técnica en ruso: redacción de comentarios, explicaciones y documentación de API en ruso sin traducción automática, orientado a equipos hispanohablantes que trabajen con clientes o código en ese idioma.
- Generación de JSON estructurado: producción de payloads válidos para integraciones y pipelines, con parámetros de generación de baja temperatura que favorecen la estabilidad.
- Resumen y condensación de texto técnico: reducción de documentación, logs o descripciones extensas manteniendo la información clave.
- Evaluación y prototipado rápido: su tamaño reducido y formato GGUF permiten probar flujos de código en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye dos conjuntos de mediciones propias, no benchmarks estándar de la industria. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

Pruebas de velocidad (6 tareas, mismo hardware, sin modo de razonamiento):

| Modelo | Tiempo medio | Código en bloque | Respuesta en ruso | JSON válido |
|---|---|---|---|---|
| base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 9b | 5067 ms | 2/2 | 4/5 | 1/1 |

Prueba "VoDa AI Test" (17 tareas con verificación automática, temperature 0.1):

| Modelo | Programación | Matemáticas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder 9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite 9b | 3/5 | 5/12 | 8/17 |

Nota: las tablas de la model card no incluyen resultados específicos para la variante 27b, por lo que no es posible atribuir estos números al modelo de este repositorio con certeza.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión debido a la contradicción en el número de parámetros. Un modelo de 0,46 mil millones de parámetros en GGUF Q4 ocuparía del orden de 0,3-0,5 GB; un modelo de 27 mil millones en Q4 requeriría aproximadamente 16-18 GB.
- GPU recomendadas: no disponibles. Para la variante de 27b en Q4 sería necesario al menos una RTX 4090 (24 GB) o una A100/H100 en entornos de servidor; para la variante de 0,46b bastaría una GPU de gama de entrada o CPU.
- Cabe en GPU de consumo: probablemente sí en el caso de la variante pequeña; la variante de 27b en Q4 cabría en una RTX 4090, aunque no está confirmado.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp por el formato GGUF; vLLM y TGI no están confirmados.
- Latencia y throughput: la model card reporta tiempos de 2 a 5 segundos frente a 5 a 90 segundos de modelos comparables en las pruebas propias, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoDa-AI4-Coder-27b | 460M (safetensors) / 27b (nombre) | no disponible | 11/17 en prueba propia (variante 9b) | Apache 2.0 | Hugging Face, Ollama |
| qwen3.8:27b | 27b | no disponible | 11/17 en prueba propia | no disponible | no disponible |
| VoDa-AI4-Coder 9b | 9b | no disponible | 11/17 en prueba propia | Apache 2.0 | Hugging Face |
| VoDa-AI4-Lite 9b | 9b | no disponible | 8/17 en prueba propia | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos en la propia model card; no se dispone de datos frente a alternativas externas de referencia como Qwen2.5-Coder, DeepSeek-Coder o CodeLlama.

## Limitaciones y advertencias

- Contradicción no resuelta entre el nombre del modelo (27b) y el recuento de parámetros en safetensors (460M); es imprescindible verificar el tamaño real antes de planificar el despliegue.
- Los benchmarks son internos, con 6 y 17 tareas respectivamente, sin validación externa ni comparación con benchmarks estándar.
- No se especifica el modelo base ni el dataset de entrenamiento, lo que dificulta evaluar sesgos heredados y calidad real.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en explicaciones técnicas y hechos; no se han publicado evaluaciones de fiabilidad factual.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la model card indica "gratis y sin límites" sin detallar condiciones de servicio.
- La ausencia de modo de razonamiento puede penalizar tareas complejas de matemáticas o lógica que se benefician de cadenas de pensamiento.
- El comando de Ollama apunta a un repositorio distinto (beebosofficial) del ID de Hugging Face (VoDa-Techno), lo que puede generar confusión sobre la fuente canónica.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Coder-27b
- Repositorio Ollama referenciado: beebosofficial/VoDa-AI4-Coder:27b
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
