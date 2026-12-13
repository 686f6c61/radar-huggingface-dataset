# TalalCoder/Wasl-0.5B-CPT

## Resumen

Wasl-0.5B-CPT es un modelo de lenguaje base de 0,5 mil millones de parámetros desarrollado por TalalCoder (Muhammad Talal Majeed y Saad Khan, proyecto de la asignatura CS-417 Large Language Models, NUST SEECS). Se trata de la etapa de preentrenamiento continuo (continual pre-training) del modelo Wasl-0.5B, construida a partir de Qwen/Qwen2.5-0.5B mediante LoRA con r=64 y alpha=128, posteriormente fusionado en los pesos base.

El objetivo del modelo es adaptar un transformer ya entrenado en inglés a un régimen bilingüe urdu-inglés sin degradar el rendimiento original en inglés. Para ello se entrenó sobre 10,24 millones de tokens con una mezcla del 75% en urdu (el corpus de la Assignment 1) y el 25% en inglés de replay procedente de FineWeb. La mezcla del 75% se eligió tras un barrido sobre 50, 75, 90 y 100% de urdu por ofrecer la mayor parte de la ganancia en urdu manteniendo el inglés al nivel del modelo base.

Es relevante porque demuestra una receta de adaptación lingüística de bajo coste (LoRA fusionado sobre un modelo pequeño) con resultados medibles: la perplejidad en urdu baja de 13,36 a 5,79 mientras el inglés se mantiene prácticamente igual (20,05 a 19,95). No es un modelo de chat: es un modelo base pensado para servir de punto de partida a instrucciones o a posteriores fine-tunings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas por el autor) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros. Sobre esa base se aplicó un preentrenamiento continuo con LoRA de rango 64 y alpha 128, cuyos adaptadores se fusionaron en los pesos finales, de modo que la inferencia no requiere cargar adaptadores adicionales.

El entrenamiento utilizó 10,24 millones de tokens con una composición del 75% en urdu (corpus de la Assignment 1) y el 25% en inglés de replay extraído de FineWeb. La proporción se seleccionó mediante un barrido sobre mezclas del 50, 75, 90 y 100% de urdu, buscando el punto que maximiza la mejora en urdu sin degradar el inglés respecto al modelo base. No se menciona en la model card el uso de RLHF, DPO ni otras etapas de alineación; se trata exclusivamente de preentrenamiento continuo.

## Capacidades

- Generación de texto en urdu e inglés como modelo base (continuación de secuencia, no instrucciones).
- Modelado de lenguaje bilingüe con perplejidad reducida en urdu (5,79 frente a 13,36 del base).
- Mantenimiento del rendimiento en inglés gracias al replay con FineWeb (perplejidad 19,95 frente a 20,05 del base).
- Punto de partida para fine-tuning supervisado o instruccional posterior.
- No soporta de forma nativa tool calling ni function calling (no es un modelo de instrucciones).
- No se documentan capacidades de agentes, razonamiento multi-paso, visión ni audio.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Preentrenamiento continuo de dominio en urdu: usar Wasl-0.5B-CPT como base para adaptar el modelo a un corpus específico (legal, médico, noticias) en urdu, aprovechando que ya parte de una perplejidad baja en ese idioma.
- Generación de texto y autocompletado en urdu: integrar el modelo en editores o asistentes de redacción en urdu para sugerencias de continuación, dado su buen modelado del idioma.
- Base para fine-tuning instruccional: servir como etapa previa a un SFT con pares instrucción-respuesta en urdu, reduciendo el coste frente a partir de Qwen2.5-0.5B sin adaptar.
- Investigación académica sobre mezclas de datos bilingües: reproducir o extender el barrido de proporciones urdu/inglés (50/75/90/100%) para estudiar el equilibrio entre idiomas.
- Evaluación de olvido catastrófico: usar el par base/CPT para medir cuánto se degrada el inglés tras el preentrenamiento continuo con replay, como referencia metodológica.
- Prototipado de bajo coste en CPU o GPU modesta: al ser un modelo de 0,5B, permite experimentar con generación de texto en urdu en entornos con recursos limitados.
- Filtrado y puntuación de corpus en urdu: emplear la perplejidad del modelo para puntuar y filtrar textos en urdu de calidad en pipelines de datos.

## Benchmarks y rendimiento

| Modelo | Perplejidad urdu (test) | Perplejidad inglés (test) |
|---|---:|---:|
| Qwen2.5-0.5B (base) | 13,36 | 20,05 |
| Wasl-0.5B-CPT (75% urdu) | 5,79 | 19,95 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB para los pesos (494M parámetros), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,5 GB; en 4 bits, alrededor de 0,3 GB (estimaciones a partir del número de parámetros; el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM en precisión completa.
- Opciones de despliegue: transformers (PyTorch), llama.cpp/Ollama (requiere conversión a GGUF, no publicada), vLLM y TGI (compatibles con arquitectura Qwen2, aunque no verificadas para este checkpoint).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Perplejidad urdu (test) |
|---|---|---|---|---|---|
| Wasl-0.5B-CPT | 494M | no disponible | ur, en | apache-2.0 | 5,79 |
| Qwen/Qwen2.5-0.5B | 494M | no disponible | multilingüe | apache-2.0 | 13,36 |
| Wasl-0.5B (instrucciones) | 494M | no disponible | ur, en | no disponible en la información | no disponible |

La comparativa se limita al modelo base del que deriva y a la variante instruccional del mismo proyecto; no se dispone de datos de otros modelos bilingües urdu-inglés de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes si se usa como asistente.
- Riesgo de alucinación inherente a un modelo de 0,5B entrenado con solo 10,24 millones de tokens de adaptación; la base Qwen2.5-0.5B ya tiene capacidad limitada de razonamiento y conocimiento factual.
- El entrenamiento se realizó sobre un corpus académico de urdu (Assignment 1) y FineWeb en inglés; la cobertura de dominios y registros es limitada y puede sesgar el estilo hacia el corpus usado.
- El equilibrio bilingüe se calibró empíricamente al 75% de urdu; mezclas distintas pueden degradar el inglés o reducir la ganancia en urdu.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- La longitud de contexto efectiva no se confirma en la model card; conviene verificar la de Qwen2.5-0.5B antes de usarlo en producción.
- Licencia apache-2.0: permite uso comercial, pero debe conservarse la atribución correspondiente y verificarse las condiciones del modelo base Qwen2.5-0.5B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TalalCoder/Wasl-0.5B-CPT
- Variante instruccional Wasl-0.5B: https://huggingface.co/TalalCoder/Wasl-0.5B
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
