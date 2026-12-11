# peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF del modelo Qwen4-35B-A3B-abliterated, una variante "abliterated" (con los mecanismos de rechazo suavizados o eliminados) del modelo Qwen4-35B-A3B de Alibaba. La cuantización la publica el usuario peterclift y está pensada para su uso con llama.cpp, con especial atención a las capas de visión, ya que el pipeline declarado es image-text-to-text. El modelo base es un Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura A3B.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo artefacto: arquitectura MoE eficiente en cómputo, capacidades multimodales (visión) y un proceso de abliteración que elimina las capas de rechazo del modelo original. Esto lo hace atractivo para entornos de investigación que necesitan un modelo sin restricciones de contenido y con requisitos de hardware moderados gracias a la activación dispersa.

No obstante, conviene señalar desde el principio que el acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. Además, la información técnica publicada en la model card es muy escasa, por lo que muchos parámetros de esta ficha se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; multimodal con torre de visión |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base); ~35B según nomenclatura del nombre |
| Parámetros activos | ~3B (según sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6 y Q8 (según nombre del repo); formato GGUF con imatrix |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, en la línea de la familia Qwen. El sufijo "A3B" indica que, de los aproximadamente 35.000 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce drásticamente el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. El repositorio incorpora además una torre de visión, ya que el pipeline es image-text-to-text y el nombre incluye "vision".

El proceso de abliteración consiste en identificar las direcciones de activación asociadas al rechazo de peticiones y proyectarlas fuera de los pesos, de modo que el modelo deja de negarse a responder ciertos tipos de contenido. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La cuantización se ha realizado con imatrix (matriz de importancia), una técnica que mejora la calidad de los GGUF cuantizados preservando los pesos más relevantes.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y respuesta en texto (image-text-to-text), gracias a la torre de visión preservada en la cuantización.
- Razonamiento y respuesta a instrucciones sin los mecanismos de rechazo habituales (abliterated).
- Eficiencia computacional por activación dispersa MoE (~3B activos).
- Compatible con endpoints de llama.cpp y con el ecosistema GGUF.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta modo de razonamiento extendido (thinking) ni capacidades de audio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo responde un LLM sin capas de rechazo, comparando su comportamiento con el modelo original en experimentos controlados de red teaming.
- Análisis de imágenes en local: al conservar la torre de visión en formato GGUF, puede desplegarse en estaciones de trabajo con llama.cpp para tareas de descripción de imágenes, OCR aproximado o respuesta a preguntas visuales sin depender de la nube.
- Generación de contenido creativo sin restricciones: útil en entornos de ficción, guion o narrativa donde el modelo original rechazaría ciertos temas.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el soporte de ambos idiomas permite construir demos de atención al cliente en esos mercados.
- Evaluación comparativa de cuantizaciones: al ofrecerse en Q6 y Q8, sirve para medir la degradación de calidad frente al modelo en precisión completa en tareas de visión y texto.
- Despliegue en hardware de gama alta de consumo: la activación de ~3B parámetros permite ejecutar el modelo en GPUs con 24-48 GB de VRAM, algo inviable para un denso de 35B.
- Experimentación académica con modelos MoE multimodales: útil para estudiar el enrutamiento de expertos y el comportamiento de la torre de visión bajo cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para Q6, en torno a 45-50 GB; para Q8, en torno a 60-65 GB, considerando el tamaño del repo (156,5 GB, que incluye ambas cuantizaciones y posiblemente varios shards).
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090/3090 de 24 GB en paralelo para Q6; Q8 requiere configuraciones de 80 GB o más.
- En GPU de consumo: Q6 puede caber en una única RTX 6000 Ada (48 GB) o en dos RTX 4090; Q8 no cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (previa importación del GGUF), y servidores compatibles con endpoints de llama.cpp.
- Latencia y throughput: no disponibles; la activación de ~3B parámetros sugiere un throughput notablemente superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Gated en HF |
| orcarouter/Qwen4-35B-A3B-abliterated (modelo base) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | no disponible |
| Qwen4-35B-A3B (original, sin abliterar) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El proceso de abliteración elimina o suaviza los rechazos, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; no es apto para producción orientada al público sin moderación externa.
- Riesgo elevado de alucinación, agravado por la cuantización Q6/Q8 y por la falta de documentación sobre el entrenamiento.
- Soporte limitado a inglés y chino; el rendimiento en castellano no está garantizado.
- La cuantización puede degradar la calidad de la torre de visión y del enrutamiento de expertos frente al modelo en precisión completa.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido en Hugging Face y el usuario debe aceptar condiciones adicionales de la plataforma.
- La model card es muy escasa: no hay información sobre contexto máximo, dataset, ni evaluación; no debe asumirse ningún comportamiento no documentado.
- El tamaño del repo (156,5 GB) y los requisitos de VRAM limitan su despliegue a infraestructura de gama alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- llama.cpp: https://github.com/ggerganov/llama.cpp
