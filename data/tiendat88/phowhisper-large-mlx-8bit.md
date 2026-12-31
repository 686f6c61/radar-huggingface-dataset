# Tiendat88/PhoWhisper-large-mlx-8bit

## Resumen

PhoWhisper-large-mlx-8bit es una cuantizacion de 8 bits del modelo vinai/PhoWhisper-large, un sistema de reconocimiento automatico del habla (ASR) especializado en vietnamita. La conversion la ha realizado el usuario Tiendat88, un tercero de la comunidad sin relacion con VinAI, y esta empaquetada en formato MLX para ejecutarse en Mac con chip Apple mediante la libreria mlx-whisper.

El modelo parte de la arquitectura Whisper-large de OpenAI (transformer encoder-decoder) reajustada y entrenada por VinAI especificamente para vietnamita. La versión cuantizada ocupa 1,64 GB en disco frente a los 3,08 GB de la version de 16 bits, y reduce el pico de memoria en inferencia de 3,9 GB a 2,5 GB, con una degradacion minima de la tasa de error de palabra (WER). Es relevante hoy porque permite inferencia local de ASR vietnamita en portatiles Apple sin GPU dedicada, manteniendo una precision practicamente identica a la del modelo original.

La cuantizacion afecta unicamente a las capas Linear y Embedding con `group_size=64`; el resto de los tensores se mantiene en 16 bits. El autor reporta mejoras tanto en velocidad como en huella de memoria y advierte de temprana madurez: 0 descargas y 0 likes en el momento de la ficha, lo que sugiere un uso limitado y poca validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de 30 segundos estandar de Whisper, no confirmada en la model card) |
| Tipos de cuantizacion | 8-bit; cuantizadas Linear y Embedding (`group_size=64`), resto en 16-bit |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD 3-Clause |
| Formato de pesos | MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper-large de OpenAI, un transformer encoder-decoder de tipo seq2seq disenado para transcripcion de audio en ventanas de 30 segundos. Sobre esta base, VinAI publico PhoWhisper en el track Tiny Papers de ICLR 2024 con un entrenamiento especifico para vietnamita, que incluye la adaptacion del vocabulario y la optimizacion sobre corpus en lengua vietnamita.

La cuantizacion aplicada en esta version (8 bits) es post-entrenamiento, no requiere reentrenamiento y afecta solo a capas Linear y Embedding. La ficha del autor indica que las capas restantes permanecen en 16 bits, lo que reduce el impacto en la precision. No se reportan datos de entrenamiento adicional, numero de tokens vistos ni tecnicas de RLHF/DPO dentro de esta informacion. La innovacion principal es la propia cuantizacion MLX, pensada para aprovechar la memoria unificada y el backend Metal de los chips Apple.

## Capacidades

- Reconocimiento automatico del habla en vietnamita.
- Transcripcion de audio con ventana estandar de Whisper (30 segundos por segmento, no confirmado explicitamente).
- Salida de texto plano con la transcripcion completa (no se documenta salida de timestamps ni segmentacion en la model card).
- Inferencia local en hardware Apple silicon usando Metal via MLX.
- No soporta (segun la documentacion disponible) vision, tool calling, agentes, razonamiento multi-paso ni generacion de codigo; es un modelo puramente ASR.
- Capacidad multilingue: limitada al vietnamita (`language: vi`).
- Modo de decodificacion greedy (`temperature=0`) recomendado por el autor para evaluacion.

## Casos de uso

- Transcripcion de reuniones y entrevistas en vietnamita en un Mac: el modelo corre localmente con 2,5 GB de pico de memoria y ~12,5x tiempo real, lo que permite procesar grabaciones largas sin depender de la nube.
- Subtitulado de contenido audiovisual vietnamita orientado a produccion editorial: la transcripcion se puede integrar en un pipeline de postproduccion ejecutado en un Mac mini o MacBook Pro.
- Asistentes de voz locales en vietnamita: al ejecutarse en MLX sobre Apple silicon, sirve como frontend ASR en aplicaciones de escritorio que no envian audio a servidores externos.
- Digitalizacion de archivos orales (podcasts, archivos historicos) con foco en privacidad: la cuantizacion reduce el coste de memoria y el modelo corre offline.
- Herramientas de accesibilidad para hablantes de vietnamita: transcripcion en tiempo cuasi-real de clases o ponencias con hardware consumer.
- Investigacion en ASR de bajo recurso: es un punto de partida cuantizado util para comparar tecnicas de cuantizacion en MLX sobre un modelo Whisper entrenado para vietnamita.

## Benchmarks y rendimiento

Resultados reportados por el autor de la conversion. WER en %,越低 mejor; 300 clips aleatorios por conjunto (FLEURS vi y Common Voice 17 vi). Decodificacion greedy, `language="vi"`, sin puntuacion, en minusculas y con marcas de tono unificadas.

