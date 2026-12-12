# scazzy/qwen3-asr-0.6b-hinglish-hiacc-v1-sherpa-onnx-int8

## Resumen

Este repositorio contiene una exportacion a ONNX con cuantizacion int8 del modelo Srota-Conv (`moorlee/qwen3-asr-0.6b-hinglish-hiacc-v1`), un ajuste fino de Qwen3-ASR 0.6B orientado a reconocimiento de voz conversacional en Hinglish (code-switching hindi-ingles). El autor de la exportacion es `scazzy` y el modelo base fue desarrollado por `moorlee` a partir de `Qwen/Qwen3-ASR-0.6B`. El paquete esta empaquetado especificamente para el reconocedor Qwen3-ASR de sherpa-onnx (version 1.13.8 o superior), lo que permite ejecutar la inferencia en CPU en macOS, Windows y Linux sin GPU.

La relevancia de esta version radica en que hace desplegable un modelo ASR especializado en habla code-switched en entornos de produccion sin acelerador, con un peso de repositorio de aproximadamente 1 GB y un consumo de memoria residente medido de 3,6 GB. El modelo transcribe cada palabra en el alfabeto en que fue pronunciada: latin para el ingles y devanagari para el hindi. No requiere indicar el idioma en la llamada, ya que el ajuste fino se entreno sin pista de idioma.

