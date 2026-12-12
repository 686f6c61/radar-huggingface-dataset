# verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF

## Resumen

Nanbeige4.3-3B Opus-4.7 Reasoning Distill (GGUF) es una destilación de razonamiento publicada por el desarrollador independiente verycoololiver (obstudio.org) sobre el modelo base Nanbeige/Nanbeige4.3-3B, un transformer de 3B parámetros con arquitectura de bucles (`num_loops=2`) y soporte nativo de etiquetas think. El modelo traslada trazas de cadena de pensamiento de Claude Opus 4.6 y 4.7 Max a un modelo pequeño mediante un adaptador LoRA de rango 16, con el objetivo de mejorar la calidad del razonamiento paso a paso en un modelo que cabe en hardware de consumo.

El problema que aborda es concreto: los modelos de 3B suelen producir cadenas de razonamiento truncadas o mal cerradas. El autor reporta mejoras medidas sobre un subconjunto de 20 problemas de GSM8K (del 70,0% al 80,0% de exact-match), un aumento de la tasa de cierre limpio de la etiqueta de cierre de pensamiento (del 65,0% al 70,0%) y una reducción de la pérdida de evaluación en razonamiento Opus retenido (de 2,0170 a 1,4887). Se distribuye en formato GGUF cuantizado para llama.cpp, Ollama y LM Studio.

