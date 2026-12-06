# Phoonnx/vits-hf_community_AsmoKoskinen_Piper_Finnish_Model

## Resumen

El modelo `vits-hf_community_AsmoKoskinen_Piper_Finnish_Model` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por AsmoKoskinen y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en finlandes (`fi-FI`) en audio inteligible, partiendo de fonemas generados por espeak-ng en alfabeto IPA. Su relevancia radica en que ofrece una voz finlandesa ligera (0,1 GB de repositorio) ejecutable localmente en formato ONNX, lo que facilita su integracion en asistentes de voz y sistemas embebidos sin depender de servicios en la nube.

El empaquetado para phoonnx anade una capa de utilidades practicas: gestion de voces, normalizacion de texto mediante la libreria scriptconv y compatibilidad con el ecosistema OVOS (Open Voice OS) a traves del plugin `ovos-tts-plugin-phoonnx`. El modelo upstream procede de `AsmoKoskinen/Piper_Finnish_Model`, un proyecto de la comunidad Piper orientado a sintesis de voz de calidad aceptable con recursos computacionales minimos.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento en la model card proporcionada. La ficha se completa con los datos disponibles y se indica explicitamente cuando un dato no esta accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repositorio ocupa 0,1 GB) |
| Idiomas soportados | finlandes (`fi-FI`) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. El modelo genera directamente la forma de onda a partir de fonemas, sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. En este caso, la entrada de texto se convierte a fonemas mediante espeak-ng en alfabeto IPA antes de alimentar el modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo upstream (`AsmoKoskinen/Piper_Finnish_Model`) pertenece a la comunidad Piper, que entrena voces con datasets de dominio publico o grabaciones propias, pero la model card no detalla estos aspectos. La innovacion principal del empaquetado es la integracion con phoonnx y scriptconv, que normaliza el texto y gestiona la fonemizacion de forma automatica.

## Capacidades

- Sintesis de voz en finlandes (`fi-FI`) a partir de texto plano.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Fonemizacion automatica mediante espeak-ng (o espyak como alternativa embebida).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en formato ONNX, sin dependencia de API externa.
- Compatibilidad con phoonnx.js para ejecucion en navegador con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision (es un modelo puramente TTS).
- Capacidad multilingue limitada al finlandes.

## Casos de uso

- Asistentes de voz locales en finlandes: el modelo se integra en OVOS mediante el plugin de phoonnx y permite construir un asistente que responda en finlandes sin enviar audio a la nube, gracias a su formato ONNX y su tamano reducido.
- Lectura de notificaciones y alertas en sistemas embebidos: con 0,1 GB de repositorio, el modelo cabe en dispositivos con recursos limitados (Raspberry Pi, routers, altavoces inteligentes) y puede sintetizar mensajes cortos en tiempo real.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en finlandes para lectores de pantalla y aplicaciones de lectura de documentos, ejecutandose localmente para preservar la privacidad.
- Generacion de audiolibros o contenido narrado: el modelo puede sintetizar parrafos largos de texto finlandes, aunque la calidad y la prosodia dependen de la fonemizacion de espeak-ng.
- Pruebas de integracion en pipelines de CI/CD: el empaquetado permite cargar la voz con `TTSModelManager` y verificar la sintesis en tests automatizados sin depender de servicios externos.
- Prototipado de interfaces de voz en navegador: mediante phoonnx.js, el modelo puede ejecutarse en el navegador con entrada espeak o unicode, lo que facilita demos interactivas y pruebas de concepto sin backend.
- Investigacion en sintesis de voz: el modelo sirve como referencia para comparar la calidad de VITS frente a otras arquitecturas TTS en finlandes, aunque la licencia no comercial limita su uso en productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que la huella de memoria es muy reducida (del orden de cientos de MB incluyendo el runtime ONNX).
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| vits-hf_community_AsmoKoskinen_Piper_Finnish_Model | VITS | finlandes | ONNX | CC-BY-NC-4.0 | 0,1 GB |
| AsmoKoskinen/Piper_Finnish_Model (upstream) | VITS | finlandes | Piper | no disponible en la informacion | no disponible |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | ONNX | variable | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion explicita del autor.
- Idioma limitado al finlandes; no soporta otros idiomas.
- La fonemizacion depende de espeak-ng; si se usa espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Riesgo de prosodia incorrecta en textos con abreviaturas, numeros o simbolos no normalizados correctamente por scriptconv.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la calidad de la voz en distintos registros (formal, coloquial, emocional).
- Alucinacion en TTS se manifiesta como pronunciacion erronea o artefactos de audio; no hay datos publicados sobre su frecuencia.
- No apto para clonacion de voz ni para sintesis expresiva; es un modelo TTS estandar.
- La model card no documenta el proceso de entrenamiento ni las metricas de calidad, lo que dificulta evaluar su robustez en produccion.

## Enlaces

- [Hugging Face: Phoonnx/vits-hf_community_AsmoKoskinen_Piper_Finnish_Model](https://huggingface.co/Phoonnx/vits-hf_community_AsmoKoskinen_Piper_Finnish_Model)
- [Modelo upstream: AsmoKoskinen/Piper_Finnish_Model](https://huggingface.co/AsmoKoskinen/Piper_Finnish_Model)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo de phoonnx.js](https://tigregotico.pt/demo)
- [Coleccion VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
