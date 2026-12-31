# nitpicky-app/pocket-tts-english

## Resumen

Pocket TTS English (nitpicky-app/pocket-tts-english) es un paquete de ficheros ONNX cuantizados a 8 bits del modelo de síntesis de voz Pocket TTS de Kyutai, distribuido por el desarrollador de la aplicación Nitpicky para su función "Read aloud". No es un modelo entrenado por nitpicky-app: el autor declara explícitamente que se trata de una copia sin modificar de artefactos generados por terceros, alojada en un único repositorio para simplificar las descargas de sus aplicaciones.

El interés practico del paquete reside en su tamaño y requisitos: aproximadamente 200 MB de repositorio (unos 180 MB de pesos y voces), inferencia sobre CPU sin GPU y audio de salida a 24 kHz, con nueve voces predefinidas en inglés. La arquitectura subyacente corresponde al modelo base kyutai/pocket-tts, exportado a ONNX en int8 y acompañado de los ficheros de decodificador y tokenizador necesarios para la síntesis completa.

Es relevante para desarrolladores que necesitan TTS local en cliente, sin servicios en la nube, con licencia CC BY 4.0 y un conjunto de voces cuyo origen y licencia están documentados de forma trazable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz basado en el modelo base kyutai/pocket-tts (flow matching con decodificador Mimi y acondicionamiento de texto); exportación en componentes ONNX separados |
| Parametros totales | No disponible (repo de 0,2 GB; ~180 MB de ficheros en 8 bits según la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int8 (ficheros con sufijo `_int8.onnx`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY 4.0 (voces: CC BY 4.0 y CC0) |
| Formato de pesos | ONNX (int8) + safetensors (un fichero por voz) + `tokenizer.model` |

Componentes declarados en la model card:

| Fichero | Funcion |
|---|---|
| `flow_lm_main_int8.onnx`, `flow_lm_flow_int8.onnx` | Modelo de voz |
| `text_conditioner_int8.onnx`, `tokenizer.model` | Procesamiento del texto |
| `mimi_decoder_int8.onnx` | Conversion a audio |
| `*.safetensors` | Un fichero por voz |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de número de parámetros del modelo base kyutai/pocket-tts en la información proporcionada. Lo que sí se documenta es la descomposición en componentes del export ONNX: un módulo de flow LM principal, un módulo de flow, un acondicionador de texto, un decodificador Mimi y un tokenizador; la combinación de estos artefactos produce audio a 24 kHz.

Tampoco se documentan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas del modelo original. La model card indica que se trata de una copia sin cambios del export de KevinAHM/pocket-tts-onnx (revisión `58a6d00c`) y de las voces de kyutai/pocket-tts-without-voice-cloning (revisión `a7056f50`), por lo que cualquier ajuste o cuantización proviene de esos terceros y no de nitpicky-app.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con salida de audio a 24 kHz.
- Inferencia en CPU, sin necesidad de GPU, con un paquete de unos 180 MB.
- Nueve voces predefinidas: Anna, Vera, Fantine, Paul, Eponine, George y Jane (corpus VCTK, CSTR, Universidad de Edimburgo, CC BY 4.0); Alba (interpretada por Alba MacKenna para Kyutai, CC BY 4.0); y Bill Boerst (LibriVox, CC0).
- Ejecución en formato ONNX int8, compatible con runtimes ONNX en cliente.
- No se documentan capacidades de clonación de voz: el origen de las voces es el repositorio `pocket-tts-without-voice-cloning`.
- No se documentan soporte de tool calling, agentes, razonamiento multietapa, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura en voz alta dentro de una aplicación de escritorio o móvil: el paquete está pensado exactamente para la función "Read aloud" de la app Nitpicky, y su tamaño (~180 MB) y su ejecución en CPU permiten distribuirlo sin depender de un servicio de TTS en la nube.
- Accesibilidad en aplicaciones de lectura o correo: convertir texto de interfaz o artículos en audio a 24 kHz en el propio dispositivo, con varias voces seleccionables por el usuario y sin enviar contenido a terceros.
- Asistentes locales con privacidad estricta: integrar el decodificador Mimi y los modelos ONNX en un pipeline de voz que no salga del equipo, por ejemplo en herramientas de notas o dictado personal.
- Generación de audio para prototipos y pruebas de producto: nueve voces con licencias documentadas (CC BY 4.0 y CC0) permiten generar avisos, contenidos de demostración o narraciones internas sin negociar licencias adicionales.
- Narrativa de contenido de dominio público en inglés: la voz Bill Boerst procede de LibriVox (CC0), lo que simplifica la publicación de audiolibros o lectura de textos de dominio público con atribución únicamente al modelo.
- Integración en pipelines de CI o servidores sin GPU: al ejecutarse sobre CPU con ONNX int8, puede usarse para generar locuciones en procesos de build o en entornos contenedorizados de bajo coste.
- Evaluación y comparación de cuantizaciones: al estar separados los módulos `_int8.onnx`, es un punto de partida práctico para medir calidad y latencia del export int8 frente a otras variantes del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas de MOS, WER, latencia ni comparaciones numéricas con otros sistemas de TTS.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está diseñado para ejecutarse en CPU; no se proporcionan cifras de memoria RAM necesaria.
- GPU recomendadas: no se documentan; el caso de uso declarado es CPU.
- Cabe en GPU de consumo: irrelevante para el caso de uso principal; el paquete es de unos 180 MB en 8 bits.
- Opciones de despliegue: runtime de ONNX (por ejemplo ONNX Runtime) sobre los ficheros `flow_lm_main_int8.onnx`, `flow_lm_flow_int8.onnx`, `text_conditioner_int8.onnx` y `mimi_decoder_int8.onnx`, junto con `tokenizer.model` y los safetensors de voz. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto generativo.
- Latencia y throughput: no disponibles.
- Frecuencia de muestreo de salida: 24 kHz.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento del modelo base ni de alternativas, por lo que la comparación se limita a características estructurales.

| Modelo | Tipo | Formato | Tamaño | Idiomas | Licencia | Inferencia en CPU |
|---|---|---|---|---|---|---|
| nitpicky-app/pocket-tts-english | TTS (export ONNX int8 de kyutai/pocket-tts) | ONNX int8 + safetensors | ~180 MB | Inglés | CC BY 4.0 | Sí |
| kyutai/pocket-tts (modelo base) | TTS | Formatos originales del autor | No disponible | No disponible | CC BY 4.0 | No disponible |
| KevinAHM/pocket-tts-onnx | Export ONNX del base | ONNX | No disponible | No disponible | CC BY 4.0 | No disponible |
| kyutai/pocket-tts-without-voice-cloning | Voces/artefactos asociados | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de cobertura multilingüe.
- Es una copia sin modificar de artefactos de terceros: los posibles fallos del export ONNX, de la cuantización int8 o de las voces deben reportarse a los autores originales, no a nitpicky-app.
- No se han publicado métricas de calidad (MOS, inteligibilidad, WER) ni benchmarks que permitan estimar la pérdida de calidad derivada de la cuantización int8.
- No se documenta la longitud máxima de texto por petición ni el contexto soportado.
- Las voces provienen de corpus con licencias CC BY 4.0 y CC0; su uso exige mantener la atribución correspondiente (VCTK/CSTR, Alba MacKenna para Kyutai, LibriVox).
- Restricciones del modelo base (kyutai/pocket-tts) citadas por el autor: uso prohibido para suplantación o clonación de voz sin consentimiento explícito y lícito, desinformación, engaño (noticias falsas, llamadas fraudulentas, presentar contenido generado como grabaciones reales) y generación de contenido ilegal, difamatorio, abusivo, acosador, discriminatorio o invasivo de la privacidad.
- No se documenta ninguna función de detección de voces sintéticas ni marca de agua del audio generado; en producción conviene exponer al usuario que el audio es sintético.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-27: es un artefacto recién publicado, sin historial de uso en producción.
- No se documenta compatibilidad con runtimes distintos de ONNX ni parámetros de decodificación recomendados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nitpicky-app/pocket-tts-english
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Export ONNX de referencia: https://huggingface.co/KevinAHM/pocket-tts-onnx (revisión `58a6d00c`)
- Voces sin clonación: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning (revisión `a7056f50`)
- Aplicación Nitpicky: https://github.com/nitpicky-app/nitpicky
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC0: https://creativecommons.org/publicdomain/zero/1.0/
