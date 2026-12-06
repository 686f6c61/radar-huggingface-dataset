# Sammykwena/whisper_tflite_models

## Resumen

Whisper TFLite models es un repositorio de espejo (mirror) que redistribuye conversiones a TensorFlow Lite y ONNX de los modelos de reconocimiento automatico del habla (ASR) de OpenAI Whisper. Lo mantiene el usuario Sammykwena para alimentar la aplicacion WhisperGhost, y su contenido original procede del repositorio DocWolle/whisper_tflite_models, con conversiones basadas en el trabajo de nyadla-sys. No se trata de un modelo entrenado desde cero, sino de artefactos de despliegue optimizados para inferencia en entornos con recursos limitados.

La relevancia de este repositorio es practica: Whisper original se distribuye en formato PyTorch (safetensors/bin), lo que complica su ejecucion en dispositivos moviles, navegadores o hardware sin aceleracion GPU. Las variantes TFLite permiten ejecutar transcripcion de audio en Android, iOS o microcontroladores con delegados de hardware, mientras que las variantes ONNX habilitan despliegue con ONNX Runtime en servidores y equipos de escritorio. El repositorio ocupa aproximadamente 0,5 GB, lo que sugiere que contiene varias tallas del modelo (tiny, base, small o similares) en formato cuantizado.

La informacion publicada es muy escasa: la model card es un simple aviso de espejo que remite a un README_upstream.md no incluido en la informacion disponible. No se detallan arquitectura, parametros, contexto ni idiomas de forma explicita, por lo que muchos campos de esta ficha deben marcarse como no disponibles. Se asume la arquitectura transformer encoder-decoder propia de Whisper, pero no hay confirmacion documental en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de OpenAI Whisper; no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 segundos, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el repositorio contiene artefactos TFLite y ONNX; el nivel exacto de cuantizacion no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | TFLite y ONNX |

## Arquitectura y entrenamiento

El repositorio no documenta un proceso de entrenamiento propio. Los pesos derivan de OpenAI Whisper, un modelo ASR de arquitectura transformer encoder-decoder entrenado por OpenAI sobre audio y texto emparejados a gran escala, con capacidad multilingue y de traduccion de voz. La model card indica explicitamente que los modelos estan basados en OpenAI Whisper bajo licencia MIT y que la conversion a TFLite se apoya en el trabajo de nyadla-sys.

La innovacion tecnica de este repositorio no reside en el entrenamiento, sino en el proceso de conversion y empaquetado: transformar los pesos PyTorch de Whisper a TensorFlow Lite (para inferencia en movil y edge) y a ONNX (para inferencia portable con ONNX Runtime). No se proporcionan detalles sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo etapas de RLHF o ajuste fino. Tampoco se especifica que tallas de Whisper estan incluidas ni si se aplicaron técnicas de destilacion o pruning durante la conversion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun el pipeline declarado `automatic-speech-recognition`.
- Ejecucion en dispositivos con recursos limitados gracias a los formatos TFLite y ONNX.
- Despliegue en aplicaciones moviles mediante TensorFlow Lite (Android, iOS) y en entornos de escritorio o servidor mediante ONNX Runtime.
- Integracion en la aplicacion WhisperGhost, segun indica la model card.
- Capacidades multilingues, traduccion de voz y deteccion de idioma: no confirmadas en la informacion disponible, aunque son propias de la familia Whisper.
- Soporte de tool calling, function calling, agentes o modos de razonamiento: no aplica (modelo ASR).

## Casos de uso

