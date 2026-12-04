# Othmanqw12/fluent-kurdish-small

## Resumen

Fluent-kurdish-small es una conversion a formato CTranslate2 del modelo de reconocimiento automatico del habla (ASR) roshna whisper-kurdish-sorani, publicada por el usuario Othmanqw12. El modelo original deriva de la familia Whisper de OpenAI, especializada en transcripcion de audio a texto, y ha sido adaptado al kurdo sorani. La conversion a CTranslate2 permite su uso con faster-whisper, una implementacion optimizada para inferencia de baja latencia y alto rendimiento.

El repositorio tiene un tamano de 0,2 GB, coherente con la variante "small" de Whisper (aproximadamente 244 millones de parametros en su version original). Los pesos no han sido modificados respecto al modelo de origen: el autor indica explicitamente que solo cambia el formato. Esta pensado para alimentar la extension de subtitulos Fluent, segun la propia model card.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de despliegue para un modelo ASR de un idioma de bajos recursos (kurdo sorani) bajo licencia Apache-2.0, lo que facilita su integracion en productos. No obstante, la informacion publicada es muy escasa y no incluye metricas de calidad ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a CTranslate2 |
| Parametros totales | no disponible (variante "small" de Whisper, ~244 M en el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small original: ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible (CTranslate2 admite int8, int8_float16, float16, float32, pero el repo no especifica cual contiene) |
| Idiomas soportados | kurdo sorani (segun el nombre del modelo base); no se detalla el resto |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (modelo convertido para faster-whisper) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper en su variante "small", una arquitectura transformer encoder-decoder disenada para ASR multitarea. El encoder procesa espectrogramas Mel de audio y el decoder genera tokens de texto de forma autorregresiva. La conversion a CTranslate2 no altera los pesos: solo transforma el grafo y el formato para permitir inferencia optimizada (cuantizacion opcional, ejecucion en CPU/GPU con mayor throughput que la implementacion original de PyTorch).

No se dispone de informacion sobre el proceso de entrenamiento del modelo base roshna whisper-kurdish-sorani: no se indican horas de audio, composicion del dataset, si hubo fine-tuning desde un checkpoint Whisper multilingue ni si se aplicaron tecnicas de aumento de datos. Tampoco se documenta el proceso de conversion (tipo de cuantizacion, herramienta exacta, parametros de ctranslate2). Toda esta informacion figura como no disponible.

## Capacidades

- Transcripcion de audio a texto en kurdo sorani.
- Deteccion de actividad de voz y segmentacion por timestamps (heredadas de Whisper/faster-whisper).
- Generacion de subtitulos, segun el uso declarado en la extension Fluent.
- Ejecucion eficiente en CPU y GPU gracias al backend CTranslate2.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingues: no documentadas; el modelo esta orientado al kurdo sorani.
- Modo thinking, vision o audio generativo: no disponible.

## Casos de uso

- Subtitulado automatico de video en kurdo sorani: el modelo transcribe pistas de audio y genera subtitulos con marcas temporales, integrándose en pipelines de edicion o plataformas de video. Es su uso declarado (extension Fluent).
- Transcripcion de reuniones y entrevistas: con faster-whisper se puede procesar audio de forma casi en tiempo real en CPU, lo que facilita la generacion de actas en entornos sin GPU.
- Indexacion y busqueda de archivos de audio: convertir grabaciones a texto permite busqueda semantica y recuperacion de contenido en archivos historicos en kurdo.
- Accesibilidad: generar subtitulos para contenido educativo o institucional dirigido a hablantes de sorani.
- Prototipado rapido de aplicaciones ASR: al estar en formato CTranslate2 y bajo Apache-2.0, se puede desplegar en servicios propios sin friccion de licencia.
- Investigacion en idiomas de bajos recursos: servir como linea base para comparar con otros sistemas ASR en kurdo sorani, siempre que se validen sus metricas de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un Whisper small en float16 se situa tipicamente en torno a 1-2 GB, y menos de 1 GB con cuantizacion int8, aunque el repositorio no confirma la variante incluida.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para float16; A100, H100, RTX 4090 o RTX 3060 son suficientes y sobredimensionadas para esta variante.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: faster-whisper (CTranslate2), WhisperX sobre CTranslate2, servidores propios con la libreria ctranslate2. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluent-kurdish-small (este) | ~244 M (variante small) | audio de 30 s (heredado) | kurdo sorani | Apache-2.0 | Hugging Face |
| roshna whisper-kurdish-sorani | no disponible | audio de 30 s (heredado) | kurdo sorani | Apache-2.0 (segun la card) | Hugging Face |
| Whisper small (OpenAI) | 244 M | audio de 30 s | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper large-v3 (OpenAI) | 1.550 M | audio de 30 s | multilingue | MIT | Hugging Face, OpenAI |

La comparativa con otros modelos ASR especificos para kurdo sorani no esta disponible en la informacion proporcionada. Frente a Whisper small original, este modelo anade la adaptacion al sorani pero carece de documentacion sobre la mejora obtenida.

## Limitaciones y advertencias

- Informacion muy escasa: no hay metricas de WER, detalles de entrenamiento ni especificacion de la cuantizacion incluida, lo que impide evaluar su calidad real.
- Riesgo de alucinacion: los modelos Whisper pueden generar texto plausible en silencios o audio ruidoso; conviene aplicar deteccion de actividad de voz.
- Sesgos conocidos: no documentados; al derivar de Whisper, puede heredar sesgos del corpus original y un rendimiento desigual segun dialecto o acento.
- Limitaciones de idioma: orientado al kurdo sorani; no se garantiza calidad en kurdo kurmanji ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y citar correctamente la cadena de derivacion.
- Caveat de produccion: al ser una conversion de formato, la responsabilidad de validacion recae en el integrador; no hay garantia del autor sobre el rendimiento en dominios concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Othmanqw12/fluent-kurdish-small
- Modelo base citado (roshna whisper-kurdish-sorani): no disponible como URL verificada en la informacion proporcionada
- faster-whisper (backend CTranslate2): https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Whisper (OpenAI): https://github.com/openai/whisper
