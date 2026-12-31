# prabhatpankaj/anahad-tts

## Resumen

Anahad TTS v0 es un modelo text-to-speech (TTS) abierto y de muy pequeno tamano desarrollado por Prabhat Pankaj, primer miembro de la familia "Anahad" de modelos de voz y lenguaje. Su nombre proviene del termino sanscrito *anahad naad* ("sonido no golpeado, eterno"). El modelo convierte texto en habla para ingles, hindi y texto mezclado ingles-hindi (Hinglish).

Tecnicamente es una arquitectura en dos etapas: un modelo acustico de ~2,3 millones de parametros basado en ConvNeXt-1D que predice un log-mel a partir de fonemas, seguido de un decodificador neuronal Vocos (13,5 millones de parametros, iSTFT) que genera audio a 24 kHz mono. El modelo acustico se ha destilado del teacher Kokoro-82M mediante destilacion de conocimiento.

Su relevancia radica en el extremo de eficiencia: con apenas 2,3 M de parametros (fichero de pesos de 9,2 MB) alcanza una calidad de ASR round-trip razonablemente cercana a la del teacher para hindi y significativamente inferior en ingles, lo que lo hace viable en dispositivos muy limitados y escenarios de despliegue en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-1D (modelo acustico) + decodificador Vocos iSTFT |
| Parametros totales | ~2,3 M (modelo acustico) + 13,5 M (Vocos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), hindi (hi), Hinglish (codigo mezclado) |
| Licencia | Apache-2.0 (espeak-ng GPL-3.0 como dependencia opcional para hindi/OOV) |
| Formato de pesos | PyTorch (`.pt`, fichero `anahad_v0.pt` de 9,2 MB) |

Otros usos: sample rate 24 kHz mono, 100 bandas mel. G2P: `misaki` para ingles, `espeak-ng` para hindi y fonemas fuera de vocabulario. Pipeline: `text-to-speech`. Libreria: `anahad`.

## Arquitectura y entrenamiento

Anahad TTS v0 es un sistema text-to-speech de dos componentes. El modelo acustico es una red ConvNeXt-1D de ~2,3 M de parametros que mapea una secuencia de fonemas a un log-espectrograma mel. Ese mel se introduce en un decodificador neuronal Vocos (MIT, 13,5 M de parametros) que aplica una iSTFT inversa para producir audio de 24 kHz y 100 bandas mel. El modelo acustico se ha obtenido por destilacion de conocimiento desde Kokoro-82M (Apache-2.0), tomado como teacher.

Los datos de entrenamiento proceden de prompts de Tatoeba (CC-BY). La fonemizacion en el lado de entrada usa `misaki` para ingles y `espeak-ng` para hindi y vocabulario fuera de dominio. No se dispone de informacion sobre numero de tokens, horas de audio, composicion detallada del dataset, ni sobre tecnicas de RLHF/DPO.

## Capacidades

- Sintesis de voz a 24 kHz mono a partir de texto en ingles, hindi y Hinglish (alternancia de codigo en una misma frase).
- Conversión fonema a mel-espectrograma y posteriormente a audio mediante decodificador vocos.
- Modo de alternancia de codigo (`--lang mixed`) para textos que mezclan caracteres latinos y devanagari, p. ej. "mujhe kal office jaana hai".
- Integracion via CLI (`anahad-tts`) y API Python (`from anahad.tts import Anahad, write_wav`).
- Descarga automatica de pesos desde el Hub con `hf_hub_download`.
- Demo interactiva publicada como Space de Hugging Face.
- No dispone de clonacion de voz, control de prosodia fino, ni soporte de tool calling o razonamiento (no aplica a un TTS).

## Casos de uso

