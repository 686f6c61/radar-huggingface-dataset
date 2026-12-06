# Phoonnx/glowtts-en-us-cmu_ksp

## Resumen

Glow-TTS en inglés estadounidense (variante `cmu_ksp`) empaquetado por Phoonnx para su biblioteca de síntesis de voz ONNX. El modelo original es un Glow-TTS desarrollado por Rhasspy dentro del proyecto Larynx v1.0, un sistema de TTS ligero pensado para asistentes de voz locales. Phoonnx se limita a reconvertir y empaquetar los pesos originales en formato ONNX para que puedan ejecutarse con su runtime Python y con el plugin `ovos-tts-plugin-phoonnx` de OVOS.

El modelo es un sintetizador acústico: recibe fonemas (en este caso, fonemas gruut en alfabeto IPA) y genera un espectrograma mel que posteriormente se convierte en audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`, también alojado en Hugging Face y descargado automáticamente por phoonnx. No es un modelo de lenguaje ni un sistema TTS de extremo a extremo: requiere un front-end de fonemización (scriptconv con gruut) y un vocoder separado.

Su relevancia es acotada: se trata de un componente de infraestructura para pipelines de voz offline de bajo consumo, no de un modelo de propósito general. El repositorio pesa 0,1 GB y acumula 87 descargas, lo que refleja un uso nicho dentro del ecosistema OVOS/Mycroft. La licencia aparece como "other" sin especificar, lo que exige verificar el release original de Larynx antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | en-US (inglés estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis acústica basado en normalizing flows que modela directamente la distribución del espectrograma mel condicionada a la secuencia de fonemas, sin necesidad de alineamientos externos ni de un modelo autorregresivo. La arquitectura combina un encoder transformer sobre la secuencia de fonemas con un bloque de flows invertibles que transforma una distribución latente en el espectrograma. El resultado es un modelo rápido en inferencia y estable en duración, adecuado para síntesis por frase.

El modelo original procede de Rhasspy Larynx v1.0, un proyecto orientado a TTS local para asistentes de voz. La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron etapas de ajuste fino o RLHF (no aplicable en TTS). La variante `cmu_ksp` hace referencia a la voz o al conjunto de datos de entrenamiento empleado por Rhasspy, pero no se especifican sus características en la documentación proporcionada. El empaquetado de Phoonnx no modifica el entrenamiento: solo exporta a ONNX y añade el front-end de fonemización mediante scriptconv y gruut.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, previa fonemización con gruut (IPA).
- Generación de espectrogramas mel que se convierten en audio mediante el vocoder HiFi-GAN multi-VCTK small.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecución local en Python a través de la librería phoonnx, sin dependencia de servicios en la nube.
- Salida en ficheros WAV mediante la API `synthesize_wav`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe limitada al inglés estadounidense; no se documentan otras lenguas.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se selecciona como módulo TTS en `mycroft.conf` y sintetiza respuestas del asistente en inglés estadounidense sin conexión a internet, aprovechando su bajo peso (0,1 GB) y su runtime ONNX.
- Síntesis offline en dispositivos de recursos limitados: al ejecutarse sobre ONNX y con un vocoder pequeño, es adecuado para Raspberry Pi o mini-PC donde no cabe un TTS neuronal de mayor tamaño.
- Generación de avisos pregrabados en inglés para sistemas embebidos: se pueden sintetizar frases fijas en tiempo de compilación o en el arranque del dispositivo y almacenarlas como WAV.
- Pruebas de integración de pipelines TTS: sirve como referencia para validar el front-end scriptconv + gruut y el vocoder HiFi-GAN antes de sustituir por una voz de mayor calidad.
- Accesibilidad en aplicaciones de escritorio en inglés: lectura de texto de interfaz o de documentos mediante la API Python de phoonnx, con salida directa a WAV.
- Investigación en TTS ligero: comparación de la calidad de Glow-TTS frente a modelos más recientes en tareas de síntesis por frase, usando el vocoder común como control.
- Prototipado de skills de voz: desarrollo de nuevas habilidades OVOS que requieran una voz en inglés sin coste por llamada a API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,1 GB) y la naturaleza de Glow-TTS, la inferencia es probablemente viable en CPU, pero no se documentan cifras.
- GPU recomendadas: no disponible. Un modelo de este tamaño podría ejecutarse en GPUs de consumo como RTX 3060 o superiores, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo y del vocoder, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en-us-cmu_ksp | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin especificar) | Hugging Face |
| Otras voces del proyecto Larynx (Rhasspy) | Glow-TTS + vocoder | varias | tarball / ONNX | según release upstream | GitHub Rhasspy |
| Modelos Piper (rhasspy/piper-voices) | VITS | varias | ONNX | MIT en su mayoría | Hugging Face |
| Coqui TTS (voces VITS) | VITS / otros | varias | PyTorch / ONNX | MPL-2.0 / otras | GitHub Coqui |

La comparación cuantitativa de parámetros, contexto y rendimiento no está disponible en la información proporcionada. Piper y Coqui son las alternativas más directas en el espacio de TTS local ligero, pero no se aportan métricas para contrastar.

## Limitaciones y advertencias

- Licencia "other" sin texto registrado: es imprescindible revisar el release original de Larynx v1.0 antes de cualquier uso comercial o redistribución.
- El modelo solo sintetiza inglés estadounidense; no se documentan otros idiomas ni variantes regionales.
- Requiere un front-end de fonemización externo (scriptconv + gruut) y un vocoder separado; no es un sistema TTS autónomo.
- El vocoder `hifigan-multi-vctk-small` es multi-hablante y de tamaño reducido, lo que puede limitar la naturalidad y fidelidad tímbrica de la voz.
- Riesgo de pronunciación incorrecta en palabras fuera de vocabulario o nombres propios, habitual en sistemas basados en fonemas.
- No hay información sobre sesgos del corpus de entrenamiento ni sobre la identidad de la voz `cmu_ksp`.
- No se documentan métricas de calidad (MOS, WER) ni benchmarks que permitan evaluar su idoneidad en producción.
- El proyecto phoonnx está en fase preliminar (`pip install --pre`), lo que implica posible inestabilidad de API.
- No apto para tareas de razonamiento, generación de texto, código o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_ksp
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release original de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_ksp-glow_tts.tar.gz
