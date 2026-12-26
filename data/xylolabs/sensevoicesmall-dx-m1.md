# Xylolabs/SenseVoiceSmall-DX-M1

## Resumen
SenseVoiceSmall-DX-M1 es una conversión a grafos DXNN en INT8 del modelo de reconocimiento automático del habla SenseVoiceSmall de FunAudioLLM, preparada por Xylolabs para su ejecución en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El problema que resuelve es llevar la inferencia ASR desde una GPU o CPU convencional a aceleradores de borde especializados, manteniendo una precisión equivalente al modelo original en FP32 con un consumo de memoria de dispositivo de 286,3 MB.

El artefacto tiene un tamaño de repositorio de 0,3 GB y se distribuye bajo la licencia FunASR Model Open Source License Agreement v1.1. La NPU ejecuta las 70 capas del encoder y la cabeza CTC, mientras que el host se encarga del cálculo de características fbank, LayerNorm, los taps FSMN y la decodificación CTC, lo que condiciona tanto el pipeline de despliegue como los requisitos de software.

Su relevancia es práctica: proporciona un camino reproducible para desplegar ASR en hardware DEEPX con latencias de 0,159 s para clips de 11,065 s (RTF 0,0144) y una tasa de error de palabra del 5,30 % frente al 5,39 % del modelo PyTorch FP32 en un conjunto de 76 clips.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer con 70 capas, taps FSMN y cabeza CTC (derivado de SenseVoiceSmall); grafos DXNN en INT8 para NPU DX-M1 |
| Parametros totales | No disponible (el repositorio contiene 211 grafos cuantizados, no pesos en formato estándar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Clips de audio de hasta 11,065 s (177.040 muestras a 16 kHz); contexto de texto no disponible |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Inglés (etiqueta `en` en la ficha); el tokenizador base soporta chino, japonés, cantonés, inglés y coreano (`chn_jpn_yue_eng_ko_spectok.bpe.model`), aunque la conversión declara solo inglés |
| Licencia | FunASR Model Open Source License Agreement v1.1 |
| Formato de pesos | Grafos DXNN INT8 (lib/contendores específicos de dxrt); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base SenseVoiceSmall es un encoder de reconocimiento del habla con 70 capas, mecanismos de memoria FSMN (Feedforward Sequential Memory Networks) y una cabeza CTC para la salida de tokens. La conversión de Xylolabs particiona el cómputo: la NPU DX-M1 ejecuta las 70 capas del encoder y la cabeza CTC en INT8, y el host ejecuta el front-end acústico (fbank), las LayerNorm, los taps FSMN y la decodificación CTC. El artefacto incluye 211 grafos DXNN que ocupan 286,3 MB de memoria de dispositivo.

No se dispone de información sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO del modelo base; esos datos pertenecen a la model card de FunAudioLLM/SenseVoiceSmall y no se detallan en la ficha de la conversión. La innovación técnica destacable de esta versión es la cuantización a INT8 con partición heterogénea NPU/host y un modo `fast` que fija aproximadamente 19 MiB de asignación DMA.

## Capacidades
- Reconocimiento automático del habla (ASR) en inglés para audio mono a 16 kHz, con clips de hasta 11,065 s.
- Ejecución de la inferencia del encoder y la cabeza CTC sobre NPU DEEPX DX-M1 mediante dx-open-runtime.
- Normalización inversa de texto (ITN) desactivada por defecto en el flujo de ejemplo.
- Decodificación con SentencePiece empleando el vocabulario BPE del modelo base.
- Soporte de grabación de tiempos de ejecución (`timing.json`) y de IDs de tokens (`ids.txt`) para integración en pipelines.
- No se documentan capacidades de tool calling, agentes, visión ni audio multimodal en esta conversión.

## Casos de uso
- Transcripción en dispositivos de borde con NPU DEEPX: el modelo ejecuta todo el encoder en la DX-M1 con 286,3 MB de memoria, lo que permite integrar ASR en cajas sin GPU dedicada y con RTF de 0,0144.
- Subtitulado y actas de reuniones en tiempo casi real: clips de hasta 11 s se procesan en 0,159 s, lo que permite segmentar audio largo en bloques y transcribir con margen para pipelines en directo.
- Análisis de llamadas de atención al cliente en centros de contacto: la baja latencia y el consumo de memoria permiten desplegar varias instancias por servidor para procesar colas de grabaciones cortas.
- Interfaces de voz para sistemas industriales: el despliegue sobre NPU reduce la huella térmica y eléctrica frente a GPU, adecuado para paneles de control con comandos cortos en inglés.
- Servicios de transcripción embebidos en equipos médicos o de laboratorio: la ejecución local sin dependencia de la nube facilita el cumplimiento de requisitos de privacidad en entornos con datos sensibles.
- Integración en pipelines C++ existentes: el ejemplo compila `whisper_dx.cpp` con C++20 y OpenMP, de modo que se puede enlazar en aplicaciones nativas Linux sin pila Python en producción.

## Benchmarks y rendimiento
Datos publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y dxm1-open 3.2.2, con mediana de 10 ejecuciones sobre el clip `6930-75918-0004` de 11,065 s y WER sobre 76 clips (1.150 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo por clip de 11,065 s | 0,159 s (RTF 0,0144) |
| Tiempo de encoder | 0,143 s |
| Memoria de dispositivo | 286,3 MB (211 grafos) |
| Tokens del clip de benchmark | Iguales que PyTorch FP32 |
| WER (76 clips) | 5,30 % (PyTorch FP32: 5,39 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- NPU DEEPX DX-M1 (probado en formato M.2 con PCIe 3.0 x4 y firmware 2.7.6); memoria de dispositivo requerida de 286,3 MB.
- Controlador dxm1-open (versión 3.2.2 en las pruebas) y librería dx-open-runtime.
- Host Linux con compilador C++20, OpenMP y, para el modo `fast`, ajuste de `ulimit -l` para permitir aproximadamente 19 MiB de asignación DMA.
- CPU de referencia en las pruebas: Ryzen 5 9600X; no se requieren GPU para la inferencia.
- No cabe en GPU de consumo porque no hay variantes GGUF ni safetensors en el repositorio; el despliegue se realiza sobre la NPU DX-M1.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 0,159 s por clip de 11,065 s (mediana de 10 ejecuciones); throughput no publicado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto de audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-DX-M1 (este) | No disponible (211 grafos INT8) | Hasta 11,065 s | WER 5,30 % en 76 clips; RTF 0,0144 en DX-M1 | FunASR Model License v1.1 | Hugging Face, requiere NPU DX-M1 |
| FunAudioLLM/SenseVoiceSmall (FP32) | No disponible | Hasta 11,065 s en el flujo comparado | WER 5,39 % en los mismos 76 clips | FunASR Model License v1.1 | Hugging Face, PyTorch |
| Otras conversiones ASR en INT8 para NPU | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks de terceros para completar una comparativa con modelos de la misma categoría fuera del propio modelo base.

## Limitaciones y advertencias
- La conversión solo está validada para inglés: aunque el modelo base cubre más idiomas, la ficha declara únicamente `en`.
- El pipeline de ejemplo desactiva la normalización inversa de texto (ITN off), por lo que las salidas numéricas y de formato pueden requerir postprocesado.
- Los clips se rellenan a 177.040 muestras (11,065 s); audios más largos exigen segmentación previa.
- El artefacto está fuertemente acoplado a hardware y software concretos (DX-M1, dxm1-open, dx-open-runtime y Linux); no es portable a GPU ni a CPU estándar sin reconversión.
- La inferencia requiere ejecutar partes del modelo en el host (fbank, LayerNorm, taps FSMN, decodificación CTC), lo que añade dependencias de sistema y dificulta el empaquetado.
- La licencia FunASR Model Open Source License Agreement v1.1 puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de desplegar en producción.
- Riesgo de alucinación y errores de transcripción inherente al modelo base, agravado por la cuantización INT8 en dominios acústicos distintos del conjunto de evaluación.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de dicha empresa.
- El repositorio no incluye pesos en safetensors ni GGUF, por lo que no se puede auditar la cuantización con las herramientas habituales de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-DX-M1
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Revisión exacta del modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/3847d57b6bdf2dd8875cb1508d2af43d80a16bf7
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Controlador dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia de grafos: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/SenseVoiceSmall-DX-M1/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/SenseVoiceSmall-DX-M1/blob/main/NOTICE
- Metodología de benchmarks: https://huggingface.co/Xylolabs/SenseVoiceSmall-DX-M1/blob/main/BENCHMARKS.md
