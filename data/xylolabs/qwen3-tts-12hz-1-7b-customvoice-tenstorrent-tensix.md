# Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo original, desarrollado por el equipo Qwen de Alibaba, resuelve la conversion de texto a voz (text-to-speech) con soporte de voces predefinidas y deteccion automatica de idioma.

La contribucion de Xylolabs no es un nuevo modelo de TTS, sino un proceso de cuantizacion con formatos de coma flotante por bloques (block floating point, BFP) orientado al hardware Tensix, distribuido en dos variantes: BFP4 y BFP8. El objetivo es permitir la inferencia de un modelo de 1.700 millones de parametros en NPUs de Tenstorrent, un hardware alternativo a las GPU convencionales, reduciendo el peso del repositorio a aproximadamente 4 GB por carpeta.

La relevancia actual radica en la portabilidad de modelos generativos de audio hacia aceleradores especializados. La licencia Apache 2.0 del modelo base y de esta adaptacion facilita su uso comercial, aunque el ecosistema de ejecucion (tensix-runner) y la validacion publicada son todavia muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-TTS (text-to-speech); cuantizacion BFP para Tensix NPU |
| Parametros totales | 1.7B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para cabezas y proyecciones selectivas |
| Idiomas soportados | no disponible (el modelo base soporta deteccion automatica de idioma, sin lista publicada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`, ~3996 MiB cada una) |

## Arquitectura y entrenamiento

El modelo base es un sistema de sintesis de voz de Qwen con un componente "talker", un "code predictor" y un decodificador de tokenizador de voz (speech tokenizer decoder). La adaptacion de Xylolabs no reentrena el modelo: aplica cuantizacion GPTQ sobre las proyecciones de atencion y MLP del talker y del code predictor, y sobre las proyecciones del transformer del decodificador del tokenizador de voz.

En la carpeta `bfp4/` las proyecciones de atencion y MLP del talker se almacenan en bfloat4_b, mientras que las del code predictor y del decodificador del tokenizador de voz usan bfloat8_b; las cabezas (codec head del talker, proyeccion de texto, proyeccion y LM heads del code predictor) permanecen en bf16. La carpeta `bfp8/` eleva las proyecciones del talker a bfloat8_b manteniendo el resto igual. La calibracion GPTQ para `bfp4/` se realizo con textos en ingles (`calib_en` y `calib2_en`, fijados por SHA-256 y no incluidos en el repositorio) ejecutados a traves de la referencia `qwen-tts` 0.1.1. No se detalla el volumen de datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de texto a voz (text-to-speech) a partir de texto de entrada.
- Seleccion de voz integrada mediante el parametro `--speaker` (voces predefinidas del modelo CustomVoice).
- Deteccion automatica de idioma, con posibilidad de forzar idioma mediante `--language`.
- Generacion de audio en formato WAV como salida.
- Ejecucion sobre NPU Tensix de Tenstorrent mediante el runner `tensix-runner`.
- Dos niveles de precision (BFP4 y BFP8) para ajustar consumo y fidelidad.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Generacion de locuciones para audiolibros y contenido editorial: el modelo permite sintetizar texto largo con una voz consistente seleccionada por `--speaker`, adecuado para produccion por lotes en hardware Tensix.
- Asistentes de voz en dispositivos con NPU Tenstorrent: al ejecutarse sobre aceleradores de bajo consumo, encaja en escenarios embebidos donde no se dispone de GPU dedicada.
- Prototipado de interfaces conversacionales: la deteccion automatica de idioma simplifica la generacion de respuestas habladas en aplicaciones multilingues sin configuracion manual.
- Generacion de avisos y notificaciones habladas: la variante BFP8 ofrece mayor fidelidad para mensajes cortos en sistemas de megafonia o alertas automatizadas.
- Investigacion en cuantizacion de modelos de audio: sirve como referencia para estudiar el impacto de BFP4 frente a BFP8 en la calidad percibida de la voz sintetizada.
- Evaluacion de portabilidad de modelos generativos a hardware alternativo: util para equipos que comparan el rendimiento de NPUs Tensix frente a GPU en cargas de TTS.
- Generacion de voces para videojuegos o demos interactivas: la seleccion de hablante predefinido permite asignar voces distintas a personajes sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es una comprobacion de rejilla (grid check) que verifica la lectura exacta de las 900 tensores de cada carpeta en un host x86_64; no se aportan metricas de calidad de audio (MOS, WER) ni de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: NPU de Tenstorrent con arquitectura Tensix (no se especifica el modelo concreto de tarjeta).
- Host de validacion: CPU x86_64, usado unicamente para las comprobaciones de rejilla.
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en memoria de la NPU Tensix. El peso por carpeta es de aproximadamente 3996 MiB (unos 4 GB).
- GPU consumer: no es el destino de esta version; no se documenta compatibilidad con CUDA ni con GPU de consumo.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner), con descarga via `hf download` incluyendo la carpeta `bfp4/*` o `bfp8/*`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix | 1.7B | no disponible | NPU Tensix | apache-2.0 | Hugging Face (repo de 7 GB) |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1.7B | no disponible | GPU/CPU convencional | apache-2.0 | Hugging Face |
| Otros modelos TTS open source de tamano similar | no disponible | no disponible | GPU/CPU | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion publicada se limita a una comprobacion de integridad de tensores; no hay evaluacion de calidad de la voz sintetizada ni comparacion con el modelo base en fidelidad.
- La calibracion GPTQ de la variante BFP4 se realizo solo con textos en ingles, lo que puede degradar la calidad en otros idiomas.
- El modelo esta disenado exclusivamente para NPUs Tensix; no es utilizable directamente en GPU CUDA ni en CPU convencional sin conversion adicional.
- El ecosistema de ejecucion (`tensix-runner`) es propio de Xylolabs y su madurez y soporte no estan documentados.
- Riesgo de alucinacion acustica y artefactos propios de la cuantizacion agresiva a 4 bits en las proyecciones del talker.
- No se publica lista de idiomas soportados ni cobertura linguistica verificada.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE por las condiciones heredadas del modelo base y de la calibracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/7c3ff1b
- Runner de ejecucion (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix/blob/main/LICENSE
