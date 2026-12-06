# Phoonnx/vits-sk_sk-cv

## Resumen

vits-sk_sk-cv es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en eslovaco (sk-SK) en audio, tomando como entrada los caracteres del texto (graphemes) sin necesidad de un fonemizador complejo. Es un modelo compacto: el repositorio completo ocupa aproximadamente 0,1 GB.

El modelo se distribuye como un artefacto listo para produccion dentro del ecosistema phoonnx, que lo ejecuta en Python y tambien como plugin de OVOS (ovos-tts-plugin-phoonnx). Esto lo hace directamente util para asistentes de voz autoalojados que necesiten sintesis en eslovaco sin depender de servicios en la nube.

Su relevancia actual es acotada pero concreta: cubre un idioma con poca representacion en el ecosistema TTS open source (eslovaco) y lo hace con una licencia permisiva BSD-3-Clause, lo que facilita su integracion en productos comerciales. No es un modelo de proposito general ni compite en la liga de los grandes sistemas TTS neuronales multilingues, sino que es una pieza de infraestructura para un idioma y un caso de uso especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres, sin ventana definida) |
| Tipos de cuantizacion | no disponible (exportacion a ONNX) |
| Idiomas soportados | eslovaco (sk-SK) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | graphemes (caracteres del texto) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Dataset de entrenamiento | Common Voice (segun la model card) |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura end-to-end que combina un codificador de texto, un predictor de duracion basado en alineamiento monotono, un decodificador generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. La particularidad de VITS es que genera audio de forma directa desde texto sin un modelo acustico separado ni un vocoder externo, lo que reduce la latencia y simplifica el despliegue.

En este caso, el modelo fue entrenado por Coqui sobre el corpus Common Voice en eslovaco y distribuido originalmente como parte de la release v0.8.0 de Coqui TTS. Phoonnx lo ha reempaquetado como ONNX para su propia libreria de inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en TTS estos terminos no aplican del mismo modo). El front-end de texto usa GraphemePhonemizer de scriptconv, es decir, trabaja directamente sobre caracteres en lugar de fonemas, lo que simplifica el pipeline pero puede limitar la naturalidad prosodica en palabras con grafia ambigua.

## Capacidades

- Sintesis de voz a partir de texto en eslovaco (sk-SK).
- Entrada basada en graphemes: no requiere transcripcion fonetica previa.
- Generacion de audio en formato WAV mediante la API de phoonnx (synthesize_wav).
- Integracion como plugin de OVOS para asistentes de voz (ovos-tts-plugin-phoonnx).
- Ejecucion sobre runtime ONNX, lo que permite despliegue en CPU y GPU sin dependencias de PyTorch.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modos de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz autoalojados en eslovaco: el modelo se integra como plugin de OVOS y permite que un asistente local responda en eslovaco sin enviar texto a servicios externos, lo que es adecuado para despliegues con requisitos de privacidad.
- Lectura de contenido en aplicaciones de accesibilidad: conversion de articulos, notificaciones o mensajes de interfaz a voz para usuarios con discapacidad visual en entornos eslovacos, aprovechando el reducido tamano del modelo (~0,1 GB) para ejecutarlo en dispositivos modestos.
- Sistemas de megafonia y anuncios automatizados: generacion de avisos pregrabados o dinamicos en estaciones, aeropuertos o comercios donde se necesite voz en eslovaco y baja latencia de sintesis.
- Prototipado rapido de interfaces conversacionales: al ejecutarse sobre ONNX y con una API Python sencilla, permite validar flujos de voz en eslovaco antes de invertir en modelos TTS mas grandes o servicios comerciales.
- Generacion de audiolibros o podcasts de bajo coste: sintesis por lotes de textos largos en eslovaco, dividiendo el texto en fragmentos y concatenando los WAV resultantes, con la ventaja de una licencia BSD-3-Clause que permite uso comercial.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de ejemplo en eslovaco para materiales didacticos o aplicaciones de vocabulario, aunque la calidad prosodica puede ser limitada por el front-end basado en graphemes.
- Integracion en pipelines de CI/CD para pruebas de voz: verificacion automatizada de que los cambios en una aplicacion de asistente producen audio valido en eslovaco, usando el modelo como dependencia ligera y determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, latencia) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (~0,1 GB) es plausible que quepa en menos de 1 GB de memoria, pero no hay dato oficial.
- GPU recomendadas: no disponible. Al ser un modelo ONNX pequeno, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser mas que suficiente, pero no se confirma en la documentacion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, aunque no hay confirmacion oficial.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-sk_sk-cv (este) | VITS | eslovaco (sk-SK) | BSD-3-Clause | ONNX | Hugging Face (Phoonnx) |
| Otros VITS de Coqui para eslavo | VITS | checo, polaco, etc. (segun release v0.8.0) | BSD-3-Clause | ONNX (via Phoonnx) | Coleccion VITS de Phoonnx |
| Modelos TTS multilingues grandes (p. ej. XTTS) | no disponible en la informacion | multilingue | no disponible | no disponible | no disponible |

La comparacion detallada con alternativas concretas no esta disponible en la informacion proporcionada. Lo unico verificable es que existen otros modelos VITS empaquetados por Phoonnx en su coleccion, con la misma licencia y formato, para distintos idiomas.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza eslovaco (sk-SK); no soporta otros idiomas.
- Front-end basado en graphemes: sin fonemizacion, la pronunciacion de palabras con grafia irregular o extranjerismos puede ser incorrecta, y la prosodia puede resultar menos natural que en sistemas con fonemizador.
- Calidad de voz no documentada: no hay metricas MOS ni evaluaciones subjetivas publicadas, por lo que la calidad real debe validarse en el caso de uso concreto.
- Dataset Common Voice: la calidad y cobertura del corpus de origen condicionan el modelo; Common Voice tiene una representacion limitada de estilos y acentos.
- Sin soporte de control prosodico avanzado: no se documentan parametros de emocion, velocidad o estilo.
- Licencia BSD-3-Clause: permisiva y apta para uso comercial, pero conviene verificar las condiciones del dataset Common Voice subyacente y los terminos de la release original de Coqui.
- Mantenimiento: el modelo fue creado en 2026 y actualizado poco despues; el nivel de soporte futuro de Phoonnx no esta garantizado en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de artefactos acusticos o pronunciaciones erroneas en entradas fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-sk_sk-cv
- Upstream original (Coqui TTS v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--sk--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
