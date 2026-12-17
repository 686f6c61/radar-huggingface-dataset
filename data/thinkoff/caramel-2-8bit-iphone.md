# ThinkOff/Caramel-2-8bit-iPhone

## Resumen

Caramel-2-8bit-iPhone es una conversión cuantizada a 8 bits del modelo de síntesis de voz (text-to-speech) Caramel-2, desarrollado originalmente por Cloudy y destilado a partir de VoxCPM2 de OpenBMB. La versión publicada por ThinkOff adapta el modelo para su ejecución local en dispositivos Apple mediante MLX, con el objetivo de alimentar la función de voz de la aplicación LocalFrontier (versión 0.6), que funciona íntegramente en el teléfono sin conexión a la red.

El modelo cuenta con aproximadamente 317 millones de parámetros en pesos completos y un repositorio de 1,4 GB (1,37 GB de descarga). La conversión aplica cuantización afín de MLX en grupos de 64 a las capas lineales grandes y a los embeddings, manteniendo el resto de pesos en BF16. La salida es únicamente en inglés y se distribuye bajo licencia Apache 2.0, la misma que el modelo original.

Su relevancia radica en demostrar que un modelo TTS de esta escala puede ejecutarse en un iPhone con chip Apple, sin red, lo que lo hace útil para aplicaciones de accesibilidad, asistentes offline y privacidad por diseño. No obstante, la propia model card advierte de que no se ha realizado una comparación formal de calidad frente al original y de que la evaluación se basó en escucha subjetiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS destilado de VoxCPM2; detalles de arquitectura no especificados en la información proporcionada) |
| Parámetros totales | 317.447.232 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (cuantización afín MLX, grupos de 64) en capas lineales grandes y embeddings; resto en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Se sabe que Caramel-2 es un modelo de síntesis de voz destilado de VoxCPM2 (OpenBMB) por Cloudy, y que la versión de ThinkOff conserva sin cambios el vocoder, las voces y el tokenizador del original. La modificación principal consiste en la cuantización de las capas lineales grandes y los embeddings a 8 bits mediante cuantización afín de MLX con grupos de 64, mientras que el resto de pesos permanece en BF16.

Además, la conversión fusiona los pesos de query, key y value en una única matriz por capa, y hace lo mismo con los pesos de gate y up. Esta reorganización implica que el archivo `caramel.py` original no carga el modelo tal cual, por lo que se requiere un cargador adaptado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Ejecución local en dispositivo (on-device) mediante MLX, sin necesidad de conexión a red.
- Voces incluidas en el paquete original de Caramel-2 (el vocoder, las voces y el tokenizador se copian sin cambios).
- Diseñado para integración en aplicaciones nativas de Apple (probado en un port propio en Swift sobre iPhone y Mac).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Accesibilidad en iOS: lectura en voz alta de texto en pantalla (notificaciones, artículos, mensajes) directamente en el dispositivo, sin enviar contenido a servidores externos, gracias a la ejecución local con MLX.
- Asistentes de voz offline: integración en aplicaciones que necesitan respuestas habladas sin conectividad, como navegación en zonas sin cobertura o dispositivos en modo avión.
- Privacidad por diseño: aplicaciones sanitarias, legales o financieras que no pueden enviar texto confidencial a servicios TTS en la nube, al ejecutarse el modelo íntegramente en el iPhone.
- Lectura de documentos y correos: conversión de correos, PDFs o notas a audio para escucha en movilidad, aprovechando que el modelo cabe en 1,37 GB y no requiere red.
- Aplicaciones de aprendizaje de idiomas: generación de audio en inglés para ejercicios de pronunciación y comprensión auditiva dentro de una app nativa.
- Integración en LocalFrontier: uso previsto por el propio autor como motor de voz de la aplicación LocalFrontier 0.6, lo que sirve como referencia de integración real en producción.
- Prototipado de interfaces conversacionales: generación de respuestas habladas en demos y pruebas de concepto en macOS o iOS sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que el modelo se probó en un port propio en Swift sobre un iPhone y un Mac, y que la calidad del sonido se juzgó mediante escucha subjetiva, sin comparación formal con el modelo original.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 1,4 GB (descarga de 1,37 GB); se requiere memoria unificada suficiente para cargar los pesos en 8 bits/BF16, aunque no se especifica el pico exacto.
- GPU recomendadas: requiere un chip Apple (Apple Silicon); la model card indica explícitamente que necesita un chip Apple.
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA; está orientado a iPhone y Mac con chip Apple.
- Opciones de despliegue: MLX (librería declarada en el Hub); el autor lo ejecutó mediante un port propio en Swift. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Caramel-2-8bit-iPhone (este modelo) | 317.447.232 | No disponible | Inglés | Apache 2.0 | safetensors (MLX, 8 bits) | Hugging Face |
| Caramel-2 (naklecha/caramel-2) | No disponible | No disponible | Inglés | Apache 2.0 | No disponible | Hugging Face |
| VoxCPM2 (OpenBMB) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Caramel-2 es el referente directo: misma licencia y mismo origen, pero sin la cuantización a 8 bits ni la fusión de matrices orientada a iPhone. VoxCPM2 es el modelo del que se destila Caramel-2, aunque no se dispone de sus especificaciones en la información proporcionada. No se han identificado otros modelos comparables con datos suficientes.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- La calidad de la voz no se ha comparado formalmente con el modelo original; la evaluación fue subjetiva mediante escucha.
- Requiere un chip Apple; no es ejecutable en GPU NVIDIA ni en hardware genérico.
- El archivo `caramel.py` original no carga este modelo tal cual, debido a la fusión de los pesos de query/key/value y gate/up; se necesita un cargador adaptado.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos para este modelo TTS.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los archivos `LICENSE` y `NOTICE` originales de Cloudy al redistribuir el modelo.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- No se especifican requisitos de memoria pico ni latencias, lo que dificulta planificar el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThinkOff/Caramel-2-8bit-iPhone
- Modelo base Caramel-2: https://huggingface.co/naklecha/caramel-2
- Ejemplos de voces de Cloudy: https://cloudy.so/caramel
- Web de Cloudy: https://cloudy.so
- Aplicación LocalFrontier: https://localfrontier.app
- Perfil del autor en Hugging Face: https://huggingface.co/ThinkOff
