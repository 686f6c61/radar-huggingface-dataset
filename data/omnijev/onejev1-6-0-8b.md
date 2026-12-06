# OmniJev/OneJev1.6-0.8B

## Resumen

OneJev1.6-0.8B es un modelo de decisión multimodal de tipo "System One" desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe una captura de pantalla, una foto, un vídeo o texto junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está construido sobre Qwen/Qwen3.5-0.8B mediante el promedio de pesos de tres fine-tunes completos.

El modelo está pensado para agentes que operan sobre interfaces gráficas (GUI agents), vídeo y datos de decisión estructurados. Su entrenamiento se apoya en entre 390.000 y 440.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. Con 852.985.920 parámetros totales, se posiciona como una alternativa de muy bajo coste computacional frente a modelos de decisión de mayor tamaño.

Su relevancia actual radica en que obtiene 48,82 en la parte pública de Decision Index 0.3, la puntuación más alta entre todos los modelos de hasta 2.500 millones de parámetros del tablero, y supera a 47 modelos de 4B parámetros o más. Emplea la librería Flide y la API System One de TypeSafe, con un campo `media` adicional para imágenes y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-0.8B (image-text-to-text); pesos promediados de tres fine-tunes completos |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se obtiene promediando los pesos de tres fine-tunes completos sobre ese mismo checkpoint base. La modalidad es image-text-to-text, con soporte adicional de vídeo a través del campo `media` de la API. La salida no es una secuencia de tokens generativa, sino un conjunto de probabilidades calibradas por pregunta tipada (tipos `noul`, `choice` y `score` según los ejemplos de la model card), lo que implica una cabeza de decisión sobre las representaciones del modelo base.

El entrenamiento utiliza entre 390.000 y 440.000 preguntas provenientes de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el paradigma de "System One": una sola pasada hacia delante que devuelve probabilidades calibradas para todas las opciones, en lugar de decodificación autoregresiva opción por opción.

## Capacidades

- Decisión multimodal calibrada: devuelve una probabilidad por opción ante una captura de pantalla, foto, vídeo o texto.
- Preguntas tipadas: soporta `noul` (probabilidad de sí), `choice` (distribución sobre criterios definidos) y `score` (nivel esperado sobre una escala).
- Comprensión de interfaces gráficas: orientado a GUI agents que deben decidir la siguiente acción (clic, escritura, scroll, parada).
- Procesamiento de vídeo e imagen como estado de la decisión.
- Evaluación de progreso de tareas: estimación de "cuánto falta" mediante preguntas de tipo score.
- Integración con la API System One de TypeSafe a través de Flide, con endpoint `/v1/systemone`.
- No se documentan capacidades de generación de texto libre, tool calling genérico ni razonamiento multi-paso en el sentido de los LLM conversacionales; su función es la decisión puntual.

## Casos de uso

- Agentes de automatización de escritorio y navegador: dado un screenshot y una tarea ("pagar la factura de ACME"), el modelo devuelve la probabilidad de cada acción posible (clic, escribir, scroll, parar), lo que permite seleccionar la acción de mayor probabilidad o aplicar umbrales de confianza.
- Verificación de finalización de tareas: mediante preguntas de tipo `noul` ("¿se ha pagado la factura?"), el agente puede detenerse cuando la probabilidad supera un umbral, evitando bucles innecesarios.
- Monitorización de progreso en pipelines de agentes: con preguntas de tipo `score` ("no iniciado / a medias / casi / hecho"), se obtiene un nivel esperado útil para planificación y reintentos.
- Moderación y clasificación de imágenes o vídeo: el modelo puede asignar probabilidades calibradas a categorías definidas por el usuario sobre contenido visual, sin necesidad de un LLM generativo.
- Enrutamiento y triaje de bajo coste: con 0,8B parámetros, puede desplegarse para decidir qué casos requieren un modelo mayor, actuando como clasificador previo en una arquitectura de cascada.
- Evaluación de políticas de agentes: al devolver probabilidades calibradas, sirve para comparar políticas y calibrar umbrales de confianza en entornos simulados de decisión.
- Investigación en calibración multimodal: la salida probabilística estandarizada facilita experimentos sobre calibración en tareas de decisión visual.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren a la parte pública de Decision Index 0.3 (37 benchmarks, 140.178 peticiones, ejecutado y puntuado con el kit del propio tablero).

