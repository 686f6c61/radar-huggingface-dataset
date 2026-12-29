# NeuralNexim/tamil-mathirai-medium

## Resumen

tamil-mathirai-medium es un modelo de lenguaje base de 121.845.504 parámetros desarrollado por NeuralNexim, orientado al tamil como idioma principal y entrenado desde cero sobre texto tamil. Se trata de un modelo de completado de texto sin ajuste por instrucciones ni plantilla de chat: continúa el texto que se le proporciona en lugar de responder a preguntas. Su relevancia radica en que ofrece una alternativa compacta, abierta (Apache-2.0) y ejecutable en CPU, con un tokenizador diseñado específicamente para no fragmentar letras tamil (akshara), lo que maximiza el aprovechamiento de su ventana de contexto de 1.024 tokens.

El modelo emplea una arquitectura decoder tipo Llama con 12 capas, dimensión oculta de 768, 12 cabezas de atención, activación SwiGLU, RoPE y embeddings atados. Fue entrenado sobre el mismo corpus tamil que tamil-mathirai-small durante dos épocas, equivalentes a aproximadamente 4.900 millones de tokens, con un tokenizador Unigram de 48.036 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder tipo Llama (12 capas, hidden size 768, 12 cabezas, SwiGLU, RoPE, embeddings atados) |
| Parámetros totales | 121.845.504 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (se publican pesos en safetensors y GGUF) |
| Idiomas soportados | Tamil (ta), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Transformer decoder de tipo Llama con 12 capas, tamaño oculto 768, 12 cabezas de atención, activación SwiGLU con dimensión intermedia 2.048, codificación posicional rotatoria (RoPE) y embeddings atados (tied embeddings). Emplea un tokenizador Unigram de 48.036 tokens denominado `hf_pua`, compartido con tamil-mathirai-small, con una fertilidad de 1,61 tokens por palabra en tamil.

Entrenado desde cero sobre texto tamil procedente del dataset `ai4bharat/sangraha`, durante dos épocas (aproximadamente 4.900 millones de tokens). El texto de entrenamiento se normalizó en NFC y los saltos de línea se sustituyeron por espacios, por lo que se recomienda mantener los prompts en una sola línea. No hubo ajuste por instrucciones ni RLHF/DPO: es un modelo base de completado puro. La seguridad tampoco está ajustada.

## Capacidades

- Generación y completado de texto en tamil, especialmente prosa periodística y web.
- Corrección lingüística: elige la oración correcta en el 97,97% de 3.000 pares mínimos tamil (orden de palabras, terminaciones de caso, ortografía).
- Multilingüe limitado a tamil e inglés, con dominio predominante del tamil.
- No incluye instruction tuning ni plantilla de chat.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Generación de noticias y boletines en tamil: el modelo continúa texto en estilo periodístico tamil con coherencia gramatical, adecuado para prototipos de redacción automática o resúmenes de titulares.
- Evaluación de modelos pequeños en tamil: sirve como referencia para estudiar el comportamiento de modelos compactos en un idioma de baja representación, gracias a pesos inspeccionables y licencia Apache-2.0.
- Ajuste fino en una GPU de consumo: con 122M de parámetros puede adaptarse a clasificación de texto, puntuación o adaptación de dominio en tamil con una sola GPU.
- Mejora de datos y filtrado: puede usarse para puntuar o completar fragmentos tamil en pipelines de curación de corpora.
- Investigación lingüística: su tokenizador Unigram (`hf_pua`) tokeniza tamil con 1,61 tokens por palabra, útil para experimentos sobre fertilidad y representación de lenguas dravídicas.
- Generación de texto asistida en CPU: con 487 MB en float32 y dependencias de `transformers`, puede ejecutarse en entornos sin GPU para demos o prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica una mejora del 5,4% en bits por carácter (menos bits por carácter) respecto a tamil-mathirai-small en texto retenido, y un 97,97% de acierto en 3.000 pares mínimos tamil.

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan 487 MB; en float16 aproximadamente 244 MB; las cuantizaciones GGUF pueden reducir aún más el uso, aunque no se publican cifras concretas.
- GPU recomendadas: no se indica ninguna específica; el modelo es suficientemente pequeño para GPUs de consumo.
- Cabe en CPU: sí, ejecutable directamente con `transformers` (ejemplo de la model card generado en CPU).
- Opciones de despliegue: `transformers`, text-generation-inference (tag `text-generation-inference`), endpoints compatibles y GGUF (no se especifica runtime concreto, probablemente llama.cpp/Ollama por el formato GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| tamil-mathirai-medium | 121.845.504 | 1.024 tokens | Apache-2.0 | Base, sin instrucciones |
| tamil-mathirai-small | No disponible (menor que 122M según la card) | No disponible | Apache-2.0 | Base, mismo tokenizador y corpus |
| Otros modelos multilingües instruction-tuned | No disponible | No disponible | Diversas | No comparados por el autor |

El autor indica que no ha evaluado este modelo frente a otros que no sean tamil-mathirai-small.

## Limitaciones y advertencias

- Modelo base de completado: no sigue instrucciones, no mantiene diálogo ni tiene plantilla de chat.
- Sin ajuste de seguridad: no rechaza solicitudes dañinas y puede generar contenido autolesivo, abusivo o sexual; requiere filtros en aplicaciones públicas.
- Riesgo de alucinación: el ejemplo de la model card muestra un pronóstico meteorológico inventado y con repetición de frases.
- Contexto corto: 1.024 tokens limitan usos que requieran documentos largos o conversaciones extensas.
- Dominio limitado: su rendimiento es mejor en noticias y texto web tamil; el inglés no es su punto fuerte.
- Datos de entrenamiento con nuevas líneas convertidas en espacios: los prompts deben enviarse en una sola línea para replicar condiciones de entrenamiento.
- No se han publicado benchmarks estandarizados ni latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNexim/tamil-mathirai-medium
- Modelo relacionado: https://huggingface.co/NeuralNexim/tamil-mathirai-small
- Datos de entrenamiento: `ai4bharat/sangraha` (dataset referenciado)
- Paper referenciado en tags: arxiv:2403.06350
- No se encontraron otros enlaces adicionales en la información proporcionada.
