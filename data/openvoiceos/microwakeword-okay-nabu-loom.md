# OpenVoiceOS/microwakeword-okay-nabu-loom

## Resumen

`OpenVoiceOS/microwakeword-okay-nabu-loom` es la conversión al formato GGUF del modelo de detección de palabra de activación (wake word) `okay_nabu`, originalmente publicado por el proyecto esphome/micro-wake-word-models como modelo microWakeWord v2 en formato TFLite. Lo desarrolla y empaqueta OpenVoiceOS para su uso con la librería `loom`, y su función es detectar la frase "okay nabu" en audio en crudo procedente de micrófonos de dispositivos de voz.

El modelo integra en un único fichero GGUF tanto el frontend de microWakeWord (ventana, FFT, banco de filtros mel, reducción de ruido, PCAN y logaritmo) como el clasificador con pesos dequantizados. Esto significa que acepta directamente audio PCM mono a 16 kHz en coma flotante, sin necesidad de un pipeline de extracción de características externo. El fichero resultante ocupa 1,29 MB en F32 y contiene 318.437 parámetros, lo que lo sitúa en la categoría de modelos embebidos para microcontroladores y dispositivos de borde.

Es relevante ahora porque permite ejecutar la detección de wake word en dispositivos de muy baja potencia (el autor reporta unos 225 ms por ventana en una Raspberry Pi Zero W con CPU ARMv6) dentro del ecosistema loom, lo que simplifica el despliegue en asistentes de voz autoalojados como los de OpenVoiceOS. La conversión la realizó Claude Opus 5.5 mediante Claude Code y, según la propia model card, no ha sido revisada por una persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | microWakeWord v2 (frontend TF micro + clasificador, portado a GGUF) |
| Parametros totales | 318.437 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 27.520 muestras (170 frames de características) |
| Tipos de cuantizacion | F32 (unico fichero publicado, `okay_nabu.gguf`) |
| Idiomas soportados | no disponible (deteccion de la frase "okay nabu" en audio; el idioma de la frase es ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `loom`) |

## Arquitectura y entrenamiento

El modelo original es un microWakeWord v2, una arquitectura compacta diseñada para detección de palabras clave en microcontroladores. Consta de dos partes: un frontend de extracción de características que replica el frontend de TensorFlow Micro (ventana, FFT, banco mel, reducción de ruido, PCAN y logaritmo) y un clasificador neuronal de pequeño tamaño que produce dos etiquetas, `not-wake` y `wake`. En esta conversión, el frontend se ha portado a coma flotante y los pesos del clasificador se han dequantizado, de modo que el GGUF acepta audio en crudo.

La model card no detalla el dataset de entrenamiento original, el número de tokens ni si hubo etapas de ajuste fino con RLHF o DPO; esa información correspondería al repositorio upstream de esphome/micro-wake-word-models. La innovación técnica del empaquetado es la integración del frontend y el clasificador en un solo fichero GGUF con entrada de audio directa. La decisión de detección se aplica con un umbral de probabilidad de 0,97 sobre la media de 5 puntuaciones consecutivas, definido en `okay_nabu.json`. El autor documenta una comprobación de paridad frente a pymicro-features y al modelo TFLite original sobre 58 clips y 5.385 ventanas: la detección a nivel de clip coincide en 58 de 58 casos y las decisiones por paso difieren en 6 ventanas, todas en cruces de umbral ajustados, con una diferencia media de puntuación de 0,002 y máxima de 0,18.

## Capacidades

- Detección de la palabra de activación "okay nabu" en audio mono a 16 kHz en coma flotante.
- Entrada de audio en crudo: el GGUF incorpora el frontend completo (ventana, FFT, mel, reducción de ruido, PCAN, log), sin dependencias externas de extracción de características.
- Salida de clasificación binaria con etiquetas `not-wake` y `wake` mediante la operación `speech2class`.
- Decisión con umbral configurable (0,97 por defecto) sobre la media móvil de 5 puntuaciones consecutivas.
- Ejecución en CPU de dispositivos de borde, incluidos ARMv6, sin GPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un clasificador de audio especializado.
- Capacidades multilingües: no disponibles; el modelo está entrenado para una frase concreta en inglés.

## Casos de uso

