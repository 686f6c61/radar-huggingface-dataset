# WqYuu/Qwen3.5-0.8B-MedicalVQA-Merged

## Resumen

Qwen3.5-0.8B-MedicalVQA-Merged es un modelo multimodal de tipo image-text-to-text obtenido mediante la fusión de pesos de dos modelos: el modelo base Qwen/Qwen3.5-0.8B (desarrollado por el equipo Qwen de Alibaba) y el modelo de dominio médico zhtstar/MedAD-R1. Lo publica el usuario WqYuu en Hugging Face el 24 de diciembre de 2026, con 0 descargas y 0 «likes» en el momento de la consulta.

El objetivo declarado es el de responder preguntas visuales en el ámbito médico (medical VQA): combinar una imagen (por ejemplo, una radiografía, una tomografía o una imagen histológica) con una pregunta en texto y generar una respuesta. La arquitectura es Qwen3_5ForConditionalGeneration, clase de transformers para modelos multimodales condicionales, con 852.985.920 parámetros totales según los metadatos del Hub (aproximadamente 0,85 mil millones), lo que sitúa al modelo en la gama muy pequeña y le permite ejecutarse en hardware de consumo.

Su relevancia actual es limitada pero interesante como experimento de fusión de modelos especializados en un modelo compacto de menos de 1.000 millones de parámetros, con soporte de la librería transformers y pesos en BF16. Es un modelo recién publicado, sin benchmarks, sin documentación de datos de entrenamiento y con licencia «other», lo que obliga a revisar los términos de los modelos progenitores antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text de la familia Qwen3.5) |
| Parametros totales | 852.985.920 (~0,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se ofrecen en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los términos de los modelos progenitores; ver LICENSE y NOTICE en el repositorio) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea la clase Qwen3_5ForConditionalGeneration de transformers, que corresponde a la arquitectura multimodal de la familia Qwen3.5: un modelo de lenguaje Transformer para la decodificación de texto acoplado a un codificador visual que procesa las imágenes de entrada. Con 852.985.920 parámetros, se trata de un modelo de escala muy reducida dentro de la familia Qwen3.5, diseñado para inferencia en dispositivos con poca memoria.

El entrenamiento no es convencional: proviene de una fusión de pesos («model merge») entre Qwen/Qwen3.5-0.8B y zhtstar/MedAD-R1. El autor indica que emplea «nuestro propio método de fusión de modelos» («采用我们自己的新模型融合方法构建»), pero no publica el algoritmo, los hiperparámetros, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste fino supervisado, RLHF o DPO. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La model card solo menciona que el entorno recomendado es PyTorch 2.12.0 y Transformers 5.20.2, y que la plantilla de conversación permite desactivar el modo de razonamiento con `enable_thinking=False` (etiquetas think).

## Capacidades

