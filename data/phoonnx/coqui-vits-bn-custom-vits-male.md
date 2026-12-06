# Phoonnx/coqui-vits-bn-custom-vits-male

## Resumen

coqui-vits-bn-custom-vits-male es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente entrenado por Coqui para el idioma bengali (codigo `bn`). El modelo ha sido empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx, una implementacion de inferencia TTS orientada a Python y al ecosistema OVOS (Open Voice OS). Se distribuye bajo licencia Apache 2.0.

El modelo resuelve la generacion de audio hablado en bengali a partir de texto plano, empleando una entrada basada en grafemas (caracteres) en lugar de fonemas. Esto simplifica el pipeline de inferencia, ya que no requiere un fonemizador especifico del idioma: el texto se normaliza mediante la libreria scriptconv y se convierte directamente en la secuencia de caracteres que consume el modelo.

Es relevante por su caracter practico: ofrece una voz masculina en bengali lista para desplegar en entornos de asistencia por voz, con un repositorio ligero (0,1 GB) y un formato ONNX que facilita la ejecucion en CPU sin depender del stack original de Coqui TTS. El numero de descargas (111) y la ausencia de likes indican un uso incipiente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | bengali (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo entrenado con perdidas GAN, junto con una perdida de reconstruccion espectrograma y una alineacion monotona por busqueda (MAS). El resultado es un modelo que genera formas de onda directamente desde la secuencia de texto, sin necesidad de un vocoder externo en cascada.

En este caso concreto, el modelo es una voz masculina entrenada por Coqui sobre un corpus personalizado de bengali (la etiqueta `custom` en el nombre indica un dataset propio no publicado). La entrada de texto es a nivel de grafemas: phoonnx entrega el texto normalizado a traves de scriptconv con `GraphemePhonemizer`, de modo que el modelo consume caracteres del alfabeto bengali. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning adicionales. El empaquetado en ONNX lo realiza Phoonnx; el modelo original se distribuye desde el release v0.13.3 de Coqui TTS.

## Capacidades

- Sintesis de voz en bengali a partir de texto plano, con salida en formato WAV.
- Voz masculina unica (el modelo no incluye seleccion de hablante ni clonacion).
- Entrada basada en grafemas, sin necesidad de diccionario fonetico ni fonemizador especifico.
- Normalizacion de texto delegada a scriptconv antes de la inferencia.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU gracias al formato ONNX (no requiere GPU).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en bengali: el modelo puede generar respuestas habladas en un asistente domestico basado en OVOS, configurando la voz `coqui/bn-custom-vits-male` en `mycroft.conf` y obteniendo audio sintetizado en tiempo de ejecucion.
- Lectura de notificaciones y alertas: integrado en un sistema de mensajeria o domotica, convierte avisos de texto en bengali en audio para usuarios con discapacidad visual o en contextos de manos libres.
- Audiolibros y contenido accesible: permite narrar articulos o documentos en bengali con una voz masculina consistente, procesando el texto por fragmentos y concatenando los WAV resultantes.
- Prototipado de interfaces conversacionales: al ser un modelo ligero (0,1 GB) y ONNX, sirve para validar rapidamente un pipeline TTS en bengali en entornos de desarrollo sin infraestructura GPU.
- Sistemas de megafonia o anuncios automatizados: genera locuciones pregrabadas en bengali para estaciones, comercios o transporte publico a partir de plantillas de texto.
- Investigacion en TTS de bajos recursos: al estar empaquetado y disponible en abierto, facilita la comparacion de arquitecturas VITS con otras aproximaciones en idiomas con pocos recursos como el bengali.
- Educacion y aprendizaje de idiomas: permite generar ejemplos de pronunciacion en bengali para materiales didacticos, aunque sin control fino de prosodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo VITS de tamano reducido (repositorio de 0,1 GB) y en formato ONNX, la inferencia esta pensada para ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; no se documenta un requisito de GPU. Cualquier GPU moderna podria acelerar la inferencia via ONNX Runtime, pero el autor no lo especifica.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| coqui-vits-bn-custom-vits-male | VITS (ONNX) | bengali | no disponible | no aplica | Apache 2.0 | Hugging Face (Phoonnx) |
| Coqui TTS VITS multilingue (upstream) | VITS | varios | no disponible | no aplica | Apache 2.0 (segun Coqui) | GitHub Coqui TTS |
| Otras voces VITS empaquetadas por Phoonnx | VITS (ONNX) | varios | no disponible | no aplica | Apache 2.0 | Coleccion VITS de Phoonnx en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo mono-hablante y mono-idioma: solo genera voz masculina en bengali; no admite otros idiomas ni seleccion de hablante.
- Entrada por grafemas: la calidad depende de la normalizacion de scriptconv; texto con numeros, abreviaturas o caracteres no bengalies puede producir pronunciaciones incorrectas.
- Sin datos de entrenamiento publicados: se desconoce el corpus, su tamano y su composicion, lo que impide evaluar sesgos o cobertura dialectal.
- Riesgo de artefactos acusticos: como en cualquier modelo VITS entrenado con dataset personalizado y no documentado, pueden aparecer ruidos, entonaciones anomalas o inestabilidad en frases largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS, WER) que respalde su uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor del empaquetado no ofrece garantias sobre los derechos del corpus original de Coqui; conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Ecosistema limitado: la libreria phoonnx se instala con `pip install --pre phoonnx` (version preliminar), lo que implica posible inestabilidad de API.
- Sin soporte documentado para aceleracion GPU ni cuantizacion: el rendimiento en produccion de alta concurrencia no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-bn-custom-vits-male
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo original Coqui TTS (release v0.13.3): https://github.com/coqui-ai/TTS/releases/download/v0.13.3_models/tts_models--bn--custom--vits_male.zip
