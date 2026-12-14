# Noggin-Labs/Noggimigo

## Resumen

Noggimigo es un motor de tutoría con IA diseñado para ejecutarse localmente, desarrollado por el Neural Computation and Cognition Lab (NCCL). No se trata de un modelo de lenguaje entrenado desde cero, sino de un sistema de tutoría experimental que combina una capa de aplicación determinista (que gestiona la progresión de lecciones y la verificación de respuestas) con una capa de modelo de lenguaje que propone explicaciones, pistas y preguntas socráticas al estudiante. El repositorio de Hugging Face actúa como acompañante del modelo y de la documentación del proyecto, cuyo código fuente se mantiene en GitHub.

El artefacto publicado en este repositorio es un adaptador LoRA resultado del experimento FT-001, un test de ingeniería de ajuste supervisado (SFT) realizado sobre el modelo base Qwen/Qwen3-0.6B. El experimento utilizó únicamente 5 ejemplos de entrenamiento, 1 época y 5 pasos de optimizador, con una pérdida de entrenamiento de 3,6843 y sin ejemplos de evaluación. El propio autor advierte explícitamente de que este resultado solo demuestra que el flujo de entrenamiento y recarga funcionó, y no establece ninguna mejora en la calidad de la tutoría, la generalización ni el aprendizaje del estudiante.