- Asistente de voz autoalojado: integrado en OpenVoiceOS como etapa de activación previa al reconocimiento de voz, de modo que el sistema completo permanece en espera hasta detectar "okay nabu" y solo entonces activa el ASR y el LLM.
- Dispositivos embebidos de bajo consumo: al ocupar 1,29 MB y ejecutarse en CPU ARMv6 en unos 225 ms por ventana, es adecuado para satélites de voz basados en Raspberry Pi Zero o microcontroladores con recursos limitados.
- Activación por voz en domótica: permite encender luces, escenas o rutinas locales sin enviar audio a la nube, ya que la inferencia se realiza en el propio dispositivo.
- Kioscos y paneles interactivos: detección continua de la frase de activación para despertar la interfaz sin botones físicos ni pulsaciones.
- Privacidad por diseño: al procesar el audio localmente y no requerir conexión, el audio solo se transmite al backend una vez confirmada la activación.
- Evaluación y sustitución de pipelines TFLite: sirve como alternativa compatible con loom para proyectos que quieran eliminar la dependencia de TensorFlow Lite en el dispositivo.
- Pruebas de paridad y regresión de wake words: los scripts de `export/` permiten comparar puntuaciones frente al modelo original y validar cambios en el frontend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta datos de paridad y velocidad:

| Metrica | Valor |
|---|---|
| Clips de prueba | 58 |
| Ventanas evaluadas | 5.385 |
| Coincidencia de deteccion a nivel de clip | 58 de 58 |
| Ventanas con decision distinta por paso | 6 (todas en cruces de umbral) |
| Diferencia media de puntuacion | 0,002 |
| Diferencia maxima de puntuacion | 0,18 |
| Latencia por ventana en Raspberry Pi Zero W (ARMv6, CPU) | ~225 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU. El fichero pesa 1,29 MB en F32 y los pesos suman 318.437 parámetros.
- GPU recomendadas: no aplica; no se ha diseñado para aceleración gráfica.
- Cabe en cualquier GPU de consumo, pero no es su entorno objetivo; el despliegue previsto es en CPU de dispositivos de borde.
- CPU de referencia: Raspberry Pi Zero W (ARMv6) con ~225 ms por ventana de 27.520 muestras.
- Opciones de despliegue: librería `loom` (formato GGUF nativo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para este tipo de modelo.
- Latencia y throughput: ~225 ms por ventana en el hardware de referencia; el throughput en otros dispositivos no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-okay-nabu-loom (este) | 318.437 | Audio 16 kHz float, 27.520 muestras | GGUF (loom) | Apache 2.0 | Hugging Face |
| okay_nabu original (esphome/micro-wake-word-models) | no disponible en la informacion | Caracteristicas microWakeWord v2 | TFLite | no disponible en la informacion | GitHub de esphome |
| Otros wake words de OpenVoiceOS en loom | no disponible en la informacion | Audio en crudo | GGUF (loom) | no disponible en la informacion | Hugging Face (organizacion OpenVoiceOS) |

La comparación detallada de parámetros, contexto y rendimiento frente a alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La conversión la generó Claude Opus 5.5 mediante Claude Code y no ha sido revisada por una persona, según advierte la propia model card.
- El frontend calcula en coma flotante y no reproduce la aritmética de punto fijo del modelo original.
- La estimación de ruido parte de cero en cada ventana, mientras que el original la arrastra desde el inicio del flujo de audio; el efecto sobre la puntuación es pequeño según los datos de paridad, pero existe.
- El modelo detecta una única frase ("okay nabu") en inglés; no es un modelo de propósito general ni multilingüe.
- El umbral de decisión (0,97 sobre la media de 5 puntuaciones) está fijado en `okay_nabu.json`; modificarlo altera la tasa de falsos positivos y falsos negativos.
- Los clips de prueba de paridad son voz sintética, no audio real de usuarios, por lo que el comportamiento en condiciones reales de ruido no está cuantificado.
- No se documentan sesgos ni tasas de alucinación en el sentido habitual de modelos generativos; el riesgo principal es la detección errónea (falsos positivos o negativos) en entornos ruidosos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene verificar la licencia del modelo original upstream antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB; se trata de una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS/microwakeword-okay-nabu-loom
- Repositorio de modelos originales microWakeWord: https://github.com/esphome/micro-wake-word-models
- Organización OpenVoiceOS en Hugging Face: https://huggingface.co/OpenVoiceOS
