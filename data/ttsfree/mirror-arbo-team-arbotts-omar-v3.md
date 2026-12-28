# ttsfree/mirror-arbo-team-arbotts-omar-v3

## Resumen
ArboTTS v3.1 Omar es un modelo de sintesis de voz (text-to-speech) ligero y bilingue indonesio-ingles, desarrollado por ARBO-TEAM y distribuido en este repositorio como espejo no modificado por ttsfree. Resuelve la generacion de voz masculina natural en indonesio con soporte de cambio de codigo (code-switching) indonesio-ingles, un caso frecuente en contextos tecnicos y profesionales del sudeste asiatico.

El modelo se basa en la arquitectura Piper VITS a 22,05 kHz y se distribuye como un unico fichero ONNX en FP32 de 60,57 MB, lo que permite ejecucion en CPU a unas 30 veces la velocidad en tiempo real (RTF 0,033 y latencias de 123-241 ms con 4 hilos de CPU). Su relevancia actual radica en que combina licencia Apache-2.0 con procedencia limpia de datos (corpus sintetico y checkpoint base de dominio publico), lo que lo hace apto para uso comercial sin restricciones.

El repositorio `ttsfree/mirror-arbo-team-arbotts-omar-v3` es un espejo de los ficheros de runtime que TTSFree4U descarga del repositorio original `arbo-team/arbotts-omar-v3`, con checksums SHA-256 verificados contra el origen y revision fijada (`9ed65ae8a9b7ea3d80bcd79d990990d1977ca76a`).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (text-to-speech, 22,05 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | FP32 (unico formato distribuido) |
| Idiomas soportados | indonesio y cambio de codigo indonesio-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`arbotts_v3_omar_fp32.onnx`, 63.516.051 bytes) mas configuracion JSON (`arbotts_v3_omar_fp32.onnx.json`, 5.774 bytes) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Piper VITS, un modelo generativo de voz de extremo a extremo con encoder de fonemas, estimador de duracion y decoder acustico, operando a una frecuencia de muestreo de 22,05 kHz. Se deriva del checkpoint base de dominio publico `rhasspy/piper-checkpoints` (`en/en_US/ljspeech/medium/lj-med_1000.ckpt`).

El ajuste fino se realizo sobre un corpus sintetico bilingue de 3.447 clips limpios (3,952 horas: 2.397 en indonesio y 1.050 en cambio de codigo indonesio-ingles), generado bajo licencia Apache-2.0 y filtrado doblemente con SpeechMOS UTMOS (umbral >= 3,20, media 3,9541) y verificacion con Whisper `small` en CUDA. El entrenamiento uso IDs de fonemas bilingues exactos de ArboTTS (`dataset_type=phoneme_ids`) y el checkpoint seleccionado fue `epoch=1085-val_mos=3.3377.ckpt`, elegido mediante un bakeoff objetivo de 120 enunciados. La fonemizacion se delega en eSpeak-NG (GPL-3.0-or-later), que constituye una dependencia con licencia distinta a la de los pesos.

## Capacidades
- Sintesis de voz masculina en indonesio con salida de audio a 22,05 kHz.
- Cambio de codigo indonesio-ingles dentro de una misma frase (terminos tecnicos, nombres de producto, anglicismos).
- Ejecucion en CPU sin GPU, con RTF de 0,033 (aproximadamente 30 veces mas rapida que tiempo real) y latencias de 123-241 ms en 4 hilos.
- Procesamiento por lotes de texto a audio mediante la libreria `arbotts` o carga directa de los ficheros ONNX.
- No dispone de tool calling, capacidades de agente, vision ni audio de entrada.
- No dispone de modo de razonamiento ni de control de estilo o emocion documentado.

## Casos de uso
- Atencion al cliente en indonesio: generar respuestas de voz para menus telefonicos o asistentes automaticos en centros de contacto, aprovechando el bajo coste de inferencia en CPU y la licencia Apache-2.0.
- Locucion de contenido tecnico con anglicismos: narrar tutoriales, documentacion o noticias donde aparecen terminos en ingles, gracias al soporte de code-switching entrenado en 1.050 clips especificos.
- Accesibilidad en aplicaciones web y moviles: convertir texto a voz en tiempo real en el cliente o en un servidor modesto, con latencias por debajo de 250 ms que permiten respuestas casi inmediatas.
- Generacion de audiolibros y podcasts automatizados: procesar textos largos por lotes en CPU con un unico fichero ONNX de 60 MB, sin necesidad de infraestructura GPU.
- Sistemas de anuncios y notificaciones: integrar la sintesis en servicios de mensajeria o altavoces inteligentes para leer alertas y avisos personalizados en indonesio.
- Prototipado de asistentes de voz bilingues: usar la voz masculina Omar junto a la voz femenina Nina (misma licencia) para construir dialogos con dos locutores en fase de desarrollo.

