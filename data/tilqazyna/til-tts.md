# TilQazyna/til-tts

## Resumen

Til-tts es un modelo de síntesis de voz (text-to-speech) desarrollado por TilQazyna, un ajuste fino del modelo base k2-fsa/OmniVoice orientado específicamente al idioma kazajo (código ISO `kk`). Con aproximadamente 612 millones de parámetros y pesos en formato safetensors, el modelo aborda la generación de habla expresiva en una lengua de bajos recursos, un ámbito donde la mayoría de sistemas TTS comerciales tienen cobertura limitada o inexistente.

El modelo hereda de OmniVoice las capacidades de clonación de voz (voice cloning) y diseño de voz (voice design), lo que permite generar habla a partir de una referencia de audio o de una descripción de características vocales. Su relevancia radica en que amplía el ecosistema de TTS open source hacia el kazajo con una licencia permisiva (Apache 2.0), lo que facilita su integración en productos y en investigación sin las restricciones habituales de los sistemas propietarios.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 7,4 GB, un tamaño considerable en relación con el número de parámetros, lo que sugiere la inclusión de artefactos adicionales como vocoder, tokenizadores o checkpoints auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base OmniVoice; no se detalla la arquitectura interna en la informacion proporcionada) |
| Parametros totales | 612.577.288 (~612 M) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Kazajo (kk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. El modelo es un ajuste fino (finetune) del checkpoint k2-fsa/OmniVoice, un sistema TTS que, según la información disponible, incorpora capacidades de clonación de voz, diseño de voz y habla expresiva. La ficha del repositorio no especifica si OmniVoice emplea un transformer autorregresivo, un modelo de difusión, un enfoque de flow matching o una arquitectura híbrida, ni detalla la composición del dataset de ajuste fino.

Tampoco se documentan el número de horas de audio kazajo utilizadas, la procedencia de los datos, la existencia de etapas de RLHF o preferencia, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Todos estos datos deben considerarse no disponibles a partir de la información consultada.

## Capacidades

- Síntesis de voz (text-to-speech) en kazajo a partir de texto escrito.
- Clonación de voz: generación de habla imitando las características tímbricas de una muestra de referencia, según las capacidades heredadas de OmniVoice.
- Diseño de voz: posibilidad de especificar características vocales deseadas en lugar de proporcionar una referencia de audio.
- Habla expresiva: el modelo está etiquetado con la categoría "expressive-speech", lo que indica soporte para variación prosódica más allá de una lectura neutra.
- Generación de audio de un solo idioma: la cobertura declarada se limita al kazajo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada más allá de la referencia de voz, ni modo de razonamiento explícito.

## Casos de uso

- Accesibilidad y lectura en voz alta en kazajo: integración en lectores de pantalla o aplicaciones de accesibilidad para usuarios kazajoparlantes, un nicho escasamente cubierto por los TTS comerciales.
- Locución automatizada de contenidos digitales: generación de audio para artículos, noticias o materiales educativos en kazajo, aprovechando la licencia Apache 2.0 para uso comercial sin regalías.
- Clonación de voz para doblaje y localización: creación de versiones en kazajo de vídeos o pódcasts manteniendo una voz de referencia consistente, útil para creadores de contenido que quieren preservar su identidad sonora.
- Asistentes de voz y sistemas de atención al cliente: síntesis de respuestas habladas en kazajo dentro de IVR o chatbots de voz, donde la cobertura lingüística es el factor crítico.
- Investigación en lenguas de bajos recursos: base para experimentos de adaptación lingüística, evaluación de TTS en kazajo o comparación de técnicas de ajuste fino sobre OmniVoice.
- Prototipado de productos de audio: dado el tamaño moderado (~612 M de parámetros) y la licencia permisiva, el modelo puede desplegarse en entornos de desarrollo para validar experiencias de voz antes de invertir en infraestructura mayor.
- Preservación y difusión cultural: generación de audiolibros o material divulgativo en kazajo, incluyendo contenidos con voces diseñadas para contextos formales o divulgativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha de Hugging Face no incluye métricas objetivas como MOS (Mean Opinion Score), WER (Word Error Rate) de intelligibilidad, similitud de hablante (SECS) ni comparaciones cuantitativas con otros sistemas TTS en kazajo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 612 M de parámetros, los pesos en fp32 ocupan aproximadamente 2,45 GB y en fp16 alrededor de 1,2 GB. El repositorio completo pesa 7,4 GB, por lo que el pipeline puede requerir componentes adicionales (vocoder, codificadores de referencia) que incrementen el consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para inferencia en fp16, incluyendo RTX 3060, RTX 4060, RTX 4090, A10, A100 y H100. Para procesamiento por lotes o baja latencia, se recomiendan A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores, aunque no se ha verificado experimentalmente en la información disponible.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al tratarse de un modelo TTS, los entornos habituales serían frameworks de inferencia de audio o el propio código de OmniVoice. Esta información no está disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Til-tts | ~612 M | No disponible | Kazajo | Apache 2.0 | Gated en Hugging Face |
| k2-fsa/OmniVoice (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas TTS open source multilingues (p. ej. XTTS, Bark) | Variable | No disponible | Multilingue (sin garantia de kazajo) | Variable (MPL-2.0, MIT) | Publicas |

No se dispone de datos de rendimiento comparativo entre Til-tts y otros sistemas TTS en kazajo, por lo que la comparación se limita a parámetros, licencia y disponibilidad. No se identifican en la información proporcionada otros modelos TTS específicos para kazajo con los que contrastar métricas.

## Limitaciones y advertencias

- Cobertura monolingüe: el modelo solo declara soporte para kazajo; no debe esperarse calidad aceptable en otros idiomas.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en pipelines de CI/CD.
- Datos de evaluación ausentes: sin métricas publicadas de MOS, inteligibilidad o similitud de hablante, el rendimiento real en producción es incierto y debe validarse empíricamente.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos, pronunciaciones incorrectas o prosodia inadecuada, especialmente con palabras poco frecuentes, préstamos lingüísticos o texto con números y siglas.
- Sesgos de los datos de entrenamiento: al desconocerse la composición del corpus de ajuste fino, no pueden evaluarse sesgos de género, dialecto o registro; es probable que la voz sintetizada refleje las características de los hablantes del dataset.
- Clonación de voz y uso responsable: la capacidad de clonación puede emplearse para suplantación de identidad o desinformación; es necesario implementar controles de consentimiento y marcas de agua en despliegues públicos.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero exige conservar el aviso de licencia y no ofrece garantías; conviene revisar también las condiciones del modelo base OmniVoice, que pueden imponer requisitos adicionales.
- Documentación técnica incompleta: la ausencia de detalles sobre arquitectura, contexto y datos de entrenamiento dificulta la reproducibilidad y la evaluación rigurosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TilQazyna/til-tts
- Modelo base OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
