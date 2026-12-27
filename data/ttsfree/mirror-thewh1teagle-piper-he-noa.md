# ttsfree/mirror-thewh1teagle-piper-he-noa

## Resumen

`ttsfree/mirror-thewh1teagle-piper-he-noa` es un espejo sin modificar del repositorio de voces Piper `thewh1teagle/piper-he-noa`, mantenido por el proyecto TTSFree4U para que las voces sigan funcionando si el repositorio original se mueve o desaparece. No es un modelo nuevo: reproduce byte a byte los ficheros de runtime (con SHA-256 verificado) de la revisión `23f8e06909e9a1e562a50f99df63e3785451379a` del origen.

El modelo subyacente es una voz de síntesis de habla (text-to-speech) Piper basada en VITS en tamano "medium", distribuida en formato ONNX a 22,05 kHz. Incluye dos hablantes en el mismo fichero: `noa` (id 0, hebreo, voz femenina) y `ljspeech` (id 1, ingles), seleccionables mediante el campo de hablante de la configuración de Piper.

Su relevancia practica es acotada pero clara: es un TTS de baja latencia y apto para CPU, con un frontend fonetico especifico para hebreo (`phoneme_type: hebrew`, transcripcion a IPA con acentos mediante renikud), lo que permite generar audio en hebreo sin depender de infraestructura GPU. El repo ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (text-to-speech, generador acustico + vocoder integrados), variante medium |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; la entrada es texto a sintetizar) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precision de exportacion estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | Hebreo (`he`, hablante `noa`) e ingles (`en`, hablante `ljspeech`) |
| Licencia | CC BY 4.0 para el modelo Piper; los datos de entrenamiento de `noa` derivan de un subconjunto de SASPEECH (OpenSLR SLR134) con licencia no comercial de IPBC segun las notas del espejo |
| Formato de pesos | ONNX (`he_IL-noa-medium.onnx`, 77.056.101 bytes) + configuracion JSON; se menciona tambien un checkpoint PyTorch `noa-ljspeech-step20322.pt` en el repo original |

## Arquitectura y entrenamiento

La arquitectura es Piper VITS en configuracion medium, exportada a ONNX para inferencia. El modelo se inicializo desde `en_US-ljspeech-medium` (entrenado desde cero sobre LJSpeech, de dominio publico) y se convirtio a multi-hablante con la condicion de hablante inicializada a cero, de modo que el comportamiento inicial coincide con el modelo base antes de especializarse.

Los datos de entrenamiento son dos conjuntos de unas 24 horas cada uno. Para `noa` se generaron 24 h de habla en hebreo con Chatterbox (MIT) a partir de frases del corpus Knesset, filtradas con Whisper; para `ljspeech` se uso el dataset LJSpeech (~24 h, dominio publico). El entrenamiento alcanzo 20322 pasos con un mejor mel L1 held-out de 0.405. El codigo de ajuste fino esta en `piper-tts-finetune`, y el frontend de fonemas para hebreo combina el diacritizador Nakdimon (MIT) con un port a IPA de `piper1-gpl` (GPL-3.0-or-later). No se documenta uso de RLHF ni DPO, algo esperable en un modelo TTS de este tipo.

## Capacidades

- Sintesis de voz en hebreo con la voz femenina `noa` y en ingles con `ljspeech`, ambas en el mismo fichero ONNX.
- Conversion de texto plano en hebreo a IPA acentuado mediante la convencion de fonemas de renikud (`phoneme_type: hebrew`).
- Salida de audio a 22,05 kHz con inferencia rapida y viable en CPU.
- Seleccion de hablante por identificador (0 para `noa`, 1 para `ljspeech`).
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo de texto a voz.
- No se documentan capacidades de clonacion de voz ni control de prosodia mas alla del hablante y la puntuacion.

## Casos de uso

