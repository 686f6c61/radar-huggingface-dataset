# sabber/tinyMedVlm

## Resumen

tinyMedVlm es un modelo de visión-lenguaje (VLM) de pequeño tamaño orientado a pregunta-respuesta sobre imágenes médicas (VQA), desarrollado por el usuario sabber. Combina un codificador visual MedSigLIP-448 de Google con el modelo de lenguaje Qwen3-0.6B, unidos mediante un proyector lineal entrenado específicamente y un adaptador LoRA sobre las proyecciones de atención del LLM. El objetivo declarado del autor es construir un VLM médico compacto apto para ejecución en dispositivo (on-device), midiendo la precisión en tareas retenidas y explorando el efecto del número de tokens visuales (256, 512 y 1.024) sobre el rendimiento.

El modelo se distribuye como un conjunto de checkpoints de investigación (proyector más tensores LoRA) que requieren descargar los modelos base originales para su carga. Solo se libera la configuración de 256 tokens visuales tras el ajuste de instrucciones, por lo que el efecto del número de tokens sobre la precisión final de VQA queda abierto según el propio autor. El repositorio ocupa aproximadamente 0,1 GB y las descargas registradas son muy bajas (16), lo que refleja su carácter experimental y reciente.

Es relevante ahora como ejemplo de especialización de sub-1B parámetros en dominios médicos concretos (radiología y patología), y porque plantea preguntas metodológicas interesantes sobre cuánto detalle visual merece la pena retener en un VLM compacto. No obstante, sus resultados están lejos de ser competitivos para uso clínico y el autor reconoce que faltan comparaciones directas contra modelos generalistas con los mismos splits y prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con codificador visual MedSigLIP-448 + proyector lineal + LLM Qwen3-0.6B con LoRA |
| Parametros totales | no disponible (LLM base de 0,6B más codificador visual y proyector) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible en Hugging Face; la model card remite a HAI-DEF Terms of Use y a la licencia upstream de Qwen |
| Formato de pesos | checkpoints .pt (proyector y tensores LoRA); los pesos base se obtienen de los repositorios originales |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón típico de un VLM de tipo conector: un codificador de imagen MedSigLIP-448 genera representaciones visuales que se agrupan en un número configurable de tokens (256, 512 o 1.024 mediante pooling del grid de parches de 32×32), un proyector lineal las traduce al espacio del LLM y Qwen3-0.6B genera la respuesta. Durante el entrenamiento se congelan tanto MedSigLIP como los pesos base de Qwen, y solo se actualizan el proyector y un adaptador LoRA de rango 16 (alpha 32, dropout 0,05) sobre las proyecciones query, key, value y output de Qwen.

El entrenamiento se organiza en tres etapas. La etapa 1 alinea el proyector con hasta una pasada sobre 59.962 captions de entrenamiento de ROCOv2, con pérdida de siguiente token y AdamW a 1e-4. La etapa 2 es un piloto de grounding sobre los mismos captions, añadiendo en dos de las tres variantes una pérdida de margen (0,25 × max(0, 0,1 + pérdida_positiva − pérdida_negativa)) sobre 607 anclas con imágenes conflictivas aleatorias o minadas por caption. La etapa 3 combina alineamiento conjunto (pérdida de caption sobre ROCOv2, dos pasadas completas) y SFT de instrucciones sobre 24.589 preguntas (1.688 de VQA-RAD, 4.912 de SLAKE en inglés y 17.989 de PathVQA), con AdamW a 1e-5 y batch efectivo de 8. El mejor checkpoint de SFT se seleccionó por pérdida de validación (1,8696 en el paso 2.500) con parada temprana en el paso 2.650.

## Capacidades

- Respuesta a preguntas visuales sobre imágenes médicas de radiología y patología (VQA médica).
- Generación de descripciones (captioning) de imágenes médicas mediante el checkpoint `stage3/extend.pt`.
- Grounding visual básico, es decir, asociación entre texto e imagen para tareas de emparejamiento.
- Funcionamiento en inglés exclusivamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan modos de pensamiento (thinking), audio ni otras modalidades.
- No se documenta capacidad multilingüe más allá del inglés.

## Casos de uso

