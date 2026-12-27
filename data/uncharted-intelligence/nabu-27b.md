# uncharted-intelligence/Nabu-27B

## Resumen
Nabu-27B es un modelo de lenguaje especializado en predicción del siguiente paso (tactic prediction) en demostraciones de Lean 4, desarrollado por Uncharted Intelligence. Se trata de un ajuste fino (post-entrenamiento) del componente textual de Qwen/Qwen3.8-27B, orientado a asistir en formalización matemática: recibe el estado actual de una prueba (hipótesis y objetivos tal y como los muestra Lean) y devuelve una táctica o un bloque corto de tácticas.

Con 26.895.998.464 parámetros (aproximadamente 27B) y pesos en BF16, el modelo se posiciona como la variante grande de la familia Nabu, complementando a Nabu-2B, que está pensada para uso local en portátil. Su relevancia radica en cubrir una tarea muy concreta y técnicamente exigente (generación de tácticas válidas en Lean 4) con una licencia Apache 2.0 que facilita la integración en pipelines de demostración automática y herramientas de asistencia a matemáticos formalizadores.

La información pública disponible sobre el modelo es limitada: no se especifican datos de entrenamiento, benchmarks ni idiomas soportados, por lo que esta ficha marca explícitamente todos esos apartados como no disponibles en lugar de inferirlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; tag `qwen3_5_text`) |
| Parámetros totales | 26.895.998.464 (≈27B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el modelo publica pesos en BF16; el repo ocupa 53,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
Nabu-27B se construye como un post-entrenamiento del componente de texto de Qwen/Qwen3.8-27B. Los metadatos del Hub indican la familia arquitectónica `qwen3_5_text` y el pipeline `text-generation`, coherente con un transformer decoder-only de aproximadamente 27.000 millones de parámetros. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset de tácticas, ni si se emplearon técnicas de refuerzo (RLHF, DPO) o ganancia por verificación en Lean.

El protocolo de entrada y salida está documentado en la model card: para uso directo con Transformers se añade el delimitador `:::` al estado de la prueba sin espacios intermedios, se tokeniza con `add_special_tokens=False`, no se aplica plantilla de chat y se detiene la generación en `<|endoftext|>` (ID 248044) o en un `:::` generado. El cliente oficial `nabu` encapsula este formato. También se ofrecen los métodos `suggest` (con parámetros de muestreo como `samples=4`, `temperature=1.3`, `seed=42`) y `suggest_batch` para procesar varios objetivos simultáneamente.

## Capacidades
- Predicción de tácticas Lean 4: dada una lista de hipótesis y un objetivo en el formato nativo de Lean, genera una táctica o un bloque corto de tácticas.
- Muestreo múltiple de candidatos: permite generar varias sugerencias con temperatura y semilla configurables para exploración dirigida.
- Procesamiento por lotes de objetivos (`suggest_batch`), útil para demostración automática iterativa.
- Integración directa con la librería `transformers` y con el cliente `nabu` (Python 3.11+ y `uv`).
- No se documentan capacidades de visión, audio, tool calling, agentes o modo de razonamiento extendido (etiquetas think) en la información disponible.
- No se documenta el conjunto de idiomas soportados; la interfaz esperada es el formato de estados de Lean, con identificadores y conectivas de Lean 4 (por ejemplo `∧`, `∀`).

## Casos de uso
- Asistencia interactiva en el IDE de Lean: un matemático escribe una prueba parcial; Nabu-27B propone una táctica a partir del estado mostrado, reduciendo el número de ensayos manuales en objetivos rutinarios (introducción, simplificación, aplicación de lemas).
- Automatización de tácticas en pipelines de CI de formalización: al fallar una prueba en un repositorio Lean, el modelo genera candidatos que se prueban automáticamente y se validan con el kernel de Lean.
- Generación de candidatos para búsqueda tipo best-first en demostradores automáticos: `suggest` con `samples=4` y temperatura 1,3 se usaría como política de expansión de un árbol de búsqueda sobre estados de prueba.
- Formación y tutoría en formalización matemática: mostrar al estudiante una propuesta de siguiente paso justificable y contrastable dentro de Lean, en lugar de una prueba completa no verificada.
- Prototipado de infraestructura de demostración automática para equipos que quieren sustituir heurísticas manuales por un modelo ajustado a Lean 4, partiendo de un checkpoint abierto bajo Apache 2.0.
- Procesamiento por lotes de bibliotecas de ejercicios: con `suggest_batch`, evaluar sugerencias sobre cientos de objetivos extraídos de material docente o de repositorios Lean para medir cuántos se resuelven con una o dos tácticas propuestas.
- Investigación en ajuste fino posterior: al derivar de Qwen/Qwen3.8-27B y publicar licencia Apache 2.0, sirve como punto de partida reproducible para experimentos de RL con recompensa de verificación Lean.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de tasa de éxito en demostraciones, comparativas con otros modelos de Lean 4, ni cifras de latencia o throughput.

## Requisitos de hardware
- Memoria para pesos: los pesos en BF16 ocupan aproximadamente 53,8 GB (tamaño del repo en el Hub), lo que exige una GPU con 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo en BF16 junto con la memoria de trabajo de inferencia.
- GPU recomendadas: A100 80GB o H100 80GB para BF16 sin cuantizar; GPUs con menos memoria requerirían cuantización, que no está documentada de forma oficial.
- Uso en GPU de consumo: el modelo no cabe en una RTX 4090 (24 GB) en BF16. La model card recomienda explícitamente Nabu-2B para uso local en portátil.
- Opciones de despliegue: cliente oficial `nabu` (Python, `uv`, con `--device cuda`) e integración con `transformers`. No se documentan soporte concreto para vLLM, llama.cpp, Ollama o TGI, ni existen archivos GGUF publicados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nabu-27B | ≈27B | no disponible | Predicción de tácticas Lean 4 | Apache 2.0 | Hugging Face, cliente `nabu` |
| Nabu-2B | no disponible | no disponible | Predicción de tácticas Lean 4 | no disponible | Hugging Face, cliente `nabu` |
| Qwen/Qwen3.8-27B | ≈27B (base) | no disponible | Generación de texto general | no disponible | Hugging Face |

Nabu-2B es la alternativa de la misma familia y orientada a equipos de escritorio, pero no se publican en la información disponible sus parámetros totales ni sus cifras de rendimiento. Qwen/Qwen3.8-27B es el modelo base del que deriva Nabu-27B: es un modelo de propósito general y Nabu-27B lo especializa para Lean 4. No se han identificado otras alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias
- Una sugerencia no es una prueba verificada: la propia model card insiste en comprobar la prueba completa en Lean frente al enunciado original antes de darla por válida.
- Riesgo de alucinación de tácticas o de nombres de lemas inexistentes en Lean 4; cualquier ejecución automatizada deben tratarse las tácticas generadas como código no confiable y ejecutarse en un entorno aislado (sandbox).
- Contexto máximo no documentado: no se conoce cuántas hipótesis y objetivos puede manejar antes de truncar, lo que afecta a objetivos complejos.
- Idiomas y sesgos no documentados: no existe información pública sobre el idioma o el sesgo del modelo, aunque el dominio de uso previsto es formal y transversal al idioma natural.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación, siempre que se conserve el archivo NOTICE y las atribuciones correspondientes a Uncharted Intelligence y al modelo base Qwen/Qwen3.8-27B.
- Se recomienda verificar el SHA-256 del conjunto de archivos publicado por el autor (excluyendo documentación) antes de desplegar el modelo en producción.
- No se documenta cuantización oficialmente soportada, por lo que cualquier uso en GPUs por debajo de 80 GB requerirá trabajo adicional de conversión y validación.
- El modelo está ajustado específicamente a Lean 4; fuera de esa tarea (texto general, código no-Lean, otros asistentes de pruebas) su comportamiento no está caracterizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/uncharted-intelligence/Nabu-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Modelo pequeño de la familia: https://huggingface.co/uncharted-intelligence/Nabu-2B
- Código de inferencia: https://github.com/Uncharted-Intelligence/nabu
- Documentación de la familia y API de lotes: https://github.com/Uncharted-Intelligence/nabu#many-goals-at-once
- Web del autor: https://www.unchartedintelligence.ai/
- Licencia: https://huggingface.co/uncharted-intelligence/Nabu-27B/blob/main/LICENSE
- NOTICE: https://huggingface.co/uncharted-intelligence/Nabu-27B/blob/main/NOTICE