- Lectura de contenido en hebreo en aplicaciones web: integrar Piper con el fichero ONNX y el frontend de renikud permite convertir articulos o notificaciones en audio en el servidor sin GPU, gracias al coste reducido de la inferencia en CPU.
- Accesibilidad en interfaces en hebreo: generar locuciones para lectores de pantalla y menus de navegacion, usando `noa` como voz por defecto a 22,05 kHz.
- Audiolibros y boletines de noticias en hebreo: sintetizar lotes de texto de forma offline con el CLI de Piper (`uvx --from piper-tts piper -m he_IL-noa-medium.onnx -f salida.wav`), aprovechando el soporte nativo de hebreo sin depender de servicios en la nube.
- Sistemas de anuncios y megafonia interna: generar avisos de voz en tiempo real o pregenerados para entornos con hardware modesto, donde el modelo medium en CPU ofrece latencia baja.
- Aplicaciones bilingues hebreo-ingles: el uso del mismo modelo con dos hablantes simplifica el despliegue de asistentes que alternan entre ambos idiomas sin cargar dos modelos separados.
- Prototipado de asistentes conversacionales: encadenar un LLM con este TTS para pruebas de bucle completo texto-voz mientras el uso sea no comercial, teniendo en cuenta la restriccion de licencia de los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la metrica de entrenamiento: mejor mel L1 held-out de 0.405 en el paso 20322.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU sin problemas; el consumo de memoria ronda el tamano del fichero ONNX (~73,5 MiB) mas el overhead del runtime ONNX.
- GPU no requerida; si se usa, cualquier GPU con soporte ONNX Runtime acelera la generacion, pero no se documentan cifras de latencia o throughput.
- Opciones de despliegue: Piper (`piper-tts` via `uvx` o Python), ONNX Runtime; el checkpoint PyTorch `noa-ljspeech-step20322.pt` permite reentrenamiento con `piper-tts-finetune`.
- El espejo ocupa 0,1 GB en total en disco.
- Latencia y throughput exactos: no disponible (Piper se describe como rapido y apto para CPU, sin numeros concretos en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-thewh1teagle-piper-he-noa` (este) | TTS VITS/ONNX medium | he, en | no aplica | CC BY 4.0 (modelo); datos `noa` con licencia no comercial IPBC | Espejo en HF, revision fija |
| `en_US-ljspeech-medium` (origen de inicializacion) | TTS VITS/ONNX medium | en | no aplica | Dominio publico / LJSpeech | Piper voices en HF |
| `nl_BE rdh` base (mencionado como base del fine-tuning Piper he_IL saspeech) | TTS Piper | nl | no aplica | CC0 | Piper voices en HF |
| Piper `he_IL saspeech` | TTS Piper | he | no aplica | Licencia no comercial IPBC (SASPEECH) | Usado por TTSFree4U segun las notas del espejo |

No se dispone de cifras comparativas de calidad (MOS, mel error) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del espejo advierte de que los derechos permanecen en los autores originales y que el espejo no anade ninguna licencia; aunque la cabecera declare CC BY 4.0, las notas de TTSFree4U indican que los datos de entrenamiento de `noa` proceden de SASPEECH (OpenSLR SLR134), con licencia no comercial, sin uso de radiodifusion ni politico y sin implicacion de respaldo. Para uso comercial habria que licenciar de forma independiente con IPBC.
- El frontend de fonemas hebreo usa codigo derivado de `piper1-gpl`, con licencia GPL-3.0-or-later; conviene revisar las implicaciones de licencia si se distribuye el software completo.
- El modelo `noa` se entreno con audio sintetico generado por Chatterbox a partir de frases de Knesset; pueden aparecer artefactos de habla sintetica y sesgos derivados del dominio parlamentario.
- Es un TTS, no un modelo de lenguaje: no genera texto ni razona; la calidad depende del frontend de fonemas (renikud) para textos sin vocalizar.
- El espejo se ancla a una revision concreta del origen (`23f8e06909e9a1e562a50f99df63e3785451379a`); actualizaciones del modelo original no se reflejaran automaticamente.
- No hay datos publicados de benchmarks de calidad ni de latencia.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-thewh1teagle-piper-he-noa
- Repositorio original: https://huggingface.co/thewh1teagle/piper-he-noa
- Piper (OHF-Voice, piper1-gpl): https://github.com/OHF-Voice/piper1-gpl
- Codigo de ajuste fino: https://github.com/thewh1teagle/piper-tts-finetune
- Renikud (fonemas hebreos): https://renikud.github.io
- Chatterbox (generacion de audio sintetico): https://github.com/resemble-ai/chatterbox
- LJSpeech: https://keithito.com/LJ-Speech-Dataset/
- TTSFree4U: https://ttsfree4u.vercel.app