- Investigación en VLM médicos compactos: el modelo sirve como banco de pruebas para estudiar el equilibrio entre número de tokens visuales y precisión en tareas de grounding y captioning, gracias a sus checkpoints separados por configuración (256, 512 y 1.024 tokens).
- Prototipado de asistentes de anotación radiológica: con `stage3/sft.pt` se pueden generar respuestas preliminares a preguntas sobre radiografías para acelerar el etiquetado humano, siempre con revisión posterior por personal clínico.
- Docencia y demostraciones: su tamaño reducido permite desplegarlo en entornos educativos para ilustrar el funcionamiento de un pipeline VLM médico (codificador visual, proyector y LLM) sin grandes recursos de cómputo.
- Evaluación de técnicas de alineamiento visual: los checkpoints de las etapas 2 y 3 (control, align, extend, sft) permiten reproducir experimentos de ablación sobre pérdidas de margen y LoRA.
- Filtrado y triaje de imágenes patológicas: con PathVQA como dominio principal, puede apoyar la clasificación preliminar de preguntas simples sobre muestras de patología en entornos de investigación.
- Generación de captions para datasets médicos: el checkpoint `extend.pt` puede producir descripciones automáticas de imágenes de ROCOv2 que luego se revisan y corrigen manualmente para ampliar corpus anotados.
- Comparación de modelos especializados frente a generalistas: sirve como línea base especializada en estudios que midan si un modelo pequeño entrenado en dominio supera a un VLM generalista en las mismas imágenes y preguntas.

## Benchmarks y rendimiento

Resultados retenidos del checkpoint de SFT (etapa 3B), decodificación greedy con límite de 64 tokens y exact match insensible a mayúsculas:

| Conjunto de test | Preguntas | Imagen correcta | Imagen permutada |
|---|---:|---:|---:|
| VQA-RAD | 375 | 141/375 (37,6 %) | 127/375 (33,9 %) |
| SLAKE inglés | 1.061 | 627/1.061 (59,1 %) | 416/1.061 (39,2 %) |
| PathVQA | 6.111 | 3.277/6.111 (53,6 %) | 2.716/6.111 (44,4 %) |
| PathVQA subconjunto con lesión | 541 | 334/541 (61,7 %) | 317/541 (58,6 %) |

La diferencia entre imagen correcta y permutada es pequeña en VQA-RAD (3,7 puntos) y en el subconjunto de lesiones de PathVQA (3,1 puntos), lo que sugiere una dependencia limitada de la información visual en esos casos. En SLAKE la brecha es mayor (19,9 puntos). No se han publicado comparaciones directas contra modelos generalistas con los mismos splits y prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con un LLM de 0,6B y un codificador visual tipo SigLIP, el conjunto en precisión reducida debería caber holgadamente en GPUs de consumo, aunque el autor indica que la latencia y el pico de memoria en el dispositivo objetivo quedan por medir.
- GPU recomendadas: no disponible; por tamaño, una RTX 4090 o incluso GPUs de gama media serían suficientes en teoría, pero no hay cifras publicadas.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo base, pero no confirmada por el autor.
- Opciones de despliegue: el paquete oficial `tinymedvlm` (instalable vía `pip install git+https://github.com/msahamed/tinyMedVlm.git`) con un loader que descarga los modelos base; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor los señala explícitamente como pendientes de medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyMedVlm | ~0,6B (LLM) + codificador visual | no disponible | VQA médica especializada (radiología, patología) | no disponible (HAI-DEF) | Hugging Face, 16 descargas |
| Qwen3-0.6B | 0,6B | no disponible en esta ficha | LLM generalista, sin visión | upstream de Qwen | Hugging Face |
| MedSigLIP-448 | no disponible en esta ficha | no aplica | Codificador visual médico | términos de Google | Hugging Face (requiere aceptación) |

No se dispone de datos de benchmarks comparables con otros VLM médicos pequeños en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Precisión baja en VQA-RAD (37,6 % de exact match), insuficiente para cualquier uso clínico.
- Dependencia limitada de la imagen en algunos conjuntos: la diferencia entre imagen correcta y permutada es de solo 3,1-3,7 puntos en VQA-RAD y en el subconjunto de lesiones de PathVQA.
- Entrenado y evaluado únicamente en inglés.
- Solo se libera la configuración de 256 tokens visuales tras el SFT; el efecto del número de tokens sobre la precisión final de VQA no se ha determinado.
- Los datos de entrenamiento y evaluación son retrospectivos y las anclas de grounding de la etapa 2 no contaron con revisión clínica.
- Riesgo de alucinación inherente a un LLM de 0,6B, agravado en un dominio donde los errores tienen consecuencias graves.
- Licencia no disponible en Hugging Face; la model card remite a los HAI-DEF Terms of Use con restricciones de uso en la sección 3.2 y a la licencia upstream de Qwen, lo que exige revisión legal antes de cualquier uso comercial.
- Acceso a MedSigLIP condicionado a la aceptación de los términos de Google.
- No se han medido latencia ni pico de memoria en el dispositivo objetivo, pese a ser uno de los objetivos declarados del proyecto.
- Descargas y adopción muy bajas (16 descargas, 1 like), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabber/tinyMedVlm
- Código y reproducción: https://github.com/msahamed/tinyMedVlm
- MedSigLIP-448: https://huggingface.co/google/medsiglip-448
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
