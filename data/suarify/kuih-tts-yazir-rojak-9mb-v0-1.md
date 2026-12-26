# Suarify/kuih-tts-yazir-rojak-9mb-v0.1

## Resumen

kuih-tts-yazir-rojak-9mb-v0.1 es un modelo de sintesis de voz (text-to-speech) de voz masculina denominada Yazir, publicado por el usuario Suarify en Hugging Face. Se distribuye como un unico fichero ONNX cuantizado en int8 de 9,27 MB, lo que lo convierte en un TTS extremadamente ligero apto para entornos con recursos muy limitados. El modelo pertenece a la familia Kuih TTS y esta orientado al multilingue "rojak" (mezcla) de ingles, malayo (BM) y chino (ZH), incluyendo enunciados que combinan los tres idiomas en una misma frase.

Tecnicamente emplea una ruta "skip-teacher" con dos etapas: una etapa de texto y una etapa de sonido basada en GAN, ajustadas finamente a partir de Crystal v0.2 sobre aproximadamente 2.000 clips de clonacion de voz de Yazir (VoxCPM2) de la cuenta de Kaggle suarifymalaysia. La etapa de sonido se limito a 110 minutos de entrenamiento (2.841 pasos), con una perdida de espectro retenida que bajo de 4,26 a 2,05. El modelo sintetiza audio mono a 24 kHz y admite controles de tono (pitch y range) y velocidad.

Su relevancia actual radica en el reducido tamano (9,27 MB en int8) combinado con soporte real de code-switching trilingue y controles prosodicos, lo que lo hace adecuado para despliegues en produccion local, movil o edge sin GPU dedicada. El proyecto se publica bajo licencia Apache-2.0 y es de acceso publico sin token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas (texto + sonido GAN), ruta skip-teacher; K 96 armonicos + voicing a 70 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX, 9,27 MB) |
| Idiomas soportados | Ingles (EN_LOCAL), malayo (BM), chino (ZH_MY) y mezclas EN/BM, ZH/EN, ZH/BM, trilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |
| Frecuencia de salida | 24 kHz mono |
| Entradas | input_ids (int64 [1,T], vocab Kokoro v1.1), speed (float32 [1]), pitch (float32 [1]), range (float32 [1]) |

## Arquitectura y entrenamiento

El modelo sigue una ruta "skip-teacher" con dos etapas diferenciadas: una etapa de texto y una etapa de sonido implementada como GAN. Ambas se ajustaron finamente de forma directa a partir del modelo Crystal v0.2 sobre un corpus de aproximadamente 2.000 clips de clonacion de voz de Yazir obtenidos mediante VoxCPM2. La etapa de sonido estuvo limitada por tiempo a 110 minutos de entrenamiento, equivalentes a 2.841 pasos, durante los cuales la perdida de espectro retenida descendio de 4,26 a 2,05. El modelo emplea una representacion acustica de 96 armonicos (K 96) junto con deteccion de voicing a 70 Hz.

La entrada de texto usa los identificadores del vocabulario de Kokoro v1.1 tras una capa local; las dependencias de runtime incluidas en la model card (onnxruntime, soundfile, numpy, misaki 0.9.4, jieba y pypinyin) permiten la tokenizacion y sintesis. Como post-proceso opcional, el script synth.py aplica un filtro ecualizador (--eq) con tres modos: match (curva por voz ajustada sobre 120 clips retenidos, con diferencias de hasta aproximadamente 1 dB), bright (match mas un realce de ~3 dB en torno a 3,2 kHz) y off (salida sin filtrar). Este ecualizador no forma parte del fichero ONNX.

## Capacidades

- Sintesis de voz masculina (Yazir) a partir de texto, con salida mono a 24 kHz.
- Soporte multilingue con code-switching real: malayo, ingles (variante local) y chino mandarin, tanto de forma aislada como en mezclas EN/BM, ZH/EN, ZH/BM y trilingue en una misma frase.
- Control de prosodia mediante parametros numericos: speed (velocidad), pitch (semitonos ascendentes o descendentes, por defecto 0) y range (movimiento de tono: 0.5 mas plano, 1.5 mas vivaz).
- Post-proceso de ecualizacion por modo (match, bright, off) en el codigo de runtime.
- Inferencia cuantizada int8 ejecutable via ONNX Runtime sin GPU.
- Generacion de audio para frases largas y de atencion al cliente (la model card incluye una muestra de tipo "bus").

## Casos de uso