Es relevante ahora porque demuestra un flujo de destilación reproducible y verificado (con auditoría de dataset y predicciones por problema en `eval_results.json`) sobre un modelo base de licencia Apache-2.0, lo que permite su uso comercial sin restricciones adicionales. No obstante, las métricas publicadas son de alcance limitado y no sustituyen a una evaluación completa tipo MMLU-Pro o GPQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (`num_loops=2`), soporte nativo de etiquetas think |
| Parametros totales | 4.169.800.704 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de Ollama usa `num_ctx 8192`) |
| Tipos de cuantizacion | Q4_K_M (2,40 GB) y Q8_0 (4,13 GB); adaptador LoRA en FP16 fusionado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (adaptador PEFT LoRA incluido en `adapter/`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 3B parámetros con una arquitectura de bucles que reutiliza bloques internos (`num_loops=2`), lo que aumenta la profundidad efectiva sin multiplicar el número de parámetros. Sobre esta base se aplicó un adaptador LoRA de rango 16 y alpha 32, con tasa de aprendizaje 2e-5, una época de entrenamiento y un tiempo de cómputo de 173,6 minutos en una Tesla T4. El adaptador se fusionó en FP16 y posteriormente se cuantizó con llama.cpp (commit `1f48d0c2dfbd`).

El entrenamiento se realizó sobre 1.350 trazas de razonamiento completas y equilibradas de Claude Opus 4.6 y 4.7, todas con longitud menor o igual a 2048 tokens y mapeadas byte a byte a la plantilla de pensamiento nativa de Nanbeige4.3. Los datasets de destilación citados son `lordx64/reasoning-distill-claude-opus-4-7-max` (4.962 trazas), `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` (4.948 trazas) y `nohurry/Opus-4.6-Reasoning-3000x-filtered` (576 trazas), todos bajo Apache-2.0. La innovación principal es la verificación estricta: solo se usan cadenas completas y no truncadas, y se mide la mejora antes y después en exactitud, tasa de cierre y pérdida de evaluación.

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa.
- Razonamiento paso a paso en modo pensamiento, con cadenas de hasta 2048 tokens y cierre limpio de la etiqueta de cierre de pensamiento.
- Razonamiento matemático de tipo GSM8K, con mejora medida del 70,0% al 80,0% en exact-match sobre un subconjunto retenido de 20 problemas.
- Resolución de problemas aritméticos de varios pasos con estructura de cadena de pensamiento destilada de Opus 4.6/4.7.
- Soporte de inferencia local en llama.cpp, Ollama, LM Studio y PocketPal.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible (modelo solo de texto).

## Casos de uso

- Tutoría de matemáticas en local: el modelo puede resolver problemas aritméticos de varios pasos mostrando la cadena de razonamiento completa, lo que resulta útil para entornos educativos donde se quiere ver el proceso y no solo la respuesta, con la ventaja de ejecutarse en un portátil con Q4_K_M.
- Asistente de razonamiento en el borde (edge): al ocupar 2,40 GB en Q4_K_M, se puede desplegar en dispositivos con poca memoria (móviles vía PocketPal, mini-PC) para tareas de cálculo y lógica sin conexión a la nube.
- Prototipado de pipelines de razonamiento: investigadores que quieran comparar trazas destiladas de Opus frente a otras destilaciones pueden usar el adaptador LoRA incluido (`adapter/`) y el `eval_results.json` como referencia reproducible.
- Generación de explicaciones paso a paso en documentación técnica: el modelo produce cadenas estructuradas que se pueden postprocesar para generar tutoriales de resolución de problemas.
- Evaluación de técnicas de destilación: el repo incluye auditoría de dataset, predicciones por problema y metadatos de verificación GGUF, lo que lo convierte en un caso de estudio para medir el efecto de LoRA r=16 sobre un modelo de 3B con bucles.
- Chat conversacional ligero en inglés: con temperatura 0,6 y top_p 0,95 (configuración recomendada por el autor), sirve para asistentes de texto de baja latencia en inglés donde no se requiere conocimiento factual extenso.
- Filtrado y verificación de razonamientos: la métrica de cierre limpio de la etiqueta de pensamiento permite usar el modelo para generar cadenas que luego se validan automáticamente en un pipeline de control de calidad.

## Benchmarks y rendimiento

| Metrica | Base (Nanbeige4.3-3B) | Opus-4.7 Distill | Delta |
|---|---:|---:|---:|
| GSM8K exact-match (subconjunto retenido de 20 problemas) | 70,0% (14/20) | 80,0% (16/20) | +10,0% |
| Tasa de cierre limpio de la etiqueta de pensamiento (`max_new_tokens=1024`) | 65,0% | 70,0% | +5,0% |
| Pérdida de evaluación en razonamiento Opus 4.6/4.7 retenido (81 filas) | 2,0170 | 1,4887 | -0,5283 |

No se han publicado resultados de MMLU, HumanEval, GPQA ni MMLU-Pro en la información disponible. Las cifras anteriores proceden de la model card del autor y se basan en un subconjunto pequeño (20 problemas), por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (2,40 GB de pesos más overhead de contexto); aproximadamente 4,5-5 GB con Q8_0 (4,13 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; Tesla T4 (usada en el entrenamiento) es suficiente; A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3050/3060 (6-8 GB), RTX 4060/4070, e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama create` con Modelfile), LM Studio y PocketPal. Compatible con endpoints según los tags del repo.
- Latencia y throughput estimados: no disponible en la información proporcionada; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Formato |
|---|---|---:|---:|---|---|
| Nanbeige4.3-3B Opus-4.7 Distill (este) | ~4,17B (3B con bucles) | no disponible (ejemplo con 8192) | 80,0% (20 problemas) | Apache-2.0 | GGUF, safetensors (LoRA) |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | no disponible | 70,0% (20 problemas) | Apache-2.0 | safetensors |
| Otras destilaciones de razonamiento de 3B | no disponible | no disponible | no disponible | variable | GGUF |

No se dispone de datos verificables de benchmarks para alternativas comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la categoría genérica de destilaciones de razonamiento de 3B.

## Limitaciones y advertencias

- Evaluación de alcance muy limitado: solo 20 problemas de GSM8K y pérdida de evaluación sobre 81 filas; no hay MMLU-Pro, GPQA ni evaluaciones de seguridad.
- Capacidad factual acotada por el tamaño: con ~3B parámetros (4,17B totales), el conocimiento del mundo es reducido y el riesgo de alucinación en preguntas factuales es alto.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Tasa de cierre limpio del 70,0%: un 30% de las generaciones pueden no cerrar correctamente la etiqueta de pensamiento, lo que exige postprocesado o validación en producción.
- Sesgos: no se documentan análisis de sesgo; al destilar trazas de un modelo propietario (Claude Opus), pueden heredarse sesgos y estilos de razonamiento del profesor.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; conviene revisar la licencia del modelo base Nanbeige4.3-3B (también Apache-2.0 según la model card).
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente de las métricas.
- Origen de los datos de destilación: las trazas provienen de un modelo propietario; el autor declara que los datasets son Apache-2.0, pero la cadena de custodia de dichas trazas no está auditada de forma independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset de destilación 1: `lordx64/reasoning-distill-claude-opus-4-7-max` (referenciado en la model card)
- Dataset de destilación 2: `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` (referenciado en la model card)
- Dataset de destilación 3: `nohurry/Opus-4.6-Reasoning-3000x-filtered` (referenciado en la model card)
- Autor: https://obstudio.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
