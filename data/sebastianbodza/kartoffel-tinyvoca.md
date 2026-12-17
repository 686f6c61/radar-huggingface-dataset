# SebastianBodza/Kartoffel-TinyVoca

## Resumen

Kartoffel-TinyVoca-v0.3 ("Drillinge") es un modelo de sintesis de voz (text-to-speech) en aleman, no autorregresivo, desarrollado por SebastianBodza. Con solo 6,8 millones de parametros (25,97 MB en `safetensors`), su propuesta es ofrecer TTS de calidad cercana a la locucion humana en CPU, sin dependencias de nube ni de motores externos de G2P como `espeak-ng`.

El modelo emplea una arquitectura NSF-iSTFTNet (vocoder neural con generacion de fase) y se entrena con supervision perceptual de WavLM-base-plus, optimizacion diferenciable de SpeechMOS (DiffRO) y un G2P aleman nativo incluido (`dizione`, Apache-2.0). Soporta 74 voces distintas y alcanza 4,403 UTMOS de media en su suite de evaluacion alemana, con un rendimiento de 15,7x tiempo real en un solo hilo de CPU (19,3x con el vocoder ONNX).

Es relevante porque demuestra que un modelo de menos de 7M de parametros puede superar en UTMOS al ground truth de estudio en algunos ejes, lo que lo hace adecuado para despliegue embebido, aplicaciones offline y entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NSF-iSTFTNet (no autorregresiva) con vocoder neural; G2P aleman nativo `dizione` |
| Parametros totales | 6.799.144 (6,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de prediccion de prosodia de 128 frames (1,37 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; vocoder ONNX de 7,83 MB) |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX (vocoder), PyTorch |

## Arquitectura y entrenamiento

El modelo es un TTS no autorregresivo basado en NSF-iSTFTNet, con un vocoder neural que sintetiza la forma de onda a partir de la representacion acustica predicha. La version v0.3 incorpora supervision perceptual multi-capa con `microsoft/wavlm-base-plus` congelado (capas 2, 4, 6, 8, 10 y 12 para matching de caracteristicas, y capas 3 y 6 para consistencia de timbre del hablante) y un entrenamiento con crops de frase multi-palabra 2,7 veces mas largos (128 frames, 1,37 s) con un 50% de prosodia de voz suave predicha para reducir el sesgo de exposicion entre entrenamiento y prueba.

El entrenamiento incluye optimizacion diferenciable de SpeechMOS anclada (DiffRO) con perdidas multi-escala de mel BigVGAN-v2 (45x), perceptual WavLM (12x), timbre de hablante (8x), discriminadores MPD/Complex-STFT y una perdida de fase anti-aliasing (APNet2). El G2P aleman `dizione` (Apache-2.0) va incluido en el repositorio, eliminando la dependencia de `espeak-ng` en tiempo de ejecucion. No se dispone de datos sobre el numero exacto de tokens de entrenamiento ni de la composicion completa del dataset.

## Capacidades

- Sintesis de voz (TTS) en aleman con 74 voces distintas (masculinas, femeninas, narrador, presentador de noticias, etc.).
- Generacion no autorregresiva, lo que permite inferencia rapida y determinista.
- Ejecucion en CPU sin GPU: 15,7x tiempo real en un solo hilo; 19,3x con el vocoder ONNX.
- G2P aleman nativo incluido (`dizione`), sin dependencia de `espeak-ng`.
- Soporte de anglicismos y vocabulario tecnico aleman moderno (entrenado con 5.415 utterances adicionales de tech/anglicismos en v0.2).
- Prosodia predicha de extremo a extremo con ventana de 128 frames (1,37 s).
- No dispone de tool calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- **Lectura de noticias y podcasts offline**: el modelo genera voz de presentador (`s01`) con prosodia natural y 15,7x tiempo real en CPU, adecuado para sintetizar boletines completos en dispositivos sin GPU.
- **Asistentes de voz embebidos**: con 25,97 MB de pesos y ejecucion en un hilo de CPU, puede integrarse en Raspberry Pi, moviles o sistemas empotrados para respuestas habladas en aleman sin conexion.
- **Accesibilidad y lectura de pantalla**: sintetizar texto de interfaces, articulos o documentos en aleman para usuarios con discapacidad visual, con 74 voces para personalizar el timbre.
- **Audioguías y contenido turistico**: generar locuciones en aleman para museos, transporte publico o aplicaciones de viaje con voces variadas y sin coste de API.
- **Prototipado de IVR y atencion al cliente**: crear respuestas de voz para menus telefonicos y flujos de atencion en aleman, con la ventaja de poder regenerar audios rapidamente en local.
- **Doblaje y narracion de contenido tecnico**: la version v0.2 incorpora vocabulario tech/anglicismos (WER de 8,20% en terminos tecnicos), util para tutoriales, documentacion hablada y videos de software.
- **Generacion de audiolibros y cuentos**: la voz `f29` (warm storyteller) y `m07` (narrator) permiten narrar textos largos por fragmentos con prosodia consistente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una suite hold-out de 48 frases en aleman:

| Version | Tamano | Low-Male UTMOS | Female UTMOS | Hard Tech/Anglicisms UTMOS | Avg UTMOS | Low hop14 | WavLM Spk Sim | Velocidad CPU 1 hilo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline TinyVoca | 17,5 MB | 3,602 | 4,059 | — | — | -3,21 dB | — | 55,5x RT |
| Studio Ground Truth | — | 4,174 | 4,273 | — | — | -1,99 dB | — | — |
| Kartoffel-TinyVoca-v0.1 | 25,97 MB | 4,198 | 4,243 | — | — | -3,27 dB | — | 15,7x RT |
| Kartoffel-TinyVoca-v0.2 | 25,97 MB | 4,223 | 4,229 | 4,168 | 4,207 | -3,87 dB | 0,7568 | 15,7x RT |
| Kartoffel-TinyVoca-v0.3 | 25,97 MB | 4,391 | 4,422 | 4,397 | 4,403 | no disponible | no disponible | 15,7x RT (19,3x ONNX) |

La model card indica tambien un WER de 5,50% global y 8,20% en terminos tecnicos para v0.2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de TTS.

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo pesa 25,97 MB en safetensors y el vocoder ONNX 7,83 MB, por lo que cabe en cualquier dispositivo con unos pocos cientos de MB de RAM.
- **GPU recomendadas**: no aplica; el diseno esta optimizado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no es necesario.
- **Consumer GPU**: si, cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- **Opciones de despliegue**: PyTorch nativo, ONNX Runtime (vocoder incluido), integracion en aplicaciones Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- **Latencia y throughput**: 15,7x tiempo real en un solo hilo de CPU; 19,3x tiempo real con el vocoder ONNX. No se publican cifras de latencia absoluta en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca-v0.3 | 6,8M | 128 frames (1,37 s) | 4,403 UTMOS medio (suite alemana) | CC-BY-4.0 | Hugging Face, ONNX, CPU |
| TinyVoca baseline | 4,56M | no disponible | 3,602 UTMOS (low-male) | no disponible | rama `baseline` del mismo repo |
| Modelos TTS alemanes de mayor tamano (p. ej. Piper, Coqui) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos TTS alemanes en la informacion proporcionada; la comparativa se limita a las versiones del propio repositorio.

## Limitaciones y advertencias

- **Idioma unico**: solo soporta aleman; no hay capacidades multilingues.
- **Riesgo de alucinacion acustica**: como todo TTS neuronal, puede producir artefactos o prosodia incorrecta en textos fuera de dominio, especialmente con extranjerismos no vistos.
- **Cobertura de voces**: 74 voces, pero no se documenta la distribucion por genero, acento o edad; pueden existir sesgos de timbre.
- **Licencia CC-BY-4.0**: permite uso comercial con atribucion; es necesario citar al autor y mantener la licencia.
- **Ventana de prosodia limitada**: 128 frames (1,37 s) por segmento; textos largos deben trocearse y puede haber discontinuidades entre fragmentos.
- **Dependencia de G2P**: aunque `dizione` va incluido, la calidad en palabras extranjeras o nombres propios no esta garantizada.
- **Sin datos de benchmarks estandar**: no hay evaluaciones con metricas habituales (WER sobre corpus publicos, MOS humano independiente) mas alla de la suite propia del autor.
- **Version en desarrollo**: el repositorio mantiene ramas `v0.1`, `v0.2`, `v0.3` y `baseline`; conviene fijar la revision al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Rama v0.2: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca/tree/v0.2
- Rama v0.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca/tree/v0.1
- Rama baseline: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca/tree/baseline
- WavLM-base-plus (supervision): https://huggingface.co/microsoft/wavlm-base-plus
