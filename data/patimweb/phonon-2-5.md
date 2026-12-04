# patimweb/phonon-2.5

## Resumen

Phonon-2.5 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Fermion Research, distribuido en este repositorio por el usuario patimweb en dos formatos listos para producción: Core ML para macOS con Neural Engine y ONNX int8 para Windows y Linux sobre CPU. El modelo es un derivado de NVIDIA Parakeet TDT 0.6B v3, del que hereda arquitectura y tokenizador, y cubre 25 idiomas europeos. Su relevancia radica en que ofrece una alternativa multilingüe de código abierto (CC-BY-4.0) con un rendimiento medido superior al Parakeet v3 int8 original en alemán (3,1 % de WER frente a 6,2 %), lo que lo hace atractivo para transcripción local sin dependencia de servicios en la nube.

La arquitectura subyacente es un transducer TDT (Token-and-Duration Transducer) de aproximadamente 0,6 mil millones de parámetros, con encoder, decoder y joiner separados. El repositorio no contiene los pesos en formato nativo safetensors, sino las conversiones Core ML y ONNX, con un tamaño total de 1,0 GB. El contexto de audio, los datos exactos de entrenamiento y el número de tokens no se detallan en la información disponible.

El modelo está pensado para despliegue en el cliente (on-device) mediante sherpa-onnx y Core ML, lo que permite reconocimiento de voz offline en equipos de sobremesa y portátiles. La cuantización int8 solo afecta a los pesos, manteniendo las activaciones en fp32, lo que preserva la precisión del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), derivada de NVIDIA Parakeet TDT 0.6B v3; encoder + decoder + joiner |
| Parámetros totales | ~0,6 mil millones (heredado de Parakeet TDT 0.6B v3; no confirmado explícitamente en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 en pesos (per-channel), activaciones fp32; DynamicQuantizeLSTM en el decoder; Core ML nativo |
| Idiomas soportados | 25: en, es, fr, de, it, pt, nl, pl, ru, uk, ro, cs, sk, bg, hr, sv, da, fi, et, lv, lt, hu, sl, mt, el |
| Licencia | cc-by-4.0 (pesos); runtime Core ML Apache-2.0; grafo ONNX de sherpa-onnx (k2-fsa) |
| Formato de pesos | Core ML (macOS) y ONNX int8 (encoder, decoder, joiner, tokens.txt) |

## Arquitectura y entrenamiento

Phonon-2.5 emplea una arquitectura TDT (Token-and-Duration Transducer), un tipo de transducer RNN-T que predice conjuntamente tokens y duraciones, lo que acelera la decodificación frente a RNN-T clásico. El modelo se compone de tres redes: encoder acústico, decoder (predictor) y joiner. La conversión ONNX replica esta estructura como un transducer offline de sherpa-onnx, con el encoder y el joiner cuantizados a int8 solo en pesos (per-channel) y el decoder usando DynamicQuantizeLSTM. El repositorio confirma que los 625 tensores de pesos de Phonon-2.5 fueron emparejados por valor con el grafo de sherpa-onnx de Parakeet v3, y que el script `Scripts/phonon-onnx.py` reproduce los ficheros byte a byte.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO (poco habitual en ASR). El modelo base es NVIDIA Parakeet TDT 0.6B v3, también CC-BY-4.0, y Phonon-2.5 se presenta como un refinamiento de Fermion Research sobre esa base. La innovación técnica destacable es la conversión fiel a int8 con preservación de precisión: el WER medido en alemán baja de 6,2 % (Parakeet v3 int8) a 3,1 % (Phonon-2.5 ONNX int8), manteniendo 0,0 % en inglés.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en 25 idiomas europeos.
- Transcripción de audio en tiempo real o por lotes mediante transducer TDT.
- Ejecución on-device: Core ML con Neural Engine en Apple Silicon y ONNX en CPU para Windows y Linux.
- Modelo de solo ASR: no genera texto libre, no razona, no escribe código ni resuelve matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: 25 idiomas (mayoría de la UE más ucraniano y ruso).
- No dispone de modo thinking, visión ni audio generativo; es exclusivamente entrada de audio y salida de texto.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar audio de reuniones en cualquiera de los 25 idiomas soportados sin enviar datos a la nube, gracias a la ejecución on-device vía ONNX o Core ML.
- Subtitulado de vídeo offline: integración en pipelines de postproducción para generar subtítulos en múltiples idiomas europeos con un único modelo, reduciendo la necesidad de modelos separados por idioma.
- Dictado por voz en aplicaciones de escritorio: el formato Core ML con Neural Engine permite baja latencia en macOS para dictado en tiempo real dentro de la app DictaFlow.
- Asistentes de voz embebidos: despliegue en equipos sin GPU mediante sherpa-onnx en CPU, adecuado para kioscos, sistemas de atención al cliente o dispositivos de sobremesa.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de archivos de audio para construir índices de búsqueda textual en archivos corporativos multilingües.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos donde no se permite el envío de audio a servicios externos por motivos de privacidad.
- Análisis de llamadas de atención al cliente: transcripción local de grabaciones para extraer métricas y cumplir con requisitos de protección de datos (RGPD) al no salir el audio del dispositivo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de WER sobre 11 clips (7 en alemán, 4 en inglés):

| Modelo | Inglés (WER) | Alemán (WER) |
|---|---|---|
| Phonon-2.5 Core ML (original) | 0,0 % | 3,1 % |
| Phonon-2.5 ONNX int8 (esta conversión) | 0,0 % | 3,1 % |
| Parakeet v3 int8 (sherpa-onnx) | 0,0 % | 6,2 % |

No se han publicado resultados de benchmarks estándar (MLSU, Common Voice, FLEURS, etc.) en la información disponible. La muestra de 11 clips es muy reducida, por lo que estos datos deben interpretarse como una validación de la conversión, no como una evaluación exhaustiva.

## Requisitos de hardware

- VRAM estimada: no aplica para Core ML (usa Neural Engine y memoria unificada en Apple Silicon); para ONNX en CPU no requiere VRAM, solo RAM del sistema (el encoder int8 ocupa ~652 MB, el decoder ~12 MB y el joiner ~6 MB).
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está orientado a CPU (ONNX) y Neural Engine (Core ML). No se documenta soporte CUDA.
- Cabe en GPU consumer: no se documenta; el despliegue previsto es CPU y Apple Silicon, no GPU.
- Opciones de despliegue: sherpa-onnx (ONNX, Windows/Linux CPU), Core ML (macOS Apple Silicon), integración en la app DictaFlow.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | WER alemán (medido) |
|---|---|---|---|---|---|
| Phonon-2.5 (este repo) | ~0,6 B | 25 | Core ML, ONNX int8 | CC-BY-4.0 | 3,1 % |
| NVIDIA Parakeet TDT 0.6B v3 | ~0,6 B | 25 | NeMo, ONNX (vía sherpa-onnx) | CC-BY-4.0 | 6,2 % (int8) |
| Whisper large-v3 | ~1,55 B | ~99 | safetensors, GGUF, ONNX | MIT (código) / pesos con restricciones | no disponible en esta fuente |

La comparación con Whisper large-v3 no incluye WER medido en la información disponible; se incluye solo como referencia de categoría (ASR multilingüe). Phonon-2.5 se posiciona como una alternativa más ligera (~0,6 B frente a ~1,55 B) y con licencia permisiva CC-BY-4.0, aunque con menor cobertura idiomática (25 frente a ~99 idiomas).

## Limitaciones y advertencias

- Los benchmarks publicados se basan en solo 11 clips (7 alemán, 4 inglés); la evaluación es insuficiente para garantizar el rendimiento en producción ni en el resto de los 23 idiomas.
- No se documentan sesgos conocidos, pero al derivar de Parakeet v3 y entrenarse presumiblemente con datos europeos, puede tener peor rendimiento en acentos no europeos o en variedades dialectales.
- Riesgo de alucinación en ASR: aunque menor que en modelos generativos, los transducers pueden producir salidas erróneas en audio con ruido, solapamiento de hablantes o silencios largos.
- Limitación de contexto: no se especifica la longitud máxima de audio procesable por segmento; conviene validar con audio largo antes de producción.
- Restricciones de licencia: los pesos son CC-BY-4.0, lo que permite uso comercial con atribución a Fermion Research y a NVIDIA Parakeet TDT 0.6B v3. El runtime Core ML es Apache-2.0 y el grafo ONNX proviene de sherpa-onnx (k2-fsa), con su propia licencia en `onnx/LICENSE.txt`.
- El repositorio no incluye pesos en formato nativo safetensors ni el checkpoint de entrenamiento; solo las conversiones Core ML y ONNX.
- No se documenta soporte para GPU NVIDIA ni para despliegue con vLLM/TGI, al no ser un modelo generativo de texto.
- La fecha de creación del repositorio (2026-12-03) y el hecho de tener 0 descargas y 0 likes sugieren que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patimweb/phonon-2.5
- Modelo base: https://huggingface.co/FermionResearch/Phonon-2.5
- Versión Core ML de Fermion Research: https://huggingface.co/FermionResearch/Phonon-2.5-CoreML
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Grafo sherpa-onnx de Parakeet v3: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3
- Repositorio DictaFlow: https://github.com/patimweb-labs/dictaflow
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
