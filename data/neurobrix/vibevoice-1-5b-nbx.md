# Neurobrix/VibeVoice-1.5B-nbx

## Resumen

VibeVoice-1.5B-nbx es una conversión y optimización del modelo de texto a voz (TTS) microsoft/VibeVoice-1.5B, publicada por Neurobrix bajo el identificador Neurobrix/VibeVoice-1.5B-nbx. Se trata de un fine-tune del modelo original de Microsoft empaquetado para ejecución local con el runtime neurobrix, que emplea kernels Triton para acelerar la inferencia. El pipeline declarado en Hugging Face es text-to-speech, por lo que su propósito es sintetizar voz a partir de texto.

El modelo conserva la arquitectura y el tamaño del VibeVoice-1.5B original (1,5 mil millones de parámetros, según la nomenclatura del modelo base), pero la información disponible no detalla la arquitectura interna, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento. El repositorio ocupa 17,2 GB, lo que sugiere pesos en precisión alta o múltiples formatos, aunque no se especifica el formato exacto de los pesos.

Su relevancia radica en que ofrece una vía de despliegue local de un modelo TTS con licencia MIT y acceso restringido (gated), orientada a entornos donde se requiere síntesis de voz sin depender de servicios en la nube. No obstante, la ausencia de documentación técnica detallada en la información proporcionada limita la evaluación rigurosa de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: microsoft/VibeVoice-1.5B; runtime neurobrix con kernels Triton) |
| Parametros totales | 1,5 mil millones (según nomenclatura del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (tamaño del repo: 17,2 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Se sabe que deriva de microsoft/VibeVoice-1.5B mediante fine-tuning y que se distribuye con el runtime neurobrix, que utiliza Triton para la inferencia local. El pipeline es text-to-speech, lo que implica un modelo generativo de audio condicionado por texto.

No se han proporcionado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o mecanismos de atención lineal. La única innovación explícita es el empaquetado con kernels Triton para ejecución local.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Ejecución local mediante el runtime neurobrix con kernels Triton.
- Integración con el ecosistema de Hugging Face (librería neurobrix).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, modo thinking, visión o audio de entrada.

## Casos de uso

- Generación de audiolibros y narración de contenido: el modelo puede convertir texto largo en voz sintetizada de forma local, evitando costes de API y dependencias de servicios externos.
- Accesibilidad en aplicaciones: integración en lectores de pantalla o herramientas de lectura asistida para convertir documentos y notificaciones en audio.
- Prototipado de asistentes de voz: uso en entornos de desarrollo para generar respuestas habladas en asistentes conversacionales sin conexión.
- Producción de contenido multimedia: generación de locuciones para vídeos, pódcast o material formativo en pipelines automatizados.
- Sistemas embebidos y edge computing: al ser un modelo de 1,5B con runtime optimizado con Triton, puede desplegarse en hardware local con GPU moderada para aplicaciones de voz en tiempo real.
- Investigación en síntesis de voz: base para experimentos de fine-tuning y evaluación de técnicas de TTS en entornos controlados con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo de 1,5B en FP16 requiere aproximadamente 3 GB de VRAM solo para pesos, más memoria para activaciones y buffers de audio; en cuantizaciones de 8 o 4 bits podría reducirse a 1,5-2 GB, pero no se confirma qué cuantizaciones ofrece este repositorio.
- GPU recomendadas: no disponible. El uso de kernels Triton sugiere compatibilidad con GPUs NVIDIA; no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 1,5B, pero no se confirma en la información disponible.
- Opciones de despliegue: runtime neurobrix (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/VibeVoice-1.5B-nbx | 1,5B (según modelo base) | No disponible | MIT | Gated en Hugging Face | Runtime neurobrix con Triton |
| microsoft/VibeVoice-1.5B | 1,5B | No disponible | No disponible en la información | Modelo base | Origen del fine-tune |
| Otros modelos TTS de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Documentación técnica muy limitada: no se especifican arquitectura, contexto, idiomas, cuantizaciones ni formato de pesos, lo que dificulta la evaluación previa al despliegue.
- Riesgo de alucinación y artefactos en la síntesis de voz: no se han publicado evaluaciones de calidad (MOS, inteligibilidad) en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial, pero deben verificarse las condiciones del modelo base microsoft/VibeVoice-1.5B, cuya licencia no se detalla en la información proporcionada.
- Dependencia del runtime neurobrix: el despliegue está ligado a esta librería y a kernels Triton, lo que puede limitar la portabilidad a otros frameworks.
- Tamaño del repositorio de 17,2 GB: requiere espacio en disco considerable y ancho de banda para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/VibeVoice-1.5B-nbx
- Modelo base: https://huggingface.co/microsoft/VibeVoice-1.5B
