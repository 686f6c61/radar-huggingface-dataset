# Phoonnx/matcha-cat-multispeaker-acoustic

## Resumen

matcha-cat-multispeaker-acoustic es un modelo acústico de síntesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por el Projecte AINA y empaquetado en formato ONNX por Phoonnx para su uso con la librería phoonnx. El modelo convierte fonemas del catalán (en alfabeto IPA, generados mediante espeak-ng) en representaciones acústicas intermedias (espectrogramas) que posteriormente un vocoder externo transforma en audio a 22 kHz. Se trata de un componente de un pipeline de dos etapas, no de un sistema TTS completo y autónomo.

El modelo está especializado exclusivamente en catalán (`ca`) y forma parte del ecosistema OpenVoiceOS, donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`. Su relevancia radica en ofrecer una alternativa libre y local para síntesis de voz en catalán, con pesos en ONNX que permiten su despliegue en entornos sin dependencias de frameworks de aprendizaje profundo pesados y con soporte de múltiples hablantes.

El repositorio ocupa aproximadamente 0,1 GB y acumula 160 descargas en Hugging Face. La licencia es GPL-3.0, heredada del modelo original de Projecte AINA, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acústico, etapa 1 de un pipeline de dos etapas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | catalán (`ca`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Vocoder asociado | vocos-multi-alvocat-22khz o wavenext-ca-bsc_lt-22khz (externos) |
| Frecuencia de muestreo de salida | 22 kHz |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo acústico de tipo flow-matching condicionado por fonemas que genera espectrogramas mel. Se trata de la primera etapa de un pipeline de dos etapas: este modelo produce la representación acústica y un vocoder separado (vocos-multi-alvocat-22khz o wavenext-ca-bsc_lt-22khz) la convierte en forma de onda de audio a 22 kHz. El modelo soporta múltiples hablantes, según indica su nombre y el modelo original de Projecte AINA.

Los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada. El modelo upstream es `projecte-aina/matxa-tts-cat-multispeaker`, entrenado por el Projecte AINA para catalán. El front-end de texto no forma parte del modelo: phoonnx delega la normalización y la fonemización en la librería scriptconv, que usa `EspeakPhonemizer` sobre espeak-ng para producir los fonemas IPA de entrada.

## Capacidades

- Síntesis de voz en catalán a partir de texto, mediante conversión previa a fonemas espeak en IPA.
- Soporte de múltiples hablantes (multispeaker), según el modelo original.
- Generación de espectrogramas acústicos que requieren un vocoder externo para producir audio.
- Integración con el ecosistema OpenVoiceOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en formato ONNX, sin necesidad de frameworks de deep learning pesados.
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades de modelos de lenguaje.
- No dispone de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz locales en catalán: el modelo, combinado con un vocoder, permite sintetizar respuestas habladas en un asistente doméstico desplegado con OpenVoiceOS, sin enviar texto a servicios en la nube.
- Lectura de contenido en catalán: conversión de artículos, noticias o documentación a audio para accesibilidad o consumo pasivo, usando la ventana de texto que el front-end divide en frases.
- Señalización y anuncios automatizados: generación de avisos pregrabados o dinámicos en catalán para transporte, aeropuertos o comercios, con la posibilidad de elegir entre distintos hablantes.
- Sistemas de accesibilidad para personas con discapacidad visual: lectura en voz alta de interfaces o documentos en catalán en aplicaciones de escritorio o móviles con inferencia local.
- Integración en pipelines de CI/CD para pruebas de audio: generación automática de clips de voz de referencia en catalán para validar sistemas de reconocimiento o de calidad de audio.
- Prototipado de aplicaciones de voz sin conexión: al ser ONNX y de tamaño reducido (0,1 GB), permite iterar en entornos con recursos limitados o sin GPU dedicada.
- Localización de contenidos multimedia: doblaje o locución de material formativo en catalán con múltiples voces, siempre que la licencia GPL-3.0 sea compatible con la distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de tamaño reducido (repositorio de 0,1 GB) y está en formato ONNX, por lo que es probable que funcione en CPU, aunque no se confirman cifras de consumo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del repositorio es plausible que quepa en GPU de consumo, pero no hay datos verificables.
- Opciones de despliegue: librería phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OpenVoiceOS; el modelo requiere un vocoder externo (vocos-multi-alvocat-22khz o wavenext-ca-bsc_lt-22khz) que phoonnx descarga junto con la voz.
- Dependencia adicional: espeak-ng instalado en el sistema para la fonemización (o el extra `phoonnx[espeak]` con el port espyak, con posibles diferencias fonéticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matcha-cat-multispeaker-acoustic (este) | Matcha-TTS (acústico) | Catalán | ONNX | GPL-3.0 | Hugging Face, 160 descargas |
| projecte-aina/matxa-tts-cat-multispeaker | Matcha-TTS (upstream) | Catalán | no disponible | GPL-3.0 | Hugging Face |
| Otros modelos Matcha-TTS empaquetados por Phoonnx | Matcha-TTS | Según modelo | ONNX | Según upstream | Colección Matcha-TTS de Phoonnx |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial en productos propietarios o distribuidos sin liberar el código fuente puede estar restringido; conviene revisar las obligaciones de copyleft antes de integrarlo.
- Es un modelo de dos etapas: sin un vocoder compatible no produce audio; la calidad final depende del vocoder elegido.
- Dependencia de espeak-ng: la fonemización con espyak puede diferir de espeak-ng y provocar errores de pronunciación en algunas palabras, según advierte la model card.
- Solo catalán: no soporta otros idiomas; no se han documentado capacidades multilingües.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar pronunciaciones incorrectas, prosodia artificial o artefactos en textos con nombres propios, siglas o números no normalizados correctamente.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el modelo multispeaker puede reflejar los sesgos de los hablantes del corpus de entrenamiento.
- Datos de entrenamiento y parámetros no disponibles: dificulta la evaluación rigurosa de su comportamiento en dominios específicos.
- Fecha de creación del repositorio (2026) posterior a la de esta ficha: verificar la vigencia y el estado de mantenimiento del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-cat-multispeaker-acoustic
- Modelo upstream: https://huggingface.co/projecte-aina/matxa-tts-cat-multispeaker
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
- Vocoder vocos-multi-alvocat-22khz: https://huggingface.co/Phoonnx/vocos-multi-alvocat-22khz
- Vocoder wavenext-ca-bsc_lt-22khz: https://huggingface.co/Phoonnx/wavenext-ca-bsc_lt-22khz
