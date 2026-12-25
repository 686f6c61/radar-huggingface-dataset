# Sentovara/Sentinel-214M-RGLL-Instruct

## Resumen

Sentinel-214M-RGLL-Instruct es un modelo de lenguaje de 213,9 millones de parámetros desarrollado por Sentovara, derivado mediante ajuste fino del modelo base Sentinel-214M-Base. Emplea la arquitectura Qwen3, se carga con la librería estándar `transformers` y dispone de una ventana de contexto de 2.048 tokens con un tokenizador propio del proyecto Sentinel.

Su rasgo diferencial no es el tamaño, sino el método de entrenamiento: RGLL (Retention-Gated Learning Loops), una técnica de aprendizaje continuo diseñada para mejorar capacidades específicas protegiendo el conocimiento previamente adquirido frente al olvido catastrófico. El modelo se orienta a conversación de un solo turno (una pregunta, una respuesta) y a tareas de razonamiento y aritmética evaluadas en estándares abiertos.

Es relevante para desarrolladores e investigadores interesados en modelos small-language-model de código abierto, entrenados desde cero, con licencia permisiva CC-BY-4.0, y en particular para estudiar cómo técnicas de aprendizaje continuo permiten especializar un modelo pequeño sin degradar sus habilidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (cargable con `transformers`) |
| Parametros totales | 213.945.344 (213,9 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | safetensors, GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer denso de 213,9 M de parámetros con tokenizador propio, compartido con Sentinel-214M-Base, del cual deriva por ajuste fino. Soporta inferencia en la ventana de 2.048 tokens y se carga directamente con `transformers` sin modificaciones del framework.

El entrenamiento se realizó en dos fases: primero un ajuste fino con RGLL (Retention-Gated Learning Loops), método de aprendizaje continuo creado por Jonathan Harriss que entrena una habilidad cada vez y activa mecanismos de retención para no perder conocimiento previo; después se aplicó la misma etapa instruct que en Sentinel-214M-Instruct. La ejecución del entrenamiento fue realizada por Claude (Anthropic). El modelo declara haber sido entrenado con el objetivo de maximizar las pruebas de Open_SLM_Leaderboard, aunque el autor aclara que no lo ha sometido a dicha leaderboard por duda sobre si esa práctica está permitida.

## Capacidades

- Generación de texto conversacional de un solo turno (una pregunta, una respuesta).
- Razonamiento de sentido común evaluado en HellaSwag y PIQA.
- Razonamiento científico y preguntas de opción múltiple evaluado en ARC-Easy y ARC-Challenge.
- Aritmética básica y razonamiento numérico evaluado en ArithMark-3.
- Continuación de texto en tareas de evaluación zero-shot con `lm-evaluation-harness`.
- Soporte de `text-generation-inference` y compatibilidad con endpoints (tag `endpoints_compatible`).
- Idiomas: únicamente inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- No se documentan modo de pensamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa de técnicas de aprendizaje continuo: el modelo permite comparar directamente contra Sentinel-214M-Instruct para medir el impacto de RGLL en retención de conocimiento, gracias a las métricas publicadas en la model card.
- Investigación en olvido catastrófico con modelos pequeños: sirve como sujeto de prueba reproducible, ya que parte de un base model público (Sentinel-214M-Base) y la licencia CC-BY-4.0 permite su redistribución y modificación.
- Generación de respuestas de un solo turno en prototipos de QA en inglés: el formato instruct está pensado para una pregunta y una respuesta, lo que encaja en pipelines simples de clasificación de intención o respuesta corta.
- Desarrollo de aplicaciones embebidas o de bajo consumo: con 213,9 M de parámetros en GGUF, puede ejecutarse en dispositivos con recursos limitados, como portátiles o mini-PC, para generación de texto sin dependencia de la nube.
- Aritmética y problemas numéricos básicos en inglés: ArithMark-3 (78,1) es su punto fuerte documentado, adecuado para tareas de cálculo sencillo en flujos educativos o de preprocesado numérico.
- Reproducción de benchmarks con `lm-evaluation-harness` 0.4.13: el modelo está diseñado para validarse con esa versión concreta del harness, útil en pipelines de CI que verifiquen regresiones de rendimiento.
- Ajuste fino adicional sobre instrucciones conversacionales: su tamaño reducido permite iterar con recursos modestos, y la licencia permisiva no restringe el uso comercial.

## Benchmarks y rendimiento

Precisión normalizada zero-shot (lm-evaluation-harness 0.4.13), según la model card:

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 | Index |
|---|---|---|---|---|---|---|
| Sentinel-214M-RGLL-Instruct | 52.2 | 71.0 | 43.7 | 68.1 | 78.1 | 45.0 |
| Sentinel-214M-Instruct | 45.5 | 59.3 | 32.9 | 69.9 | 45.5 | 30.9 |
| Cambio | +14.8 % | +19.8 % | +33.0 % | -2.6 % | +71.6 % | +45.7 % |

El índice corresponde a la fórmula de Open_SLM_Leaderboard, calculado por el autor. El modelo no se ha sometido a la leaderboard. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: en torno a 0,43 GB solo para pesos; con buffers de activación y KV cache para 2.048 tokens, aproximadamente 0,8-1,2 GB en una GPU de gama media.
- VRAM estimada en cuantización GGUF Q8: aproximadamente 0,22 GB; en Q4, aproximadamente 0,13 GB de pesos.
- GPU recomendadas: RTX 3060, RTX 4060 o superiores para inferencia rápida en FP16; cualquier GPU con más de 2 GB de VRAM puede ejecutarlo en cuantización.
- Cabe en GPU de consumo y en CPU: con Q4/Q8 puede correr en portátiles y mini-PC sin GPU dedicada.
- Opciones de despliegue: `transformers`, Text Generation Inference (tag `text-generation-inference`), llama.cpp y Ollama mediante los pesos GGUF, así como entornos compatibles con endpoints.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Index (Open_SLM, run del autor) |
|---|---|---|---|---|---|
| Sentinel-214M-RGLL-Instruct | 213,9 M | 2.048 | en | CC-BY-4.0 | 45.0 |
| Sentinel-214M-Instruct | no disponible | 2.048 (misma arquitectura Qwen3) | en | no disponible | 30.9 |
| Sentinel-214M-Base | no disponible | 2.048 (misma arquitectura Qwen3) | en | no disponible | no disponible |

El único comparable documentado en la información disponible es la familia Sentinel; no se han publicado comparativas frente a modelos de otros proyectos con contextos o tamaños equivalentes. Otros modelos pequeños como Qwen2.5-0.5B o SmolLM2-360M no aparecen en la ficha y sus datos no están disponibles en esta búsqueda.

## Limitaciones y advertencias

- Idiomas: solo inglés, lo que excluye casos de uso en castellano u otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Diseñado para conversación de un solo turno; no está validado para diálogo multi-turno ni para uso con herramientas.
- Riesgo de alucinación habitual en modelos de este tamaño; tareas complejas de razonamiento o generación de código no están cubiertas.
- Entrenado explícitamente contra pruebas de Open_SLM_Leaderboard, por lo que las métricas publicadas pueden sobreestimar el rendimiento en uso real; el autor no lo ha sometido a la leaderboard.
- Sin benchmark de MMLU, HumanEval ni GSM8K publicado; la evaluación es limitada.
- Licencia CC-BY-4.0: permite uso comercial y derivados, pero exige atribución y no impone restricciones adicionales; conviene citar la autoría al distribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación externa de la comunidad.
- El autor documenta que las decisiones técnicas las tomó Jonathan Harriss y la ejecución fue realizada por Claude (Anthropic); conviene tenerlo en cuenta al auditar el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-214M-RGLL-Instruct
- Modelo base: https://huggingface.co/Sentovara/Sentinel-214M-Base
- Modelo de referencia instruct: https://huggingface.co/Sentovara/Sentinel-214M-Instruct
- Paper de RGLL: no disponible
- Blog o demo: no disponible
- Repositorio de código: no disponible