La exportacion sigue el esquema de tres grafos de sherpa-onnx (front-end convolucional en fp32, encoder y decoder cuantizados dinamicamente a int8 con ONNX Runtime) y conserva el tokenizer y la configuracion originales sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR 0.6B con front-end convolucional (Srota-Conv), exportado a ONNX en tres grafos |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio limitada por `--max-total-len 512` en la exportacion) |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime) en encoder y decoder; front-end convolucional en fp32 |
| Idiomas soportados | hindi (devanagari) e ingles (latin), con code-switching dentro de la misma frase |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` con pesos en ficheros `.data` adyacentes), tokenizer y config originales |
| Tamano del repositorio | 1,0 GB |
| Libreria de despliegue | sherpa-onnx >= 1.13.8 |
| Revision exportada | `b6d7a400e653326e963d81abd50fdbbd8a851146` |
| Herramienta de exportacion | Wasser1462/Qwen3-ASR-onnx (commit `0829a57`) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3-ASR 0.6B, un modelo de reconocimiento automatico del habla de la familia Qwen3. La exportacion mantiene la estructura en tres componentes que espera el reconocedor de sherpa-onnx: un front-end convolucional que procesa la senal de audio, un encoder acustico y un decoder de texto. En esta version, el front-end se conserva en fp32 y el encoder y el decoder se cuantizan dinamicamente a int8 mediante ONNX Runtime. Los pesos de encoder y decoder se almacenan en ficheros `.data` junto a cada grafo, y el directorio `tokenizer/` contiene el tokenizer y la configuracion del modelo original sin cambios.

El ajuste fino de `moorlee` se entreno sobre el split de entrenamiento del corpus HiACC, un conjunto de conversaciones en Hinglish, y sin pista de idioma, de modo que el modelo detecta y alterna idiomas de forma implicita. La exportacion se valido contra la implementacion en PyTorch: la comprobacion en fp32 dio una diferencia maxima de 0,000046 y la version int8 se verifico para producir salidas finitas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto con salida en el alfabeto correspondiente al idioma hablado: latin para ingles y devanagari para hindi.
- Manejo de code-switching intra-frase (Hinglish), alternando hindi e ingles dentro de una misma intervencion sin cambiar de modelo.
- Reconocimiento de habla conversacional, no solo lectura de texto o audio limpio de estudio.
- Funcionamiento sin pista de idioma: no es necesario configurar el idioma de entrada.
- Inferencia en CPU en macOS, Windows y Linux.
- Integracion con el reconocedor `OfflineRecognizer.from_qwen3_asr` de sherpa-onnx.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y llamadas con hablantes bilingues hindi-ingles: el modelo mantiene cada palabra en su alfabeto original, lo que simplifica la revision humana y el posterior procesamiento por idioma.
- Subtitulado de contenido audiovisual indio: permite generar subtitulos que preservan el devanagari para el hindi y el latin para los prestamos del ingles, sin forzar una transliteracion unica.
- Atencion al cliente en centros de contacto: al ejecutarse en CPU con 3,6 GB de memoria pico, puede desplegarse en servidores sin GPU para transcribir conversaciones de soporte en Hinglish.
- Analitica de voz y mineria de conversaciones: la transcripcion con alfabetos separados facilita el analisis por idioma y la busqueda de terminos en hindi o en ingles.
- Asistentes de voz embebidos o de escritorio: el paquete ONNX con sherpa-onnx permite integrar ASR en aplicaciones de macOS, Windows y Linux sin dependencias de CUDA.
- Generacion de actas y notas a partir de audio de entrevistas o focus groups con participantes que alternan idiomas.
- Preprocesado para pipelines de NLP posteriores (resumen, traduccion, analisis de sentimiento) que necesiten texto con la script original preservada.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Mac con Apple Silicon el 2026-12-12, con sherpa-onnx 1.13.8 y 2 hilos. Se reporta WER y, tras la barra, CER con ambos lados transliterados a una sola script.

| Modelo | HiACC (150 clips) | Svarah (50 clips) | Memoria pico |
|---|---|---|---|
| Este modelo (int8 ONNX) | 15,8% / 6,6% | 10,5% | 3,6 GB |
| Srota-Conv original (PyTorch) | 11,8% / 4,5% | 8,8% | 1,7 GB |
| Srota-Conv 8-bit (MLX, solo Apple Silicon) | 12,4% / 4,7% | 9,1% | 1,0 GB |
| Nemotron 3.5 streaming (sherpa-onnx) | 41,7% / 17,4% | 66,0% | 2,7 GB |
| Whisper large-v3-turbo q5_0 (whisper.cpp) | 39,9% / 27,6% | 6,7% | 0,85 GB |

La cuantizacion int8 supone una perdida de aproximadamente 4 puntos de WER en HiACC respecto al original en PyTorch. El autor advierte que Srota-Conv se entreno con el split de entrenamiento de HiACC, por lo que esa prueba favorece al modelo; Svarah no forma parte del entrenamiento de ninguno de los modelos comparados. La memoria pico se mide como memoria residente.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU en macOS, Windows y Linux.
- Memoria pico medida: 3,6 GB de memoria residente con la configuracion de referencia (2 hilos).
- GPU: no se documenta soporte de GPU ni requisitos de VRAM para esta exportacion ONNX; el objetivo declarado es CPU.
- Cabe en equipos de consumo con al menos 4 GB de RAM disponibles para el proceso; no se especifican modelos de GPU porque no se usa acelerador.
- Despliegue: sherpa-onnx >= 1.13.8 mediante `OfflineRecognizer.from_qwen3_asr` con `conv_frontend`, `encoder.int8.onnx`, `decoder.int8.onnx` y `tokenizer`.
- Latencia y throughput: no disponibles; solo se reporta el consumo de memoria y los errores de reconocimiento.
- Ajuste de hilos: la referencia usa `num_threads=2`; no se documenta el efecto de aumentar hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER HiACC | WER Svarah | Memoria pico | Licencia | Despliegue |
|---|---|---|---|---|---|---|---|
| Este modelo (int8 ONNX) | 0,6 B | hi, en (Hinglish) | 15,8% | 10,5% | 3,6 GB | Apache-2.0 | sherpa-onnx CPU |
| Srota-Conv original (PyTorch) | 0,6 B | hi, en (Hinglish) | 11,8% | 8,8% | 1,7 GB | Apache-2.0 | PyTorch |
| Srota-Conv 8-bit (MLX) | 0,6 B | hi, en (Hinglish) | 12,4% | 9,1% | 1,0 GB | Apache-2.0 | MLX, solo Apple Silicon |
| Nemotron 3.5 streaming | no disponible | no disponible | 41,7% | 66,0% | 2,7 GB | no disponible | sherpa-onnx |
| Whisper large-v3-turbo q5_0 | no disponible | multilingue | 39,9% | 6,7% | 0,85 GB | no disponible | whisper.cpp |

La comparativa muestra que la version int8 pierde precision frente al original en PyTorch pero conserva una ventaja amplia sobre Nemotron 3.5 streaming en Hinglish. Whisper large-v3-turbo obtiene mejor WER en ingles indio (Svarah) pero mucho peor en Hinglish conversacional.

## Limitaciones y advertencias

- La cuantizacion int8 degrada el WER en HiACC en unos 4 puntos respecto al modelo original en PyTorch (15,8% frente a 11,8%).
- El modelo esta especializado en hindi e ingles; no se documenta soporte de otros idiomas y no debe asumirse.
- El ajuste fino se entreno sobre el split de entrenamiento de HiACC, por lo que las metricas en ese corpus estan sesgadas a favor del modelo.
- El consumo de memoria pico (3,6 GB) es mas del doble que el del original en PyTorch (1,7 GB) y que el de la version MLX (1,0 GB), lo que puede ser relevante en entornos con RAM limitada.
- No se documenta el comportamiento ante ruido, acentos distintos del Hinglish o audio de baja calidad; las metricas disponibles son de dos corpus concretos.
- No hay informacion sobre sesgos demograficos o dialectales del modelo base.
- Riesgo de alucinacion inherente a los modelos ASR generativos: no se documentan mecanismos de mitigacion ni umbrales de confianza.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base y de Qwen3-ASR-0.6B; conviene verificar las licencias de la cadena completa antes de desplegar.
- Requiere sherpa-onnx 1.13.8 o superior; versiones anteriores no soportan este reconocedor.
- El modelo no acepta pista de idioma, lo que puede ser una limitacion en escenarios donde se conoce el idioma de antemano y se quiere forzar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scazzy/qwen3-asr-0.6b-hinglish-hiacc-v1-sherpa-onnx-int8
- Modelo base (Srota-Conv): https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish-hiacc-v1
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Herramienta de exportacion Qwen3-ASR-onnx: https://github.com/Wasser1462/Qwen3-ASR-onnx
- Perfil del autor del modelo base: https://huggingface.co/moorlee
