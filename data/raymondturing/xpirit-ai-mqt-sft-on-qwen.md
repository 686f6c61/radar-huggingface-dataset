# RaymondTuring/xpirit-ai-mqt-sft-on-qwen

## Resumen

Xpirit AI MQT historical register es un artefacto GGUF publicado por el usuario RaymondTuring en Hugging Face, presentado por su autor, Marcelo Marshall De Siqueira (Xpirit AI), como un registro histórico de una exploración temprana destinada a expresar en lenguaje natural la Macrobiotic Quantum Theory (MQT), un marco teórico publicado por el mismo autor. El modelo se distribuye como un ajuste fino supervisado (SFT) sobre una base Qwen, según indica el identificador del repositorio, aunque la model card no documenta ni la arquitectura, ni la configuración, ni los datos de entrenamiento, ni el proceso de construcción.

El interés práctico es limitado: el autor declara explícitamente que el repositorio contiene únicamente el artefacto histórico y que no representa los modelos actuales ni propietarios de Xpirit. A pesar de sus aproximadamente 8.190 millones de parámetros en formato safetensors y de un tamaño de repositorio de 5,0 GB, la ausencia de documentación técnica impide verificar capacidades, calidad o comportamiento en producción. Es relevante ahora solo como pieza de archivo para quienes investiguen la genealogía de ajustes finos sobre Qwen o el uso de terminología de teoría cuántica en dominios divulgativos.

La licencia Apache 2.0 permite uso comercial y modificación, pero la falta de especificaciones hace desaconsejable su adopción sin una evaluación empírica previa. El idioma declarado es únicamente inglés y la fecha de creación indicada (31 de octubre de 2026) es posterior a la de esta ficha, dato que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere base Qwen; no confirmado en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio se describe como GGUF cuantizado; niveles concretos no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien se reportan safetensors de 8.190.735.360 parametros) |

## Arquitectura y entrenamiento

La model card no publica detalles de arquitectura, configuración, datos de entrenamiento ni proceso de build. El identificador del repositorio, `xpirit-ai-mqt-sft-on-qwen`, sugiere un ajuste fino supervisado (SFT) sobre una base de la familia Qwen, pero no se especifica la variante, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor afirma que el contenido es un registro histórico y que no se publican detalles de arquitectura ni de entrenamiento.

No se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, atención híbrida u otras). El único dato estructural verificable es el recuento de parámetros en safetensors, 8.190.735.360, compatible con un transformer denso de escala 8B, sin confirmación oficial.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Expresión en lenguaje natural de conceptos de Macrobiotic Quantum Theory, propósito declarado del ajuste.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Archivo histórico y estudio de la genealogía de ajustes finos sobre Qwen: el artefacto permite a investigadores comparar prácticas de publicación y documentación de modelos de 2026, aunque sin metadatos de entrenamiento el valor es principalmente documental.
- Divulgación de la Macrobiotic Quantum Theory en inglés: el ajuste puede emplearse para generar explicaciones en lenguaje natural de los conceptos del marco, siempre con revisión humana por la falta de evaluación publicada.
- Prototipado conversacional de bajo riesgo en inglés: al ser un modelo de 8B en GGUF, puede desplegarse en local para experimentar con diálogo sin coste de API, aceptando la ausencia de garantías de calidad.
- Docencia y demostraciones sobre cuantización GGUF: sirve como ejemplo práctico de conversión y despliegue de un modelo de 8B en formatos cuantizados para entornos con recursos limitados.
- Investigación sobre sesgos terminológicos en dominios de física especulativa: permite analizar cómo un SFT sobre vocabulario técnico concreto afecta a la fluidez y a la precisión del discurso.
- Evaluación comparativa de artefactos escasamente documentados: útil como caso de estudio sobre los riesgos de adoptar modelos sin model card técnica completa en pipelines de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 8B, una cuantización de 4 bits requeriría del orden de 5-6 GB de VRAM, y una de 8 bits, en torno a 9-10 GB, sin que el autor confirme estos valores.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar funcionamiento en RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100 y H100 con cuantización adecuada, sin confirmación del autor.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más de VRAM usando cuantización de 4 bits, sujeto a verificación empírica.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI requerirían pesos en safetensors y una configuración no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Documentacion |
|---|---|---|---|---|---|
| Xpirit AI MQT historical register | 8.190.735.360 | no disponible | Apache 2.0 | Hugging Face (GGUF) | Minima (sin arquitectura ni entrenamiento) |
| Qwen2.5-7B-Instruct | 7.600 millones | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, Ollama, vLLM | Completa (model card, benchmarks) |
| Llama 3.1 8B Instruct | 8.030 millones | 128.000 tokens | Llama 3.1 Community License | Hugging Face, Ollama, vLLM | Completa (model card, benchmarks) |
| Mistral 7B Instruct v0.3 | 7.240 millones | 32.000 tokens | Apache 2.0 | Hugging Face, Ollama, vLLM | Completa (model card, benchmarks) |

La comparación es aproximada: los tres modelos alternativos cuentan con documentación técnica y evaluaciones publicadas, mientras que el artefacto de Xpirit carece de ambas. No se dispone de datos de rendimiento del modelo evaluado para comparar calidad.

## Limitaciones y advertencias

- La model card declara explícitamente que el repositorio es un registro histórico y que no representa los modelos actuales ni propietarios de Xpirit AI.
- No se publican arquitectura, configuración, datos de entrenamiento ni detalles de build, lo que impide auditar el modelo.
- Riesgo elevado de alucinación en dominios técnicos por la ausencia de evaluación y por el carácter especulativo del marco teórico de referencia.
- Idioma limitado al inglés; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto desconocida, lo que impide planificar su uso en conversaciones de contexto largo.
- Sesgos conocidos: no disponibles; la falta de documentación impide evaluar sesgos de género, etnia o dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de garantías técnicas hace desaconsejable su empleo en producción sin evaluación previa.
- La fecha de creación indicada (31 de octubre de 2026) es posterior a la fecha actual, lo que sugiere posible manipulación de metadatos o error de registro.
- El modelo acumula 496 descargas y 0 likes, señal de adopción muy baja y de escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RaymondTuring/xpirit-ai-mqt-sft-on-qwen
- Referencia bibliográfica citada en la model card: *The Forgotten Quantum of Einstein*, M. M. De Siqueira, 3.ª ed., 2026 (no se proporciona enlace directo)
- Papers con DOI permanente asociados a la Macrobiotic Quantum Theory: mencionados en la model card sin URL concreta
