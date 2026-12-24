# Prahaladha/hima-tts-nano-te

## Resumen

hima-tts-nano-te es un modelo de síntesis de voz (text-to-speech) para telugu desarrollado por el usuario Prahaladha y publicado en Hugging Face. Con 62 millones de parámetros, está disenado para ejecutarse en la CPU de un portátil a velocidad superior al tiempo real, lo que lo convierte en una opción poco habitual dentro de la síntesis de voz en lenguas indias de bajos recursos, donde la mayoría de los sistemas comerciales son propietarios y de gran tamano.

El modelo resuelve la generación de audio a partir de texto en telugu (con soporte para palabras en inglés escritas en alfabeto latino, tal como se usan habitualmente), e incluye seis voces integradas (tres femeninas y tres masculinas), clonación de voz a partir de una grabación de 5 a 10 segundos o mediante semillas, y la posibilidad de guardar voces personalizadas para reutilizarlas. La salida se genera a 24 kHz.

Su relevancia actual radica en la combinación de tamano reducido, licencia abierta (aunque clasificada como "other") y disponibilidad de versiones optimizadas en ONNX y MLX que alcanzan entre 11 y 70 veces el tiempo real en Apple M4 Pro. La model card reporta una tasa de error de letras del 4,2 % al transcribir 1.202 frases telugu con el reconocedor Sarvam saaras v4, y del 5,2 % con Hima ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz con códec de audio; la model card no detalla el tipo de red) |
| Parametros totales | 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa texto por frases; el texto largo se divide en fin de frase) |
| Tipos de cuantizacion | PyTorch fp32/bf16 (inferido del repo base), ONNX `int8`, MLX fp16 y MLX 8-bit en repos separados |
| Idiomas soportados | telugu (te) y palabras en inglés (en) escritas en alfabeto latino o en escritura telugu |
| Licencia | other |
| Formato de pesos | safetensors (modelo base, códec, adaptador y voces), ONNX y MLX en repos derivados |

## Arquitectura y entrenamiento

La model card no especifica el tipo de arquitectura del modelo (transformer, autoregresivo, difusión o híbrido), ni los datos de entrenamiento, número de tokens, composición del dataset o si se emplearon técnicas de RLHF o DPO. Lo que sí se documenta es la estructura de ficheros: un modelo base `model.safetensors`, un códec `codec.safetensors` que convierte la salida del modelo en audio, un tokenizador `tokenizer.model` y un adaptador `voices/adapter.safetensors` que habilita las seis voces integradas.

Como innovación práctica destaca el diseno modular de las voces: el modelo base permanece inalterado y las voces son opcionales (`use_voices=False` o `--no-voices` las omite por completo). Se pueden emplear voces integradas, clonar una voz a partir de 5-10 segundos de audio limpio (requiere `speechbrain`), generar voces aleatorias mediante semilla o guardar una voz en un fichero `.safetensors` para reutilizarla sin la grabación original. La síntesis devuelve un array NumPy a 24 kHz, y el parámetro `seed` permite reproducir exactamente la misma toma.

## Capacidades

- Síntesis de voz en telugu de alta fidelidad a 24 kHz a partir de texto en escritura telugu.
- Manejo de palabras en inglés dentro del texto telugu, tanto en alfabeto latino (`Weekend Vizag trip plan చేస్తున్నాం...`) como en escritura telugu.
- Normalización de números, fechas y cantidades antes de la lectura (por ejemplo `₹2,500` o `15/08/2026`).
- Seis voces integradas: Bhavana, Lakshmi y Sravani (femeninas); Srinivas, Karthik y Pranay (masculinos).
- Clonación de voz a partir de 5-10 segundos de audio limpio.
- Generación de voces aleatorias controlables mediante semilla y guardado de voces en `.safetensors`.
- Procesamiento de texto largo mediante división en frases.
- Ejecución en CPU de portátil y en GPU, con variantes ONNX y MLX para aceleración.
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada; es un modelo exclusivamente TTS.

## Casos de uso

