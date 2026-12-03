# vishalbhatt001/infinitetalk-bf16

## Resumen

InfiniteTalk-bf16 es una conversión de formato de los pesos DiT (Diffusion Transformer) del modelo InfiniteTalk, un sistema de generación de vídeo con audio y habla sincronizada desarrollado por MeiGen-AI sobre la base de Wan2.1-I2V-14B-480P de Alibaba. Este repositorio, publicado por el usuario vishalbhatt001, no introduce ningún cambio arquitectónico ni de entrenamiento: se limita a convertir a bfloat16 los shards en float32 del DiT original, manteniendo nombres de ficheros y de tensores. El resultado son ficheros con la mitad de tamaño que se cargan con la mitad de RAM, sin alterar los resultados de inferencia.

El modelo subyacente, InfiniteTalk, es una variante de generación de vídeo condicionada por imagen y audio (image-to-video con locución) que parte de Wan2.1-I2V-14B-480P, un DiT de 14 000 millones de parámetros capaz de generar vídeo a 480p. InfiniteTalk añade el módulo de sincronización labial y audio, y este repositorio empaqueta únicamente los pesos del DiT en bf16, por lo que el resto de componentes (config.json, T5, CLIP, VAE y tokenizadores) deben descargarse del repositorio original de Wan-AI.

La relevancia de esta ficha es práctica: permite ahorrar aproximadamente la mitad de VRAM y de espacio en disco en el pipeline de inferencia de InfiniteTalk, algo crítico dado que el repositorio ocupa 37,8 GB y el modelo base es de 14B parámetros. Es una conversión de formato, no un modelo nuevo, y así debe tratarse en cualquier evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) sobre Wan2.1-I2V-14B-480P, con módulo de sincronización audio-vídeo de InfiniteTalk |
| Parametros totales | 14 000 millones (heredados de Wan2.1-I2V-14B-480P) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repositorio); float32 en los repositorios originales |
| Idiomas soportados | no disponible (el modelo genera vídeo con habla; el idioma depende del audio de entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); shards del DiT únicamente |

## Arquitectura y entrenamiento

El modelo subyacente es un Diffusion Transformer (DiT) de 14 000 millones de parámetros derivado de Wan2.1-I2V-14B-480P, un modelo de generación de vídeo image-to-video a resolución 480p de Alibaba. InfiniteTalk lo extiende para generar vídeo con habla sincronizada a partir de una imagen de referencia y una pista de audio, añadiendo el módulo de sincronización labial sobre el DiT base. La arquitectura completa combina el DiT con un codificador de texto T5, un codificador visual CLIP y un VAE para la decodificación de vídeo.

Este repositorio concreto no aporta entrenamiento nuevo: es una conversión exacta a bfloat16 (redondeo round-to-nearest-even) de los shards float32 del DiT de Wan2.1-I2V-14B-480P y del fichero `single/infinitetalk.safetensors` de MeiGen-AI/InfiniteTalk. Según el autor, el cargador de InfiniteTalk ya convierte estos pesos a bf16 en cada carga, por lo que los resultados de inferencia son idénticos y solo cambia el tamaño en disco y el consumo de RAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de vídeo image-to-video condicionada por una imagen de referencia y una pista de audio.
- Sincronización labial y generación de habla con movimiento facial coherente con el audio de entrada.
- Generación de vídeo a resolución 480p (heredada de Wan2.1-I2V-14B-480P).
- Integración de codificación de texto (T5) y visual (CLIP) para condicionamiento multimodal.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el idioma del habla depende del audio proporcionado.
- No se documenta modo thinking, visión general ni audio de salida más allá del vídeo generado.

## Casos de uso

- Generación de vídeos de presentación con avatar: a partir de una imagen fija y una locución grabada, el modelo produce un vídeo con sincronización labial, útil para formación corporativa o marketing sin grabar cámara.
- Doblaje y localización de vídeo: se puede alimentar una imagen del hablante y una pista de audio en otro idioma para regenerar el vídeo con el nuevo audio sincronizado.
- Creación de contenido para redes sociales: generación de clips cortos a 480p con habla sincronizada a partir de una foto y un guion locutado, reduciendo costes de producción.
- Prototipado de asistentes virtuales: evaluación de avatares conversacionales con audio pregrabado antes de invertir en captura de movimiento o actores reales.
- Investigación en generación de vídeo condicionada por audio: el repositorio en bf16 facilita experimentar con menos VRAM en entornos de investigación con GPUs limitadas.
- Pruebas de integración en pipelines de producción: al reducir a la mitad el peso del DiT, encaja mejor en flujos con restricciones de memoria y permite iterar más rápido en la carga del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 37,8 GB en bf16 y el modelo base es de 14B parámetros, por lo que se requiere una GPU de gama alta con al menos 40-80 GB de VRAM para el pipeline completo (DiT + T5 + CLIP + VAE), aunque no se confirma en la información.
- GPU recomendadas: no disponible; por el tamaño del modelo, se esperan A100 80 GB o H100 para el pipeline completo, sin confirmación oficial.
- ¿Cabe en consumer GPU? No disponible; el tamaño del DiT en bf16 y los componentes adicionales hacen improbable que quepa en una RTX 4090 de 24 GB sin cuantización adicional, pero no se confirma.
- Opciones de despliegue: el repositorio indica que debe usarse con el cargador de InfiniteTalk; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| InfiniteTalk-bf16 (este repo) | 14B (DiT) | no disponible | Apache 2.0 | Hugging Face, 37,8 GB | Conversión bf16 de los pesos DiT |
| MeiGen-AI/InfiniteTalk | 14B (DiT) | no disponible | Apache 2.0 | Hugging Face | Modelo original en float32 |
| Wan-AI/Wan2.1-I2V-14B-480P | 14B | no disponible | Apache 2.0 | Hugging Face | Base image-to-video sin sincronización labial |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio solo contiene los shards del DiT en bf16; es imprescindible descargar config.json, T5, CLIP, VAE y tokenizadores del repositorio original de Wan-AI para poder ejecutarlo.
- No es un modelo nuevo ni un fine-tuning: es una conversión de formato, por lo que hereda todas las limitaciones de InfiniteTalk y Wan2.1-I2V-14B-480P.
- No se documentan sesgos conocidos del modelo original en la información disponible.
- Riesgo de alucinación visual y de artefactos en la generación de vídeo, habitual en modelos de difusión; no cuantificado.
- Resolución limitada a 480p según el modelo base.
- El idioma del habla depende del audio de entrada; no se documenta cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de copyright originales de Wan-AI y MeiGen-AI.
- El autor del repositorio es un usuario individual (vishalbhatt001), no el equipo original; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vishalbhatt001/infinitetalk-bf16
- Modelo base Wan2.1-I2V-14B-480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Modelo original InfiniteTalk: https://huggingface.co/MeiGen-AI/InfiniteTalk
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
