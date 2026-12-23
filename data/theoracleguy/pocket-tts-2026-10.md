# theoracleguy/pocket-tts-2026-10

## Resumen

Pocket TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por Kyutai, distribuido aquí en un repositorio espejo mantenido por OpenVox con copias sin modificar de los pesos oficiales. El modelo está diseñado para funcionar en dispositivo (on-device) y soporta clonación de voz, con variantes por idioma que cubren inglés, francés, alemán, italiano, portugués, español y neerlandés. La mayoría de las variantes son modelos compactos de 6 capas y 219 MB de pesos, mientras que el francés dispone de una versión de 24 capas y 672 MB.

La relevancia de este lanzamiento radica en su huella reducida: con 219 MB por idioma, es viable ejecutar TTS de calidad en hardware modesto, incluidos dispositivos móviles o embebidos, algo poco común en modelos de voice cloning. El repositorio empaqueta cada idioma con su tokenizador correspondiente (`model.safetensors` y `tokenizer.model`), y advierte de que los tokenizadores difieren entre idiomas y entre releases, por lo que deben emparejarse siempre desde la misma carpeta.

Se trata de una finetune del modelo base `kyutai/pocket-tts` (revisión `64d365c78d35`), publicado bajo licencia CC BY 4.0 con atribución obligatoria a Kyutai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS de Kyutai; variantes de 6 y 24 capas) |
| Parámetros totales | No disponible (pesos: 219 MB en variantes de 6 capas; 672 MB en francés de 24 capas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés, francés, alemán, italiano, portugués, español, neerlandés |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (con `tokenizer.model` por idioma) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá del número de capas por variante (6 capas para inglés, alemán, italiano, portugués, español y neerlandés; 24 capas para la versión francesa). El modelo base es `kyutai/pocket-tts` de Kyutai, y este repositorio contiene copias byte a byte de los archivos oficiales en la revisión `64d365c78d35`, verificables mediante el archivo `source.json` que incluye tamaño y SHA-256 de cada fichero.

No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card remite al paper arXiv:2509.06926 y al repositorio `kyutai-labs/pocket-tts` para detalles técnicos. Tampoco se incluyen en este repositorio otras tallas de modelo ni los embeddings de voz predefinidos de Kyutai, que deben obtenerse del repositorio original.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas: inglés, francés, alemán, italiano, portugués, español y neerlandés.
- Clonación de voz (voice cloning), según los tags del repositorio.
- Ejecución on-device, orientada a dispositivos con recursos limitados.
- Integración con OpenVox para speech on-device, según indica la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistentes de voz en dispositivos móviles o embebidos: con 219 MB de pesos por idioma, el modelo cabe en memoria de dispositivos con recursos limitados y permite TTS local sin depender de la nube, reduciendo latencia y preservando privacidad.
- Lectura de contenidos en aplicaciones de accesibilidad: conversión de texto a voz para lectores de pantalla o notificaciones en siete idiomas, usando la variante de 6 capas para minimizar el consumo de recursos.
- Clonación de voz con consentimiento para doblaje o locuciones personalizadas: el modelo soporta voice cloning, adecuado para generar locuciones con una voz autorizada en flujos de producción de audio.
- Atención al cliente con respuestas habladas: integración en IVR o chatbots que necesiten sintetizar respuestas en español, francés o alemán sin salir del dispositivo o del servidor local.
- Generación de audio para vídeo y podcasts en varios idiomas: producción de narraciones en los siete idiomas soportados, eligiendo la variante francesa de 24 capas cuando se requiera mayor capacidad en ese idioma.
- Prototipado de interfaces conversacionales: al ser un modelo pequeño y de licencia permisiva (CC BY 4.0), es adecuado para experimentar con pipelines de TTS y voice cloning en entornos de desarrollo con GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ocupan 219 MB (variantes de 6 capas) y 672 MB (francés de 24 capas), por lo que el consumo de memoria será del orden de unos pocos GB incluyendo buffers y estado de inferencia.
- GPU recomendadas: no se especifican; por el tamaño del modelo, es plausible su ejecución en GPU consumer (por ejemplo, RTX 3060 o superiores) e incluso en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, dado el tamaño de los pesos.
- Opciones de despliegue: la librería indicada es `pocket-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS (este repo) | 219 MB (6 capas) / 672 MB (fr, 24 capas) | No disponible | 7 idiomas | CC BY 4.0 | Hugging Face |
| kyutai/pocket-tts (base) | Mismo modelo, incluye otras tallas y voces predefinidas | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| Alternativas TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; en TTS el riesgo se traduce en errores de pronunciación o prosodia, no verificables con los datos aportados.
- Limitaciones de contexto o idioma: el modelo cubre siete idiomas; no se documenta la longitud máxima de texto de entrada ni el comportamiento en idiomas no soportados.
- Restricciones de licencia: CC BY 4.0 exige atribución a Kyutai. Además, aplican los términos de Kyutai, que prohíben usos ilegales, engañosos o fraudulentos, incluida la suplantación o clonación de voz sin consentimiento explícito y lícito, la desinformación y la generación de contenido dañino o invasivo de la privacidad.
- Caveats para producción: los tokenizadores difieren entre idiomas y entre releases, por lo que debe emparejarse siempre `model.safetensors` con el `tokenizer.model` de la misma carpeta. Este repositorio no incluye otras tallas ni voces predefinidas de Kyutai. Es un espejo no oficial mantenido por OpenVox; para versiones actualizadas debe consultarse el repositorio original de Kyutai.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theoracleguy/pocket-tts-2026-10
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Revisión de origen: https://huggingface.co/kyutai/pocket-tts/tree/64d365c78d353ddeadadf12dd2a2baaeeb7ae602
- Código y documentación: https://github.com/kyutai-labs/pocket-tts
- Paper: https://arxiv.org/abs/2509.06926
- OpenVox: https://openvoxai.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
