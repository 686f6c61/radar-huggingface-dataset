# nitpicky-app/nitpicky-rewriter-2b

## Resumen

Nitpicky rewriter 2B es un modelo de reescritura de texto en inglés, afinado a partir de Qwen/Qwen3.5-2B (licencia Apache 2.0) por el proyecto nitpicky-app. Su propósito es reescribir un pasaje cuando el usuario lo solicita, conservando la voz y el estilo del autor original, y se distribuye como GGUF de 8 bits (2,0 GB) para ejecutarse localmente con llama.cpp. Es el rewriter por defecto de las aplicaciones de Nitpicky, un corrector gramatical gratuito y de código abierto para Windows, Chrome y Edge.

El modelo tiene 1.881.825.088 parámetros en los metadatos del Hub y está pensado para un caso de uso acotado: edición de texto asistida dentro de una aplicación de escritura, con verificación posterior mediante comprobaciones heurísticas (nombres propios, números, negaciones, afirmaciones añadidas y frases típicas de IA). Es relevante porque muestra un patrón de despliegue muy concreto: un modelo pequeño cuantizado, integrado en una app de escritorio, con prompts y reintentos versionados en el propio repositorio de la aplicación.

La información publicada es escasa: no hay pipeline declarado, ni contexto, ni datos de cuantizaciones alternativas, ni benchmarks estándar. Los únicos datos de calidad son métricas internas de "usabilidad" y de deriva semántica evaluadas con jueces LLM sobre 250 pasajes de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de Qwen/Qwen3.5-2B; arquitectura base no detallada en la model card) |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 bits (única publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (repo de 2,0 GB) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo más allá de que es un fine-tune de Qwen/Qwen3.5-2B. El entrenamiento se hizo en dos fases: primero un ajuste supervisado sobre pasajes procedentes de Project Gutenberg, Wikinews, Tatoeba y Stack Exchange (todos con licencias compatibles salvo la última, CC BY-SA, que condiciona la licencia final de los pesos), con reescrituras objetivo generadas por Smaug-Humanizer (Apache 2.0) y filtradas; después, entrenamiento de preferencias sobre pares de salidas del propio modelo.

No se indican número de tokens de entrenamiento, composición exacta del dataset ni si hubo RLHF o DPO explícitos (solo "preference training on pairs of the model's own outputs"). Tampoco se describe ninguna innovación técnica como decodificación especulativa o atención lineal. Lo más destacable del diseño es externo al modelo: la aplicación solicita hasta cuatro versiones y muestra la primera que supera una batería de comprobaciones (nombres, números, negación, afirmaciones añadidas y frases típicas de IA), con reintentos.

## Capacidades

- Reescritura de texto en inglés: reformula un pasaje manteniendo la voz del autor, a petición explícita.
- Conversacional: los tags del Hub incluyen `conversational` y `endpoints_compatible`.
- Procesamiento pasaje a pasaje (no documentos largos).
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Corrección estilística en el editor de Nitpicky: la app de escritorio descarga el GGUF y lo ejecuta con llama.cpp; el modelo reescribe el pasaje seleccionado y la app valida la salida con sus comprobaciones antes de mostrarla al usuario.
- Integración en extensiones de navegador (Chrome y Edge): el mismo modelo sirve de rewriter por defecto en el flujo de escritura de correos, formularios o comentarios, con la lógica de prompts y reintentos en `extension/public/writing-tools.js`.
- Herramientas internas de documentación en inglés: reescritura de párrafos para ajustar tono o claridad manteniendo nombres, cifras y negaciones, gracias a las comprobaciones que acompañan al modelo en la app.
- Prototipado de asistentes de edición offline: al ser un GGUF de 2,0 GB que corre en local, permite experimentar con reescritura asistida sin enviar texto a servicios externos.
- Evaluación de pipelines de verificación post-generación: útil como caso de estudio para medir cuánta deriva semántica introduce un rewriter pequeño (6,8%–7,6% según los jueces LLM del autor) y calibrar filtros propios.
- Base para fine-tunes posteriores en tareas de edición: punto de partida pequeño y con licencia compartida (CC BY-SA 4.0) para experimentos de reescritura en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas son internas del autor, medidas sobre 250 pasajes de desarrollo con comprobaciones de la propia aplicación:

| Metrica | 2B | 4B (modelo hermano) |
|---|---|---|
| Usable, hasta cuatro versiones | 80,0% | 82,4% |
| Usable, una versión y un reintento | 72,8% | 75,6% |
| Deriva de significado (juez LLM 1; 920 pasajes, una versión) | 6,8% | aproximadamente igual (5,6% en muestra menor) |
| Deriva de significado (juez LLM 2; misma muestra) | 7,6% | aproximadamente igual (6,6% en muestra menor) |
| Tamano | 2,0 GB | 4,5 GB |

Los propios autores advierten de que los jueces fueron modelos de lenguaje, no personas, y de que los pasajes sirvieron para elegir el modelo, por lo que cabe esperar resultados algo peores en texto nuevo.

## Requisitos de hardware

- VRAM estimada: el GGUF de 8 bits ocupa 2,0 GB, por lo que la inferencia cabe aproximadamente en 2,5–3,5 GB de VRAM contando la caché KV, que depende del contexto (no publicado).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o superiores, y también en iGPU con memoria unificada suficiente.
- Despliegue: llama.cpp (método oficial usado por la app de escritorio); también debería ser compatible con Ollama y servidores compatibles con GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles.
- Ejecución en CPU: viable por tamaño y cuantización, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| nitpicky-rewriter-2B | 1.881.825.088 | no disponible | Usable 80,0% (hasta 4 versiones), deriva 6,8%–7,6% | CC BY-SA 4.0 | GGUF 8-bit |
| nitpicky-rewriter-4B (hermano) | no disponible | no disponible | Usable 82,4%, deriva 5,6%–6,6% (muestra menor) | no disponible | GGUF (4,5 GB) |
| Qwen/Qwen3.5-2B (base) | no disponible en la ficha | no disponible | no disponible | Apache 2.0 | no disponible |
| Smaug-Humanizer (generador de datos) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Solo inglés y pasaje a pasaje: no está pensado para documentos largos ni otros idiomas.
- Puede omitir detalles o alterar lo que afirma una frase; sin las comprobaciones de la app pasan más derivas semánticas. El autor recomienda leer siempre la reescritura antes de usarla.
- Las métricas de calidad proceden de jueces LLM y de pasajes usados en la selección del modelo, por lo que están sesgadas al alza.
- Licencia CC BY-SA 4.0 derivada del uso de datos de Stack Exchange: obliga a compartir igual y puede ser restrictiva para uso comercial propietario.
- No se documenta el modelo que generó el texto de entrenamiento de Smaug-Humanizer, lo que introduce incertidumbre sobre la procedencia de parte de los datos.
- No hay datos de contexto, sesgos, alucinación fuera de la tarea de reescritura ni comportamiento en tareas generales.
- Riesgo de frases típicas de IA, mitigado en la app mediante comprobaciones, pero no garantizado en otros usos.

## Enlaces

- Hugging Face: https://huggingface.co/nitpicky-app/nitpicky-rewriter-2b
- Repositorio del proyecto: https://github.com/nitpicky-app/nitpicky
- Prompts y comprobaciones de la app: https://github.com/nitpicky-app/nitpicky/blob/main/extension/public/writing-tools.js
- Licencias de datos de entrenamiento: https://github.com/nitpicky-app/nitpicky/blob/main/DATA_LICENSES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Generador de reescrituras objetivo: https://huggingface.co/abacusai/Smaug-Humanizer