La relevancia de este proyecto es, por tanto, la de un banco de pruebas de investigación y desarrollo para flujos de tutoría asistida por IA en local, no la de un modelo listo para producción. El sistema soporta integraciones con proveedores de modelos locales, incluyendo Hugging Face Transformers y Ollama, y somete las respuestas generadas a comprobaciones y comportamientos de respaldo en la capa de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (Qwen3-0.6B); capa de aplicación determinista para progresión de lecciones |
| Parametros totales | No disponible (el adaptador no es un modelo autónomo; depende del checkpoint base Qwen3-0.6B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B, no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

Noggimigo se organiza en dos capas. La primera es una capa de aplicación determinista que controla la progresión de las lecciones y toma las decisiones de verificación de respuestas. La segunda es una capa de modelo de lenguaje que genera las explicaciones, pistas y avisos socráticos dirigidos al estudiante. Esta separación permite que la lógica pedagógica y de validación no dependa del comportamiento estocástico del modelo. El sistema admite integraciones con proveedores locales como Hugging Face Transformers y Ollama, y aplica comprobaciones del lado de la aplicación y comportamientos de respaldo sobre las respuestas generadas.

El único entrenamiento documentado es el experimento FT-001, un ajuste supervisado con LoRA sobre Qwen/Qwen3-0.6B. Los detalles reportados son: 5 ejemplos de entrenamiento, 1 época, 5 pasos de optimizador, 804 tokens supervisados y una pérdida de entrenamiento de 3,6843, sin ejemplos de evaluación. Tras el entrenamiento, el adaptador se recargó correctamente y se inspeccionó una respuesta generada. No se documentan composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas de decodificación o atención. El adaptador no es un modelo autónomo: requiere un checkpoint base compatible y el software de carga de adaptadores correspondiente.

## Capacidades

- Generación de texto orientada a tutoría: explicaciones, pistas y preguntas socráticas para el estudiante.
- Retroalimentación consciente de misconceptions (concepciones erróneas), según la descripción del sistema.
- Progresión estructurada de lecciones gestionada por la capa de aplicación determinista.
- Verificación de respuestas y comportamiento de respaldo del lado de la aplicación.
- Integración con proveedores de modelos locales: Hugging Face Transformers y Ollama.
- Ejecución local, sin dependencia obligatoria de proveedores remotos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes multi-paso, visión o audio: no documentados en la información disponible.

## Casos de uso

- Investigación en tutoría asistida por IA: el sistema sirve como banco de pruebas para estudiar cómo se combinan una capa determinista de progresión de lecciones con un modelo de lenguaje que genera pistas y explicaciones, permitiendo experimentar con la separación entre lógica pedagógica y generación.
- Desarrollo de prototipos de tutores locales: al soportar Transformers y Ollama, permite desplegar un tutor en una máquina local sin enviar datos del estudiante a proveedores remotos, lo que encaja con el requisito del autor de evitar información identificable en servicios externos.
- Evaluación de flujos de ajuste fino: el adaptador LoRA y el informe FT-001 documentan un flujo mínimo de entrenamiento y recarga que puede reutilizarse como plantilla para experimentos de SFT sobre modelos pequeños como Qwen3-0.6B.
- Pruebas de integración de capas de validación: la arquitectura con comprobaciones y respaldo del lado de la aplicación permite estudiar cómo filtrar o corregir respuestas generadas antes de mostrarlas al estudiante.
- Docencia e ingeniería de software educativo: el repositorio de GitHub y la documentación de arquitectura sirven como referencia para construir sistemas de tutoría con separación de responsabilidades entre lógica determinista y modelo generativo.
- Experimentación con modelos de 0,6B parámetros: al partir de Qwen3-0.6B, el sistema es adecuado para entornos con recursos limitados donde se quiere iterar rápidamente sobre el comportamiento del tutor sin grandes costes de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de entrenamiento reportado es el del experimento FT-001:

| Métrica | Resultado |
|---|---:|
| Ejemplos de entrenamiento | 5 |
| Épocas | 1 |
| Pasos de optimizador | 5 |
| Tokens supervisados | 804 |
| Pérdida de entrenamiento | 3,6843 |
| Ejemplos de evaluación | 0 |

El autor indica explícitamente que estas métricas no constituyen evidencia de eficacia educativa ni de mejora en la calidad de la tutoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al depender de Qwen3-0.6B, el modelo base es de pequeño tamaño y, en principio, apto para GPU de consumo, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información; el tamaño del modelo base (0,6B parámetros) sugiere que podría ejecutarse en hardware modesto, pero no se documenta.
- Opciones de despliegue: Hugging Face Transformers y Ollama, según la model card. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (motores de tutoría con IA) ni datos de rendimiento que permitan una comparación rigurosa. El modelo base Qwen/Qwen3-0.6B es el único punto de referencia técnico mencionado, pero no se ofrecen métricas comparativas.

## Limitaciones y advertencias

- El proyecto es experimental y no debe tratarse como una intervención educativa validada ni como evidencia de que la tutoría con IA mejora el aprendizaje.
- El adaptador FT-001 se entrenó con solo 5 ejemplos y 1 época; no hay evaluación ni comparación controlada, por lo que no demuestra generalización ni mejora de calidad.
- El adaptador no es un modelo autónomo: requiere un checkpoint base compatible y software de carga de adaptadores.
- Las respuestas del modelo son falibles; las comprobaciones del lado de la aplicación no garantizan que todas las explicaciones sean correctas.
- No debe usarse para diagnosticar discapacidades, condiciones neurológicas ni el estado cognitivo del estudiante.
- No deben interpretarse los tiempos de respuesta ni las marcas temporales del software como mediciones biológicas o neuronales.
- Debe evitarse enviar registros identificables de estudiantes o información sensible a proveedores remotos de modelos.
- No debe sustituir a los docentes; las salidas deben ser revisadas.
- Idiomas soportados, cuantizaciones y contexto no están documentados, lo que limita la planificación de despliegues en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre idoneidad educativa.

## Enlaces

- Hugging Face: https://huggingface.co/Noggin-Labs/Noggimigo
- GitHub del proyecto: https://github.com/NCCL-Research/noggimigo
- Documentación de arquitectura: https://github.com/NCCL-Research/noggimigo/blob/main/docs/ARCHITECTURE.md
- Informe del experimento FT-001: https://github.com/NCCL-Research/noggimigo/blob/main/experiments/FT-001/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
