# OmniJev/OneJev1.5-9B

## Resumen

OneJev1.5-9B es un modelo multimodal de 9.409.813.744 parámetros desarrollado por OmniJev, presentado como un "System One decision model". A diferencia de los LLM conversacionales convencionales, no genera texto libre: recibe un estado (captura de pantalla, foto, vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Es un fine-tune completo de Qwen/Qwen3.5-9B sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión.

Su relevancia radica en el enfoque: en lugar de razonar paso a paso mediante cadenas de pensamiento, el modelo está optimizado para la toma de decisión rápida y calibrada, lo que lo hace adecuado para agentes de interfaz gráfica (GUI agents) y pipelines donde se necesita una señal probabilística fiable por paso. En la parte pública del Decision Index 0.3 (37 benchmarks, 140.178 peticiones) obtiene 59,03, la puntuación más alta entre los modelos de hasta 10B de parámetros del tablero, y supera a 31 de los 43 modelos de 25B a 36B.

La arquitectura subyacente es la de Qwen3.5-9B (transformers, pipeline image-text-to-text), con licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 18,8 GB y acumula 1.348 descargas desde su publicación en octubre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune completo de Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se somete a un fine-tune completo (no se menciona LoRA ni adaptadores) sobre unas 320.000 preguntas. Estas preguntas proceden de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. La model card no detalla la composición exacta del dataset, el número total de tokens vistos ni si se aplicaron fases de RLHF o DPO.

La innovación principal no está en el bloque transformer, sino en la interfaz de salida: el modelo responde a preguntas tipadas (por ejemplo, tipo `noul` para probabilidad de sí, tipo `choice` para distribución sobre opciones, tipo `score` para nivel esperado) y produce una distribución calibrada en un solo forward pass. El despliegue se realiza mediante Flide, que implementa la API System One de TypeSafe con un campo `media` adicional para imágenes y vídeo. El paper asociado es arXiv:2610.42148.

## Capacidades

- Toma de decisión multimodal: recibe capturas de pantalla, fotos, vídeo o texto y devuelve probabilidades calibradas por opción.
- Respuesta a preguntas tipadas: soporta tipos `noul` (probabilidad de sí), `choice` (una probabilidad por opción con criterios definidos) y `score` (nivel esperado sobre una escala ordinal).
- Agentes de interfaz gráfica (GUI agents): diseñado para decidir la siguiente acción (clic, escritura, scroll, parada) a partir del estado de pantalla.
- Procesamiento de vídeo como entrada de estado.
- Calibración probabilística: las salidas están pensadas para ser usadas directamente como señal de decisión, no como texto a interpretar.
- Integración con API compatible con endpoints (`endpoints_compatible` en los tags).
- Capacidades conversacionales y multilingües: no disponibles en detalle en la información proporcionada.

## Casos de uso

- Agentes de automatización de interfaz gráfica: dado un screenshot y una tarea ("pagar la factura de ACME"), el modelo devuelve la distribución de probabilidad sobre la siguiente acción (clic, escribir, scroll, parar) y una estimación de progreso, lo que permite a un orquestador elegir la acción de mayor probabilidad o detenerse si la confianza es baja.
- Verificación de finalización de tareas: usando la pregunta tipo `noul` ("la factura ha sido pagada"), el agente puede comprobar automáticamente si ha completado el objetivo antes de cerrar el bucle.
- Enrutamiento y triaje en pipelines de agentes: las probabilidades calibradas permiten umbrales de confianza para derivar casos ambiguos a revisión humana.
- Evaluación de políticas de agente: el modelo puede puntuar estados intermedios con la pregunta tipo `score` para medir el progreso de una trayectoria sin necesidad de un evaluador externo.
- Análisis de vídeo para decisión: al aceptar vídeo como `media`, puede emplearse en escenarios donde el estado relevante es una secuencia temporal (por ejemplo, demos de interfaz o grabaciones de procesos).
- Señal auxiliar en sistemas de recomendación de acciones: integrado como componente de decisión dentro de un sistema mayor que use un LLM generativo para la parte conversacional y OneJev para la parte de elección calibrada.
- Control de calidad en datasets de decisión: al estar entrenado sobre conjuntos públicos de decisión, puede usarse para detectar etiquetas inconsistentes comparando la probabilidad asignada a la opción anotada.

## Benchmarks y rendimiento

La model card proporciona resultados en el Decision Index 0.3 (parte pública) y en el test set propio de OneJev. Los datos disponibles son los siguientes:

| Evaluación | Resultado |
|---|---|
| Decision Index 0.3 (parte pública, 37 benchmarks, 140.178 peticiones) | 59,03 |
| Comparación con Nace.AI Drex v1.5 | 58,1 |
| Comparación con Bespoke Nimble 9B v3 | 57,2 |
| Comparación con Cloudflare clef-flash | 56,1 |
| Comparación con Sieve 9B Plus | 53,4 |
| Modelos de 25B-36B superados | 31 de 43 |
| Comparación con linne-fern 1.0 | 58,9 |
| Comparación con Surogate Rune v3 | 58,3 |
| Comparación con Blink v0.3 | 58,2 |
| Comparación con deck31b | 58,2 |
| Comparación con decisio 0.6.0 | 58,1 |
| Comparación con GEV-26B-Decide | 58,0 |

Las puntuaciones de los demás modelos corresponden a la parte pública del tablero a fecha de 12 de octubre de 2026. La model card menciona además una tabla de resultados frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking en el test set propio de OneJev, pero los valores numéricos no están incluidos en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9.409.813.744 parámetros, en FP16 se requieren aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y del codificador visual; en cuantizaciones de 8 bits o 4 bits el requisito bajaría, pero no se documentan formatos soportados.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de ~9,4B en FP16 encaja en GPUs de 24 GB o más (RTX 4090, L40S, A100 40GB, H100).
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) en FP16 con margen ajustado; en GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: Flide (`flide serve --model OmniJev/OneJev1.5-9B`), que expone la API System One con endpoint `/v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Decision Index (parte pública) | Licencia | Disponibilidad |
|---|---|---|---|---|
| OneJev1.5-9B | 9,4B | 59,03 | Apache 2.0 | Hugging Face |
| Nace.AI Drex v1.5 | no disponible | 58,1 | no disponible | no disponible |
| Bespoke Nimble 9B v3 | ~9B | 57,2 | no disponible | no disponible |
| Cloudflare clef-flash | no disponible | 56,1 | no disponible | no disponible |
| Sieve 9B Plus | ~9B | 53,4 | no disponible | no disponible |
| linne-fern 1.0 | 25B-36B (rango) | 58,9 | no disponible | no disponible |
| GEV-26B-Decide | 26B | 58,0 | no disponible | no disponible |

La comparación se limita al Decision Index porque no hay datos de benchmarks estándar para ninguno de los modelos citados en la información disponible. Los detalles de parámetros, contexto y licencia de los competidores no están documentados en la model card.

## Limitaciones y advertencias

- No es un modelo generativo de texto libre: su salida es una distribución de probabilidad sobre preguntas tipadas; usarlo como chatbot requeriría un componente adicional.
- Riesgo de calibración sesgada: las probabilidades están calibradas sobre la distribución de los datos de entrenamiento (agentes, vídeo, imágenes y datasets públicos de decisión); en dominios fuera de esa distribución la calibración puede degradarse.
- Riesgo de alucinación: aunque el formato de salida limita la generación libre, las probabilidades pueden ser excesivamente confiadas en estados ambiguos o novedosos.
- Idiomas soportados no documentados: no se especifica cobertura multilingüe, por lo que el rendimiento fuera del inglés (u otros idiomas no indicados) es incierto.
- Longitud de contexto no documentada: no se puede garantizar el manejo de estados con muchas imágenes o vídeos largos.
- Dependencia de Flide: el flujo de despliegue documentado usa el servidor Flide y su API propietaria de facto (System One de TypeSafe); no se documentan alternativas de serving estándar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por si impone condiciones adicionales no reflejadas en esta ficha.
- Fecha de referencia de los benchmarks: las puntuaciones comparativas corresponden al 12 de octubre de 2026 y pueden haber cambiado.
- Sin datos de benchmarks estándar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, lo que dificulta comparar con LLM convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.5-9B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Paper (Flide): https://arxiv.org/abs/2610.42148
- Repositorio Flide: https://github.com/OmniJev/Flide
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
