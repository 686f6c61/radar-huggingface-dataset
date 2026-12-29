# racore/jack-american-arabic-tts

## Resumen

Jack American Arabic (جاك أمريكان أربي) es un sistema de síntesis de voz (text-to-speech) para arabe egipcio (arz) y arabe estandar moderno (ar), desarrollado por el usuario racore bajo el identificador `racore/jack-american-arabic-tts`. Su rasgo principal es que no usa aprendizaje profundo: el motor de voz es un sistema de seleccion de unidades (unit selection) con atencion softmax de cuatro cabezas y busqueda de Viterbi sobre grabaciones reales, donde las proyecciones de clave y consulta se obtienen por regresion ridge en forma cerrada. No hay redes neuronales entrenadas por gradiente en el modelo de voz, ni se requiere GPU: cada voz se entrena en menos de dos minutos en la CPU de un portatil.

El repositorio distribuye dos voces en un formato propio (`.npz`): una voz egipcia (cairota) de 63 MB entrenada con 1,45 horas utiles de audio, y una voz de arabe estandar moderno de 77 MB entrenada con 3,8 horas. El repo completo ocupa unos 0,1 GB. Resulta relevante ahora como alternativa ligera y en CPU para sintesis en arabe, un ambito con menos cobertura de herramientas abiertas que el ingles, y por su enfoque transparente y reproducible para investigadores interesados en modelos de voz sin redes neuronales. Ademas incluye un clasificador lineal para restaurar vocales en egipcio, alineamiento GMM-HMM y control de tempo WSOLA.

