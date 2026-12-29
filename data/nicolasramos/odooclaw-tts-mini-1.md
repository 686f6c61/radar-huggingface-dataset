# nicolasramos/odooclaw-tts-mini-1

## Resumen

odooclaw-tts-mini-1 es un espejo (mirror) de los pesos de NeuTTS Mini 1, un modelo de sintesis de voz (text-to-speech) desarrollado por Neuphonic, publicado por el usuario nicolasramos para que las instalaciones de OdooClaw puedan descargar los ficheros sin requerir autenticacion en Hugging Face. Los pesos son identicos byte a byte a los de la release original, tal como se documenta en el fichero `SHA256SUMS` del repositorio.

El modelo es un sistema TTS de tres componentes (backbone, decoder y voice encoder) distribuido en formato GGUF con cuantizacion q8_0, pensado para ejecutarse en CPU sin PyTorch ni GPU, con un total de 37.043.409 parametros en los pesos completos. Soporta nueve idiomas (espanol, ingles, frances, aleman, italiano, portugues, japones, coreano y chino) e incluye clonacion de voz mediante el modulo `add_voice`.

Su relevancia radica en que permite sintesis de voz multilingue en entornos con recursos limitados (CPU only) y sin dependencias de PyTorch, lo que facilita su integracion en aplicaciones empresariales como Odoo, si bien la licencia NeuTTS Open License 1.1 impone un umbral de facturacion anual de 1.000.000 USD para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS de tres modulos: backbone, decoder y voice encoder; detalles internos no documentados en la informacion disponible) |
| Parametros totales | 37.043.409 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | es, en, fr, de, it, pt, ja, ko, zh |
| Licencia | neutts-open-license-1.1 (NeuTTS Open License 1.1, Neuphonic Limited) |
| Formato de pesos | GGUF (ficheros `neutts-backbone-q8_0.gguf`, `neutts-decoder-q8_0.gguf`, `neutts-voice-encoder-q8_0.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion ni datos de entrenamiento). Lo que si se documenta es la descomposicion en tres ficheros GGUF cuantizados a q8_0: un backbone de 54.083.840 bytes para la sintesis, un decoder de 24.452.704 bytes para la sintesis y un voice encoder de 49.207.712 bytes necesario unicamente para clonar voces mediante `add_voice`. El paquete `neutts` 2.0.1 se ejecuta en CPU sin PyTorch y requiere Python >= 3.10.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla del diseno orientado a CPU y la cuantizacion q8_0 en GGUF.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en nueve idiomas: espanol, ingles, frances, aleman, italiano, portugues, japones, coreano y chino.
- Salida de audio en formato WAV, 24 kHz mono float32, segun el ejemplo de uso de la model card.
- Clonacion de voz mediante el modulo `add_voice` y el fichero `neutts-voice-encoder-q8_0.gguf`.
- Ejecucion en CPU sin PyTorch, lo que permite desplegar el modelo en entornos sin GPU.
- Seleccion de voz por identificador (`speaker="lucia"` en el ejemplo documentado).
- Opcion de desactivar la telemetria de uso mediante `telemetry=False` o la variable de entorno `NEUTTS_TELEMETRY=0`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo es exclusivamente TTS.

## Casos de uso

- Atencion al cliente automatizada en espanol: el modelo sintetiza respuestas habladas en tiempo real desde CPU, sin GPU ni PyTorch, lo que lo hace adecuado para integraciones en ERP como Odoo donde los recursos de servidor son limitados.
- Notificaciones y avisos telefonicos en multiples idiomas: con soporte para nueve idiomas, permite generar mensajes de voz para usuarios de distintas regiones desde un unico despliegue.
- Clonacion de voz para asistentes corporativos: el voice encoder permite registrar una voz de referencia con `add_voice` y reutilizarla en todas las interacciones, manteniendo consistencia de marca.
- Accesibilidad en aplicaciones web: conversion de texto a audio para lectores de pantalla o contenido dinamico generado por el backend, ejecutandose en el mismo servidor de aplicaciones sin infraestructura adicional.
- Generacion de audio para contenido formativo o documentacion: sintesis de narraciones a partir de guiones en varios idiomas, con salida WAV de 24 kHz mono lista para postprocesado.
- Integracion en pipelines de OdooClaw: el repositorio existe precisamente para que las instalaciones descarguen los pesos sin login de Hugging Face, lo que facilita despliegues automatizados y entornos air-gapped.
- Prototipado rapido de interfaces de voz: el paquete `neutts` 2.0.1 con `NeuTTSMini` permite generar audio en pocas lineas de Python, adecuado para pruebas de concepto en entornos de desarrollo sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU sin PyTorch.
- GPU recomendadas: no se requieren GPU; el paquete `neutts` 2.0.1 es CPU only segun la model card.
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: paquete Python `neutts==2.0.1` (Python >= 3.10), que carga los ficheros GGUF locales. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 0.1 GB, con ficheros GGUF de 54.083.840 bytes (backbone), 24.452.704 bytes (decoder) y 49.207.712 bytes (voice encoder).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base `neuphonic/neutts-mini-1`, del que este repositorio es un espejo byte a byte.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| odooclaw-tts-mini-1 | 37.043.409 | no disponible | neutts-open-license-1.1 | GGUF q8_0 | Espejo de neuphonic/neutts-mini-1 |
| neuphonic/neutts-mini-1 | no disponible | no disponible | neutts-open-license-1.1 | no disponible | Modelo base upstream |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: la NeuTTS Open License 1.1 solo concede uso comercial mientras la entidad legal que lo utilice facture menos de 1.000.000 USD anuales; por encima de ese umbral se requiere una licencia de Neuphonic.
- La redistribucion esta permitida siempre que se incluyan la licencia y los avisos, lo cual se cumple en este repositorio.
- Telemetria activada por defecto en el paquete `neutts`: es necesario establecer `telemetry=False` o `NEUTTS_TELEMETRY=0` para desactivar el contador de uso.
- El modelo es exclusivamente TTS; no genera texto, razonamiento ni codigo.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma mas alla de la lista de nueve idiomas soportados.
- No se dispone de informacion sobre calidad de sintesis, latencia ni rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo reciente sin validacion comunitaria.
- El voice encoder solo es necesario para clonar voces; si no se usa `add_voice`, puede omitirse el fichero correspondiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nicolasramos/odooclaw-tts-mini-1
- Modelo base upstream: https://huggingface.co/neuphonic/neutts-mini-1
- Paquete Python: `pip install neutts==2.0.1`
- Licencia: fichero `LICENSE` del repositorio (NeuTTS Open License 1.1)
- Avisos de terceros: fichero `THIRD_PARTY_NOTICES.md` del repositorio
