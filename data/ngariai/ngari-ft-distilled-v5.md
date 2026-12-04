# NGARiAI/ngari-ft-distilled-v5

## Resumen

NGARi ngari-ft-distilled-v5 es un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por NGARiAI como parte de su programa "Open Source Saturday" (edición 001, 28 de noviembre de 2026). Se distribuye como un único archivo GGUF cuantizado en Q4_K_M de 0,99 GB, pensado para despliegue en el borde (edge AI) y para su uso a través de Ollama, y ocupa el rol de "fast tier" en la infraestructura del propio autor (referenciado como `ngari-ft-distilled-v5:stable` en `core/api/tiers.py`).

El modelo parte de la arquitectura transformer densa de Qwen2.5-1.5B-Instruct (1.543.714.304 parámetros reales según los safetensors del repositorio) y aplica un ajuste fino cuyo objetivo declarado es mejorar el conocimiento general a costa del rendimiento aritmético. La propia model card reconoce ese intercambio: sube MMLU de 0,55 a 0,57 (dos puntos) y baja GSM8K de 0,56 a 0,42 (catorce puntos) respecto al base sin modificar.

Es relevante ahora por dos motivos: por un lado, es un ejemplo poco habitual de ficha que publica explícitamente sus regresiones y los registros por ejemplo que las respaldan; por otro, el checkpoint ha sido marcado como **superseded** el 29 de noviembre de 2026 en favor de `NGARiAI/ngari-ft-distilled`. El autor indica que esta tarjeta no se mantiene y no formula ninguna afirmación de rendimiento más allá de los números citados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct, no confirmada en la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`ngari-ft-distilled-v5-q4_K_M.gguf`, 0,99 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parámetros aproximadamente. La model card describe el proceso como "adapter o full fine-tune" sin especificar cuál de las dos variantes se aplicó, y remite a la receta publicada en el repositorio `NGARiAI/ngari-datasets`, bajo el directorio `training/`, para los detalles. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación declarada no es arquitectónica sino metodológica: el autor publica los registros de evaluación por ejemplo (`quality_ngari-ft-distilled-v5-stable_20261119T041255Z.json` y `quality_ngari-ft-distilled-v5-stable_20261119T041434Z.json`) con los nombres de campo originales del evaluador, y afirma explícitamente que dos de esos registros no se han re-derivado. La tarjeta incluye además una sección "What this is not" que reconoce que el modelo base supera a este checkpoint en GSM8K.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base Instruct.
- Conocimiento general medido en MMLU (0,57 de accuracy según la tarjeta).
- Razonamiento aritmético limitado: GSM8K cae a 0,42, por debajo del base (0,56).
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y con el ecosistema Ollama.

## Casos de uso

- Clasificación y enrutado de consultas en el borde: con 0,99 GB en Q4_K_M cabe en dispositivos con poca memoria y permite etiquetar o derivar peticiones antes de enviarlas a un modelo mayor, que es precisamente el rol de "fast lane" que el autor le asigna.
- Asistente conversacional de baja latencia en local: para respuestas cortas en inglés en portátiles o mini-PC sin GPU dedicada, donde el coste de cargar un modelo mayor no se justifica.
- Extracción de campos en pipelines de datos: tareas de parsing y normalización de texto en inglés donde el conocimiento general importa más que la aritmética, aprovechando la mejora en MMLU.
- Prototipado rápido con Ollama: el formato GGUF y la etiqueta `ollama` permiten levantar un endpoint compatible en minutos para validar flujos de producto antes de invertir en infraestructura.
- Filtrado previo en sistemas RAG: el modelo puede puntuar o reformular consultas en inglés antes de la recuperación, reduciendo el número de llamadas al modelo generador principal.
- Evaluación de linaje y reproducibilidad: dado que el autor publica la receta y los registros de evaluación, sirve como caso de estudio para auditar cómo un ajuste fino puede mejorar una métrica y degradar otra de forma medible.
- No recomendado para cálculo, contabilidad ni problemas matemáticos de varios pasos, dada la caída de catorce puntos en GSM8K.

## Benchmarks y rendimiento

| Benchmark | ngari-ft-distilled-v5 | Qwen2.5-1.5B-Instruct (base) | Delta |
|---|---|---|---|
| MMLU (accuracy) | 0,57 | 0,55 | +0,02 |
| GSM8K (accuracy) | 0,42 | 0,56 | -0,14 |

Los datos proceden de la model card del autor. No se han publicado en la información disponible resultados de HumanEval, MMLU-Pro, MT-Bench ni otras evaluaciones. El autor advierte que no presenta comparaciones de capacidad con modelos mayores ni resultados de un solo tablero como si fueran de flota.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,0-1,2 GB con Q4_K_M, incluyendo overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores; también en iGPU con memoria unificada suficiente.
- Opciones de despliegue: Ollama (etiqueta explícita), llama.cpp, y servidores compatibles con endpoints según la etiqueta `endpoints_compatible`. vLLM y TGI no están confirmados para este checkpoint GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| ngari-ft-distilled-v5 | 1,54 B | no disponible | 0,57 | 0,42 | Apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-1.5B-Instruct | 1,54 B | no disponible | 0,55 | 0,56 | Apache-2.0 | safetensors, GGUF |
| NGARi ngari-ft-distilled (sucesor) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

La comparación con el base es la única respaldada por números en la información disponible. El sucesor `NGARiAI/ngari-ft-distilled` se menciona como checkpoint actual, pero no se aportan sus métricas.

## Limitaciones y advertencias

- Checkpoint marcado como **superseded** el 29 de noviembre de 2026; el autor recomienda migrar a `NGARiAI/ngari-ft-distilled` y advierte que esta tarjeta no se mantiene.
- Regresión aritmética documentada: GSM8K baja de 0,56 a 0,42 respecto al base, una pérdida de catorce puntos que el propio autor califica de significativa.
- Solo inglés: el campo `language` declara únicamente `en`.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de un modelo de 1,5 B.
- Sesgos conocidos: no documentados en la tarjeta.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del base Qwen2.5-1.5B-Instruct, también Apache-2.0 según la tarjeta.
- Solo se publica una cuantización (Q4_K_M); no hay versiones en FP16, Q8_0 ni Q5_K_M en este repositorio.
- El autor declara que dos de los registros de evaluación no se han re-derivado, por lo que la trazabilidad completa de esos números no está garantizada.
- No se especifica si el ajuste fue por adapter o full fine-tune, lo que dificulta reproducir el resultado sin consultar la receta externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft-distilled-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Sucesor: https://huggingface.co/NGARiAI/ngari-ft-distilled
- Dataset y receta de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Colección Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Programa y reglas: https://ngari.ai/open-source-saturday