Es importante senalar que, pese al nombre, no contiene datos de ingles estadounidense ni acento estadounidense: solo habla egipcio y arabe estandar. El proyecto tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y se publico en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seleccion de unidades con atencion softmax de cuatro cabezas, regresion ridge en forma cerrada y busqueda de Viterbi; sin capas neuronales entrenadas por gradiente |
| Parametros totales | no disponible (pesos en formato propio `.npz`; voz egipcia 63 MB, voz MSA 77 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (sintesis por segmentos de media-fono, no modelo autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe egipcio (arz) y arabe estandar moderno (ar) |
| Licencia | Mixta: CC-BY 4.0 y Apache 2.0 (`mixed-cc-by-4.0-and-apache-2.0`); detalle en NOTICE.md |
| Formato de pesos | `.npz` (formato propio, no compatible con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura se aparta del paradigma neuronal. Cada fono grabado se representa como un par (clave, valor); las claves y las consultas son vectores de contexto linguistico proyectados mediante regresion ridge en forma cerrada. Sobre todas las grabaciones de un mismo fono se aplica una atencion softmax de cuatro cabezas que predice duracion, tono (pitch), energia y timbre. A continuacion, una busqueda de Viterbi selecciona medias-fonos reales grabados que se ajustan a la prediccion y enlazan con suavidad. En el caso del egipcio, ademas, un clasificador lineal restaura las vocales ausentes, un GMM-HMM alinea el audio y WSOLA fija un tempo pausado. No hay decodificacion especulativa ni atencion lineal en el sentido de los transformers: es un pipeline clasico de procesamiento de senal y aprendizaje estadistico.

El entrenamiento usa tres conjuntos de datos publicos de Hugging Face: `halabi2016/arabic_speech_corpus`, `ahmedez10/egyptian-arabic-tts-dataset` y `masterofaudio2077/Tashkeal-GPT-Luna-6` (el ultimo citado en las etiquetas). Segun la model card, la voz egipcia liberada se entreno con 764 clips procedentes de una descarga parcial, de modo que una descarga completa produce un modelo distinto. El flujo de entrenamiento es reproducible: `src/fetch_egyptian.py`, `src/check_align.py` y `src/train_egyptian.py` para egipcio, y `src/train.py` para MSA, que requiere `arabic-speech-corpus.zip` y el archivo `orthographic-transcript.txt` para el proceso de vocalizacion. No se empleo RLHF ni DPO, dado que no hay modelo neural generativo implicado.

## Capacidades

- Sintesis de voz en arabe egipcio (cairota) con la voz `egyptian_attention_tts.npz`.
- Sintesis de voz en arabe estandar moderno con la voz `arabic_attention_tts.npz`.
- Control de velocidad de habla mediante el parametro `speed` (por ejemplo, `--speed=0.85` o `speed=1.0` en la API de Python).
- Restauracion automatica de vocales para egipcio mediante clasificador lineal (aproximadamente 5 % de letras erroneas).
- Inferencia exclusivamente en CPU, sin GPU y sin dependencias de aprendizaje profundo.
- Entrenamiento y ajuste de una voz nueva en menos de dos minutos en CPU de portatil.
- Salida en WAV a 48 kHz mediante `soundfile` (la API de ejemplo escribe a 48000 Hz).
- No soporta tool calling, agentes, vision, audio de entrada, razonamiento multi-paso ni modo thinking: es un sintetizador TTS dedicado.

## Casos de uso

- **Lectura de noticias o articulos en arabe estandar**: la voz MSA, entrenada con 3,8 horas, genera audio a partir de texto con tashkeel completo, adecuada para boletines o resumenes de prensa en entornos sin GPU.
- **Aplicaciones de accesibilidad en arabe egipcio**: la voz egipcia permite leer en voz alta interfaces, correos o mensajes en dialecto cairota, con control de velocidad para usuarios con dificultades de lectura, todo en CPU de un dispositivo local.
- **Atencion al cliente y respuestas automaticas en dialecto**: la voz `egy` puede integrarse en un sistema de menus telefonicos o chatbots que respondan en arabe egipcio natural, donde el dialecto mejora la cercania frente al MSA.
- **Locucion para contenidos educativos en arabe**: el modelo MSA permite narrar lecciones o articulos con texto vocalizado, y su bajo requisito de hardware (0,1 GB de repo) facilita el despliegue en aula o en portatiles modestos.
- **Prototipado de asistentes de voz sin GPU**: gracias a la inferencia en CPU y al formato `.npz` de 63-77 MB, es posible iterar rapidamente en prototipos de asistentes en arabe en equipos sin acelerador.
- **Investigacion sobre TTS sin aprendizaje profundo**: el codigo y los scripts de entrenamiento permiten reproducir el pipeline (ridge, atencion softmax, Viterbi, GMM-HMM, WSOLA) como referencia en estudios comparativos frente a TTS neuronal.
- **Generacion de avisos y notificaciones en arabe**: para mensajes cortos institucionales (recordatorios, alertas) la sintesis de una o dos frases con latencia baja en CPU resulta practica.
- **Doblaje de baja fidelidad o demos de podcast**: mediante el control de `speed`, se pueden generar locuciones de prueba para maquetas de audiolibros o podcasts en arabe egipcio.

## Benchmarks y rendimiento

Datos de prosodia sobre frases no usadas en entrenamiento (error; menor es mejor):

| Metrica | Egipcio (53 clips) | Media por fono | MSA (100 frases) | Media por fono |
|---|---|---|---|---|
| RMSE de duracion | 20 ms | 24 ms | 35 ms | 41 ms |
| RMSE de pitch | 4,2 st | 5,0 st | 1,8 st | 2,3 st |

Claridad del egipcio en 30 clips fuera de entrenamiento: un reconocedor de fonos GMM entrenado solo con MSA identifica el 66,8 % de los sonidos (52,4 % en las grabaciones originales, que son mucho mas rapidas). La propia model card indica que esta es una medida relativa y no de inteligibilidad de palabras. No se ha realizado prueba formal de escucha (MOS) ni comparacion con TTS neuronal.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (funciona en CPU; es un pipeline estadistico y de procesamiento de senal).
- GPU recomendadas: no recomendadas; el proyecto no usa GPU por diseno.
- Cabe en cualquier consumer device: el repo ocupa 0,1 GB y las voces pesan 63 MB y 77 MB.
- Opciones de despliegue: scripts propios (`src/say.py`) y API de Python `arabtts.engine.Speaker`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card indica que el entrenamiento de una voz tarda menos de dos minutos en CPU de portatil.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables documentados junto a este proyecto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jack American Arabic (este) | no disponible (pesos 63-77 MB) | no aplica | prosodia: 20-35 ms RMSE de duracion, 1,8-4,2 st RMSE de pitch | CC-BY 4.0 + Apache 2.0 | Hugging Face |
| Alternativas de TTS en arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola voz por modelo; las uniones entre medias-fonos grabados pueden ser audibles.
- Las vocales ausentes se adivinan: aproximadamente 5 % de letras erroneas en egipcio (frente a referencias generadas por maquina) y 13,6 % en MSA; para MSA se recomienda escribir con tashkeel completo.
- Las letras latinas se ignoran en el texto de entrada.
- No hay prueba de escucha MOS ni comparacion con TTS neuronal; la medida de claridad (66,8 %) es relativa y no de inteligibilidad de palabras.
- Riesgo de salida artificial o robótica en fraseo largo por la concatenacion de segmentos; no es un modelo neural, por lo que la naturalidad es limitada.
- Restricciones de licencia: licencia mixta CC-BY 4.0 y Apache 2.0 (`NOTICE.md`); no presentar la voz generada como grabacion de una persona real.
- La voz egipcia se entreno con descarga parcial (764 clips); la reproduccion con descarga completa genera un modelo distinto, lo que complica la reproducibilidad exacta.
- Formato `.npz` propio: no carga con `transformers` y el widget solo muestra muestras.
- Uso comercial: debe revisarse el `NOTICE.md` por la parte CC-BY, que puede exigir atribucion.
- No contiene datos ni acento de ingles estadounidense pese al nombre del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/racore/jack-american-arabic-tts
- Archivo de licencia y creditos: https://huggingface.co/racore/jack-american-arabic/blob/main/NOTICE.md
- Dataset MSA: https://huggingface.co/datasets/halabi2016/arabic_speech_corpus
- Dataset de arabe egipcio: https://huggingface.co/datasets/ahmedez10/egyptian-arabic-tts-dataset
- Dataset de vocalizacion: https://huggingface.co/datasets/masterofaudio2077/Tashkeel-GPT-Luna-6
- Repositorio de codigo: no disponible (los scripts `src/say.py`, `src/train.py`, `src/train_egyptian.py` se distribuyen dentro del repo de Hugging Face)
- Paper: no disponible
