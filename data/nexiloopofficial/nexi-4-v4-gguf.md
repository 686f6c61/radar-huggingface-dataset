# nexiloopofficial/nexi-4-v4-GGUF

## Resumen

NEXI-4 v4 es un modelo de lenguaje de aproximadamente 1.880 millones de parámetros (1,88 B) desarrollado por nexiloopofficial y distribuido en formato GGUF bajo licencia Apache 2.0. Está diseñado específicamente como modelo especialista para despliegue en el borde (edge), con un enfoque claro en el tool calling o function calling y en el cumplimiento estricto de formatos de salida (JSON, listas con viñetas y llamadas a herramientas). Su tamaño compacto, con un repositorio de 1,3 GB en cuantización Q4_K_M, lo hace apto para ejecutarse en hardware modesto, incluso en CPU.

La versión v4 corrige una regresión de formato detectada en la v3: según la model card, las salidas con formato estricto ahora son limpias, sin ruido de razonamiento mezclado con la respuesta final. El modelo se entrenó con datos de function calling escalados (xlam) y trazas de razonamiento de Inkling-2-Mini reformateadas como razonamiento seguido de respuesta final limpia. Esta combinación busca que el modelo emita llamadas a herramientas correctas y respuestas estructuradas sin contaminación textual.

Es relevante ahora porque cubre un nicho concreto: agentes ligeros y pipelines de automatización que necesitan un modelo pequeño, rápido y con disciplina de formato fiable, sin depender de infraestructura GPU. No obstante, la propia model card advierte de una regresión honesta en matemáticas respecto a la v3, por lo que no es un modelo de razonamiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (según model card); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,3 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un modelo transformer de ~1,88 B de parámetros. La model card indica que el entrenamiento combina datos escalados de function calling (xlam) con trazas de razonamiento del modelo Inkling-2-Mini, reformateadas bajo un esquema de "razonamiento primero, respuesta final limpia". No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de la v4 es la corrección de la disciplina de formato: según el autor, las salidas estrictas (JSON exacto, viñetas, llamadas a herramientas) ahora se emiten sin ruido de razonamiento, lo que resuelve la regresión de la v3. No se mencionan técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional.
- Tool calling / function calling, con especial énfasis en la emisión exacta de llamadas a herramientas.
- Cumplimiento estricto de formatos de salida: JSON exacto y listas con viñetas.
- Razonamiento básico, aunque con regresión documentada en matemáticas respecto a la v3.
- Generación de código (3/4 en la suite de 12 tareas del autor).
- Conocimiento general (2/2 en la suite del autor).
- Capacidades multilingües: no disponibles según la información.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito más allá del esquema de razonamiento-then-answer.

## Casos de uso

- Agentes ligeros de automatización: el modelo puede emitir llamadas a herramientas con formato estricto, lo que permite integrarlo en orquestadores de agentes que dependen de JSON limpio para encadenar acciones.
- Enrutamiento de intenciones en asistentes: su disciplina de formato y su tamaño reducido lo hacen adecuado para clasificar y estructurar peticiones en pipelines de atención al cliente.
- Ejecución en dispositivos de borde: con 1,3 GB en Q4_K_M y 2,07 GB de RSS máximo en 8 núcleos de CPU, puede desplegarse en portátiles, mini-PC o entornos sin GPU.
- Extracción de datos estructurados: la corrección de formato de la v4 permite generar JSON exacto a partir de texto libre para tareas de parsing y normalización.
- Prototipado de function calling en CI/CD: al ser Apache 2.0 y ligero, sirve para validar pipelines de herramientas y esquemas antes de escalar a modelos mayores.
- Asistente de código en entornos con recursos limitados: con 3/4 en la suite de coding del autor, puede apoyar tareas simples de generación y corrección de fragmentos.
- Chat conversacional de bajo coste: para aplicaciones donde la latencia y el consumo de memoria priman sobre el razonamiento profundo.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la suite de 12 tareas del propio autor (execution-verified), comparando v3 y v4:

| Categoria | v3 | v4 |
|---|---|---|
| Coding | 2/4 | 3/4 |
| Math | 3/3 | 1/3 |
| Format | 2/3 | 3/3 (estricto) |
| Knowledge | 2/2 | 2/2 |
| Total | 9/12 | 9/12 |

Datos adicionales medidos por el autor: 9/12 de aprobación estricta, 22,4 tokens/s y 2,07 GB de RSS máximo en 8 núcleos de CPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en Q4_K_M ocupa ~1,3 GB en disco; la inferencia puede ejecutarse en CPU con ~2,07 GB de RSS máximo según el autor.
- GPU recomendadas: no disponibles en la información; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM podría alojarlo en Q4_K_M.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, aunque no se aportan mediciones.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: 22,4 tokens/s en 8 núcleos de CPU (dato del autor); sin datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-4 v4 | ~1,88 B | no disponible | Tool calling / edge | Apache 2.0 | GGUF en HF |
| NEXI-20-instruct (mismo autor) | no disponible | no disponible | Razonamiento flagship | no disponible | GGUF en HF |
| Alternativas de ~2 B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos suficientes para comparar con modelos de terceros de la misma categoría; la única referencia interna es el modelo nexi-20-instruct-GGUF del mismo autor, recomendado para razonamiento de gama alta.

## Limitaciones y advertencias

- Regresión en matemáticas: la v4 baja de 3/3 a 1/3 en la suite del autor; el propio autor reconoce que "salta el razonamiento y adivina", y que la v3 sigue siendo mejor para matemáticas.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; el énfasis en formato no garantiza corrección del contenido.
- Idiomas soportados no especificados: no hay garantía de rendimiento multilingüe.
- Longitud de contexto no disponible: limita la planificación en conversaciones largas o documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y con benchmarks únicamente del autor.
- Modelo especialista: no apto como modelo generalista de razonamiento; para tareas complejas se recomienda el modelo flagship del mismo autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-4-v4-GGUF
- Repositorio de drivers y benchmarks citado en la model card: NEXI-Models-Drivers (ruta `nexi-4gb/BENCHMARKS.md`), sin URL directa disponible en la información.
- Modelo flagship del mismo autor: nexi-20-instruct-GGUF (sin URL directa disponible).
