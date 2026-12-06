# Phoonnx/vits-en_us-kristin

## Resumen

vits-en_us-kristin es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de agentvibes/piper-custom-voices, con autoría de agentvibe, y ha sido adaptado para funcionar con el ecosistema phoonnx, que incluye integracion con Python y con el asistente OVOS. Su proposito es convertir texto en ingles estadounidense en audio inteligible de forma ligera y ejecutable en local.

El modelo trabaja exclusivamente con fonemas espeak en alfabeto IPA como entrada de texto, lo que implica que el front-end debe fonemizar el texto antes de la sintesis. Esta orientado a voces personalizadas de la comunidad Piper y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

Con un tamano de repositorio de aproximadamente 0,1 GB y formato ONNX, es un modelo compacto pensado para despliegues de baja latencia en CPU o GPU modesta, mas que para sintesis de alta fidelidad. Su relevancia actual radica en la demanda de TTS local, privado y sin dependencias de servicios en la nube para asistentes de voz y aplicaciones embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en (en-US) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis neuronal end-to-end que combina un encoder de texto, un predictor de duracion, un flujo normalizador y un decoder generativo basado en GAN, con un discriminador multi-periodo durante el entrenamiento. El modelo recibe fonemas IPA generados por espeak-ng y produce directamente la forma de onda de audio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El modelo es una voz personalizada de la coleccion piper-custom-voices de agentvibes, empaquetada para phoonnx; el autor original es agentvibe. La innovacion practica principal es el empaquetado ONNX para inferencia local y su integracion con el front-end scriptconv, que normaliza el texto y lo convierte a fonemas espeak antes de la sintesis.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Entrada basada en fonemas espeak en alfabeto IPA; requiere fonemizacion previa.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS y permite sintetizar respuestas del asistente sin enviar texto a la nube, preservando la privacidad del usuario.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: su tamano reducido (0,1 GB) y formato ONNX permiten cargarlo en segundo plano y sintetizar mensajes cortos con baja latencia.
- Audiolibros y lectura de articulos en ingles: se puede usar para convertir texto largo en audio por fragmentos, gestionando la fonemizacion con espeak-ng y concatenando los WAV resultantes.
- Accesibilidad web: integrado mediante phoonnx.js en el navegador, permite ofrecer lectura en voz alta de contenido sin depender de APIs externas de TTS.
- Prototipado de interfaces conversacionales: sirve para validar flujos de voz en ingles antes de invertir en voces comerciales de mayor calidad.
- Sistemas embebidos y Raspberry Pi: al ser un modelo VITS compacto en ONNX, puede ejecutarse en hardware de bajos recursos para avisos de domotica o dispositivos IoT.
- Generacion de contenido multimedia: sintesis de narraciones para videos o demos en ingles con una voz personalizada de la comunidad Piper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,1 GB), es probable que quepa en menos de 1 GB de memoria, aunque no se confirma.
- GPU recomendadas: no se especifican; al ser un modelo ONNX compacto, puede ejecutarse en CPU y en GPU de gama baja.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido, aunque no hay confirmacion oficial.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-en_us-kristin (Phoonnx) | VITS | en-US | ONNX | apache-2.0 | Hugging Face |
| Otras voces de piper-custom-voices (agentvibes) | VITS | en-US y otras | ONNX/Piper | segun cada voz | Hugging Face |
| Modelos VITS de la coleccion Phoonnx | VITS | varios | ONNX | segun cada modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es adecuado para otros idiomas.
- Requiere espeak-ng instalado para la fonemizacion; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Es una voz personalizada de la comunidad, sin benchmarks publicados que garanticen su calidad frente a voces comerciales.
- Riesgo de prosodia limitada y artefactos en frases largas o con puntuacion compleja, propio de modelos VITS compactos.
- No se documentan sesgos especificos, pero al entrenarse con datos de una voz concreta puede reflejar caracteristicas del hablante original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de la voz.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-kristin
- Modelo upstream: https://huggingface.co/agentvibes/piper-custom-voices
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
