# Phoonnx/vits-hf_community_paolapersico1_Piper-TTS-Italian

## Resumen
El modelo `Phoonnx/vits-hf_community_paolapersico1_Piper-TTS-Italian` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por el proyecto Phoonnx para su ejecucion en ONNX. La voz original, denominada `paola`, fue entrenada por paolapersico1 a partir del repositorio Piper-TTS-Italian, y este repositorio la redistribuye en un formato listo para consumir desde la libreria phoonnx. El modelo esta orientado exclusivamente al idioma italiano (`it-IT`) y toma como entrada texto convertido a fonemas mediante espeak-ng en alfabeto IPA.

La relevancia de este modelo radica en su integracion con el ecosistema OVOS (Open Voice OS), un stack de asistentes de voz de codigo abierto, y en su licencia CC0-1.0, que permite uso comercial sin restricciones. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato ONNX, lo que facilita su despliegue en entornos con recursos limitados, incluidos dispositivos de borde y navegadores mediante phoonnx.js.

Es importante senalar que la propia model card indica que este repositorio ha sido reemplazado por una version posterior (`Phoonnx/vits-it_it-paola-espeak-v2`), reentrenada sobre los modelos base de Piper 1.5. Por tanto, se trata de una version legacy que se mantiene por compatibilidad, pero que no representa la ultima iteracion de la voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | italiano (`it-IT`) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. El modelo genera audio crudo a partir de fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. En este caso, la entrada no es texto crudo sino fonemas espeak-ng en alfabeto IPA, lo que exige un front-end de fonemizacion antes de la sintesis.

La voz `paola` fue entrenada originalmente por paolapersico1 sobre el repositorio Piper-TTS-Italian, en la variante `medium`. La model card no detalla el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicional. El empaquetado para phoonnx convierte los pesos a ONNX para su ejecucion en Python (via `phoonnx`) y en el navegador (via `phoonnx.js`). La model card advierte que la version posterior fue reentrenada sobre Piper 1.5, lo que sugiere que este repositorio conserva los pesos de la iteracion anterior.

## Capacidades
- Sintesis de voz a partir de texto en italiano (`it-IT`), con salida en formato WAV.
- Conversion texto a fonemas mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Integracion con el stack OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python mediante `TTSModelManager` y en navegador mediante phoonnx.js.
- Normalizacion de texto y conversion de script mediante la libreria scriptconv.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al italiano.

## Casos de uso
- Asistentes de voz en OVOS: el modelo se integra como plugin TTS en `mycroft.conf` y permite dotar de voz italiana a un asistente domestico de codigo abierto sin coste de licencia.
- Lectura de contenido en italiano: conversion de articulos, noticias o documentacion a audio para aplicaciones de accesibilidad o podcasts automatizados.
- Sistemas de anuncios en comercios o transporte: generacion de mensajes hablados en italiano con latencia baja gracias a la inferencia ONNX.
- Prototipado de interfaces conversacionales: su tamano reducido (0,1 GB) permite iterar rapidamente en entornos de desarrollo sin GPU dedicada.
- Aplicaciones web con sintesis en cliente: mediante phoonnx.js el modelo puede ejecutarse en el navegador, evitando enviar texto a un servidor y reduciendo costes de infraestructura.
- Educacion de idiomas: generacion de pronunciacion italiana a partir de texto para herramientas de aprendizaje, aunque con la advertencia de que espyak puede producir fonemas distintos a espeak-ng.
- Integracion en pipelines de CI/CD para pruebas de regresion de audio: al ser un modelo pequeno y determinista, sirve para validar cambios en front-ends de texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) se espera que la inferencia quepa en CPU y en GPU de gama baja, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponible; al ser un modelo VITS pequeno en ONNX, cualquier GPU consumer (por ejemplo, GTX 1650 o superior) deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: `phoonnx` (Python), `phoonnx.js` (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| Este modelo (vits-hf_community_paolapersico1) | VITS | Italiano | CC0-1.0 | ONNX | no aplica |
| Phoonnx/vits-it_it-paola-espeak-v2 | VITS | Italiano | no disponible | ONNX | no aplica |
| Piper-TTS-Italian (upstream paolapersico1) | VITS | Italiano | CC0-1.0 | no disponible | no aplica |

La comparativa se limita a las variantes del mismo linaje, ya que la informacion proporcionada no incluye otros modelos TTS italianos con datos verificables. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias
- Repositorio reemplazado: la model card indica que la version vigente es `Phoonnx/vits-it_it-paola-espeak-v2`; este repositorio se conserva por compatibilidad.
- Dependencia de espeak-ng: sin espeak-ng instalado, phoonnx recurre a espyak, cuyos fonemas pueden diferir y producir palabras mal pronunciadas.
- Idioma unico: solo soporta italiano (`it-IT`); no hay soporte multilingue.
- Entrada fonetica: el modelo espera fonemas IPA, no texto crudo; el front-end de scriptconv es obligatorio para un uso correcto.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos de genero, acento o dialecto en la voz entrenada.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar prosodia incorrecta o artefactos en textos fuera de dominio, aunque no se documentan tasas.
- Licencia CC0-1.0: permite uso comercial sin restricciones, pero el autor no garantiza la calidad de la voz para produccion.
- Sin benchmarks: no hay metricas objetivas (MOS, WER) publicadas que permitan evaluar la calidad frente a alternativas.
- Fecha de creacion futura (2026) en los metadatos de Hugging Face: conviene verificar la vigencia del repositorio antes de adoptarlo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_paolapersico1_Piper-TTS-Italian
- Version sucesora: https://huggingface.co/Phoonnx/vits-it_it-paola-espeak-v2
- Upstream (Piper-TTS-Italian): https://huggingface.co/paolapersico1/Piper-TTS-Italian/tree/main/paola/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
