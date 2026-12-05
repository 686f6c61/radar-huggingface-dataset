# Phoonnx/glowtts-nl-flemishguy

## Resumen

Glow-TTS en neerlandés (variante flemishguy) empaquetado en formato ONNX para la librería phoonnx. El modelo original es un Glow-TTS desarrollado por Rhasspy dentro del proyecto Larynx, un sistema de síntesis de voz pensado para asistentes de voz offline. Phoonnx se limita a redistribuir los pesos originales en un contenedor ONNX compatible con su runtime Python y con el ecosistema OVOS/Mycroft. El modelo convierte texto en neerlandés (fonemas gruut en alfabeto IPA) en un espectrograma mel, que después se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small.

La relevancia de esta ficha es acotada: no es un modelo de propósito general ni compite con los TTS neuronales modernos basados en difusión o flow matching. Su interés está en el despliegue local de bajo coste, la integración con asistentes de voz open source y la disponibilidad de un pipeline completo (fonemizador, acústico y vocoder) en un único paquete de aproximadamente 0,1 GB. La licencia no está registrada, lo que condiciona su uso comercial.

El repositorio tiene 124 descargas y ningún like en el momento de la consulta, lo que sugiere un uso muy nicho. La información pública disponible es escasa: no se detallan parámetros, contexto ni datos de entrenamiento más allá de lo que figura en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX, presumiblemente FP32) |
| Idiomas soportados | neerlandés (`nl`) |
| Licencia | other (sin licencia registrada; la model card indica consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamaño del repo | 0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz basado en normalizing flows que aprende una correspondencia monotónica entre fonemas y frames de espectrograma mel, sin necesidad de alineamientos externos ni de un modelo de atención autorregresivo. La arquitectura combina un encoder de texto, un bloque de flow invertible y un decoder que produce el espectrograma. Sobre ese espectrograma actúa un vocoder HiFi-GAN, en este caso la variante multi-VCTK small, que genera la forma de onda final.

El modelo procede del proyecto Larynx de Rhasspy (release v1.0), orientado a TTS offline para asistentes de voz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO; en TTS estos mecanismos no son habituales y la model card no los menciona. La innovación relevante aquí es de empaquetado: phoonnx exporta los pesos a ONNX y delega la normalización y fonemización del texto en la librería scriptconv, usando el fonemizador gruut para neerlandés. No hay decodificación especulativa ni atención lineal; es un TTS clásico de flujo.

## Capacidades

- Síntesis de voz a partir de texto en neerlandés, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante gruut, integrada en el pipeline de phoonnx.
- Generación de espectrograma mel y posterior conversión a audio con el vocoder HiFi-GAN incluido.
- Integración nativa con OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso offline: no requiere conexión a servicios en la nube una vez descargados los pesos y el vocoder.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- No tiene modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al neerlandés.

## Casos de uso

- Asistentes de voz offline en neerlandés: integración en OVOS/Mycroft mediante el plugin de phoonnx para leer respuestas del asistente sin depender de APIs externas, con un coste de almacenamiento de unos 0,1 GB.
- Lectura de notificaciones y alertas en sistemas embebidos: el modelo cabe en dispositivos con recursos limitados y puede generar audio localmente para paneles domóticos o sistemas de megafonía.
- Accesibilidad para personas con discapacidad visual: conversión de texto en neerlandés a voz en aplicaciones de escritorio o móviles que ejecuten Python y ONNX Runtime.
- Prototipado rápido de interfaces de voz: al estar empaquetado en ONNX y con un pipeline documentado, permite montar una demo de TTS neerlandés en pocas líneas de código.
- Generación de audiolibros o contenido pregrabado en neerlandés: síntesis por lotes de textos largos con un modelo determinista y ligero.
- Pruebas de regresión en pipelines de voz: servir como referencia estable de TTS neerlandés para comparar con modelos más modernos en evaluaciones internas.
- Educación e investigación: estudio de arquitecturas Glow-TTS y de la cadena fonemizador-vocoder en un caso real y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repo (0,1 GB) y la naturaleza del modelo, se espera un consumo bajo, inferior a 1 GB en FP32.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU con ONNX Runtime, y en GPU cualquier tarjeta moderna (RTX 3060 o superior) sería más que suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-nl-flemishguy | Glow-TTS + HiFi-GAN | neerlandés | ONNX | other (sin registrar) | Hugging Face, 124 descargas |
| Rhasspy Larynx nl_flemishguy (upstream) | Glow-TTS + HiFi-GAN | neerlandés | tar.gz (Larynx) | no disponible | GitHub releases de Rhasspy |
| Otros modelos de la colección Glow-TTS de Phoonnx | Glow-TTS + HiFi-GAN | varios | ONNX | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explícitamente que no hay licencia registrada y que se consulte el release upstream antes de usarlo. El uso comercial no está garantizado.
- Idiomas: solo neerlandés; no sirve para castellano ni para otros idiomas sin un modelo distinto.
- Calidad de voz: al ser un Glow-TTS de la generación de Larynx v1.0 con vocoder HiFi-GAN small, la naturalidad y prosodia quedan por debajo de los TTS neuronales actuales basados en difusión o flow matching.
- Riesgo de alucinación: en TTS se traduce en pronunciaciones incorrectas o artefactos ante texto no visto, siglas, números o palabras extranjeras; el fonemizador gruut mitiga parte del problema pero no lo elimina.
- Dependencia de la cadena scriptconv + gruut: cualquier fallo en la fonemización afecta directamente a la calidad del audio.
- Sin datos de benchmarks ni de evaluación subjetiva (MOS) publicados, lo que impide comparar objetivamente con alternativas.
- Repositorio con muy poca tracción (0 likes, 124 descargas): menor probabilidad de mantenimiento y soporte comunitario.
- No apto para tareas de razonamiento, código, matemáticas ni agentes; es exclusivamente un modelo de síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-nl-flemishguy
- Upstream original (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/nl_flemishguy-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