- Narración de contenidos en telugu para medios digitales: el modelo sintetiza artículos y guiones a 24 kHz con seis voces seleccionables, suficiente para locuciones informativas sin depender de servicios en la nube.
- Accesibilidad: convertir texto en telugu (noticias, documentación, correos) en audio para personas con discapacidad visual, ejecutándose localmente en un portátil sin conexión.
- Asistentes de voz y agentes conversacionales en telugu: la clonación de voz con 5-10 segundos permite dotar al asistente de una voz de marca consistente y guardada en `.safetensors`.
- Audiolibros y pódcast de bajo coste: el texto largo se divide por frases y se lee de forma secuencial; la semilla permite reproducir una misma voz entre sesiones.
- Integración en aplicaciones móviles o de escritorio sin GPU: la versión ONNX `int8` alcanza 15 veces el tiempo real en CPU, adecuada para dispositivos de gama media.
- Prototipado de interfaces de voz en Linux, Windows o macOS: la versión MLX fp16 llega a 29 veces el tiempo real (70 veces en lotes) en Apple silicon, útil para generar lots de audios de prueba en pipelines de evaluación.
- Generación de avisos e IVR locales en telugu: la normalización de fechas y cantidades facilita leer mensajes con importes o fechas sin preprocesado manual.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre 1.202 frases telugu, cada una transcrita por dos reconocedores de voz, contando como error de letras el porcentaje de caracteres incorrectos (un inglés escrito en telugu o en latín cuenta como la misma palabra):

| Letras incorrectas (menor es mejor) | Sarvam saaras v4 | Hima ASR |
|---|---|---|
| Este modelo | 4,2 % | 5,2 % |
| ONNX `int8` | 4,3 % | 5,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 62M de parámetros; en fp32 ocupa aproximadamente 0,25 GB y en fp16/bf16 unos 0,12 GB, más el códec y el adaptador (repo total de 0,8 GB). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU de portátil a 6 veces el tiempo real con PyTorch. En Apple silicon (M4 Pro) la versión MLX fp16 alcanza 29 veces el tiempo real y 70 veces con múltiples textos en lote; la versión MLX 8-bit, 50 veces en lote.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.); el cuello de botella es la memoria del sistema, no la VRAM.
- Opciones de despliegue: el repo principal con PyTorch y el módulo `hima_tts`, la variante ONNX para cualquier CPU (Windows, Linux, Mac) y las variantes MLX para GPU de Apple silicon. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 6x tiempo real en CPU con PyTorch, 11x en ONNX y 15x con ONNX `int8`, 29x en MLX fp16 en M4 Pro (70x en lote) y 50x en MLX 8-bit en lote. El audio se genera a 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hima-tts-nano-te | 62M | no disponible (división por frases) | 4,2 % de letras incorrectas con Sarvam saaras v4; 5,2 % con Hima ASR | other | Hugging Face, ONNX y MLX |
| Sarvam saaras v4 | no disponible | no disponible | usado como reconocedor de referencia en la evaluación anterior | no disponible | no disponible |
| Hima ASR | no disponible | no disponible | usado como reconocedor de referencia en la evaluación anterior | no disponible | no disponible |

No se dispone de datos sobre otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset ni metodología de entrenamiento, lo que dificulta evaluar riesgos de sesgo de género, dialecto o prosodia.
- Riesgo de alucinación: como modelo TTS, no genera texto, pero puede producir errores de pronunciación en palabras poco frecuentes, extranjerismos o nombres propios; la evaluación reporta entre un 4,2 % y un 5,2 % de letras incorrectas según el reconocedor.
- Limitación de idioma: el modelo está orientado al telugu; el inglés solo se admite como palabras intercaladas y escrito en alfabeto latino o en escritura telugu, no como texto completo en inglés.
- La licencia figura como "other" y no se detallan sus términos en la información disponible; conviene revisar el fichero de licencia del repositorio antes de usarlo en producción comercial.
- La clonación de voz por grabación requiere `pip install speechbrain` y 5-10 segundos de audio limpio; las voces aleatorias cambian en cada ejecución salvo que se fijen con semilla o se guarden en disco.
- El texto largo se procesa frase a frase, por lo que la coherencia prosódica entre frases puede degradarse en pasajes extensos.
- El alcance del recuento de parámetros no está verificado por la plataforma; el tamaño de 62M procede de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prahaladha/hima-tts-nano-te
- Versión ONNX: https://huggingface.co/Prahaladha/hima-tts-nano-te-ONNX
- Versión MLX fp16: https://huggingface.co/Prahaladha/hima-tts-nano-te-mlx-fp16
- Versión MLX 8-bit: https://huggingface.co/Prahaladha/hima-tts-nano-te-mlx-8bit
