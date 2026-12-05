# pnnbao-ump/VieNeu-TTS

## Resumen

VieNeu-TTS es un modelo de síntesis de voz (text-to-speech) en vietnamita con capacidad de clonación de voz instantánea a partir de 3-5 segundos de audio de referencia. Lo desarrolla Pham Nguyen Ngoc Bao (usuario pnnbao-ump) y se distribuye bajo licencia Apache 2.0. La variante alojada en este repositorio es la de 0,55 mil millones de parámetros (552.914.304), construida como un ajuste fino de la arquitectura NeuTTS Air de Neuphonic, y entrenada sobre el corpus VieNeu-TTS-1000h.

El modelo está diseñado para inferencia en dispositivo (on-device) y despliegue ligero, con soporte de cuantización GGUF y un SDK de Python (`vieneu`) que permite ejecución en CPU mediante llama.cpp. Resuelve el problema de generar voz vietnamita natural y personalizable sin depender de servicios en la nube, algo relevante para aplicaciones de accesibilidad, lectura de documentos y asistentes conversacionales en ese idioma.

Es importante señalar que esta variante está marcada como obsoleta (deprecated) por el propio autor: la model card recomienda migrar a VieNeu-TTS v3 Turbo, que ofrece audio a 48 kHz, clonación de voz instantánea y ejecución en tiempo real sobre CPU. Aun así, la ficha documenta esta versión por su valor de referencia y por su uso extendido en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (tag `qwen2`), ajustada desde NeuTTS Air |
| Parametros totales | 552.914.304 (aproximadamente 0,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes Q4 mencionadas en el SDK); otras no disponibles |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 7,8 GB |
| Modelo base | neuphonic/neutts-air |
| Pipeline | text-to-speech |
| Datasets de entrenamiento | pnnbao-ump/VieNeu-TTS-1000h, pnnbao-ump/VieNeu-TTS-140h |
| Fecha de creacion | 2025-10-28 |
| Ultima actualizacion | 2026-12-05 |
| Descargas | 1161 |
| Likes | 89 |

## Arquitectura y entrenamiento

El modelo parte de NeuTTS Air, una arquitectura de TTS basada en un backbone transformer de la familia Qwen2 (el tag del repositorio lo confirma), y se ajusta de forma supervisada sobre el corpus VieNeu-TTS-1000h, complementado con el subconjunto VieNeu-TTS-140h. El entrenamiento se orienta a estabilidad en la síntesis y a la capacidad de clonación zero-shot con audio de referencia corto. No se documentan en la información disponible el número exacto de tokens de audio procesados, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación principal es la clonación de voz instantánea con 3-5 segundos de referencia, soportada también en las variantes GGUF. El repositorio incluye además una variante hermana, VieNeu-TTS-0.3B, entrenada desde cero y con inferencia aproximadamente 2 veces más rápida y menor latencia, pensada para escenarios de tiempo real. El despliegue se apoya en llama.cpp para CPU y en un servidor LMDeploy vía Docker para modo remoto de alta velocidad.

## Capacidades

- Síntesis de voz en vietnamita a partir de texto, con salida de audio en formato WAV.
- Clonación de voz zero-shot usando 3-5 segundos de audio de referencia más su transcripción.
- Gestión de voces preestablecidas (preset voices) seleccionables por identificador mediante el SDK.
- Ejecución en CPU gracias a cuantización GGUF Q4, sin requerir GPU para inferencia básica.
- Modo remoto cliente-servidor mediante un servidor LMDeploy desplegado en Docker con soporte de túnel.
- Integración con Python mediante el paquete `vieneu` y una interfaz web (`vieneu-web`).
- Soporte de inferencia por lotes o secuencial dentro de una misma sesión del SDK.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Lectura de documentos y prensa en vietnamita: el modelo convierte artículos o libros en audio natural, adecuado para aplicaciones de accesibilidad y consumo de contenido en movilidad.
- Asistentes conversacionales de voz: con clonación de 3-5 segundos se puede dotar a un chatbot de una voz consistente y personalizada, manteniendo latencia baja en CPU con la variante Q4.
- Audiolibros y narración: la estabilidad del ajuste sobre 1000 horas de audio permite generar narraciones largas por fragmentos y concatenarlas sin cambios bruscos de timbre.
- Atención al cliente automatizada: integrado en un pipeline de IVR o centro de contacto, sintetiza respuestas dinámicas en vietnamita con la voz de la marca clonada a partir de una muestra corta.
- Accesibilidad para personas con discapacidad visual: el SDK en Python y la ejecución en CPU facilitan su integración en lectores de pantalla y dispositivos de bajo coste.
- Localización de contenido multimedia: doblaje de vídeos o cursos al vietnamita clonando la voz del ponente original para preservar la identidad sonora.
- Prototipado e investigación en TTS: al ser Apache 2.0 y de tamaño contenido (0,55B), sirve como base para experimentos de clonación y ajuste fino en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,55B parámetros en precisión completa el peso ronda 1,1 GB en FP16, y en GGUF Q4 aproximadamente 0,3-0,4 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100 o H100 no son necesarias para inferencia, solo para entrenamiento o ajuste fino.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también funciona solo en CPU mediante llama.cpp.
- Opciones de despliegue: SDK `vieneu` (CPU con llama.cpp), servidor LMDeploy en Docker (`pnnbao/vieneu-tts:serve`), interfaz web `vieneu-web`; no se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la variante 0.3B es aproximadamente 2 veces más rápida que esta, y que v3 Turbo alcanza tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Clonacion | Licencia | Estado |
|---|---|---|---|---|---|---|
| VieNeu-TTS (esta ficha) | 0,55B | vietnamita | no disponible | si, 3-5 s | Apache 2.0 | obsoleto |
| VieNeu-TTS-0.3B | 0,3B | vietnamita | no disponible | si, 3-5 s | Apache 2.0 | activo |
| VieNeu-TTS v3 Turbo | no disponible | vietnamita | no disponible | si, instantanea | no disponible | recomendado |
| NeuTTS Air (modelo base) | no disponible | ingles (principal) | no disponible | si | no disponible | activo |

La comparativa se limita a la familia VieNeu y su modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: no recibe mantenimiento y se recomienda migrar a VieNeu-TTS v3 Turbo.
- Solo soporta vietnamita; no se documenta cobertura multilingüe.
- Riesgo de alucinación acústica: en TTS esto se traduce en prosodia incorrecta, pronunciación errónea de nombres propios o artefactos en textos largos o con caracteres especiales.
- La clonación de voz exige consentimiento explícito del hablante; su uso para suplantación o deepfakes es un riesgo ético y legal relevante.
- No se documentan sesgos específicos del dataset, pero al entrenarse sobre 1000 horas de audio vietnamita puede reproducir sesgos de acento, género o registro presentes en el corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base NeuTTS Air debe verificarse por si impone condiciones adicionales.
- No se documentan límites de longitud de texto por inferencia; en produccion conviene fragmentar entradas largas.
- El despliegue en Windows requiere un índice de paquetes alternativo para evitar errores de compilación de llama-cpp-python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnnbao-ump/VieNeu-TTS
- Variante 0.3B: https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B
- Version recomendada v3 Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Dataset VieNeu-TTS-1000h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h
- Dataset VieNeu-TTS-140h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-140h
- Modelo base NeuTTS Air: https://huggingface.co/neuphonic/neutts-air
- Servidor Discord: https://discord.gg/yJt8kzjzWZ
- Apoyo al proyecto: https://buymeacoffee.com/pnnbao
