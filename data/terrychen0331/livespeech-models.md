# terrychen0331/livespeech-models

## Resumen

LiveSpeech models es un repositorio de artefactos derivados publicado por el usuario terrychen0331 en Hugging Face, pensado como soporte para LiveSpeech, un intérprete offline chino-inglés. No se trata de un modelo entrenado desde cero, sino de dos ficheros ONNX obtenidos a partir de modelos existentes con licencia Apache-2.0: un codificador BERT chino con cuantización int8 y un joiner de un sistema ASR streaming bilingüe zh-en modificado para emitir únicamente caracteres latinos.

El valor del repositorio es de ingeniería de despliegue: empaqueta en formato ONNX optimizado para sherpa-onnx dos piezas necesarias para un pipeline de traducción de voz offline. El primer fichero expone la cabeza de masked-LM de bert-base-chinese en ONNX con cuantización dinámica int8; el segundo toma el joiner de sherpa-onnx-streaming-zipformer-bilingual-zh-en-2023-02-20 y le aplica un sesgo constante de -1e4 sobre cada logit de carácter Han, de modo que el decodificador solo puede producir inglés.

Es relevante para desarrolladores que necesiten componentes ligeros y ejecutables en CPU para interpretación de voz bidireccional sin conexión, con un tamaño de repositorio de 0,2 GB y licencia Apache-2.0 compatible con uso comercial. No hay información sobre parámetros totales, contexto ni idiomas declarados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) para el componente de lenguaje; Zipformer streaming para el componente ASR |
| Parametros totales | no disponible (repo de 0,2 GB con dos ficheros ONNX int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (ONNX) |
| Idiomas soportados | chino e inglés (el joiner modificado restringe la salida a inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El repositorio no incluye entrenamiento propio. El fichero `bert-base-chinese-int8/int8.onnx` deriva de google-bert/bert-base-chinese, un transformer encoder de 12 capas y 768 dimensiones ocultas con vocabulario chino; se exportó la cabeza de masked-LM a ONNX y se aplicó cuantización dinámica int8. El segundo fichero, `asr/joiner-epoch-99-avg-1.en-only.int8.onnx`, deriva del joiner del sistema sherpa-onnx-streaming-zipformer-bilingual-zh-en-2023-02-20, basado en la arquitectura Zipformer de k2-fsa / Next-gen Kaldi, y se modificó añadiendo un sesgo constante de -1e4 a cada logit de carácter Han.

No se dispone de información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de decodificación más allá de la modificación del joiner y la exportación a ONNX para inferencia con sherpa-onnx.

## Capacidades

- Masked language modeling en chino mediante la cabeza de BERT exportada a ONNX.
- Reconocimiento de voz streaming bilingüe zh-en en el pipeline original; el joiner redistribuido fuerza salida exclusivamente en inglés.
- Ejecución offline en CPU mediante sherpa-onnx, sin dependencia de servicios en la nube.
- Integración en pipelines de intérprete zh↔en (LiveSpeech).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a chino e inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible más allá del componente ASR.

## Casos de uso

- Interpretación de voz offline zh↔en: el par de ficheros permite montar un pipeline de reconocimiento y traducción sin conexión usando sherpa-onnx, adecuado para entornos con red restringida.
- Subtitulado en tiempo real de audio en inglés: el joiner modificado restringe la salida a caracteres latinos, lo que simplifica la transcripción cuando el audio contiene mezcla de idiomas.
- Aplicaciones de accesibilidad en dispositivos de bajos recursos: la cuantización int8 y el formato ONNX permiten ejecución en CPU sin GPU dedicada.
- Procesamiento de lenguaje chino en local: la cabeza masked-LM de BERT chino puede usarse para tareas de relleno de huecos o puntuación en pipelines propios.
- Prototipado de asistentes de voz embebidos: el tamaño de 0,2 GB facilita el despliegue en dispositivos edge.
- Investigación en ASR bilingüe: sirve como referencia de cómo modificar un joiner Zipformer para restringir el alfabeto de salida.
- Integración en herramientas de transcripción de reuniones: combinado con un VAD y un decoder sherpa-onnx, permite transcribir audio en inglés de forma local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, los ficheros int8 ocupan una fracción de los 0,2 GB del repositorio.
- GPU recomendadas: no disponible; el formato ONNX y sherpa-onnx están orientados a CPU.
- Cabe en GPU consumer: sí, por tamaño, aunque no se documentan requisitos específicos.
- Opciones de despliegue: sherpa-onnx (principal), ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiveSpeech models (este repo) | no disponible | no disponible | Apache-2.0 | ONNX int8 | Artefactos derivados para intérprete offline zh↔en |
| google-bert/bert-base-chinese | ~110 M (estimado, no confirmado en la información) | no disponible | Apache-2.0 | safetensors / PyTorch | Modelo original del que deriva el componente de lenguaje |
| sherpa-onnx-streaming-zipformer-bilingual-zh-en-2023-02-20 | no disponible | no disponible | Apache-2.0 | ONNX | Sistema ASR original del que deriva el joiner |

## Limitaciones y advertencias

- No es un modelo entrenado: son artefactos derivados, por lo que no debe evaluarse como un modelo base.
- El joiner modificado solo puede emitir inglés; no sirve para transcripción en chino.
- No se declaran idiomas en los metadatos de Hugging Face; la información proviene de la model card.
- Sin datos de benchmarks, no es posible comparar su precisión con alternativas.
- Riesgo de sesgos heredados de bert-base-chinese y del sistema Zipformer original.
- Riesgo de alucinación en la cabeza masked-LM, inherente a BERT.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor de los modelos originales (Google; k2-fsa / Next-gen Kaldi) permanecen con sus autores.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.
- No hay información sobre latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/terrychen0331/livespeech-models
- Modelo original BERT chino: https://huggingface.co/google-bert/bert-base-chinese
- Sistema ASR original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-bilingual-zh-en-2023-02-20
- Licencia Apache-2.0: http://www.apache.org/licenses/LICENSE-2.0
