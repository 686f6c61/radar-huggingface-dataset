# Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components

## Resumen

SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components es una exportación de componentes de pesos del modelo de reconocimiento automático del habla FunAudioLLM/SenseVoiceSmall, preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo ni un checkpoint completo listo para usar: el repositorio distribuye únicamente proyecciones alternativas del encoder y de la cabeza de clasificación (CTC head), cuantizadas en perfiles BFP4, BFP8 y BF16, pensadas para integrarse dentro de una arquitectura de referencia que aporta el resto del grafo.

El modelo base, SenseVoiceSmall, desarrollado por FunAudioLLM (Alibaba Group), es un modelo de reconocimiento de voz de pequeño tamaño con arquitectura SAN-M (Self-Attention with Memory) que resuelve transcripción de audio, detección de eventos acústicos y reconocimiento emocional. Esta variante mantiene el pipeline `automatic-speech-recognition`, pero su público objetivo es muy concreto: desarrolladores que quieren desplegar el modelo sobre NPU de Tenstorrent y necesitan pesos pre-empaquetados en formatos numéricos de bloque (block floating point) que el hardware Tensix aprovecha de forma nativa.

Su relevancia ahora es de nicho pero estratégica: la disponibilidad de componentes cuantizados en BFP4/BFP8 para hardware no-GPU facilita experimentar con inferencia de ASR sobre aceleradores abiertos, un espacio donde el soporte de pesos en formatos propietarios o de bloque es todavía escaso. El repo ocupa 1,9 GB e incluye dos carpetas de exportación (`encoder-bfp4-bfp8-bf16/` y `encoder-bfp8/`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAN-M (encoder de auto-atención con memoria) sobre base SenseVoiceSmall; exportación de componentes para Tenstorrent Tensix |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4, BFP8 y BF16 (block floating point y bfloat16) |
| Idiomas soportados | ko (según metadatos); el modelo base soporta zh, en, ja, ko y yue |
| Licencia | FunASR Model Open Source License Agreement v1.1 (el loader de Xylolabs usa Apache 2.0) |
| Formato de pesos | safetensors (componentes BFP4/BFP8/BF16 en carpetas separadas) |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall emplea una arquitectura SAN-M: un encoder transformer con mecanismos de memoria (self-attention with memory) orientado a tareas de audio de baja latencia. Sobre ese encoder se sitúa una cabeza de reconocimiento tipo CTC, que en esta exportación se distribuye como operando BFP8 (y alternativa BF16) junto con 280 proyecciones del encoder en BFP4 y 281 proyecciones/operandos en BFP8. La carpeta `encoder-bfp8/` contiene 70 capas SAN-M y la cabeza CTC en BFP8/BF16.

No se han publicado en esta ficha datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF/DPO, porque el repositorio no los incluye y la model card se centra exclusivamente en el empaquetado de componentes. La innovación técnica destacable de esta release es el uso de aritmética de punto flotante de bloque (block floating point) de 4 y 8 bits, orientada a la precisión configurable de las unidades Tensix. El README indica que `bf8_projections` y `bf16_projections` corresponden a 281 alternativas de proyección y cabeza, y que para conservar el perfil BFP4 guardado debe usarse la cabeza CTC en BFP8 incluida.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto mediante encoder SAN-M y cabeza CTC.
- Detección de eventos acústicos y reconocimiento emocional, heredados del modelo base FunAudioLLM/SenseVoiceSmall.
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante el runner de Xylolabs.
- Selección de precisión por capas: perfiles BFP4, BFP8 y BF16 combinables según el compromiso entre exactitud y uso de memoria.
- Soporte multilingüe limitado en metadatos a coreano (ko); el modelo original trabaja con zh, en, ja, ko y yue.
- No soporta tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo de ASR puro.

## Casos de uso

- Transcripción en el borde sobre NPU Tenstorrent: desplegar SenseVoiceSmall en un acelerador Wormhole o Blackhole para transcribir audio localmente, reduciendo la latencia frente a servicios en la nube y evitando enviar audio fuera del dispositivo.
- Integración en pipelines de audio en tiempo real: usar el perfil BFP4 del encoder junto con la cabeza CTC en BFP8 para alimentar transcripciones de baja latencia en aplicaciones de subtitulado o dictado.
- Reconocimiento de eventos acústicos en automatización del hogar: aprovechar la capacidad de detección de eventos y emociones del modelo base para clasificar sonidos y estados de ánimo en flujos de automatización.
- Evaluación comparativa de cuantización BFP: los perfiles BFP4, BFP8 y BF16 permiten medir la degradación de WER por nivel de precisión dentro de un mismo pipeline de referencia.
- Investigación en aceleradores abiertos: usar los componentes como caso de estudio de despliegue de ASR sobre ISA Tensix, con el runner público `XylolabsInc/tensix-runner`.
- Prototipado de dictado en coreano y otros idiomas del base model: integrando el encoder exportado con una arquitectura de referencia que aporte preprocesado, token decoding y la cabeza CTC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta WER, MMLU, ni comparativas cuantitativas con el modelo base cuantizado en otros formatos.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repo de componentes ocupa 1,9 GB y la carpeta `encoder-bfp4-bfp8-bf16/` pesa 1,37 GB, lo que da una cota inferior del tamaño en disco; la huella en memoria de inferencia depende de la arquitectura de referencia y del reparto de capas.
- GPU recomendadas: no aplica directamente; este release está destinado a NPUs Tenstorrent Tensix (Wormhole y Blackhole). Sobre GPU convencional los componentes pueden cargarse en PyTorch, pero requieren integrar el grafo completo.
- Compatibilidad con GPU consumer: no disponible; el flujo oficial es el tensix-runner de Xylolabs sobre Tarjetas Tenstorrent.
- Opciones de despliegue: `XylolabsInc/tensix-runner` con la guía de Model Zoo (`modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/`); carga mediante `safetensors` y el script `load_components.py` incluido en cada carpeta.
- Latencia y throughput estimados: no disponible. La model card indica que la integración arquitectónica, los operandos compartidos, el preprocesado y la decodificación de tokens son responsabilidad del desarrollador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components | no disponible | no disponible | ko (metadatos) | FunASR License v1.1 | Hugging Face, componentes para Tensix |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | no disponible | zh, en, ja, ko, yue | FunASR License v1.1 | Hugging Face, checkpoint completo |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | no disponible | no disponible | zh, en, ja, ko, yue | FunASR License v1.1 | Hugging Face, exportación sherpa-onnx |

La diferencia clave frente a las otras dos entradas es el formato: el repo base y la exportación sherpa-onnx ofrecen pesos en su formato estándar (PyTorch / ONNX), mientras que esta variante solo aporta proyecciones y cabezeras en BFP4/BFP8/BF16 para hardware Tenstorrent, y no es autocontenida.

## Limitaciones y advertencias

- No es un modelo completo: el README advierte explícitamente que se requieren integración arquitectónica, operandos compartidos, preprocesado y decodificación de tokens, además de una arquitectura de referencia que no se incluye en el repositorio.
- Los metadatos declaran únicamente `ko` como idioma soportado, aunque el modelo base trabaja en cinco idiomas; no hay datos sobre el rendimiento multilingüe tras el empaquetado BFP.
- El perfil BFP4 introduce cuantización agresiva; el README pide usar la cabeza CTC en BFP8 para conservar el perfil guardado, pero no se publica el impacto medido en WER.
- Licencia: los pesos quedan bajo la FunASR Model Open Source License Agreement v1.1, con obligaciones de atribución de fuente y autor, retención del nombre del modelo y cláusulas de propósito de referencia y aprendizaje. El uso comercial queda sujeto a los términos del acuerdo; el loader de Xylolabs usa Apache 2.0, pero esa licencia no cubre los pesos.
- Advertencia de marcas: es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Riesgo de alucinación: no disponible (no se reporta evaluación de hallucinations del modelo base en esta información).
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportación sherpa-onnx citada: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/
- Repositorio de referencia de Xylolabs (bfp-gptq): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
