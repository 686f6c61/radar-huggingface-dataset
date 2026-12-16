# SebastianBodza/Kartoffel-TinyVoca-v0.2

## Resumen

Kartoffel-TinyVoca-v0.2 (apodado "Drillinge") es un modelo de texto a voz (TTS) en aleman de tamano ultrarreducido, desarrollado por SebastianBodza como parte de la familia Kartoffel de modelos TTS alemanes. Con solo 6.799.144 parametros, el modelo esta disenado para sintesis de voz local en CPU, sin dependencia de la nube, y ofrece 74 voces distintas en un paquete de aproximadamente 26 MB.

La version 0.2 introduce un ajuste fino end-to-end sobre 5.415 enunciados alemanes modernos generados y alineados con wav2vec2, cubriendo anglicismos y compuestos tecnicos como "Cloud", "Megabyte", "CPU" o "Open Source". Ademas, incorpora un modulo G2P aleman `dizione` (Apache-2.0) empaquetado, eliminando la dependencia de `espeak-ng` en tiempo de ejecucion, y un vocoder ONNX opcional que alcanza 19,3x tiempo real en un solo hilo de CPU.

El modelo es relevante para desarrolladores que necesitan TTS aleman de baja latencia en entornos con recursos limitados (edge, Raspberry Pi, servidores sin GPU) y para investigadores interesados en arquitecturas TTS extremadamente compactas basadas en NSF-ISTFTNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con encoder, duration predictor, prosody predictor, decoder y vocoder NSF-ISTFTNet |
| Parametros totales | 6.799.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX (vocoder), PyTorch |

## Arquitectura y entrenamiento

El modelo sigue un pipeline TTS clasico de extremo a extremo: un encoder procesa la representacion fonetica (IPA generada por el G2P aleman `dizione`), seguido de un duration predictor y un prosody predictor que modelan la duracion y la prosodia de cada fonema. El decoder genera representaciones mel y el vocoder NSF-ISTFTNet (Neural Source-Filter Inverse Short-Time Fourier Transform Network) sintetiza la forma de onda final. El vocoder se distribuye tambien en formato ONNX (`onnx/vocoder.onnx`, 7,83 MB) con entradas `mel [1, T, 80]`, `f0 [1, T]` y `uv [1, T]`, y salida `wave [1, T*256]`.

El entrenamiento de la version 0.2 se realizo mediante ajuste fino end-to-end de todos los componentes (encoder, duration predictor, prosody predictor, decoder y vocoder) sobre 5.415 enunciados alemanes modernos generados y alineados con wav2vec2, usando una mezcla 50/50 de replay con el corpus base de 869 horas, distribuida entre las 74 voces. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz (texto a audio) en aleman con 74 voces predefinidas (26 femeninas documentadas, el resto no detallado en la informacion disponible).
- Generacion de voz en CPU sin GPU, con un rendimiento de 15,7x tiempo real end-to-end en un solo hilo de CPU.
- Vocoder ONNX independiente con 19,3x tiempo real (RTF = 0,0519) en un solo hilo de CPU.
- G2P aleman nativo (`dizione`, Apache-2.0) empaquetado, sin necesidad de `espeak-ng`.
- Manejo mejorado de anglicismos y compuestos tecnicos alemanes (Cloud, Megabyte, CPU, GPU, Streaming, Software, Download, Smartphone, Podcast, Update, Open Source).
- Voces con estilos diferenciados: masculina grave, femenina clara, masculina casual, narradora calida, narrador masculino, presentadora de noticias.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz locales en dispositivos edge: el modelo cabe en ~26 MB y funciona en CPU a 15,7x tiempo real, lo que permite integrarlo en Raspberry Pi o dispositivos IoT para leer notificaciones o responder en aleman sin conexion a la nube.
- Lectura de articulos y noticias en aleman: con voces como `s01` (presentadora de noticias) y `m07` (narrador), el modelo puede convertir feeds RSS o articulos en audio para consumo pasivo en movilidad.
- Accesibilidad para personas con discapacidad visual: sintesis de texto en pantalla en aleman con baja latencia y sin dependencia de servicios externos, adecuada para lectores de pantalla en entornos con privacidad estricta.
- Generacion de audio para podcasts y contenido tecnico: el ajuste fino en anglicismos y terminos tecnicos (Cloud, CPU, Open Source) lo hace adecuado para narrar contenido de software y tecnologia en aleman.
- Automatizacion de avisos y alertas en sistemas industriales o de monitorizacion: el modelo puede generar mensajes de voz dinamicos en aleman para notificaciones de estado, alarmas o resumenes operativos en entornos sin GPU.
- Prototipado rapido de interfaces conversacionales en aleman: al no requerir `espeak-ng` ni GPU, permite iterar rapidamente en el desarrollo de chatbots de voz o demos interactivas en portatiles y contenedores ligeros.
- Generacion de audiolibros o cuentos: voces como `f29` (narradora calida) permiten sintetizar narraciones largas en aleman con prosodia natural, procesando texto por lotes en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de hold-out aleman de 36 frases:

| Modelo | Voces | Tamano | UTMOS masculino grave ↑ | UTMOS femenino ↑ | `hop14` (93,75 Hz Buzz) ↓ | `metal_score` ↓ | Velocidad CPU 1 hilo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Studio Ground Truth | — | — | 4,174 | 4,273 | -1,99 dB | — | — |
| Baseline TinyVoca (v0.1 baseline) | 74 | 17,5 MB | 3,602 | 4,059 | -3,21 / +11,59 dB | 4,91 / 24,70 | 55,5x RT |
| Kartoffel-TinyVoca-v0.1 | 74 | 25,97 MB | 4,198 | 4,243 | -3,27 dB | 2,46 | 15,7x RT (E2E) |
| Kartoffel-TinyVoca-v0.2 | 74 | 25,97 MB | 4,221 | 4,227 | -3,10 dB | 1,81 | 15,7x RT (E2E) · 19,3x RT (ONNX Voc) |

La model card indica ademas un UTMOS de 4,25 en prompts de tecnologia moderna y anglicismos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (el modelo esta disenado para CPU; en GPU el consumo seria minimo, inferior a 1 GB).
- GPU recomendadas: no disponible (no se documentan requisitos de GPU; el modelo funciona en CPU).
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque su diseno objetivo es CPU.
- Opciones de despliegue: PyTorch (`torch`, `safetensors`, `soundfile`, `huggingface_hub`, `numpy`) y ONNX Runtime con `CPUExecutionProvider` para el vocoder.
- Latencia y throughput estimados: 15,7x tiempo real end-to-end en un solo hilo de CPU; 19,3x tiempo real (RTF = 0,0519) para el vocoder ONNX en un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca-v0.2 | 6,8 M | no aplica (TTS) | UTMOS 4,221 (masc.) / 4,227 (fem.); 15,7x RT CPU | CC-BY-4.0 | Hugging Face |
| Kartoffel-TinyVoca-v0.1 | no disponible | no aplica (TTS) | UTMOS 4,198 / 4,243; 15,7x RT CPU | no disponible en la informacion | Hugging Face |
| Baseline TinyVoca (v0.1 baseline) | no disponible | no aplica (TTS) | UTMOS 3,602 / 4,059; 55,5x RT CPU | no disponible en la informacion | Hugging Face |
| Kartoffel-1B / Kartoffel_Orpheus-3B / Kartoffelbox | no disponible | no aplica (TTS) | no disponible | no disponible | mencionados en la model card |

No se dispone de datos de benchmarks de modelos TTS externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman; no se documenta soporte multilingue.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del conjunto de hold-out de 36 frases.
- Riesgo de alucinacion: no aplica en el sentido textual, pero la calidad de la sintesis puede degradarse con texto fuera del dominio de entrenamiento (por ejemplo, nombres propios o siglas no vistas).
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir los terminos de atribucion.
- El modelo depende de un G2P especifico (`dizione`) empaquetado; la calidad de la pronunciacion esta ligada a la cobertura de ese modulo.
- No se documentan cuantizaciones adicionales ni versiones optimizadas para GPU.
- El numero de descargas y likes en el Hub es 0 en el momento de la consulta, lo que indica un modelo reciente con poca validacion comunitaria.
- El rendimiento de 15,7x tiempo real se mide en un solo hilo de CPU; en entornos con carga concurrente o hardware muy limitado puede variar.
- No se documenta el uso de tecnicas de seguridad o filtrado de contenido en la sintesis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Version baseline v0.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1/tree/baseline
- Vocoder ONNX: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.2/resolve/main/onnx/vocoder.onnx
