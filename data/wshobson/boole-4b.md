# wshobson/Boole-4B

## Resumen

Boole 4B es un modelo de decisión tipada de 4.200 millones de parámetros desarrollado por wshobson, publicado como fine-tune completo de Qwen/Qwen3.5-4B. No es un modelo generativo conversacional: recibe un estado (texto o JSON) junto con una o más preguntas tipadas y devuelve, en un único forward pass, una distribución de probabilidades sobre las respuestas permitidas de cada pregunta, sin emitir texto libre.

El modelo cubre tres tipos de pregunta: `choice` (clasificación entre opciones definidas en la petición, sin entrenamiento adicional), `noul` (sí/no con probabilidad) y `score` (valoración ordinal sobre niveles descritos por el usuario). Soporta hasta 255 opciones por pregunta y preguntas de hasta 32.768 tokens, lo que lo sitúa en el rango de clasificadores zero-shot de contexto largo.

Su relevancia radica en que sustituye el patrón habitual de "prompt + parseo de la salida del LLM" por una interfaz tipada con probabilidades calibradas por temperatura por tipo de pregunta, orientada a enrutamiento, filtrado, guard rules y selección de herramientas. La versión publicada es la primera pública del autor y requiere código de inferencia propio incluido en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B, con atención bidireccional en las capas de atención completa |
| Parámetros totales | 4.205.751.296 (4,2 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens para la pregunta más larga |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16, unos 8 GB) |
| Idiomas soportados | inglés (entrenado mayoritariamente en texto en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de texto de Qwen/Qwen3.5-4B y aplica un fine-tune de pesos completos, sin adaptadores. La innovación clave es que las capas de atención completa se entrenaron con atención bidireccional, de modo que cada posición lee el prompt completo; por eso no puede servirse con un runtime causal estándar y no se ofrecen builds para vLLM, llama.cpp, GGUF u Ollama (ejecutarlos con atención causal degrada las respuestas). Cada pregunta se convierte en un prompt que contiene el estado, las instrucciones y las opciones, cada opción asociada a un símbolo de un solo token; el modelo ejecuta un único forward pass y los logits de esos símbolos en la última posición se convierten en probabilidades. Las puntuaciones se calculan en float de 32 bits porque en bfloat16 los empates exactos entre opciones se vuelven frecuentes.

El entrenamiento usó datasets públicos con licencias que permiten uso comercial: 497 fuentes listadas en `data-card.csv`, con un conjunto principal de unas 590.000 filas. Aproximadamente la mitad son filas generales de decisión tipada de corpus públicos y la otra mitad filas con los formatos de petición de los benchmarks del Decision Index público. Para las filas Choice y Noul, la mitad del objetivo es la etiqueta gold y la otra mitad la probabilidad que asigna un modelo profesor, Perplexity Decider v1.3 27B (licencia Apache-2.0); las filas Score usan solo la etiqueta gold. El recetario fue una pasada con tasa de aprendizaje 3e-6. Las probabilidades se calibran con una temperatura por tipo de pregunta ajustada sobre filas de validación del conjunto de entrenamiento y almacenada en `calibration.json`.

## Capacidades

- Clasificación zero-shot de texto o registros JSON en clases definidas en la propia petición, sin reentrenamiento.
- Preguntas booleanas (`noul`) con probabilidad de "sí", útiles para enrutamiento, filtrado y reglas de guarda.
- Valoración ordinal (`score`) sobre niveles descritos por el usuario, con nivel medio, probabilidades por nivel y confianza.
- Selección de una opción entre hasta 255 candidatos (herramientas, intenciones, documentos).
- Procesamiento por lotes: varias preguntas sobre un mismo estado se resuelven en un solo batch.
- Preguntas de hasta 32.768 tokens, aptas para documentos largos o registros extensos.
- No genera texto ni explica sus respuestas; devuelve únicamente probabilidades.
- No dispone de tool calling generativo, modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica el mensaje del cliente en categorías definidas en la petición (`billing`, `shipping`, `other`) y devuelve probabilidades por categoría, lo que permite dirigir el ticket al equipo correcto con un umbral de confianza.
- Reglas de guarda en pipelines de entrada: preguntas `noul` como "¿el usuario solicita datos personales de terceros?" o "¿el mensaje contiene una amenaza?" devuelven una probabilidad de sí que se compara con un umbral antes de dejar pasar la petición.
- Selección de herramienta o intención: con hasta 255 opciones por pregunta, se puede pasar el catálogo de herramientas o intenciones como criterios y elegir la más probable en un único forward pass, sin generar texto intermedio.
- Moderación y priorización: preguntas `score` con niveles como "calma / molesto / enfadado" permiten ordenar una cola de mensajes por urgencia o enfado usando el nivel medio y la confianza.
- Clasificación de documentos largos: con 32.768 tokens de contexto, se puede clasificar un contrato, un informe o un hilo completo sin trocear, pasando el texto como estado y las categorías como criterios.
- Etiquetado de registros JSON: al aceptar JSON como estado, encaja en pipelines ETL donde cada registro se clasifica en varias dimensiones a la vez (varias preguntas en un mismo batch).
- Evaluación de calidad de contenido: valoración ordinal de respuestas generadas o resúmenes sobre una escala descrita por el usuario, con probabilidades por nivel para calibrar umbrales.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Public Decision Index, edición 0.3, ejecución completa | 66,27 |
| Puntuación completa del tablero (tests privados, 21 de diciembre de 2026) | 55,70 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8 GB en bfloat16 para los pesos; el cálculo de las puntuaciones se hace en float de 32 bits, por lo que conviene margen adicional para el prompt y los logits.
- GPU recomendadas: el autor indica un único dispositivo CUDA; no especifica modelos concretos. Por tamaño, cabe en GPUs de 16 GB o más (RTX 4090, A10, L4) y en A100/H100 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM en bfloat16.
- Opciones de despliegue: únicamente el código de inferencia incluido en la carpeta `inference/` del repositorio (clase `Boole`), con Python 3.12, `torch` 2.14.1, `transformers` 5.19.0 y `flash-linear-attention` 0.6.1. Sin `flash-linear-attention` funciona con rutinas más lentas y números ligeramente distintos. No hay soporte para vLLM, llama.cpp, GGUF, Ollama ni TGI, y un `generate` estándar no produce las respuestas del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boole 4B | 4,2 mil millones | 32.768 tokens | Decisión tipada con probabilidades, sin generación de texto | Apache-2.0 | Hugging Face, requiere código de inferencia propio |
| Perplexity Decider v1.3 27B | 27 mil millones (según la model card) | no disponible | Decisor; usado como profesor en el entrenamiento de Boole | Apache-2.0 | no disponible |
| Qwen/Qwen3.5-4B | 4 mil millones (modelo base) | no disponible | LLM generativo de propósito general | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto ni explica sus respuestas, solo devuelve probabilidades.
- Entrenado mayoritariamente en inglés; el rendimiento en otros idiomas no está garantizado.
- Las respuestas son probabilidades y pueden ser erróneas; el autor advierte explícitamente de no usarlo en solitario para decisiones sobre salud, dinero, posición legal o seguridad de las personas.
- La atención bidireccional impide servirlo con runtimes causales estándar; usar vLLM, llama.cpp, GGUF u Ollama con atención causal empeora las respuestas.
- Las puntuaciones deben calcularse en float de 32 bits; en bfloat16 los empates exactos entre opciones son frecuentes.
- Dependencias de versión muy concretas (Python 3.12, `torch` 2.14.1, `transformers` 5.19.0, `flash-linear-attention` 0.6.1); sin la librería de atención lineal los resultados pueden variar ligeramente.
- Es la primera versión pública del modelo, con 89 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B y el profesor Perplexity Decider v1.3 27B tienen sus propias condiciones que conviene revisar.
- No se han publicado benchmarks independientes más allá del Decision Index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wshobson/Boole-4B
- Demo Space: https://huggingface.co/spaces/wshobson/Boole-4B-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Data card del entrenamiento: `data-card.csv` en el repositorio del modelo
- Configuración de entrenamiento: `boole_training.json` en el repositorio del modelo
- Calibración: `calibration.json` en el repositorio del modelo
