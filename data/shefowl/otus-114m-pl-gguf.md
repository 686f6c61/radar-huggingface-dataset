# shefowl/otus-114m-pl-GGUF

## Resumen

Otus 114M es un modelo de reconocimiento automático del habla (ASR) en streaming para polaco, desarrollado por el usuario shefowl. Esta ficha corresponde a la versión cuantizada en GGUF del modelo original `shefowl/otus-114m-pl`, pensada para ejecutarse con NeMo-Speech.cpp, un runtime basado en ggml que ofrece CLI, servidor HTTP/WebSocket y gRPC compatible con Riva.

El modelo resuelve transcripción de voz en tiempo real con baja latencia, orientado a despliegue on-device y en servidor. Con 119.919.472 parámetros (aproximadamente 114M), es lo bastante pequeño para caber en GPUs de consumo e incluso en hardware embebido, manteniendo un compromiso entre precisión y recursos.

Su relevancia radica en que permite transcripción en streaming de polaco con look-ahead configurable (ajustado a 560 ms, es decir, 6 frames de 80 ms), y ofrece múltiples cuantizaciones (desde F16 de 252 MB hasta Q4_K de 96 MB) que facilitan su integración en aplicaciones de dictado, atención al cliente o procesamiento de audio en directo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (RNN-T) en streaming, según la referencia a decodificación greedy de transductores y a `rnnt_right_context`; detalles internos no disponibles |
| Parametros totales | 119.919.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el look-ahead de streaming se configura en frames de 80 ms (valor recomendado: 6 frames = 560 ms) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | Polaco (pl) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica que Otus es un modelo de reconocimiento de voz en streaming de tipo transductor (RNN-T), con un decodificador greedy en NeMo-Speech.cpp y un parámetro de look-ahead (`rnnt_right_context`) medido en frames de 80 ms. El modelo está ajustado y medido para un look-ahead de 560 ms (6 frames). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Una innovación destacable del modelo original es su decodificador con fusión de modelo de lenguaje (LM), que reduce el WER de forma significativa (por ejemplo, en FLEURS de 12.4% a 8.7%). Sin embargo, esta versión GGUF para NeMo-Speech.cpp decodifica de forma greedy y, por tanto, se ejecuta sin el LM integrado. Además, no requiere priming de silencio al inicio del stream, a diferencia del paquete int8 de sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla en polaco, en modo streaming.
- Transcripción de ficheros de audio y de micrófono en directo mediante la CLI de NeMo-Speech.cpp.
- Despliegue como servidor HTTP/WebSocket y gRPC compatible con Riva.
- Look-ahead configurable (0, 1, 6 o 13 frames de 80 ms) para ajustar latencia frente a precisión.
- Ejecución on-device gracias a las cuantizaciones de 96 a 252 MB.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio distinto al ASR o modo de razonamiento.

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio o móviles: el modelo puede transcribir voz a texto con un look-ahead de 560 ms y un peso de 96-159 MB, adecuado para ejecución local sin conexión.
- Atención al cliente telefónica en polaco: integrado como servidor gRPC compatible con Riva, permite transcribir llamadas en streaming y alimentar sistemas de análisis o agentes conversacionales.
- Subtitulado y transcripción de reuniones: con la CLI o el servidor WebSocket se puede procesar audio en directo y generar transcripciones con latencia inferior a un segundo.
- Documentación clínica dictada: los benchmarks del modelo original muestran un WER del 17.0% en dictado médico con q8_0, lo que lo hace viable para borradores que luego revisa un profesional.
- Procesamiento de entrevistas y charlas de negocio: el modelo está evaluado en estos dominios (WER del 16.1% en entrevistas y 23.0% en charlas de negocio con q8_0) y puede integrarse en pipelines de transcripción por lotes.
- Asistentes de voz embebidos en dispositivos con recursos limitados: la cuantización Q4_K (96 MB) permite ejecutar el modelo en hardware con poca memoria, manteniendo un WER de 12.5% en FLEURS.
- Análisis de audio en el borde (edge computing) para aplicaciones de accesibilidad: transcripción local de voz a texto en polaco sin enviar datos a la nube.

## Benchmarks y rendimiento

Word error rate (%), con look-ahead de 560 ms, sobre conjuntos de test completos, según la model card:

| Modelo / cuantizacion | FLEURS | Dictado medico | Charlas de negocio | Entrevistas |
|---|---:|---:|---:|---:|
| q8_0 | 12.4 | 17.0 | 23.0 | 16.1 |
| q4_k | 12.5 | 17.9 | 23.2 | 16.4 |
| Paquete int8 sherpa-onnx, greedy | 12.8 | 17.3 | 23.7 | 15.8 |
| Paquete int8 sherpa-onnx, con LM | 8.7 | 11.3 | 21.5 | 14.8 |

Según la model card, f16, q6_k y q5_k coinciden con q8_0 dentro del margen de ruido en una comprobación de 60 clips. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.1-0.3 GB según cuantización (Q4_K 96 MB, Q8_0 159 MB, F16 252 MB), más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en GPUs de consumo como RTX 3060, RTX 4090 o incluso iGPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna; también es viable en CPU.
- Opciones de despliegue: NeMo-Speech.cpp (CLI, servidor HTTP/WebSocket, gRPC compatible con Riva). Para el decodificador con LM fusionado, el paquete int8 de sherpa-onnx del repositorio principal.
- Latencia y throughput estimados: no disponibles; el look-ahead mínimo configurable es de 80 ms (0 frames) y el recomendado de 560 ms (6 frames).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento (FLEURS, WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Otus 114M (GGUF, q8_0) | 119.919.472 | Streaming, look-ahead 560 ms | 12.4% | CC BY 4.0 | Hugging Face |
| Otus 114M (int8 sherpa-onnx, con LM) | 119.919.472 | Streaming | 8.7% | CC BY 4.0 | Hugging Face (repo principal) |
| Otras alternativas ASR en polaco | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta polaco; no está entrenado para otros idiomas.
- Esta versión GGUF decodifica de forma greedy sin el modelo de lenguaje integrado, lo que empeora el WER respecto a la versión con LM (12.4% frente a 8.7% en FLEURS).
- El WER es notablemente más alto en dominios específicos como charlas de negocio (23.0%) o dictado médico (17.0%), por lo que en producción conviene revisión humana o adaptación al dominio.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto plausible en segmentos de audio ambiguos o con ruido.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- No se dispone de información sobre sesgos específicos del modelo.
- El look-ahead recomendado (560 ms) introduce una latencia mínima en aplicaciones en tiempo real; valores menores pueden degradar la precisión.

## Enlaces

- Hugging Face (esta versión GGUF): https://huggingface.co/shefowl/otus-114m-pl-GGUF
- Modelo base: https://huggingface.co/shefowl/otus-114m-pl
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
