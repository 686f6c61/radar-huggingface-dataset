# Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix

## Resumen
SenseVoiceSmall-Tenstorrent-Tensix es una exportacion cuantizada del modelo de reconocimiento automatico de voz SenseVoiceSmall de FunAudioLLM (Alibaba Group), preparada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El paquete no es un modelo ejecutable autonomo: contiene pesos alternativos de proyecciones y cabezas (encoder y cabeza CTC) en formato de componentes, pensados para integrarse en un runner compatible que aporte arquitectura, preprocesado y decodificacion.

La relevancia actual radica en que permite llevar un ASR compacto de codigo abierto al ecosistema de hardware de Tenstorrent, cada vez mas presente en entornos de inferencia descentralizada. La cuantizacion se realiza con formatos de bloque BFP (bfloat4_b, bfloat8_b, bfloat16) y el repositorio ocupa 1,9 GB en total. La model card declara coreano (ko) como unico idioma, aunque el modelo base es multilingue (zh, en, ja, ko, yue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base SenseVoiceSmall; exportacion en componentes BFP para NPU Tensix) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bfloat16 |
| Idiomas soportados | ko (segun la model card); el modelo base soporta zh, en, ja, ko y yue |
| Licencia | funasr-model-license-1.1 (pesos); el loader de Xylolabs es Apache 2.0 |
| Formato de pesos | safetensors (componentes separados en carpetas) |

Adicionalmente, el repositorio contiene dos carpetas con contenido distinto:
- `encoder-bfp4-bfp8-bf16/`: 280 proyecciones BFP4 del encoder, 281 operandos BFP8 y 281 alternativas BF16, 1,37 GB.
- `encoder-bfp8/`: 70 capas SAN-M y la cabeza CTC en BFP8/BF16, 0,52 GB.

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo que si describe es la exportacion de Xylolabs: pesos de proyeccion y cabeza CTC preparados para las NPU Tensix de Tenstorrent (Wormhole, Blackhole), con distintas precisiones (BFP4, BFP8, BF16) y operands compartidos. Para mantener el perfil BFP4 se debe usar la cabeza CTC BFP8 incluida en el mismo paquete.

El proceso de cuantizacion emplea cuantizacion de bloque (BFP) con grano de bloque, segun la nomenclatura `bfloat4_b`/`bfloat8_b`. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Reconocimiento automatico de voz (ASR): el pipeline declarado es `automatic-speech-recognition`.
- Salida CTC: el paquete incluye la cabeza CTC en BFP8/BF16.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el runner de Xylolabs.
- El modelo base SenseVoiceSmall incorpora habitualmente reconocimiento multilingue y deteccion de emociones/eventos, pero la model card de esta exportacion solo declara coreano (ko) como idioma. Las demas capacidades del base no se detallan en la informacion proporcionada.
- No se documentan en esta ficha capacidades de tool calling, agentes, o modos de razonamiento, al tratarse de un modelo de ASR.

## Casos de uso
- Transcripcion de audio en coreano sobre hardware Tenstorrent: desplegar ASR en NPU Wormhole o Blackhole para entornos que requieran inferencia en acelerador dedicado y evitar GPU convencional.
- Pipelines de subtitulado offline: integrar el encoder y la cabeza CTC en un runner de Xylolabs y procesar lotes de audio para generar transcripciones coreanas.
- Investigacion de cuantizacion BFP: usar las distintas precisiones (BFP4, BFP8, BF16) para comparar degradacion de calidad del reconocimiento frente al modelo base.
- Evaluacion de compilado/inferencia en Tensix: servir como modelo de referencia para validar la integracion de componentes y operands compartidos en el runner `tensix-runner`.
- Sistemas embebidos de voz con requisitos de memoria reducidos: aprovechar el perfil BFP4 (1,37 GB en proyecciones) para despliegues con presupuesto de memoria ajustado.
- Reproduccion de benchmarks de ASR en hardware alternativo: ejecutar el modelo con la cabeza CTC BFP8 para mantener coherencia numerica con el perfil BFP4.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole). No es un modelo para GPU CUDA estandar.
- Almacenamiento: repositorio completo de 1,9 GB; la carpeta `encoder-bfp4-bfp8-bf16` ocupa 1,37 GB y la carpeta `encoder-bfp8` 0,52 GB.
- Memoria de acelerador: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no aplica (orientado a NPU Tenstorrent); las alternativas BF16/BFP8 en `encoder-bfp4-bfp8-bf16` estan pensadas para el mismo ecosistema.
- Despliegue: `hf download` de la carpeta correspondiente, carga de componentes con el `load_components.py` incluido, y uso con [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner) y su [Model Zoo](https://modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-Tenstorrent-Tensix (este) | Exportacion ASR cuantizada para NPU Tensix | No disponible | No disponible | FunASR Model License 1.1 (loader Apache 2.0) | Hugging Face (Xylolabs) |
| FunAudioLLM/SenseVoiceSmall | ASR original | No disponible | No disponible | FunASR Model License 1.1 | Hugging Face |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | Exportacion ONNX para sherpa-onnx | No disponible | No disponible | Derivada del modelo base | Hugging Face |

El modelo base y la exportacion sherpa-onnx aparecen referenciados por el propio autor como origen y similares; el resto de datos comparativos no esta disponible.

## Limitaciones y advertencias
- El paquete no es autoejecutable: requiere una integracion de arquitectura, operands compartidos, preprocesado y decodificacion de tokens que no se incluyen.
- La model card declara unicamente coreano (ko); el uso para otros idiomas del modelo base no esta garantizado en esta exportacion.
- Solo se puede usar la cabeza CTC BFP8 si se quiere conservar el perfil BFP4; mezclar precisiones puede degradar la coherencia numerica.
- La licencia FunASR Model License 1.1 impone atribucion de autor y fuente, retencion del nombre del modelo, y clausulas de proposito de referencia/aprendizaje, conducta comunitaria, terminacion y revision. Conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El loader de Xylolabs tiene licencia Apache 2.0, distinta de la de los pesos: no confundir ambas.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo esta destinado a ASR; no se documentan capacidades de generacion de texto abierto, agentes o tool calling.
- No hay informacion sobre sesgos, alucinacion o rendimiento medido en esta exportacion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportacion sherpa-onnx (referencia): https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Runner: https://github.com/XylolabsInc/tensix-runner
- Model Zoo Xylolabs: https://modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
