# SLM-Records/Nikity__lille-130m-base

## Resumen

Lille 130M Base es un modelo de lenguaje de 127,17 millones de parámetros desarrollado por Nikity (replicado en el Hub bajo la organización SLM-Records) como pieza central de un stack de aprendizaje profundo completamente abierto: tokenizador propio, dataset curado, optimizador eficiente en memoria y framework de evaluación, todo publicado. Emplea una arquitectura Transformer decoder moderna con Grouped-Query Attention (GQA), RoPE y RMSNorm.

La versión Base se ha preentrenado con 4.270 millones de tokens de FineWeb-Edu tras un paso de postprocesado para retener solo el contenido de mayor calidad. Está pensada para completado de texto y conocimiento general, y sirve como punto de partida para ajuste fino; el autor publica además una variante instruct ajustada sobre Kyoto-Corpus.

Su relevancia radica en dos factores: el tamaño reducido (ejecutable en GPU de consumo e incluso CPU con cuantización) y la trazabilidad total del pipeline de entrenamiento. No obstante, el propio autor documenta que en diagnósticos industriales el modelo se queda en nivel de azar (27,9 % frente a 27,5 % de adivinación), por lo que su utilidad práctica se limita a tareas de lenguaje general y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con Grouped-Query Attention (GQA), RoPE y RMSNorm |
| Parametros totales | 127.236.768 (127,17 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; el formato ONNX permite cuantización posterior, no se detalla) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tokens de preentrenamiento | 4.270 millones |
| Dataset | HuggingFaceFW/fineweb-edu (con filtrado de calidad) |
| Tamano del repositorio | 2,3 GB |
| Versiones | Base y Instruct (Nikity/lille-130m-instruct) |

## Arquitectura y entrenamiento

Lille es un Transformer decoder estándar con atención agrupada por consultas (GQA), incrustaciones posicionales rotatorias (RoPE) y normalización RMSNorm, una combinación orientada a reducir el coste de memoria y el cálculo de la atención frente a la atención multi-cabeza clásica. El modelo no emplea mezcla de expertos ni arquitecturas híbridas: es un decoder denso completo.

El preentrenamiento consumió 4.270 millones de tokens extraídos de FineWeb-Edu, un corpus de documentos web educativos filtrados. El autor aplicó un postprocesado adicional para conservar únicamente el contenido de mayor calidad. El entrenamiento se realizó con un tokenizador propio y un optimizador eficiente en memoria también publicado. No se documenta en la información disponible si hubo fases de RLHF o DPO en la versión Base; la Instruct se ajusta sobre Kyoto-Corpus, pero no se especifican los métodos de alineación. La tokenización y longitud de contexto no aparecen en la ficha.

## Capacidades

- Generación de texto y completado de secuencias en inglés, con conocimiento general derivado de contenido web educativo.
- Punto de partida para ajuste fino (fine-tuning) en tareas específicas.
- Conversación y seguimiento de instrucciones en la variante Lille-130M-Instruct, ajustada sobre Kyoto-Corpus.
- Compatibilidad con dos backends: Hugging Face Transformers (requiere el paquete `simpleai-sdk` para registrar la clase `LilleConfig`/`LilleForCausalLM`) y ONNX.
- Interfaz de alto nivel mediante el SDK `simple_ai` con métodos `chat()` (con historial y `reset_chat()`) y `generate()` con parámetros `temperature`, `top_p` y `max_new_tokens`.
- Soporte multilingüe: solo inglés declarado.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Completado de texto en inglés en aplicaciones de escritura asistida: el modelo puede continuar prompts con `generate()` a baja latencia gracias a su tamaño de 127 millones de parámetros, adecuado para ejecución local.
- Ajuste fino para dominios específicos: al publicarse el tokenizador, el dataset y el optimizador, es viable reentrenar sobre corpus propio con presupuesto de cómputo reducido (4.270 millones de tokens de preentrenamiento como referencia).
- Prototipado de pipelines de generación en investigación: sirve como punto de control pequeño para validar infraestructura de evaluación con `lm-eval` o `simple-eval` antes de escalar a modelos mayores.
- Despliegue en entornos sin GPU: la disponibilidad de pesos en ONNX permite inferencia en CPU para demos y pruebas de integración.
- Educación y divulgación sobre entrenamiento de LLM: el stack completo publicado (datos, tokenizador, optimizador) permite reproducir el proceso de preentrenamiento a escala reducida.
- Evaluación comparativa de sesgo de posición en benchmarks de opción múltiple: el autor documenta que Lille elige la opción "A" más del 90 % de las veces en FailureSensorIQ y DiagnosticIQ, lo que lo convierte en un caso de estudio útil para metodologías de evaluación.
- Chat básico en inglés mediante la variante Instruct con el SDK `simple_ai`: gestión de conversaciones multi-turno con historial y reinicio de contexto.

