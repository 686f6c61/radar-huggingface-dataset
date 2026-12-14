# optima-tools-ch/voice-low

## Resumen

Optima Tools voice-low es un paquete de modelos de sintesis de voz (text-to-speech) ligeros, distribuido por el usuario optima-tools-ch para el proyecto Optima Tools. No se trata de un modelo entrenado por el autor, sino de una recopilacion byte a byte de tres voces ya publicadas por sus creadores originales en el repositorio rhasspy/piper-voices (revision 5041a7a49ae5b3a0f30e6837769eb03fdbb231bd). El paquete agrupa las voces Siwis (frances), Thorsten (aleman) y LibriTTS-R (ingles), todas ellas ejecutables con el motor Piper, que funciona en CPU sin necesidad de GPU.

La relevancia de este repositorio es practica: ofrece un conjunto de voces TTS de baja carga computacional, empaquetadas con verificacion de integridad mediante sumas SHA-256 y con las fichas de credito de cada voz preservadas en el directorio credits. Esta pensado para integrarse en un instalador o pipeline que necesite sintesis de voz multilingue sin dependencias de aceleracion por hardware.

El tamano del repositorio es de aproximadamente 0,2 GB y los pesos se distribuyen en formato ONNX, el formato nativo del motor Piper. No se dispone de informacion sobre parametros, arquitectura interna detallada ni resultados de evaluacion mas alla de lo que consta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de sintesis de voz para el motor Piper, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (Siwis), aleman (Thorsten), ingles (LibriTTS-R) |
| Licencia | cc-by-4.0-and-cc0-1.0 (Siwis: CC BY 4.0; LibriTTS-R: CC BY 4.0; Thorsten: CC0 1.0) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,2 GB |
| Motor de inferencia | Piper (CPU, sin GPU) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de cada voz en la documentacion proporcionada. Se trata de modelos de sintesis de voz compatibles con el motor Piper, que ejecuta inferencia en CPU. El paquete no incluye entrenamiento propio: es una copia identica, byte por byte, de los archivos publicados en rhasspy/piper-voices, sin modificaciones, con los caminos reorganizados en los directorios voices/ y credits/.

Las voces proceden de tres corpus distintos: Siwis, derivado de la SIWIS French Speech Synthesis Database de la University of Edinburgh; Thorsten, con licencia CC0 1.0; y LibriTTS-R para el ingles, con licencia CC BY 4.0. El paquete incorpora un archivo .optima-package.json que lista el tamano y la huella SHA-256 de cada archivo, lo que permite verificar la integridad en la instalacion.

## Capacidades

- Sintesis de voz (text-to-speech) en frances, aleman e ingles mediante el motor Piper.
- Ejecucion en CPU sin GPU, adecuada para entornos con recursos limitados.
- Verificacion de integridad de los archivos mediante sumas SHA-256 incluidas en el paquete.
- Conservacion de las fichas MODEL_CARD originales de cada voz en el directorio credits/.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, por tratarse de un modelo TTS.

## Casos de uso

- Lectura por voz de interfaces y asistentes en aplicaciones de escritorio: el motor Piper en CPU permite generar audio en tiempo real sin GPU, adecuado para integrarse en un cliente ligero que necesite locucion en frances, aleman o ingles.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de lectura de pantalla o documentos, con tres idiomas cubiertos en un unico paquete de 0,2 GB.
- Generacion de avisos y notificaciones de voz en sistemas embebidos o servidores sin acelerador: al no requerir GPU, el paquete puede desplegarse en contenedores pequenos o dispositivos de bajos recursos.
- Doblaje y previsualizacion de contenido multilingue: sintesis rapida de borradores de audio en frances, aleman e ingles antes de una locucion profesional.
- Integracion en pipelines de instalacion con verificacion criptografica: el archivo .optima-package.json con SHA-256 permite validar la integridad de las voces en el momento de la instalacion, util en distribuciones automatizadas.
- Prototipado de asistentes conversacionales por voz: combinado con un modelo de reconocimiento de voz y un LLM, puede cerrar el bucle de respuesta hablada en entornos de desarrollo sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el motor Piper ejecuta inferencia en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo de consumo: el paquete completo ocupa 0,2 GB en disco y la inferencia se realiza en CPU.
- Opciones de despliegue: motor Piper (formato ONNX nativo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Optima Tools voice-low | Paquete TTS (Piper) | Frances, aleman, ingles | ONNX | CC BY 4.0 / CC0 1.0 | Copia de rhasspy/piper-voices con verificacion SHA-256 |
| rhasspy/piper-voices | Repositorio TTS (Piper) | Multiples | ONNX | Variable por voz | Fuente original de las voces incluidas |
| Coqui TTS | Framework TTS | Multiples | Varios | MPL 2.0 (framework) | Requiere configuracion adicional; no es un paquete de voces |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no aporta modelo propio: es una copia de terceros, por lo que cualquier problema de calidad o sesgo de las voces corresponde a sus autores originales.
- La licencia del repositorio es "other" con nombre cc-by-4.0-and-cc0-1.0; el uso comercial de las voces Siwis y LibriTTS-R exige atribucion a sus respectivos autores (University of Edinburgh y LibriTTS-R), mientras que Thorsten es CC0 1.0.
- La etiqueta MIT del repositorio de origen no sustituye las licencias individuales de cada voz, segun advierte la propia model card.
- No se documentan idiomas adicionales ni voces mas alla de las tres incluidas.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica a TTS) ni limitaciones de calidad de sintesis.
- Al ser un paquete de 0,2 GB con verificacion SHA-256, cualquier modificacion de los archivos invalidaria la comprobacion de integridad en la instalacion.
- No se dispone de informacion sobre mantenimiento futuro ni sobre compatibilidad con versiones concretas del motor Piper.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/optima-tools-ch/voice-low
- Repositorio de origen de las voces: https://huggingface.co/rhasspy/piper-voices
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