- Sistemas de atencion al cliente en Malasia o contextos trilingues: el modelo sintetiza frases de servicio que combinan malayo, ingles y chino en un mismo turno, algo habitual en el sudeste asiatico, con una voz consistente y latencia minimizada por el tamano int8.
- Asistentes de voz embebidos en dispositivos edge (Raspberry Pi, moviles, cajas IoT): el fichero ONNX de 9,27 MB cabe en memoria en reposo y puede ejecutarse sobre CPU con ONNX Runtime, eliminando la dependencia de GPUs o APIs en la nube.
- Locuciones para aplicaciones de mensajeria o notificaciones: las entradas speed, pitch y range permiten adaptar el ritmo y el tono segun el contexto (alertas urgentes mas rapidas y con mayor pitch, avisos informativos mas pausados).
- Prototipado rapido de chatbots de voz: el script synth.py permite generar WAV a partir de texto con una linea de comandos, facilitando iteracion sobre guiones conversacionales antes de integrar el modelo en un pipeline productivo.
- Traduccion de contenidos escritos a audio para audiencias que mezclan idiomas: mensajes de marketing o soporte que citan terminos en ingles dentro de frases en malayo o chino, sin necesidad de segmentar por idioma.
- Generacion de voces para e-learning o guiones formativos multilingues: el control de pitch y range ayuda a ajustar el estilo narrativo (mas plano para contenido tecnico, mas vivaz para material divulgativo) manteniendo una sola voz en todo el curso.

## Benchmarks y rendimiento

La model card reporta calidad evaluada con el modelo de reconocimiento de voz Scicom Tiny-Malaysian-STT sobre 10 frases generadas a partir de texto solo, midiendo el error relativo de caracteres (CER) con la ecualizacion desactivada (eq off). La mediana de CER es 0.00.

| Idioma | CER | Frase |
|---|---|---|
| BM | 0.0 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0.176 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0.0 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0.0 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0.0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0.0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0.056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0.0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0.0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0.0 | 请问你们几点开门？ |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica realmente; el modelo es int8 ONNX de 9,27 MB y esta disenado para ejecucion en CPU via ONNX Runtime.
- GPU recomendadas: no se especifican; cualquier GPU consumer o integrada es sobrada para inferencia por su tamano.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y tambien en CPU sin aceleracion.
- Opciones de despliegue: ONNX Runtime (dependencia declarada en la model card); no se mencionan soporte para vLLM, llama.cpp, Ollama o TGI, que son runtimes de LLM y no aplican a este TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables de la misma categoria (TTS ligero con code-switching trilingue) en la documentacion disponible. El modelo se presenta como parte de la familia Kuih TTS de Suarify, de la que tambien se cita Crystal v0.2 como modelo base del fine-tuning, aunque sin datos publicos de parametros o benchmarks comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kuih-tts-yazir-rojak-9mb-v0.1 | no disponible (9,27 MB int8 ONNX) | no aplica (TTS) | Apache-2.0 | Publico en Hugging Face, sin token |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente que la salida "no ha sido comprobada de oido por el propietario" ("Not yet ear-checked by the owner"); la calidad auditiva percibida no esta verificada formalmente.
- La evaluacion de calidad se limita a 10 frases con un unico STT (Scicom Tiny-Malaysian-STT); el CER de EN_LOCAL alcanza 0.176 en una de las frases, lo que sugiere menor robustez en ese registro.
- No hay datos de sesgos, alucinacion acustica, comportamiento fuera de dominio ni latencia medidos de forma independiente.
- El fichero ONNX no esta incluido en el repositorio git del proyecto ("*.onnx is ignored"); hay que descargarlo por separado desde Hugging Face o copiarlo manualmente segun indica la model card.
- El ecualizador opcional (--eq) se aplica en el script de runtime, no dentro del ONNX; cualquier integracion en produccion debe replicar ese post-filtro si se desea el perfil tonal "match" o "bright".
- La licencia general es Apache-2.0 (uso comercial permitido), pero la propia model card advierte de posibles licencias upstream (por ejemplo, CC BY-SA 4.0 de Wiktionary o lexicones Hokkien, o CC BY 4.0 de fuentes cantonas) cuyos terminos y creditos estan en LICENSE y NOTICE del repositorio GitHub suarify/kuih-tts.
- No se dispone de informacion sobre el idioma espanol ni sobre otros dominios distintos de BM, EN y ZH.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1/resolve/main/samples/01_BM.wav (y hasta 10 ficheros de muestra 01_BM a 10_ZH_MY en la carpeta samples)
- Referencias citadas en la model card: Kokoro v1.1 (vocabulario), VoxCPM2 (clonacion de voz), Crystal v0.2 (modelo base), Scicom Tiny-Malaysian-STT (evaluacion). No se han proporcionado URL directas a estos recursos en la informacion disponible.
