# XformAI-india/Whisper-tiny-xrt

## Resumen

Whisper-tiny-xrt es una distribución empaquetada del modelo de reconocimiento automático de voz openai/whisper-tiny, publicada por XformAI-india para su uso con el runtime propietario XformAI (formato de fichero `.xrt`). El modelo no introduce cambios en los pesos: reempaqueta el checkpoint original de OpenAI en distintos anchos de cuantización (de 16 a 3 bits) para su ejecución optimizada en el runtime XRT, con orientación a despliegue en dispositivos móviles.

La relevancia práctica del repositorio no está en el modelo en sí, sino en la tabla de compromiso entre tamaño, precisión y latencia que acompaña a los distintos empaquetados. El autor reporta tasas de error de palabra (WER aproximado sobre un conjunto propio de 12 grabaciones en inglés, 223 palabras) y tiempos de transcripción en un teléfono Dimensity 1200, lo que permite evaluar rápidamente qué ancho de cuantización conviene usar.

Se trata de un modelo muy pequeño (whisper-tiny, aproximadamente 39 millones de parámetros en su forma original) especializado en transcripción de voz a texto. La licencia es Apache 2.0, heredada del modelo base, y el tamaño total del repositorio es de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | no disponible en la informacion proporcionada (whisper-tiny, aproximadamente 39 M en el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (packs `.xrt`) |
| Idiomas soportados | no disponibles (las pruebas reportadas son sobre grabaciones en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (formato del runtime XformAI); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es whisper-tiny, la variante más pequeña de la familia Whisper de OpenAI: un transformer encoder-decoder entrenado para reconocimiento automático de voz y traducción de voz, con entrada de audio procesada como espectrograma log-Mel. No se ha realizado entrenamiento adicional: los packs `.xrt` se generan a partir del checkpoint de openai/whisper-tiny (los de 16 y 8 bits) y, para los anchos de 6, 5, 4 y 3 bits, a partir de los valores del pack de 16 bits.

La innovación técnica del repositorio es el propio proceso de empaquetado y cuantización para el runtime XRT, no la arquitectura. El autor documenta el impacto de cada ancho de bits sobre la calidad de transcripción y el tamaño del fichero, así como la latencia en un dispositivo móvil con SoC MediaTek Dimensity 1200.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en inglés, según las pruebas reportadas.
- Ejecución en runtime XRT con distintos anchos de cuantización para ajustar tamaño y precisión.
- Despliegue en dispositivos móviles: se reportan transcripciones correctas en un teléfono Dimensity 1200 con todos los anchos probados.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada más allá de voz, ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada (aunque el modelo base Whisper es multilingüe, no se confirma el comportamiento de estos packs).

## Casos de uso

- Transcripción en dispositivos móviles sin conexión: los packs de 5 a 8 bits ocupan entre 55,5 y 59,9 MB y transcriben 6,5 s de audio en 1,7-1,9 s en un Dimensity 1200, lo que los hace viables para dictado o notas de voz en el propio teléfono.
- Aplicaciones de accesibilidad en tiempo real: el pack de 8 bits reduce el tamaño un 22 % respecto al de 16 bits (59,9 frente a 76,9 MB) con un coste de solo 3 palabras distintas de 223, adecuado para subtitulado en vivo en móvil.
- Integración en el runtime XformAI: cualquier aplicación que ya use el runtime XRT puede cargar estos packs directamente sin conversión adicional, simplificando el despliegue de ASR en producción.
- Prototipado y evaluación de cuantización: la tabla de precisión por ancho de bits permite elegir el compromiso tamaño/calidad antes de invertir en hardware, por ejemplo descartando el pack de 3 bits por su degradación severa.
- Procesamiento por lotes de audio corto en entornos con recursos limitados: el pack de 5 bits (55,5 MB, 1 palabra distinta de 223 respecto al de 16 bits) es el mejor compromiso calidad/tamaño reportado.
- Transcripción de comandos de voz en apps embebidas: la latencia inferior a 2 s para 6,5 s de audio en un SoC móvil de gama media permite su uso en asistentes por voz locales.

## Benchmarks y rendimiento

Los datos reportados por el autor son sobre 12 grabaciones en inglés (223 palabras) en un portátil, más una prueba en un teléfono Dimensity 1200. No son benchmarks estándar (no hay MMLU, HumanEval ni GSM8K, que no aplican a un modelo ASR).

| Pack | Bits | Tamano | Palabras erroneas | Palabras distintas del pack de 16 bits | Latencia en telefono (6,5 s de audio) |
|---|---|---|---|---|---|
| `whisper-tiny-f16.xrt` | 16 | 76,9 MB | 13 % | - | 2,3 s |
| `whisper-tiny-q8.xrt` | 8 | 59,9 MB | 14 % | 3 de 223 | 1,7 s |
| `whisper-tiny-q6.xrt` | 6 | 57,7 MB | 13 % | 2 de 223 | 1,9 s |
| `whisper-tiny-q5.xrt` | 5 | 55,5 MB | 13 % | 1 de 223 | 1,9 s |
| `whisper-tiny-q4.xrt` | 4 | 53,4 MB | 15 % | 14 de 223 | 1,8 s |
| `whisper-tiny-q3.xrt` | 3 | 51,3 MB | 167 % | 356 de 223 | 1,9 s |

El pack de 3 bits se documenta como no utilizable: en las 12 grabaciones entró en bucles de repetición, generando más palabras erróneas que palabras había.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los packs ocupan entre 51,3 y 76,9 MB en disco, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; el autor valida ejecución en CPU de un SoC móvil MediaTek Dimensity 1200.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles; no se requiere GPU dedicada.
- Opciones de despliegue: únicamente el runtime XformAI (formato `.xrt`). No se publican pesos en safetensors, GGUF ni formatos compatibles con llama.cpp, Ollama, vLLM o TGI.
- Latencia reportada: 1,7-2,3 s para 6,5 s de audio en un Dimensity 1200, según el ancho de bits. No se reporta throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-tiny-xrt | ~39 M (base) | no disponible | `.xrt` (XRT) | Apache 2.0 | Hugging Face (repo de 0,4 GB) |
| openai/whisper-tiny | ~39 M | 30 s de audio por ventana (modelo base) | safetensors, PyTorch | Apache 2.0 | Hugging Face, transformers |
| openai/whisper-base | ~74 M | 30 s de audio por ventana (modelo base) | safetensors, PyTorch | Apache 2.0 | Hugging Face, transformers |
| faster-whisper (tiny) | ~39 M | 30 s de audio por ventana | CTranslate2 | Apache 2.0 | Hugging Face, GitHub |

La comparativa se limita al ecosistema Whisper porque no se dispone de datos de rendimiento frente a otros modelos ASR en la información proporcionada. La ventaja diferencial de Whisper-tiny-xrt es el empaquetado cuantizado para móvil; su desventaja es la dependencia exclusiva del runtime XRT.

## Limitaciones y advertencias

- El pack de 3 bits es inutilizable: 167 % de palabras erróneas y bucles de repetición en las pruebas del autor.
- El pack de 4 bits muestra una degradación notable (14 palabras distintas de 223 respecto al de 16 bits, frente a 1-3 en los packs de 5-8 bits).
- Las pruebas se limitan a 12 grabaciones en inglés (223 palabras) y un único teléfono; la muestra es pequeña y no permite generalizar.
- No se documentan sesgos, comportamiento multilingüe ni robustez ante acentos o ruido de fondo.
- Riesgo de alucinación y repetición inherente a los modelos Whisper, agravado en cuantizaciones bajas.
- Dependencia total del runtime XformAI: los pesos no son utilizables con transformers, llama.cpp, vLLM ni otras herramientas estándar.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero conviene verificar las condiciones del runtime XRT, que no se detallan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Whisper-tiny-xrt
- Modelo base: https://huggingface.co/openai/whisper-tiny
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