## Benchmarks y rendimiento

Resultados publicados para Lille-130M-Base en diagnósticos industriales (lm-eval 0.4.13, zero-shot, puntuación por letra de mayor probabilidad logarítmica):

| Benchmark | Preguntas | Accuracy | Nivel de azar |
|---|---|---|---|
| FailureSensorIQ (una respuesta correcta) | 2.667 | 27,9 % | 27,5 % |
| DiagnosticIQ | 6.690 | 26,8 % | 26,9 % |

Puntuaciones adicionales detalladas por el autor: al puntuar el texto completo de la respuesta en FailureSensorIQ se obtiene 27,2 % (28,8 % normalizado por longitud); en DiagnosticIQ, promediado por tipo de activo, 29,1 % frente a un azar de 26,7 %. El autor señala que el modelo selecciona la opción "A" más del 90 % de las veces en ambos benchmarks.

Las evaluaciones de Lille-130M-Instruct se presentan en la model card como imagen (`assets/evaluations.png`) y no como tabla numérica, realizadas con el framework abierto `simple-eval`; los datos comparativos de otros modelos provienen del Open LLM Leaderboard o de sus respectivas model cards. No hay resultados numéricos de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 127,17 millones de parámetros, ~255 MB en fp16 y ~510 MB en fp32 solo para pesos; el consumo real añade la caché KV, no cuantificada en la documentación disponible.
- GPU recomendadas: cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090), así como en A100/H100 para despliegues en lote.
- Cabe en GPU de consumo: sí, sin restricciones prácticas por memoria.
- Opciones de despliegue: `simpleai-sdk` sobre backend Hugging Face o ONNX (soportados explícitamente); Transformers con registro de `LilleConfig` y `LilleForCausalLM`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Lille-130M-Base | 127,17 M | no disponible | Apache 2.0 | Hugging Face (safetensors, ONNX) | Nivel de azar en FailureSensorIQ y DiagnosticIQ |
| SmolLM2 | no disponible en la información | no disponible | no disponible | Referenciado en la model card en comparaciones con `simple-eval` | Datos ARC-C/ARC-E tomados de su model card o del Open LLM Leaderboard |
| Modelos instruct evaluados en la card | no disponible | no disponible | no disponible | Datos del Open LLM Leaderboard | Solo figura la comparativa gráfica de `assets/evaluations.png` |

No se dispone de datos numéricos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor recomienda explícitamente no usar Lille para decisiones de mantenimiento: en FailureSensorIQ y DiagnosticIQ se sitúa en nivel de azar y sesga más del 90 % de sus respuestas hacia la opción "A".
- Sesgo de posición documentado en tareas de opción múltiple, con impacto directo en la fiabilidad de evaluaciones de formato cerrado.
- No se ha comprobado la posible solapación (overlap) de los datos de test con FineWeb-Edu, según indica el autor.
- Idioma: solo inglés; no se documenta calidad en castellano u otros idiomas.
- Ventana de contexto no especificada, lo que impide garantizar comportamiento en prompts largos.
- Riesgo de alucinación propio de un modelo de 127 millones de parámetros entrenado con 4.270 millones de tokens; no se documentan mitigaciones (RLHF, DPO, filtros de salida).
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia; no hay cláusulas de uso restringido documentadas.
- El uso con `transformers` requiere actualmente instalar `simpleai-sdk` y registrar manualmente la configuración y el modelo; la arquitectura no está integrada de forma nativa en la librería.
- El repositorio aparece sin descargas ni likes en el Hub en la fecha de consulta (0/0), lo que indica ausencia de validación comunitaria.
- La variante identificada en el Hub como `SLM-Records/Nikity__lille-130m-base` apunta a la versión pública `Nikity/lille-130m-base`; conviene verificar integridad y procedencia de los pesos antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Nikity__lille-130m-base
- Modelo original (versión base): https://huggingface.co/Nikity/lille-130m-base
- Modelo instruct: https://huggingface.co/Nikity/lille-130m-instruct
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Kyoto-Corpus: https://huggingface.co/datasets/Nikity/Kyoto-Corpus
- Framework de evaluación simple-eval: https://github.com/Nikityyy/simple-eval
- Repositorio del proyecto Lille: https://github.com/Nikityyy/lille
- Código de evaluación industrial: https://github.com/Nikityyy/lille/tree/main/eval/industrial
- Dataset FailureSensorIQ: https://huggingface.co/datasets/ibm-research/FailureSensorIQ
- Dataset DiagnosticIQ: https://www.kaggle.com/datasets/devindesilva1710/diagnosticiq-paper-rules
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