| Modelo | Parametros | Decision Index (parte publica) |
|---|---|---|
| OneJev1.6-0.8B | 0,8B | 48,82 |
| OneJev1.5-0.8B | 0,8B | 42,71 |
| vLLM-SR d3-nano | 2B | 42,22 |
| Sieve 2B v2 | 2B | 37,26 |
| vLLM-SR d3-lite | 0,8B | 36,93 |
| Crivo-150M | 150M | 36,39 |

Comparativa con modelos de mayor tamaño en el mismo tablero (misma fecha, 16 de octubre de 2026):

| Modelo | Parametros | Decision Index (parte publica) |
|---|---|---|
| OneJev1.6-0.8B | 0,9B | 48,8 |
| decisio 0.4.0 | no disponible | 48,4 |
| Hopper | 12B | 48,3 |
| Decider | 35B-A3B | 47,7 |
| JevK5 9B v0.3.3 | 9B | 47,6 |
| Jebadiah 9B v2.1 | 9B | 47,2 |
| JPT 9B | 9B | 47,0 |

La model card menciona además una tabla de resultados frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking sobre el conjunto de test de OneJev, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos en la información disponible, lo cual es coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parámetros en safetensors (1,7 GB de repo), la inferencia en fp16 requiere aproximadamente 1,7 GB de pesos más memoria para activaciones y el codificador visual; en fp32 rondaría los 3,4 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM debería poder alojar los pesos; para producción se recomiendan GPUs de datacenter (A100, H100, L40S) por throughput agregado, aunque el tamaño no las exige.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores. No se especifica el mínimo exacto.
- Opciones de despliegue: el método documentado es `flide serve --model OmniJev/OneJev1.6-0.8B` con el paquete `flide` y `torchvision`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un único forward pass sin decodificación autoregresiva, la latencia esperada es inferior a la de un LLM generativo del mismo tamaño, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index (publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.6-0.8B | 0,8B | No disponible | 48,82 | Apache 2.0 | Hugging Face |
| vLLM-SR d3-nano | 2B | No disponible | 42,22 | No disponible | Tablero Decision Index |
| Sieve 2B v2 | 2B | No disponible | 37,26 | No disponible | Tablero Decision Index |
| Crivo-150M | 150M | No disponible | 36,39 | No disponible | Tablero Decision Index |

Frente a modelos de decisión de mayor tamaño, OneJev1.6-0.8B supera a Hopper 12B (48,3), Decider 35B-A3B (47,7) y JevK5 9B (47,6) en la parte pública del tablero, con un orden de magnitud menos de parámetros. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos comparados más allá de lo indicado.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a preguntas tipadas predefinidas; no sirve como LLM conversacional ni para generación de código o texto.
- Riesgo de calibración defectuosa fuera de distribución: las probabilidades están calibradas sobre los tipos de pregunta y dominios de entrenamiento; en dominios nuevos la calibración puede degradarse.
- Sesgos: no se documentan análisis de sesgo; al entrenarse con ejecuciones reales de agentes y datasets públicos, puede heredar sesgos de esas fuentes.
- Alucinación: al no generar texto, el riesgo se traslada a probabilidades mal calibradas o decisiones erróneas con alta confianza, lo que exige umbrales y validación en producción.
- Idiomas: no se especifican los idiomas soportados; la información disponible no permite garantizar cobertura multilingüe.
- Contexto: no se documenta la longitud máxima de contexto, lo que limita la planificación de entradas largas (vídeos extensos o historiales de agente).
- Dependencia de la librería Flide y de la API System One de TypeSafe: el ecosistema de despliegue es específico y no se documentan alternativas estándar como vLLM u Ollama.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B y de los datasets de entrenamiento.
- Fecha de creación (octubre de 2026) y ecosistema joven: menor madurez de tooling y comunidad en comparación con modelos establecidos.

## Enlaces

- Hugging Face: https://huggingface.co/OmniJev/OneJev1.6-0.8B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Decision Index 0.3 (parte pública): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
