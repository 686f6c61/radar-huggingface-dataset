# Xylolabs/SenseVoiceSmall-Tensix-Precision-Components

## Resumen

SenseVoiceSmall-Tensix-Precision-Components es un paquete de pesos alternativos derivado de FunAudioLLM/SenseVoiceSmall, un modelo de reconocimiento automático del habla (ASR) de tipo encoder SAN-M con cabeza CTC. Lo publica Xylolabs (proyecto comunitario independiente, sin afiliación con Tenstorrent) y está preparado específicamente para ejecutarse en NPU Tensix de Tenstorrent (Wormhole y Blackhole), no en GPU convencionales.

El repositorio no contiene el modelo completo en un único checkpooint, sino componentes de precisión separados en dos carpetas: por un lado, 280 proyecciones del encoder en BFP4 junto con 281 operandos BFP8 de proyección/cabeza CTC y 281 alternativas BF16; por otro, 70 capas SAN-M y la cabeza CTC en BFP8/BF16. El objetivo es ofrecer variantes cuantizadas de las proyecciones y de la cabeza de salida para aprovechar los formatos numéricos nativos del acelerador Tensix (block floating point de 4 y 8 bits).

Es relevante ahora porque permite desplegar un modelo ASR compacto y multilingüe del ecosistema FunAudioLLM sobre hardware Tenstorrent, un nicho de aceleradores alternativos a GPU que está ganando tracción en inferencia de borde y en entornos de bajo consumo. La información disponible no especifica el número de parámetros del modelo base ni la longitud de contexto, aunque SenseVoiceSmall es conocido por ser una variante pequeña de la familia SenseVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SAN-M (SenseVoice) con cabeza de salida CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b), BFP8 (bfloat8_b), BF16 (bfloat16) |
| Idiomas soportados | `ko` declarado en el repositorio; el modelo base SenseVoiceSmall soporta zh, en, ja, ko y yue segun la referencia a sherpa-onnx |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1); el loader de Xylolabs usa Apache 2.0 |
| Formato de pesos | safetensors (componentes separados por precision) |

## Arquitectura y entrenamiento

El modelo base, SenseVoiceSmall de FunAudioLLM (Alibaba Group), emplea una arquitectura SAN-M (encoder transformer con atención no autoregresiva) seguida de una cabeza CTC para transcripción de voz. La inferencia es no autoregresiva, lo que permite transcribir audio sin decodificación secuencial token a token. El repositorio de Xylolabs no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esta información no está disponible en la model card.

La innovación técnica de este release concreto es la exportación de proyecciones del encoder y de la cabeza CTC a formatos de punto flotante por bloques propios de Tenstorrent: BFP4 para las proyecciones internas, BFP8 para operandos de proyección y cabeza, y BF16 como alternativa de mayor precisión. El paquete incluye un `load_components.py` que permite iterar tensores por nombre de componente, y advierte de que la integración de la arquitectura, los operandos compartidos, el preprocesado y la decodificación de tokens deben aportarse por parte del usuario. Para conservar el perfil BFP4 guardado, la card indica que debe usarse la cabeza CTC en BFP8 incluida en el paquete.

## Capacidades

- Reconocimiento automático del habla (ASR) no autoregresivo sobre audio.
- Transcripción orientada al idioma coreano (`ko`) según los metadatos del repositorio; el modelo base soporta además chino, inglés, japonés y cantonés.
- Cabeza CTC para alineamiento y decodificación de transcripciones.
- Ejecución en NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante el loader propietario de Xylolabs y el runner `tensix-runner`.
- Carga granular de componentes por precisión (BFP4, BFP8, BF16), lo que permite ajustar el compromiso precisión/memoria.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio-vision ni modo de razonamiento explícito.

## Casos de uso