- Transcripcion de audio en aplicaciones moviles: los artefactos TFLite permiten ejecutar Whisper en Android o iOS sin conexion a un servidor, usando delegados de GPU o NNAPI para acelerar la inferencia.
- Subtitulado automatico en tiempo casi real: integrado en pipelines de video, el modelo ONNX puede generar transcripciones por segmentos de audio y alimentar un generador de subtitulos.
- Asistentes de voz embebidos: en dispositivos IoT o edge con poca memoria, la variante TFLite cuantizada reduce el consumo de RAM y permite reconocimiento de comandos o dictado local.
- Aplicaciones de accesibilidad: conversion de voz a texto en herramientas para personas con discapacidad auditiva, ejecutandose localmente para preservar la privacidad del audio.
- Procesamiento por lotes en servidor sin GPU: ONNX Runtime en CPU permite transcribir grandes volumenes de grabaciones (reuniones, llamadas) en infraestructura sin aceleradores dedicados.
- Prototipado rapido en navegador o escritorio: la variante ONNX se puede cargar con onnxruntime-web u onnxruntime para validar flujos de ASR antes de invertir en infraestructura GPU.
- Integracion en la app WhisperGhost: caso de uso explicito del repositorio, que actua como fuente de modelos para esa aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de artefactos TFLite y ONNX, el consumo depende de la talla de Whisper incluida y del nivel de cuantizacion, datos no especificados.
- GPU recomendadas: no disponible. Las variantes TFLite estan pensadas para aceleracion movil (GPU integrada, NNAPI, Core ML) y las ONNX para CPU o GPU via ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada. El formato TFLite y el tamano del repositorio (0,5 GB) sugieren que al menos parte de los modelos cabe en dispositivos de gama media, pero no hay datos verificables.
- Opciones de despliegue: TensorFlow Lite (interprete TFLite, delegados GPU/NNAPI), ONNX Runtime (CPU, CUDA, DirectML), y potencialmente LiteRT. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos ASR de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper TFLite models (este repo) | no disponible | no disponible | TFLite, ONNX | MIT | Hugging Face (espejo) |
| OpenAI Whisper (original) | 39M a 1550M segun talla | ventanas de 30 s de audio | PyTorch (safetensors/bin) | MIT | GitHub de OpenAI, Hugging Face |
| faster-whisper | mismos pesos que Whisper | ventanas de 30 s de audio | CTranslate2 | MIT | GitHub, Hugging Face |
| whisper.cpp | mismos pesos que Whisper | ventanas de 30 s de audio | GGML/GGUF | MIT | GitHub |

La comparativa se limita a la familia Whisper porque la informacion disponible no identifica otras alternativas ASR empaquetadas en TFLite. Los datos de parametros y contexto de las alternativas son los publicos de la familia Whisper; los de este repositorio no se detallan en su model card.

## Limitaciones y advertencias

- La model card es un aviso de espejo; no documenta tallas, cuantizacion, idiomas ni metricas, lo que dificulta evaluar su idoneidad en produccion.
- Al ser un espejo de DocWolle/whisper_tflite_models, la trazabilidad y el mantenimiento dependen de terceros; el repositorio original puede cambiar sin que este se actualice.
- Riesgo de alucinacion inherente a Whisper en audio con ruido, silencios largos o habla no vista durante el entrenamiento; no hay documentacion especifica sobre mitigaciones en estas conversiones.
- Sesgos de genero, acento y dialecto heredados del entrenamiento original de Whisper; no se detallan evaluaciones de equidad.
- Idiomas soportados no confirmados: no se puede garantizar cobertura multilingue sin consultar el README_upstream.md, no incluido en la informacion disponible.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones de los pesos originales de OpenAI Whisper y de las herramientas de conversion (nyadla-sys) antes de redistribuir.
- Las conversiones TFLite pueden degradar la precision respecto al modelo original, especialmente si se aplico cuantizacion post-entrenamiento; no se documenta el impacto.
- No apto para tareas de generacion de texto, razonamiento o agentes; es exclusivamente un modelo ASR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sammykwena/whisper_tflite_models
- Repositorio upstream citado: https://huggingface.co/DocWolle/whisper_tflite_models (referencia textual de la model card; no verificado en la busqueda)
- OpenAI Whisper (modelo base): https://github.com/openai/whisper
- Conversiones TFLite de nyadla-sys: no disponible (no se proporciona URL en la informacion)
- Aplicacion WhisperGhost: no disponible (no se proporciona URL en la informacion)