- Respuesta a preguntas visuales médicas: el modelo recibe imagen y texto y genera una respuesta textual (pipeline image-text-to-text).
- Generación de texto conversacional y multimodal.
- Modo de razonamiento desactivable: la plantilla de conversación admite `enable_thinking=False` para suprimir el modo de pensar (etiquetas think).
- Carga directa con AutoProcessor y Qwen3_5ForConditionalGeneration en transformers.
- Compatible con inferencia en BF16 y con `device_map="auto"`.
- Capacidad de tool calling, uso de agentes, capacidades multilingües específicas y otras funciones especiales: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de apoyo a radiología académica: el modelo puede recibir una radiografía junto a una pregunta en linguaje natural («¿hay consolidación en el lóbulo inferior derecho?») y devolver un texto descriptivo, gracias a su entrada image-text-to-text. Su tamaño (~0,85B) permite desplegarlo en un portátil o en una estación de trabajo con una sola GPU.
- Prototipado de pipelines de VQA médica para investigación: sirve como punto de partida de bajo coste para validar la interfaz de un sistema de preguntas sobre imágenes médicas antes de escalar a modelos mayores.
- Clasificación y descripción asistida de imágenes histológicas: como modelo multimodal pequeño, puede generar descripciones textuales de muestras de tejido en experimentos de visión computacional médica.
- Educación y formación médica interactiva: permite construir demos conversacionales en las que el estudiante sube una imagen y formula preguntas; el modo de thinking desactivable facilita respuestas más directas en entornos de aula.
- Evaluación comparativa de técnicas de fusión de modelos: el modelo es un objeto de estudio en sí mismo, útil como referencia en investigaciones sobre model merging aplicado a dominios especializados.
- Generación de texto con contexto médico en entornos sin GPU dedicada: la cuantización no está documentada, pero con 0,85B de parámetros los pesos BF16 (~1,7 GB en el repositorio) caben en tarjetas de consumo, lo que permite experimentar en equipos modestos.
- Preprocesado o generación de preguntas sobre informes de imagen: el modelo puede integrarse en flujos que generen cuestionarios o resúmenes a partir de pares imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K, SLAKE, VQA-RAD, PathVQA ni de ningún otro conjunto de evaluación médico o general en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 1,7 GB solo para los pesos, más las activaciones y la caché KV del codificador visual; en la práctica, entre 2,5 y 4 GB para una ventana de contexto moderada.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- También puede ejecutarse en CPU para pruebas y demos, con latencias mayores.
- GPU recomendadas para producción: cualquiera de gama media con al menos 8 GB como margen (RTX 4070/4080, A10, L4); A100/H100 son innecesarias para este tamaño.
- Opciones de despliegue: transformers con AutoProcessor y Qwen3_5ForConditionalGeneration (recomendado por el autor); vLLM, llama.cpp, Ollama y TGI no están documentados como probados, pero vLLM suele soportar modelos de la familia Qwen cuando la arquitectura está implementada; comprobar compatibilidad de la clase Qwen3_5ForConditionalGeneration.
- Entorno de referencia según el autor: PyTorch 2.12.0 y Transformers 5.20.2, con `dtype=torch.bfloat16` y `device_map="auto"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MedicalVQA-Merged | 0,85B | no disponible | other (heredada de progenitores) | sin benchmarks | repositorio de 1,7 GB en HF |
| Qwen/Qwen3.5-0.8B (progenitor base) | 0,85B (según el merger) | no disponible | no disponible en la información | no disponible | HF, modelo oficial del equipo Qwen |
| zhtstar/MedAD-R1 (progenitor de dominio) | no disponible | no disponible | no disponible | no disponible | HF |
| Otros modelos medical VQA de <1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento para ninguno de los modelos progenitores en esta consulta; la comparativa se limita a trazar la procedencia de la fusión.

## Limitaciones y advertencias

- Modelo recién publicado (creado el 24 de diciembre de 2026) con 0 descargas y 0 «likes»: no ha sido validado por la comunidad ni evaluado externamente.
- Ausencia total de benchmarks: no se puede afirmar que la fusión haya mejorado el rendimiento médico respecto a los progenitores; el método de fusión no se describe.
- Licencia «other»: es obligatorio revisar el archivo LICENSE, el NOTICE y los términos de Qwen/Qwen3.5-0.8B y zhtstar/MedAD-R1 antes de cualquier uso comercial. No se garantiza derecho de uso comercial.
- Riesgo de alucinación alta en un modelo de 0,85B aplicado a dominio médico: los pesos fusionados no han sido entrenados de forma explícita para VQA médica más allá de heredar el dominio del progenitor, y los modelos pequeños generan con frecuencia respuestas seguras pero incorrectas.
- Limitación de contexto desconocida: la longitud de contexto no está documentada, lo que dificulta planificar conversaciones multi-turno largas.
- Idiomas soportados no documentados: la model card está en chino, pero no se detalla cobertura multilingüe; no asumir un buen desempeño en castellano.
- Uso asistencial descartado: no debe emplearse en diagnóstico ni en decisiones clínicas reales sin validación regulatoria; es un modelo de investigación.
- Documentación mínima: faltan datos de entrenamiento, método de fusión, evaluación de sesgos y guía de cuantización; la compatibilidad de despliegue en vLLM/llama.cpp/Ollama no está verificada.
- El nombre «MedicalVQA» sugiere una especialización que no se respalda con métricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-0.8B-MedicalVQA-Merged
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de dominio progenitor: https://huggingface.co/zhtstar/MedAD-R1
- LICENSE y NOTICE del repositorio: disponibles en la raíz del repositorio de Hugging Face
- Páginas de referencia adicionales (paper, blog, demo, repositorio GitHub): no disponibles en la información proporcionada