## Benchmarks y rendimiento
Evaluacion publicada en la informacion disponible sobre el banco `ARBO-TTS-Bench-ID` (120/120 enunciados, Whisper `small` en CUDA, SpeechMOS `utmos22_strong`, CPU con 4 hilos, IC bootstrap al 95%):

| Modelo | Licencia | UTMOS ↑ | WER Best ↓ | CER Best ↓ | DSP Pass ↑ | Anomalia ↓ | RTF medio ↓ |
|---|---|---|---|---|---|---|---|
| ArboTTS v3.1 Omar FP32 | Apache-2.0 | 3,241 [3,199; 3,280] | 20,53% [17,90%; 23,10%] | 5,15% [4,31%; 5,93%] | 100,0% | 0,0% | 0,033 |
| Legacy ArboTTS v2.7 Omar FP32 | CC BY-NC-SA 4.0 | 3,019 [2,968; 3,073] | 24,44% [21,67%; 27,36%] | 6,40% [5,53%; 7,26%] | 100,0% | 0,0% | 0,037 |

Datos adicionales: en un conjunto reservado de 5 frases con code-switching indonesio-ingles, UTMOS medio de 3,4350 (pico 3,8194). En la categoria `01_code_switching_tech` el WER bajo de 39,89% a 23,97%, y en `09_scientific_medical_legal` de 35,79% a 19,69%.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en el modo habitual; el modelo corre en CPU. En GPU, el fichero ONNX FP32 de 60,57 MB ocupa menos de 100 MB, sin datos publicados de VRAM medidos.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU.
- GPU de consumo: cabe con holgura en cualquier GPU consumer, aunque el modo de ejecucion documentado es por CPU.
- Opciones de despliegue: libreria `arbotts` (`pip install git+https://github.com/ARBO-TEAM/arboTTS.git`) o carga directa de los ficheros ONNX con runtime ONNX; compatibilidad con Piper VITS.
- Latencia y throughput: RTF de 0,033 y latencias de 123-241 ms con 4 hilos de CPU; aproximadamente 30 veces mas rapida que tiempo real.

## Comparativa con modelos similares
| Modelo | Parametros / tamano | Contexto | Rendimiento (UTMOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArboTTS v3.1 Omar FP32 | 60,57 MB (FP32 ONNX) | no aplica | 3,241 | Apache-2.0 | ONNX en Hugging Face y repo GitHub |
| Legacy ArboTTS v2.7 Omar FP32 | no disponible | no aplica | 3,019 | CC BY-NC-SA 4.0 | no disponible |
| ArboTTS Nina v3 (voz femenina) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (`arbo-team/arbotts-nina-v3`) |
| TTS multilingue de TTSFree (servicio web) | no disponible | no aplica | no disponible | servicio propietario | plataforma web |

## Limitaciones y advertencias
- Ambito linguistico limitado a indonesio y cambio de codigo indonesio-ingles; no hay documentos que acrediten soporte de castellano ni de otros idiomas.
- Datos de entrenamiento sinteticos y filtrados con Whisper, por lo que la naturalidad puede degradarse fuera de los dominios cubiertos; UTMOS medio de 3,241 frente a 3,435 en el conjunto reservado.
- WER medio del 20,53% en el banco de evaluacion, con casos concretos mas altos; conviene revisar la inteligibilidad en textos largos o con terminologIA muy especifica.
- La fonemizacion depende de eSpeak-NG bajo GPL-3.0-or-later: aunque los pesos son Apache-2.0, la distribucion conjunta requiere cumplir la licencia GPL de la dependencia.
- El repositorio es un espejo no modificado: cualquier cambio en el repositorio original `arbo-team/arbotts-omar-v3` no se refleja automaticamente; la revision esta fijada.
- No se especifican sesgos conocidos, datos de genero, edad o acento mas alla de la voz masculina descrita como "Omar".
- La licencia Apache-2.0 permite uso comercial y re-distribucion con atribucion; no se aplican restricciones de uso no comercial en este modelo (a diferencia de la version 2.7 legacy).

## Enlaces
- Repositorio en Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-arbo-team-arbotts-omar-v3
- Repositorio original en Hugging Face: https://huggingface.co/arbo-team/arbotts-omar-v3
- Repositorio GitHub de ARBO-TEAM: https://github.com/ARBO-TEAM/arboTTS
- Release v3.1.0 en GitHub: https://github.com/ARBO-TEAM/arboTTS/releases/tag/v3.1.0
- Voz femenina companera (Nina v3): https://huggingface.co/arbo-team/arbotts-nina-v3
- Banco de evaluacion abierto: https://github.com/ARBO-TEAM/arbo-tts-bench-id
- Aplicacion TTSFree4U: https://ttsfree4u.vercel.app
