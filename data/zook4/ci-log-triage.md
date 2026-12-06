# zook4/ci-log-triage

## Resumen

CI Log Triage es un clasificador de texto de autoría individual (usuario zook4) publicado en Hugging Face, diseñado para enrutar fragmentos cortos de logs de integración continua (CI) en inglés hacia una de cinco categorías de fallo: instalación de dependencias, fallo de tests, lint o comprobación de tipos, configuración en tiempo de ejecución, o revisión manual. No es un modelo de lenguaje generativo, sino un clasificador estadístico ligero basado en pesos de unigramas y bigramas, entrenado sobre 44 ejemplos sintéticos escritos a mano.

El modelo resuelve un problema acotado pero recurrente en equipos de desarrollo: dada la salida de un pipeline fallido, sugerir por dónde empezar a mirar. Su propuesta diferencial es la ejecución en navegador o en Node.js sin dependencias externas, ya que los pesos se distribuyen en un fichero `model.json` y la lógica de inferencia en un módulo `classifier.mjs`.

Es relevante por su enfoque minimalista y transparente: incluye los ejemplos de entrenamiento, el entrenador, las entradas de evaluación y los resultados individuales. Sin embargo, su alcance es muy limitado: no se ha evaluado sobre logs reales, el entrenamiento es puramente sintético y el número de parámetros es despreciable frente a cualquier transformer. Debe considerarse un prototipo o utilidad de nicho, no un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador lineal con pesos de unigramas y bigramas (conteos suavizados) |
| Parámetros totales | No disponible (pesos dispersos en `model.json`; no se reporta recuento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (diseñado para "fragmentos cortos" de logs; sin límite formal declarado) |
| Tipos de cuantización | No aplica (pesos en JSON, sin cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | JSON (`model.json`) más módulo JavaScript (`classifier.mjs`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador de texto basado en bolsa de palabras con unigramas y bigramas. El modelo aprende pesos a partir de conteos de tokens suavizados sobre 44 ejemplos sintéticos en inglés, escritos a mano por el autor. No emplea redes neuronales, transformers ni embeddings densos; la inferencia consiste en puntuar la entrada contra los pesos aprendidos y seleccionar la etiqueta de mayor puntuación.

Incluye un mecanismo de abstención: cuando las dos etiquetas mejor puntuadas están próximas o hay poca evidencia discriminante, devuelve `needs_review` en lugar de forzar una categoría. El paquete de distribución incluye los ejemplos de entrenamiento, el entrenador, las entradas de evaluación y los resultados individuales, lo que permite reproducir y auditar el comportamiento. No se reporta uso de RLHF, DPO ni datos reales de CI.

## Capacidades

- Clasificación de fragmentos cortos de logs de CI en inglés en cinco categorías: `dependency_install`, `test_failure`, `lint_or_typecheck`, `runtime_config` y `needs_review`.
- Abstención controlada: devuelve `needs_review` ante ambigüedad o evidencia insuficiente.
- Inferencia en navegador y en Node.js 20 o superior sin dependencias externas.
- Distribución ligera: dos ficheros (`classifier.mjs` y `model.json`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüismo: solo inglés.

## Casos de uso

- Triaje automático en pipelines de CI: tras un fallo, el clasificador etiqueta el fragmento de log y enruta la alerta al equipo o al canal adecuado (por ejemplo, dependencias frente a tests), reduciendo el tiempo hasta la primera inspección.
- Prellenado de incidencias: al abrir un ticket automático desde el CI, la etiqueta sugerida puede asignarse como campo inicial que el desarrollador confirma o corrige.
- Asistente en el navegador para desarrolladores: mediante la demo en Hugging Face Spaces, un desarrollador puede pegar un fragmento de error y obtener una sugerencia sin enviar datos a un servidor propio.
- Filtrado y agrupación de fallos: clasificar lotes de fragmentos de log para agrupar fallos recurrentes por categoría y priorizar los más frecuentes.
- Integración en herramientas de desarrollo local: ejecutable con Node.js 20 en scripts de pre-commit o utilidades de terminal para orientar la depuración antes de abrir el pipeline.
- Educación y onboarding: al incluir ejemplos, entrenador y evaluación, sirve como material didáctico para entender clasificación de texto con conteos de n-gramas y abstención.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado |
|---|---|
| Conjunto sintético de sanidad (12 ejemplos etiquetados) | 12 de 12 correctos |
| Casos de revisión (3 ejemplos) | 3 de 3 devueltos como `needs_review` |
| Logs reales de CI | No evaluado |

No se han publicado resultados sobre benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos son los de un conjunto sintético de sanidad separado del entrenamiento.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU.
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier equipo: los pesos son un fichero JSON y la inferencia se ejecuta en navegador o en Node.js 20 o superior.
- Opciones de despliegue: Node.js (ejecución directa del módulo `classifier.mjs`), navegador web y Hugging Face Spaces (demo `zook4/atlas-dev-models`).
- Latencia y throughput: no disponibles; al ser un clasificador de n-gramas sobre fragmentos cortos, la latencia esperada es de milisegundos, pero no se reportan medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CI Log Triage (zook4) | Clasificador de n-gramas | No disponible | No disponible | Inglés | No disponible | Hugging Face, ejecución en navegador y Node.js |
| Clasificadores de texto tipo DistilBERT fine-tuneados para logs | Transformer encoder | ~66 M (DistilBERT base) | 512 tokens | Multilingüe según checkpoint | Variable según checkpoint | Hugging Face, vLLM, TGI |
| Modelos de lenguaje pequeños para triaje (p. ej. variantes de 1-3 B) | Transformer decoder | 1-3 B | 4k-32k tokens | Multilingüe | Variable | Hugging Face, llama.cpp, Ollama |

No se dispone de datos de rendimiento comparables publicados para CI Log Triage frente a estas alternativas; la comparación es estructural (tipo de modelo, tamaño y despliegue), no de calidad.

## Limitaciones y advertencias

- Entrenado únicamente con 44 ejemplos sintéticos en inglés; no se ha evaluado sobre logs reales de CI.
- Logs con múltiples fallos independientes pueden recibir una única etiqueta engañosa.
- Solo admite inglés; fragmentos en otros idiomas o con mucho ruido no están cubiertos.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: el resultado debe tratarse como una sugerencia de primera inspección, no como un diagnóstico.
- Sin datos de sesgo publicados; el vocabulario y los ejemplos reflejan los sesgos del autor.
- No apto para decisiones automáticas sin revisión humana dada la ausencia de evaluación en datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zook4/ci-log-triage
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/zook4/atlas-dev-models
