# theoracleguy/VoxCPM2-4bit

## Resumen

VoxCPM2-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de síntesis de voz VoxCPM2, desarrollado originalmente por OpenBMB y adaptado por el usuario theoracleguy para su ejecución local en Apple Silicon mediante la librería mlx-audio. El modelo base es un sistema text-to-speech de 2.000 millones de parámetros orientado a generación multilingüe de voz, clonación zero-shot y diseño de voces a partir de descripciones en lenguaje natural.

La versión cuantizada reduce el peso del repositorio a 2,3 GB, lo que facilita la inferencia offline en equipos Mac con chip Apple Silicon sin depender de servicios en la nube. El modelo produce audio a 48 kHz y cubre 30 idiomas, incluyendo castellano, inglés, chino, japonés, coreano, árabe y hindi, entre otros.

Su relevancia actual radica en la combinación de licencia Apache 2.0, soporte multilingüe amplio y capacidad de clonación de voz sin entrenamiento adicional, lo que lo hace apto para pipelines de generación de voz privados y en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS; la model card no detalla la arquitectura interna) |
| Parámetros totales | 2.000 millones (según model card del modelo base) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | 30 idiomas: ar, my, zh, da, nl, en, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base VoxCPM2 (tipo de red, mecanismo de atención, componentes de tokenización acústica o vocoder). Se trata de un modelo de síntesis de voz con 2.000 millones de parámetros, del cual esta ficha describe únicamente la versión cuantizada a 4 bits para MLX.

Tampoco se documentan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas más allá de las capacidades funcionales declaradas: clonación zero-shot, diseño de voz por prompt textual y cuatro modos de generación (síntesis zero-shot, generación por continuación, clonación basada en referencia y generación combinada de referencia y continuación).

## Capacidades

- Síntesis de voz multilingüe en 30 idiomas con manejo automático de idioma y soporte de contenido multilingüe.
- Salida de audio a 48 kHz, orientada a narración, pódcasts, audiolibros y locución profesional.
- Clonación de voz zero-shot a partir de una grabación de referencia corta y autorizada, sin entrenamiento adicional.
- Diseño de voz a partir de descripciones en lenguaje natural (por ejemplo, tono, acento, estilo y emoción).
- Control de estilo vocal y características expresivas mediante prompts descriptivos.
- Cuatro modos de generación: zero-shot, continuación, clonación por referencia y combinación de referencia con continuación.
- Inferencia totalmente offline una vez descargados los pesos.
- Optimización nativa para Apple Silicon mediante MLX y mlx-audio.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Audiolibros y narración de documentos largos: el modelo convierte libros, informes y guiones extensos en audio a 48 kHz, con control de estilo para mantener un tono narrativo consistente a lo largo de capítulos.
- Pódcasts y diálogos multipersona: combinando el diseño de voz por prompt y la clonación por referencia se pueden generar voces diferenciadas para entrevistas, debates o ficción sonora.
- Doblaje localizado: con soporte para 30 idiomas, el modelo permite generar locuciones en el idioma destino a partir de guiones o subtítulos, manteniendo coherencia de voz mediante clonación de referencia.
- Atención al cliente y avisos automatizados: síntesis offline de mensajes y respuestas de voz en varios idiomas, apta para entornos con requisitos de privacidad donde no se desea enviar texto a la nube.
- Accesibilidad y lectura asistida: conversión de texto a voz para personas con discapacidad visual o para lectura de contenidos en dispositivos Mac, aprovechando la ejecución local en Apple Silicon.
- Creación de contenido y prototipado de voces: generación rápida de voces sintéticas mediante descripciones textuales para pruebas de concepto, demos de videojuegos o personajes antes de contratar locución real.
- Pipelines privados de generación de voz: integración en flujos de trabajo locales donde los guiones y las grabaciones de referencia no deben salir del equipo, gracias a la inferencia offline con pesos MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,3 GB en pesos de 4 bits; se requiere memoria adicional para el estado de inferencia y el búfer de audio, aunque no se especifica una cifra exacta en la información disponible.
- GPU recomendadas: chips Apple Silicon (serie M) con soporte MLX; no se documentan requisitos para GPU NVIDIA o AMD en esta versión.
- Compatibilidad con GPU de consumo: sí, en equipos Mac con Apple Silicon; no hay datos sobre tarjetas gráficas de consumo tipo RTX 4090.
- Opciones de despliegue: mlx-audio para Python en macOS; la aplicación OpenVox AI como interfaz gráfica sin código en Mac (y en Windows mediante un backend compatible, según la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-4bit (MLX) | 2.000 millones (base) | No disponible | No disponible | Apache 2.0 | Hugging Face, mlx-audio, OpenVox AI |
| VoxCPM2 (original, OpenBMB) | 2.000 millones | No disponible | No disponible | Apache 2.0 | Hugging Face (openbmb/VoxCPM2) |
| Alternativas TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa se limita al modelo base y su versión cuantizada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un sistema TTS multilingüe, es previsible que refleje sesgos de acento, género y prosodia presentes en los datos de entrenamiento, aunque no se cuantifican.
- Riesgo de alucinación en el sentido de pronunciación incorrecta, entonación anómala o artefactos acústicos en textos fuera de dominio; no se aportan métricas de calidad (MOS u otras).
- La clonación de voz exige grabaciones de referencia autorizadas; el uso indebido para suplantación de identidad es un riesgo relevante en producción.
- La versión MLX está optimizada para Apple Silicon; en otras plataformas el rendimiento o la compatibilidad no están garantizados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de atribución correspondientes.
- No se documentan limitaciones específicas de longitud de contexto ni de idiomas concretos más allá de la lista de 30 idiomas soportados.
- El recuento de parámetros no está verificado según la propia ficha de Hugging Face; el tamaño de 2,3 GB corresponde al repositorio cuantizado, no a los pesos originales.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/VoxCPM2-4bit
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- OpenVox AI: https://openvoxai.com/
- Guía de VoxCPM2 en OpenVox: https://openvoxai.com/models/voxcpm2
- OpenVox para Mac: https://openvoxai.com/text-to-speech-for-mac
- Documentación de OpenVox: https://openvoxai.com/support
- Aplicación en Mac App Store: https://apps.apple.com/us/app/openvox-ai-text-to-speech/id6758789314
- Repositorio MLX: https://github.com/ml-explore/mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
