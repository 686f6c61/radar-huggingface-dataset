# OmniJev/OneJev1.6g-31B

## Resumen

OneJev1.6g-31B es un modelo de decisión de "Sistema Uno" desarrollado por OmniJev, construido mediante ajuste fino sobre google/gemma-4-31B-it. A diferencia de un modelo generativo convencional, recibe un texto de estado junto con un conjunto de preguntas tipadas y devuelve, en un único paso hacia delante, una probabilidad calibrada para cada opción de respuesta. El sufijo "1.6g" hace referencia a la generación del sistema (System One, versión 1.6), no al tamaño del modelo.

El modelo resuelve el problema de convertir un LLM generativo en un clasificador estructurado y calibrado sin necesidad de prompts de formato ni de parseo de salida libre: las preguntas se declaran con tipos (noul, choice, score) y el modelo emite directamente distribuciones de probabilidad. Esto resulta relevante para pipelines de enrutamiento, triaje y toma de decisiones automatizada donde se necesita una salida numérica fiable y no una cadena de texto.

Con 31.273.086.512 parámetros totales (31B densos, sin componente MoE declarado) y un repositorio de 62,6 GB en safetensors, se distribuye bajo licencia Apache 2.0 y se sirve mediante la librería flide, que expone una API compatible con el endpoint /v1/systemone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-31B-it), adaptado a clasificación/decision |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 62,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer denso de 31B parámetros, y se ajusta fino para la tarea de decisión tipada del sistema OneJev. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente declara el modelo base y el pipeline de text-classification.

La innovación principal es la interfaz System One: en lugar de generar texto y postprocesarlo, el modelo produce directamente probabilidades calibradas por opción en un solo forward pass. Los tipos de pregunta documentados son noul (probabilidad de sí), choice (una probabilidad por cada opción declarada en criteria) y score (nivel esperado sobre una escala de criterios). El paper asociado (arXiv:2610.42148) describe el framework Flide que da soporte a esta API.

## Capacidades

- Clasificación y decisión tipada: devuelve probabilidades calibradas para preguntas de tipo noul, choice y score.
- Salida estructurada en un único paso hacia delante, sin generación de texto libre.
- Procesamiento de estados de texto (tickets, mensajes, documentos) como entrada.
- Enrutamiento y triaje: asignación de categorías con distribución de probabilidad por opción.
- Puntuación ordinal: estimación de un nivel esperado sobre escalas definidas por el usuario.
- Integración vía API HTTP (endpoint /v1/systemone) mediante la librería flide.
- Soporte multimodal heredado del modelo base (tag image-text-to-text), aunque la model card solo documenta uso sobre texto.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: clasificar cada ticket por equipo (billing, tech, shipping, sales) y urgencia en una sola llamada, usando los tipos choice y score para obtener probabilidades y nivel esperado.
- Enrutamiento de correo entrante: decidir a qué departamento dirigir un mensaje con una distribución de probabilidad que permite umbrales de confianza y revisión humana en casos ambiguos.
- Detección de intención de reembolso: usar preguntas noul para determinar si el cliente solicita devolución de dinero y activar el flujo correspondiente.
- Moderación y clasificación de contenido: asignar categorías de riesgo con probabilidades calibradas, aprovechando la calibración para fijar políticas de escalado.
- Priorización de colas de atención: puntuar la urgencia de cada caso sobre una escala ordinal y ordenar la cola por score esperado.
- Análisis de encuestas y feedback: convertir respuestas abiertas en distribuciones sobre opciones predefinidas para agregación estadística posterior.
- Decisiones en pipelines automatizados: sustituir prompts generativos por preguntas tipadas donde se requiere una salida numérica estable y parseable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27B parámetros en safetensors, en fp16 se requieren aproximadamente 62 GB de VRAM; en cuantizaciones de 8 bits rondaría los 31 GB y en 4 bits unos 16-18 GB (estimación teórica, no confirmada por el autor).
- GPU recomendadas: A100 80 GB o H100 para fp16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo con cuantización de 4 bits.
- Cabe en GPU de consumo: únicamente con cuantización agresiva (4 bits) en tarjetas de 24 GB como la RTX 4090; no cabe en fp16.
- Opciones de despliegue: servidor flide (`flide serve --model OmniJev/OneJev1.6g-31B`), que expone la API /v1/systemone; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.6g-31B | 31,27B | no disponible | Decisión tipada con probabilidades calibradas | Apache 2.0 | Hugging Face (393 descargas) |
| google/gemma-4-31B-it | 31B (aprox.) | no disponible | Generación de texto e imagen-texto | Términos de Gemma | Hugging Face |
| Clasificadores BERT de decisión | 0,1-0,3B | 512 tokens típicos | Clasificación supervisada | variable | Hugging Face |

Frente al modelo base, OneJev1.6g-31B cambia la interfaz generativa por una salida probabilística tipada, a costa de perder la generación libre de texto. Frente a clasificadores pequeños tipo BERT, ofrece mucha mayor capacidad de razonamiento semántico pero con un coste de hardware sustancialmente superior. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Riesgo de alucinación reducido por la salida estructurada, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de ajuste.
- Longitud de contexto e idiomas soportados no declarados: no se puede garantizar cobertura multilingüe ni entradas largas.
- Licencia Apache 2.0 declarada, pero al derivar de Gemma conviene verificar la compatibilidad con los términos de uso del modelo base para uso comercial.
- Requiere la librería flide y su servidor específico; no hay soporte documentado en ecosistemas estándar como vLLM o llama.cpp.
- Modelo con muy poca adopción (393 descargas, 0 likes) y sin benchmarks publicados: validar exhaustivamente antes de usarlo en producción.
- El pipeline declarado es text-classification, pero el tag image-text-to-text sugiere capacidades multimodales no documentadas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.6g-31B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Librería Flide: https://github.com/OmniJev/Flide
- Paper (arXiv): https://arxiv.org/abs/2610.42148
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
