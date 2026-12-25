# neuphonic/neutts-mini-1

## Resumen

neuTTS-mini-1 es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz, desarrollado por Neuphonic y publicado en Hugging Face bajo el identificador `neuphonic/neutts-mini-1`. Con 37.043.409 parámetros de pesos completos y un repositorio de solo 0,4 GB, esta diseñado para ejecución on-device en entornos con recursos limitados, algo poco habitual en la categoría de TTS con clonación de voz.

El modelo resuelve el problema de generar voz natural y personalizada sin depender de APIs en la nube, facilitando despliegues en dispositivos locales y escenarios con requisitos de privacidad. Su relevancia actual reside en la combinación de tres factores: tamaño reducido (compatible con hardware de consumo), soporte para nueve idiomas (en, fr, de, es, pt, it, ko, zh, ja) y distribución en formato GGUF, lo que simplifica la integración con motores de inferencia ligeros.

La versión 1 se publicó el 15 de diciembre de 2026 y se actualizó el 22 de diciembre de 2026. El acceso está restringido: requiere aceptar las condiciones de la licencia `neutts-open-license-1.1` en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz, pesos en formato GGUF) |
| Parametros totales | 37.043.409 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes de cuantizacion no especificadas) |
| Idiomas soportados | en, fr, de, es, pt, it, ko, zh, ja (9 idiomas) |
| Licencia | neutts-open-license-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en los metadatos del Hub. El modelo pertenece a la familia neuTTS-mini de Neuphonic y se distribuye en formato GGUF, lo que indica compatibilidad con motores de inferencia que consumen este formato.

Dado su tamaño de 37 millones de parámetros y su orientación on-device, se trata de un modelo diseñado para inferencia local en CPU o GPU de gama baja. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens de audio, la composición de las voces ni si se emplearon técnicas de ajuste (RLHF/DPO equivalentes para audio) en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en nueve idiomas: inglés, francés, alemán, español, portugués, italiano, coreano, chino y japonés.
- Clonación de voz (voice cloning) a partir de muestras de referencia.
- Ejecución on-device optimizada para recursos limitados.
- Generación de audio a partir de texto (pipeline text-to-speech).
- Compatibilidad con el formato GGUF para despliegue en motores ligeros.
- No se dispone de información sobre soporte de tool calling, agentes, vision o audio adicional.

## Casos de uso

- **Síntesis de voz en aplicaciones móviles sin conexión**: el modelo puede ejecutarse en el dispositivo gracias a su tamaño de 37 millones de parámetros y formato GGUF, permitiendo generar voz en apps de navegación o lectura sin enviar texto a servicios en la nube y sin costes de API.
- **Lectores de pantalla y accesibilidad**: integración en lectores de pantalla locales para leer textos largos en alguno de los nueve idiomas soportados, con clonación de voz para que el usuario mantenga una voz familiar.
- **Generación de voz en pipelines de vídeo o pódcast**: uso en producción de contenido para generar narraciones en distintas lenguas con voces clonadas a partir de muestras cortas, reduciendo la dependencia de grabaciones adicionales.
- **Asistentes de voz en entornos privados**: despliegue en dispositivos de domótica o equipos personales donde los datos no deben salir del dispositivo, aprovechando el soporte multilingüe y la ejecución local.
- **Prototipado de interfaces conversacionales**: sustitución de servicios TTS de pago durante el desarrollo de chatbots o asistentes, con coste cero de inferencia y latencia controlada localmente.
- **Localización de contenido**: generación automática de audios en español, francés, alemán, italiano, portugués, coreano, chino o japonés a partir de un mismo guion, manteniendo coherencia de voz con clonación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 37 millones de parámetros y formato GGUF, el modelo debería caber en menos de 1 GB en cuantizaciones habituales.
- GPU recomendadas: no disponible. Por tamaño, es compatible con GPU de consumo (RTX 3060, RTX 4090, etc.) y probablemente con CPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros y formato GGUF.
- Opciones de despliegue: motores compatibles con GGUF (por ejemplo, llama.cpp, Ollama u otros motores GGUF). No se confirma compatibilidad con vLLM o TGI desde la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| neuTTS-mini-1 | 37.043.409 | no disponible | 9 | neutts-open-license-1.1 | GGUF |
| Alternativas TTS ligeras | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia en Hugging Face antes de descargar los pesos.
- Licencia `neutts-open-license-1.1`: es una licencia personalizada, no estándar; es imprescindible revisar sus términos para uso comercial y redistribución antes de integrarla en producción.
- No se dispone de información sobre sesgos conocidos, calidad de voz por idioma ni evaluaciones de naturalidad.
- Riesgo de mala pronunciación o artefactos en textos fuera de dominio, propio de modelos TTS pequeños; no se han publicado métricas que lo cuantifiquen.
- Riesgo de uso indebido de la clonación de voz: conviene aplicar controles de consentimiento y marcas de agua o detección de audio sintético en producción.
- No se especifica la longitud máxima de texto por inferencia ni la duración máxima de audio soportada.
- Falta de detalles sobre arquitectura, entrenamiento y benchmarks que permitan extrapolar rendimiento frente a alternativas comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/neuphonic/neutts-mini-1
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
