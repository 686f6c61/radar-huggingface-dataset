# Padierfind/qwen3-4b-x-replies

## Resumen

Qwen3-4B X replies es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por Padierfind para la competición White Circle Halo (pista `ft-hf`). El objetivo del modelo es generar respuestas a publicaciones de X (Twitter) que resulten indistinguibles de las que escribiría una persona real: breves, centradas en el tema del post y con un tono informal y opinativo. Está pensado para integrarse en la plataforma cmo.xyz y se distribuye con licencia Apache 2.0.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales (aproximadamente 4 mil millones) y un tamaño de repositorio de 8,1 GB en formato safetensors. El entrenamiento combina un ajuste supervisado (SFT) con LoRA de rango 64 sobre 4.834 pares reales de publicación y respuesta, seguido de cuatro rondas de GRPO offline con evaluación por modelos juez.

Su relevancia radica en que demuestra una mejora medible en la naturalidad de las respuestas generadas: mientras que el modelo base solo engaña a los jueces un 2,7 % de las veces, este ajuste alcanza el 41,7 %, acercándose al 52,2 % de las respuestas humanas reales. Es un caso de estudio de alineación conductual mediante RL sobre un modelo pequeño y de propósito muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones estándar de la familia Qwen3) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, sobre la que se aplicó un ajuste fino en dos fases. La primera fase consistió en un SFT con LoRA de rango 64 sobre 4.834 pares reales de publicación y respuesta, durante 3 épocas. La segunda fase aplicó cuatro rondas de GRPO offline: en cada ronda el modelo genera seis respuestas por publicación, modelos juez las puntúan mediante el test ciego descrito en la model card, y el algoritmo GRPO offline de Halo entrena sobre los grupos puntuados (3 épocas, tasa de aprendizaje 2e-5, ventajas normalizadas por cuantiles y pérdida DAPO). Las respuestas cortas y las aperturas demasiado repetidas reciben menor recompensa.

Los adaptadores resultantes se fusionaron en un modelo autónomo. Los jueces empleados en el entrenamiento fueron GPT-5 mini y Claude Sonnet 5.5; Gemini 3.8 Flash se reservó como juez independiente nunca visto durante el entrenamiento. Los datos, recompensas y filtros se documentan en el dataset Padierfind/x-replies-halo.

## Capacidades

- Generación de respuestas breves a publicaciones de X, con una media de 15,6 palabras por respuesta.
- Mantenimiento del tema de la publicación: 97,6 % de respuestas consideradas on-topic por los jueces.
- Tono informal, opinativo y conversacional, aprendido de los datos de entrenamiento.
- Generación de texto conversacional de un solo turno (el caso de uso previsto es una respuesta por publicación).
- Soporte de plantilla de chat con mensajes de sistema y usuario mediante transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación de respuestas automatizadas en X para la plataforma cmo.xyz: el modelo se usa con el prompt de sistema de entrenamiento para producir una respuesta breve a cada publicación, aprovechando su capacidad de imitar el registro informal de la red social.
- Investigación sobre detección de contenido generado: sirve como generador de referencia para entrenar y evaluar clasificadores que distingan respuestas humanas de sintéticas, dado que su tasa de engaño (41,7 %) está documentada frente a tres jueces distintos.
- Estudio de alineación conductual con RL: el pipeline SFT + GRPO offline con recompensas basadas en jueces es replicable y el modelo sirve como caso de estudio de cómo el RL moldea el estilo y la longitud de las respuestas.
- Simulación de audiencias y pruebas de producto: permite generar respuestas plausibles a publicaciones para probar interfaces de moderación, ranking o recomendación antes de lanzarlas con usuarios reales.
- Generación de borradores para community managers: el modelo puede producir una primera versión de respuesta que un humano revisa y edita, reduciendo el tiempo de redacción en cuentas personales o de creadores.
- Evaluación comparativa de jueces automáticos: al haberse medido con Gemini 3.8 Flash, GPT-5 mini y Claude Sonnet 5.5, permite analizar la sensibilidad de distintos jueces ante texto generado en dominios conversacionales cortos.

## Benchmarks y rendimiento

Resultados del test ciego con 248 publicaciones reservadas, 3 semillas y temperatura 0,8. La columna «Fooled» indica la frecuencia con la que el juez identifica la respuesta humana como la artificial (un juez incapaz de distinguirlas puntúa en torno al 50 %).

| Respuestas escritas por | Fooled (media de 3 jueces) | Gemini 3.8 Flash | GPT-5 mini | Claude Sonnet 5.5 | On-topic | Palabras medias |
|---|---|---|---|---|---|---|
| Qwen3-4B base | 2,7 % | 0,0 % | 8,2 % | 0,0 % | 99,4 % | 54,4 |
| Este modelo | 41,7 % | 34,9 % | 51,8 % | 38,4 % | 97,6 % | 15,6 |
| Persona real (referencia) | 52,2 % | 49,3 % | 54,4 % | 52,8 % | 82,7 % | No disponible |

Por semilla, el modelo base obtiene 3,0 %, 2,8 % y 2,4 %; este modelo obtiene 42,5 %, 41,2 % y 41,4 %. En GSM8K (200 preguntas), el modelo base puntúa 91,0 % y este modelo 85,0 %, lo que indica una pérdida de capacidad general tras el ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 8 GB solo para pesos, más memoria para el contexto y el runtime.
- Cuantización a 8 bits: en torno a 4-5 GB de VRAM; a 4 bits: en torno a 2,5-3 GB.
- GPU recomendadas: A100 o H100 para despliegues de producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8-10 GB de VRAM en BF16 y en tarjetas de 4-6 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería indicada en el repositorio), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama son viables para el modelo base, aunque no se documentan explícitamente para este ajuste.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B X replies (este modelo) | 4,02 B | No disponible | 41,7 % de engaño a jueces; 97,6 % on-topic | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | 2,7 % de engaño; 99,4 % on-topic; 91,0 % en GSM8K | Apache 2.0 | Hugging Face |
| Respuestas humanas reales (referencia) | No aplica | No aplica | 52,2 % de engaño; 82,7 % on-topic | No aplica | No aplica |

No se dispone de datos de benchmarks frente a otros ajustes de la misma competición ni frente a modelos conversacionales de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Inventa afirmaciones personales: el modelo declara poseer objetos o haber visitado lugares, imitando el estilo de los datos de entrenamiento. No se debe publicar su salida desde una cuenta de marca sin revisión humana.
- Pérdida de capacidad general: en GSM8K baja del 91,0 % al 85,0 %; no es adecuado como asistente general.
- Persiste una brecha frente a personas: el juez que nunca participó en el entrenamiento se deja engañar un 34,9 % de las veces, frente al 49,3 % de las respuestas humanas.
- Refleja el tono de sus datos: opinativo, informal y en ocasiones incorrecto en materia de hechos.
- Solo inglés: no se documenta soporte para otros idiomas.
- Riesgo de alucinación en afirmaciones factuales y de atribución de opiniones ajenas al usuario.
- Sesgos: al entrenarse con publicaciones reales de X, puede reproducir sesgos de opinión, registro y temática presentes en ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza del modelo (suplantación de estilo humano) exige revisar las políticas de la plataforma donde se despliegue y las obligaciones de transparencia sobre contenido generado.
- Uso previsto muy acotado: respuestas de un solo turno; no se ha validado para conversaciones multi-turno ni para tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Padierfind/qwen3-4b-x-replies
- Dataset de entrenamiento: https://huggingface.co/datasets/Padierfind/x-replies-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Halo: https://github.com/whitecircle/halo
- Plataforma cmo.xyz: https://cmo.xyz
