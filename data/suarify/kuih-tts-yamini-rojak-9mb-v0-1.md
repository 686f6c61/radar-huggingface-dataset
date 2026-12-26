# Suarify/kuih-tts-yamini-rojak-9mb-v0.1

## Resumen

kuih-tts-yamini-rojak-9mb-v0.1 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, distribuido como un unico archivo ONNX cuantizado a int8 de aproximadamente 9,27 MB. Se trata de la voz Yamini, una voz femenina entrenada mediante una ruta de "skip-teacher" a partir de Crystal v0.2, con soporte para texto en malayo (BM), ingles local y chino, asi como combinaciones mezcladas de los tres idiomas (rojak) en una misma frase.

El modelo resuelve el problema de generar voz natural en contextos multilingues del sudeste asiatico, donde es habitual mezclar malayo, ingles y chino dentro de una misma intervencion. Su tamano reducido (9 MB en int8) permite ejecutarlo en CPU con onnxruntime sin necesidad de GPU, lo que lo hace relevante para despliegues en entornos con recursos muy limitados.

El contexto disponible no documenta parametros del modelo, longitud de contexto ni arquitectura interna mas alla de la referencia a una etapa de texto y una etapa de audio basada en GAN. La salida es audio mono a 24 kHz e incluye controles de velocidad, tono (pitch) y rango de entonacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etapa de texto + etapa de sonido GAN, segun la model card) |
| Parametros totales | No disponible (peso int8 ONNX de 9,27 MB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Malayo (BM), ingles local, chino; mezcla EN/BM/ZH (rojak) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (yamini_v1_int8.onnx) |

## Arquitectura y entrenamiento

La model card describe una arquitectura en dos etapas: una etapa de texto y una etapa de sonido basada en GAN. El modelo se ha obtenido mediante una ruta "skip-teacher", ajustando directamente desde Crystal v0.2 sobre aproximadamente 2.000 clips de clonacion de Yamini procedentes de VoxCPM2 (cuenta de Kaggle seanlon). La etapa de sonido estuvo limitada a 110 minutos de entrenamiento, con 2.651 pasos y una evolucion de held_spec_loss de 4,36 a 2,27.

La entrada del modelo son `input_ids` (int64 [1,T]) correspondientes a los identificadores del vocabulario de Kokoro v1.1 tras la capa local, junto con tres controles escalares: `speed` (1 normal, mayor que 1 mas rapido), `pitch` (semitones arriba o abajo, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo). El ajuste de ecualizacion (`--eq`) es un postfiltro implementado en `synth.py`, no dentro del ONNX: `match` aplica una curva por voz ajustada sobre 120 clips retenidos con diferencias de hasta aproximadamente 1 dB, `bright` anade unos 3 dB alrededor de 3,2 kHz y `off` deja la salida sin procesar.

## Capacidades

- Sintesis de voz (TTS) a partir de texto, con salida mono a 24 kHz.
- Soporte multilingue y code-switching: malayo, ingles local y chino, incluyendo frases mezcladas EN/BM, ZH/EN, ZH/BM y combinaciones de los tres.
- Control de velocidad de habla mediante el parametro `speed`.
- Control de tono y entonacion mediante los parametros `pitch` (semitones) y `range`.
- Postprocesado de ecualizacion configurable en el script de inferencia (`match`, `bright`, `off`).
- Ejecucion via onnxruntime con dependencias Python (`onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`).
- No dispone de tool calling, capacidad de agentes, vision ni modos de razonamiento; es exclusivamente un modelo de TTS.

## Casos de uso

- Atencion al cliente en Malasia: el modelo genera respuestas habladas que combinan malayo e ingles en una misma frase, adecuado para menus telefonicos y respuestas automaticas en contextos bilingues.
- Asistentes de voz multilingues en comercios locales: permite leer en chino mandarin con acentos y mezclas de malayo, util para negocios con clientela diversa.
- Anuncios y avisos publicos: genera locuciones en malayo (BM) con prosodia controlable mediante `pitch` y `range` para adaptar la entonacion a avisos institucionales o comerciales.
- Audiolibros y contenido en formato rojak: sintetiza textos que alternan chino, ingles y malayo, un formato frecuente en redes sociales y contenido informal del sudeste asiatico.
- Prototipado de interfaces de voz en CPU: al ser un ONNX int8 de 9 MB, permite integrar TTS en dispositivos sin GPU o en entornos con memoria muy limitada.
- Generacion de anuncios automatizados con velocidad ajustable: el parametro `speed` permite adaptar la duracion de la locucion a espacios publicitarios de duracion fija.
- Sistemas de lectura de notificaciones y correos: permite leer en voz alta mensajes en ingles local o malayo, util en aplicaciones de movilidad o mensajeria.

## Benchmarks y rendimiento

La model card reporta una evaluacion con 10 frases solo de texto usando Scicom Tiny-Malaysian-STT con CER (con `--eq off`), con mediana 0,00:

| Idioma | CER | Frase |
|---|---|---|
| BM | 0.0 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0.118 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0.0 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0.045 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0.0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0.0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0.056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0.0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0.0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0.0 | 请问你们几点开门？ |

No se han publicado mas resultados de benchmarks (como MMLU o HumanEval, no aplicables a un modelo TTS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un ONNX int8 de 9,27 MB y puede ejecutarse en CPU via onnxruntime.
- GPU recomendadas: no disponibles; no requiere GPU.
- Compatibilidad con GPU consumer: no aplica; puede ejecutarse en CPU en equipos de escritorio y dispositivos con recursos limitados.
- Opciones de despliegue: onnxruntime en Python (dependencias `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`) con el script `synth.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible, ya que la informacion proporcionada no incluye modelos comparables.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo "Not yet ear-checked by the owner" (no revisado auditivamente por el propietario), por lo que la calidad perceptual no esta confirmada.
- No se han documentado sesgos del modelo; la voz se entrena sobre clips de una unica hablante (Yamini) y puede presentar limitaciones de naturalidad en voces o estilos fuera de ese dominio.
- El CER reportado es de 0,118 en ingles local, lo que indica mayor tasa de error en ese idioma frente al malayo y el chino.
- Los idiomas soportados son limitados: malayo, ingles local y chino; no se documenta soporte para otros idiomas ni variantes regionales.
- La cuantizacion int8 puede degradar la calidad respecto a un modelo en punto flotante; los controles de ecualizacion en `synth.py` pueden compensar parcialmente esta perdida.
- Licencia Apache-2.0 para pesos y codigo, con excepciones donde existan licencias upstream declaradas en la model card (por ejemplo, fuentes lexicas bajo CC BY-SA 4.0 o CC BY 4.0); revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- El modelo no es apto para tareas de razonamiento, generacion de texto ni codigo; es exclusivamente un sintetizador de voz.

## Enlaces

- [Hugging Face: Suarify/kuih-tts-yamini-rojak-9mb-v0.1](https://huggingface.co/Suarify/kuih-tts-yamini-rojak-9mb-v0.1)
- [Repositorio GitHub de Kuih TTS](https://github.com/suarify/kuih-tts)
- Muestras de audio en la model card: `samples/01_BM.wav` a `samples/10_ZH_MY.wav` en la misma URL de Hugging Face.
