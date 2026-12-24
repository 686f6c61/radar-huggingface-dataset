# Xylolabs/SenseVoiceSmall-Tensix-Precision-Components

## Resumen
Este repositorio contiene una exportacion cuantizada de los pesos de SenseVoiceSmall (FunAudioLLM, Alibaba Group) preparada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un paquete de componentes: proyecciones del encoder, la cabeza CTC y sus operandos asociados, reorganizados y cuantizados en formatos propietarios BFP4, BFP8 y BF16 por carpetas.

El proposito es facilitar el despliegue de reconocimiento automatico del habla (ASR) sobre hardware de Tenstorrent, un nicho creciente frente a las GPU tradicionales para inferencia de baja latencia y consumo reducido. SenseVoiceSmall es un modelo compacto orientado a ASR y deteccion de eventos de audio, con soporte multilingue en su publicacion original.

El repositorio es relevante ahora porque habilita ejecutar ASR open source en aceleradores alternativos, si bien exige integrar la arquitectura del modelo, operandos compartidos, preprocesado y decodificacion de tokens por separado. La tarjeta declara exclusivamente el idioma coreano (`ko`) y una licencia restrictiva heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SAN-M (Self-Attention with Memory) con cabeza CTC, segun exportacion sherpa-onnx de SenseVoiceSmall |
| Parametros totales | No disponible (no declarados en la tarjeta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4, BFP8, BF16 (formatos Tensix) |
| Idiomas soportados | Coreano (`ko`) segun la tarjeta; el modelo base es multilingue (zh, en, ja, ko, yue) |
| Licencia | funasr-model-license-1.1 (pesos); Apache 2.0 solo para el loader de Xylolabs |
| Formato de pesos | Safetensors (componentes por carpeta) |

## Arquitectura y entrenamiento
La tarjeta describe la exportacion en dos carpetas. `encoder-bfp4-bfp8-bf16/` contiene 280 proyecciones del encoder en BFP4, 281 operandos de proyeccion y cabeza CTC en BFP8, y 281 alternativas de proyeccion/cabeza en BF16 (1,37 GB). `encoder-bfp8/` contiene 70 capas SAN-M y la cabeza CTC en BFP8 y BF16 (0,52 GB). El modelo base SenseVoiceSmall emplea un encoder SAN-M con atencion no autoregresiva y decodificacion CTC, pero la tarjeta no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de este repositorio es la cuantizacion en formatos de bloque BFP (block floating point) orientados a las NPU Tensix, junto con un loader en Python (`load_components.py`) que permite iterar componente a componente. El autor advierte que se requiere integracion de arquitectura, operandos compartidos compatibles, preprocesado y decodificacion de tokens; para conservar el perfil BFP4 guardado debe usarse la cabeza CTC BFP8 incluida.

## Capacidades
- Reconocimiento automatico del habla (ASR) mediante encoder SAN-M y decodificacion CTC.
- Deteccion de eventos de audio conforme al modelo base SenseVoiceSmall (no detallada en esta tarjeta).
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) con operandos en BFP4, BFP8 y BF16.
- Carga selectiva de componentes mediante el loader incluido (`iter_component`).
- Soporte multilingue heredado del modelo base, aunque la tarjeta solo declara coreano.
- No se documenta tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso
- Reconocimiento de voz en dispositivos con NPU Tenstorrent: desplegar un ASR compacto en Wormhole o Blackhole para transcripcion local de audio en coreano sin depender de GPU.
- Transcripcion de llamadas o reuniones en infraestructura de borde: usar la exportacion BFP8 para balancear precision y consumo en servidores con aceleradores Tenstorrent.
- Investigacion en cuantizacion de bloques: comparar perfiles BFP4, BFP8 y BF16 del mismo encoder midiendo degradacion de WER frente al modelo en BF16.
- Evaluacion de la cadena sherpa-onnx sobre hardware Tensix: integrar preprocesado y decodificacion de sherpa-onnx con estos componentes como banco de pruebas.
- Prototipado de ASR coreano en CI: cargar componentes con el loader y validar transcripciones en pipelines automatizados de pruebas.
- Estudio de portabilidad entre aceleradores: reutilizar el modelo base SenseVoiceSmall como referencia y medir la fidelidad de la exportacion Tensix en tareas de reconocimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (arquitectura Tensix).
- VRAM/RAM estimada: el repositorio ocupa 1,9 GB en total; la carpeta `encoder-bfp4-bfp8-bf16` suma 1,37 GB y `encoder-bfp8` 0,52 GB.
- GPU consumer: no aplica como destino principal; el modelo esta pensado para NPU Tensix, aunque los tensores BF16 podrian cargarse en GPU con integracion adicional no documentada.
- Despliegue: loader Python propio de Xylolabs, `tensix-runner` y la guia del Model Zoo; requiere PyTorch y safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SenseVoiceSmall-Tensix-Precision-Components | No disponible | No disponible | ko (tarjeta); multilingue en base | funasr-model-license-1.1 | Hugging Face (19 descargas) |
| FunAudioLLM/SenseVoiceSmall (base) | No disponible en la informacion | No disponible | zh, en, ja, ko, yue | funasr-model-license-1.1 | Hugging Face |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | No disponible | No disponible | zh, en, ja, ko, yue | No disponible en la informacion | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks ni de parametros para contrastar con alternativas ASR de otros autores.

## Limitaciones y advertencias
- La tarjeta declara unicamente coreano (`ko`), lo que puede restringir el uso multilingue esperado del modelo base.
- No es un modelo autocontenido: exige integrar arquitectura, operandos compartidos, preprocesado y decodificacion; el loader por si solo no produce transcripciones.
- Licencia `funasr-model-license-1.1` con clausulas de atribucion, retencion de nombre, proposito de referencia/aprendizaje, conducta comunitaria y terminacion; revisar antes de uso comercial.
- La cuantizacion BFP4 puede degradar la precision; el autor recomienda conservar el perfil BFP4 con la cabeza CTC BFP8.
- Riesgo de alucinacion inherente a modelos ASR/CTC; no se documenta evaluacion de sesgos.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Wormhole y Blackhole son marcas registradas.
- El repo tiene 19 descargas y 0 likes; madurez y soporte limitados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tensix-Precision-Components
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportacion sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de herramientas BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