- Transcripción en borde sobre NPU Tenstorrent: desplegar ASR en una Wormhole o Blackhole para transcribir audio en local sin GPU, usando los componentes BFP4/BFP8 para reducir huella de memoria.
- Evaluación de precisión mixta en aceleradores Tensix: comparar las salidas de las proyecciones BFP4, BFP8 y BF16 del mismo encoder para medir degradación de WER en un corpus coreano.
- Pipeline de subtitulado offline: integrar la cabeza CTC y las capas SAN-M con un preprocesado de audio propio y decodificar transcripciones para generar subtítulos en lote.
- Investigación en cuantización block floating point: usar los tres conjuntos de operandos exportados como banco de pruebas para estudiar el efecto de BFP4 frente a BFP8 en modelos ASR.
- Prototipos de atención al cliente en coreano: desplegar transcripción de llamadas o mensajes de voz en infraestructura Tenstorrent de bajo consumo, siempre que se aporte la integración de arquitectura y decodificación.
- Integración en `tensix-runner`: utilizar el repositorio como fuente de pesos para el runner de Xylolabs en entornos de demostración del Model Zoo, sustituyendo exportaciones previas.
- Benchmarking de operadores Tensix: emplear los 280/281 operandos documentados como conjunto de referencia para validar kernels de proyección y cabeza CTC en el NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No está pensado para GPU convencionales.
- VRAM estimada: no disponible; el tamaño del repositorio es de 1,9 GB, con 1,37 GB en `encoder-bfp4-bfp8-bf16/` y 0,52 GB en `encoder-bfp8/`.
- GPU recomendadas: no aplica; el modelo está exportado para Tensix. No se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU.
- Despliegue: requiere el loader `load_components.py` incluido en el repositorio y, para ejecución completa, el runner `tensix-runner` de Xylolabs y la guía del Model Zoo.
- Requisitos de software: PyTorch y safetensors para cargar los componentes; la card indica que la integración de arquitectura, operandos compartidos, preprocesado y decodificación de tokens son responsabilidad del usuario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SenseVoiceSmall-Tensix-Precision-Components | no disponible | no disponible | NPU Tensix (Wormhole, Blackhole) | funasr-model-license-1.1 | Hugging Face (31 descargas) |
| FunAudioLLM/SenseVoiceSmall | no disponible | no disponible | GPU/CPU convencional | funasr-model-license-1.1 | Hugging Face, modelo base |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | no disponible | no disponible | CPU/ONNX Runtime | no disponible en la informacion | Hugging Face (exportación sherpa-onnx) |

El modelo de Xylolabs se diferencia de los otros dos por estar orientado a aceleradores Tensix y por ofrecer componentes en BFP4/BFP8/BF16, mientras que el base y la exportación sherpa-onnx están pensados para GPU/CPU y ONNX respectivamente. No hay datos de rendimiento comparativos en la información disponible.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para usar: contiene componentes de pesos, no una arquitectura completa; el usuario debe aportar integración de arquitectura, operandos compartidos, preprocesado y decodificación de tokens.
- Requiere hardware Tenstorrent Tensix; no se documenta funcionamiento en GPU ni CPU.
- El idioma declarado en los metadatos es solo `ko`, aunque el modelo base soporta más idiomas; el comportamiento multilingüe de esta exportación no está verificado en la información disponible.
- La licencia funasr-model-license-1.1 impone atribución de fuente y autor, retención del nombre del modelo, y contiene disposiciones sobre uso de referencia/aprendizaje, conducta comunitaria, terminación y revisiones; conviene revisarla antes de uso comercial.
- El modelo base SenseVoiceSmall es propenso a errores de transcripción en audio ruidoso o con acentos no representados en entrenamiento; no hay datos de WER publicados para esta exportación.
- No se documentan sesgos conocidos específicos de esta exportación, pero hereda los del modelo base.
- La conversión a BFP4 puede degradar la precisión; la card sugiere usar la cabeza CTC en BFP8 para conservar el perfil guardado, lo que implica una restricción de configuración.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- El enlace de quickstart en la card apunta a `Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix`, distinto del ID de este repositorio; conviene verificar la ruta correcta antes de automatizar descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tensix-Precision-Components
- Modelo base SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportación sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Repositorio relacionado de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