| Version | Tamano | FLEURS vi (WER %) | Common Voice 17 vi (WER %) | Memoria pico | Velocidad |
|---|---|---|---|---|---|
| 16-bit MLX (sin cuantizar) | 3,08 GB | 9,06 | 8,27 | 3,9 GB | 11,0x |
| 8-bit MLX (esta version) | 1,64 GB | 9,24 | 8,18 | 2,5 GB | 12,5x |
| 4-bit MLX | 0,88 GB | 9,58 | 9,26 | 1,8 GB | 14,1x |

Diferencias de WER respecto a 16 bits con intervalo de confianza del 95 % (bootstrap emparejado):

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0,03 a +0,52 | -0,23 a 0,00 |
| 4-bit | -0,14 a +1,17 | +0,27 a +1,79 |

La velocidad se expresa como multiplo del tiempo real, medida sobre 40 clips de FLEURS en un M3 Max de 64 GB con otras aplicaciones abiertas. El autor advierte de que el WER de FLEURS esta inflado porque el modelo escribe numeros con letras mientras que las referencias de FLEURS usan digitos.

## Requisitos de hardware

- VRAM/ memoria unificada estimada para inferencia: ~2,5 GB de pico en 8-bit, ~3,9 GB en 16-bit y ~1,8 GB en 4-bit (datos del autor).
- GPU recomendadas: chips Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con backend Metal via MLX; el autor midio en un M3 Max de 64 GB.
- Compatibilidad con consumer GPU NVIDIA/AMD: no disponible; MLX esta disenado para Apple silicon y no esta pensado para GPUs discretas.
- Opciones de despliegue: `mlx-whisper` via pip (requiere `ffmpeg`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque MLX no es compatible con esos motores.
- Latencia y throughput: 12,5x tiempo real en la medicion del autor con M3 Max; el rendimiento en chips M1/M2 basicos no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER vi (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/PhoWhisper-large-mlx-8bit | no disponible (Whisper-large, ~1,55B estimados) | ventana estandar Whisper (no confirmada) | 9,24 FLEURS vi / 8,18 CV17 vi | BSD 3-Clause | HF, MLX |
| Tiendat88/PhoWhisper-large-mlx-4bit | no disponible | no disponible | 9,58 FLEURS vi / 9,26 CV17 vi | BSD 3-Clause | HF, MLX |
| vinai/PhoWhisper-large (original 16-bit) | no disponible | no disponible | 9,06 FLEURS vi / 8,27 CV17 vi | BSD 3-Clause | HF |
| vinai/PhoWhisper-medium | no disponible | no disponible | no disponible | BSD 3-Clause (probable, no confirmado) | HF |

El modelo comparable mas directo es la version 4-bit del mismo autor, con menor huella (0,88 GB) pero peor WER en Common Voice 17 (9,26 frente a 8,18). Frente al PhoWhisper-large original en 16-bit, la version 8-bit sacrifica ~0,18 puntos de WER en FLEURS a cambio de casi la mitad del espacio y un 35 % menos de memoria pico.

## Limitaciones y advertencias

- Fuerte en vietnamita; nombres propios y palabras de origen extranjero se transcriben a menudo de forma fonetica, lo que provoca errores.
- No evaluado en entornos ruidosos, con varios hablantes solapados ni en audio telefonico; estos escenarios pueden degradar la calidad.
- El ajuste `condition_on_previous_text=False` es importante: en pruebas del autor con un audio de 2:39, el comportamiento por defecto produjo resultados notablemente peores en algunos casos.
- El WER de FLEURS puede estar inflado por la diferencia entre la salida del modelo (numeros con letras) y las referencias (numeros con digitos).
- Licencia BSD 3-Clause: permite uso comercial con atribucion; el autor pide citar el paper de PhoWhisper (ICLR 2024).
- El modelo es una conversion comunitaria no oficial de VinAI; no existe respaldo de VinAI ni garantias de mantenimiento.
- Reputacion y uso muy limitados: 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente.
- Solo vietnamita; no sirve para otros idiomas sin un modelo distinto.
- Requiere `ffmpeg` en el entorno para decodificar formatos de audio.
- Riesgo de alucinacion en tramos sin voz o con musica: Whisper tiende a inventar texto en silencios prolongados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/PhoWhisper-large-mlx-8bit
- Version 4-bit del mismo autor: https://huggingface.co/Tiendat88/PhoWhisper-large-mlx-4bit
- Modelo base: https://huggingface.co/vinai/PhoWhisper-large
- Libreria mlx-whisper: https://pypi.org/project/mlx-whisper/
- Paper PhoWhisper (ICLR 2024 Tiny Papers): https://arxiv.org/abs/2402.17913 (referencia habitual; no verificada en la informacion proporcionada)
- Referencia Whisper (OpenAI): https://github.com/openai/whisper (no presente en la model card)