- Narracion de articulos y boletines en ingles o hindi: el pequeno tamano del modelo (9,2 MB de pesos) permite generacion rapida offline en CPU o en GPUs de baja gama para convertir texto a audio por lotes.
- Aplicaciones moviles o de borde en hindi: el modelo acustico de 2,3 M de parametros y el decodificador Vocos caben en dispositivos con poca memoria, y el soporte nativo de Hinglish cubre usuarios que mezclan idiomas en sus textos reales.
- Asistentes conversacionales multilingues en ingles e hindi: puede integrarse como motor TTS de un pipeline RAG/chat siempre que no se requiera clonacion de voz ni multiples voces por idioma (el modelo solo ofrece una voz por idioma).
- Prototipado rapido de interfaces de voz: la API Python y el CLI permiten generar audios de prueba en segundos durante el desarrollo.
- Educacion y accesibilidad en contenido bilingue hindi-ingles: la generacion de audio de textos tecnicos con terminos ingleses dentro de frases en hindi es un escenario donde el modo `mixed` resulta directamente aplicable.
- Evaluacion de destilacion y modelos TTS ligeros: como referencia de investigacion para comparar la brecha de calidad frente al teacher Kokoro-82M con solo 2,3 M de parametros acusticos.

## Benchmarks y rendimiento

Evaluacion ASR round-trip (sintesis -> transcripcion con Whisper-medium -> error frente al texto de entrada) sobre frases de validacion. Kokoro actua como techo de referencia.

| Idioma | Anahad (WER / CER) | Kokoro teacher (WER / CER) | Brecha al teacher |
|---|---|---|---|
| Ingles (en) | 21,2 % / 11,9 % | 4,6 % / 3,5 % | ~16 WER |
| Hindi (hi) | 32,9 % / 17,3 % | 27,5 % / 10,9 % | ~5 WER |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tamano de pesos (modelo acustico 2,3 M + Vocos 13,5 M; fichero 9,2 MB), es esperable que quepa holgadamente en cualquier GPU consumer, en CPU y en dispositivos de borde, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Por el tamano mencionado, no requiere GPUs de datacenter (A100, H100) ni de gama alta (RTX 4090); se puede ejecutar en CPU.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: CLI `anahad-tts`, API Python del paquete `anahad`, y Space en Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica a un TTS de este tipo).
- Latencia y throughput estimados: no disponible.
- Requisito adicional: `espeak-ng` opcional (GPL-3.0) para hindi y fonemas fuera de vocabulario.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Idiomas | Licencia | Calidad (WER ASR round-trip en) |
|---|---|---|---|---|---|
| Anahad TTS v0 | ~2,3 M acustico + 13,5 M Vocos | ConvNeXt-1D + Vocos | en, hi, Hinglish | Apache-2.0 (GPL opcional) | en 21,2 % / hi 32,9 % |
| Kokoro-82M | 82 M | Teacher de referencia | multiidioma (aprox. 50 voces) | Apache-2.0 | en 4,6 % / hi 27,5 % |

Otras alternativas comparables de TTS ligeras: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad esta acotada por la del teacher Kokoro-82M: no puede superarla.
- El rendimiento en hindi es notablemente inferior al de ingles (32,9 % WER frente a 21,2 %) porque la voz hindi de Kokoro es de calidad media.
- Una sola voz por idioma; sin clonacion de voz.
- La fonemizacion de hindi y de vocabulario fuera de dominio requiere `espeak-ng` (GPL-3.0), distribuido como paquete opcional del sistema; una obra combinada que lo incluya queda sujeta a GPL.
- La evaluacion se ha realizado unicamente con ASR round-trip; no hay evaluaciones MOS de naturalidad ni pruebas de robustez frente a texto complejo.
- El repo tiene un tamano de 0.0 GB y 60 descargas en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica del mismo modo que en modelos de lenguaje, aunque si errores de pronunciacion en texto no visto) ni sobre requisitos de atribucion mas alla de la licencia Apache-2.0. Los datos originales provienen de Tatoeba bajo CC-BY (atribucion a sus contribuyentes).

## Enlaces

- Hugging Face: https://huggingface.co/prabhatpankaj/anahad-tts
- Repositorio GitHub: https://github.com/prabhatpankaj/anahad
- Fichero NOTICE con atribuciones: https://github.com/prabhatpankaj/anahad/blob/main/NOTICE
- Demo Space: https://huggingface.co/spaces/prabhatpankaj/anahad-tts
- Modelo teacher Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Decodificador Vocos: https://github.com/gemelo-ai/vocos
- Muestras de audio: https://huggingface.co/prabhatpankaj/anahad-tts/resolve/main/samples/sample_en.wav · https://huggingface.co/prabhatpankaj/anahad-tts/resolve/main/samples/sample_hi.wav · https://huggingface.co/prabhatpankaj/anahad-tts/resolve/main/samples/sample_hinglish.wav
