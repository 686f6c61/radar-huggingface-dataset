# Phoonnx/vits-it_it-riccardo_fasol-low

## Resumen

vits-it_it-riccardo_fasol-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado en formato ONNX por Phoonnx para su libreria de TTS. El modelo genera voz sintetica en italiano (it-IT) a partir de texto, utilizando fonemas gruut en alfabeto IPA como entrada intermedia. Su variante "low" indica una configuracion de calidad reducida, pensada para entornos con recursos limitados.

El modelo resuelve el problema de la sintesis de voz offline y ligera: al estar empaquetado en ONNX y tener un tamano de repositorio de aproximadamente 0,1 GB, puede ejecutarse en dispositivos de gama baja o en entornos embebidos sin necesidad de GPU dedicada. Es relevante para desarrolladores que necesitan un motor TTS local en italiano dentro del ecosistema OVOS (Open Voice OS) o en aplicaciones Python que requieran privacidad y baja latencia sin depender de servicios en la nube.

La integracion con phoonnx y scriptconv permite normalizar el texto y convertirlo a fonemas antes de la sintesis, lo que mejora la pronunciacion en italiano. El modelo se distribuye bajo licencia CC-BY-SA-4.0, lo que impone condiciones de atribucion y compartir igual para usos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; la variante "low" sugiere menor precision o menor tamano) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. La variante "low" de Mimic3 corresponde a una configuracion de menor capacidad o calidad reducida, adecuada para dispositivos con restricciones de memoria y computo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo fue entrenado originalmente por Mycroft AI y distribuido en el repositorio mimic3-voices; Phoonnx lo ha convertido a ONNX y lo ha empaquetado para su libreria. La entrada de texto se procesa mediante scriptconv, que normaliza el texto y lo convierte a fonemas gruut en alfabeto IPA antes de la sintesis.

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto escrito.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Conversion de texto a fonemas IPA mediante gruut (a traves de scriptconv).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion offline y local, sin dependencia de servicios en la nube.
- Modelo ligero (~0,1 GB) apto para entornos con recursos limitados.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidad multilingue limitada al italiano.

## Casos de uso

- Asistentes de voz locales en italiano: el modelo puede integrarse en OVOS como motor TTS para responder a comandos de voz sin conexion, gracias a su formato ONNX ligero y su integracion nativa con el plugin de phoonnx.
- Lectura de notificaciones y alertas: en aplicaciones de escritorio o moviles que necesiten leer en voz alta mensajes en italiano, el modelo ofrece sintesis local con baja latencia y sin enviar texto a servidores externos.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en italiano dentro de lectores de pantalla o aplicaciones de asistencia, aprovechando que el modelo es pequeno y puede ejecutarse en hardware modesto.
- Sistemas embebidos y dispositivos IoT: al ocupar ~0,1 GB y ejecutarse en ONNX, puede desplegarse en Raspberry Pi u otros dispositivos de gama baja para anuncios hablados en italiano.
- Prototipado rapido de aplicaciones TTS: desarrolladores que necesiten validar un pipeline de sintesis en italiano pueden usar el modelo con pocas lineas de Python mediante `TTSModelManager` de phoonnx.
- Generacion de audiolibros o contenido educativo en italiano: el modelo puede sintetizar frases largas de forma secuencial, aunque su calidad "low" lo hace mas adecuado para prototipos que para produccion final.
- Automatizacion de respuestas telefonicas o IVR en italiano: integrado en un sistema de atencion telefonica, puede generar respuestas habladas para menus y confirmaciones, con la ventaja de ejecutarse localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es probable que pueda ejecutarse en CPU sin GPU dedicada, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; por el tamano del modelo, no requiere GPU de gama alta.
- Cabe en GPU consumer: probablemente si, dado el tamano reducido, aunque no se especifica en la informacion disponible.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-it_it-riccardo_fasol-low | VITS | it-IT | ~0,1 GB | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otros modelos VITS de Mimic3 (p. ej., variantes high) | VITS | varios | no disponible | CC-BY-SA-4.0 | ONNX | Hugging Face (coleccion VITS de Phoonnx) |
| Modelos TTS comerciales en la nube (p. ej., Google TTS, Amazon Polly) | no disponible | multilingue | no aplica | propietaria | API | servicios en la nube |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Calidad de voz reducida: la variante "low" esta pensada para entornos con recursos limitados, por lo que la naturalidad y fidelidad de la voz seran inferiores a las de variantes de mayor calidad.
- Solo italiano: el modelo no soporta otros idiomas; el texto de entrada debe estar en it-IT.
- Dependencia de fonemas gruut: la entrada debe convertirse a fonemas IPA mediante scriptconv y gruut, lo que anade una dependencia adicional en el pipeline.
- Riesgo de pronunciacion incorrecta en palabras extranjeras, siglas o nombres propios no cubiertos por el fonemizador.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y que las obras derivadas se compartan bajo la misma licencia; es importante revisar las condiciones para productos propietarios.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier expectativa en ese sentido es incorrecta.
- No se dispone de informacion sobre sesgos en la voz generada (genero, acento, edad) ni sobre la composicion del dataset de entrenamiento.
- El modelo fue creado en 2026 segun los metadatos, pero no se dispone de informacion sobre su mantenimiento o actualizaciones futuras.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-riccardo_fasol-low
- Repositorio upstream (MycroftAI/mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/it_IT/riccardo-fasol_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
