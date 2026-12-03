# Suarify/kucing-tts-omar-expression-0.1

## Resumen

Kucing TTS — Omar Expression 0.1 es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado bajo licencia Apache-2.0. Se distribuye como un unico fichero ONNX cuantizado de 8,46 MB, lo que lo situa en la categoria de modelos TTS ultra-ligeros aptos para inferencia en CPU o en dispositivos con recursos muy limitados. El modelo se integra mediante la libreria `kucing` y acepta texto malayo con etiquetas de expresion embebidas que modifican la prosodia (F0, velocidad y energia) antes del vocoder.

La caracteristica diferencial es el control de emociones mediante etiquetas de estilo en linea: el usuario escribe el texto e intercala marcas como `[sedih]` (triste), `[gembira]` (feliz) o `[marah]` (enfadado) para modular la entonacion, y marcas de evento como `[ketawa]` (risa) o `[nangis]` (llanto) que insertan clips cortos interpretados con la misma voz del personaje "Omar". Esto permite generar audio expresivo sin necesidad de reentrenar ni de disponer de un pipeline separado de control emocional.

El modelo esta orientado a un unico idioma (malayo, codigo `ms`) y a una unica voz. No es un modelo de proposito general: es un componente especializado para aplicaciones de voz en malayo donde se requiera una voz concreta con control expresivo y un coste computacional minimo. Su publicacion es reciente (noviembre de 2026) y su adopcion en Hugging Face es todavia muy baja (54 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (segun tag `style_text_to_speech_2`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, no modelo de lenguaje) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero cuantizado de 8,46 MB) |

## Arquitectura y entrenamiento

El modelo se etiqueta como `style_text_to_speech_2`, lo que indica una implementacion basada en StyleTTS 2, una arquitectura de sintesis de voz que combina un encoder de texto, un modulo de estilo y un decoder acustico con vocoder, y que se caracteriza por generar habla natural mediante difusion de estilo y entrenamiento adversario. El autor no documenta en la model card el numero de parametros, el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado.

La innovacion declarada es el sistema de etiquetas de expresion: las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, etc.) modifican F0, velocidad y energia antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos grabados o sintetizados con la voz de Omar. No se detalla si el control de estilo se implementa como condicionamiento del modelo o como post-procesado sobre los parametros prosodicos. El repositorio no contiene informacion sobre el dataset ni sobre el proceso de entrenamiento.

## Capacidades

- Sintesis de voz en malayo a partir de texto plano.
- Control de emocion mediante etiquetas de estilo en linea: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Insercion de eventos vocales no verbales: `[ketawa]` (risa), `[hela]` (respiracion), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Voz unica de personaje ("Omar"), sin seleccion de hablante.
- Inferencia via ONNX, con soporte de ejecucion en CPU.
- Integracion mediante la libreria Python `kucing` (`from kucing import Kucing`).
- No soporta tool calling, function calling, agentes, vision ni audio de entrada.
- No dispone de modo de razonamiento (thinking mode).

## Casos de uso

- **Generacion de audiolibros y narracion expresiva en malayo**: el modelo permite marcar cada parrafo con un estilo emocional (`[sedih]`, `[tenang]`, `[gembira]`) para que la narracion acompanie el tono del texto, sin necesidad de un actor de voz ni de un pipeline de control prosodico adicional.
- **Prototipado rapido de asistentes de voz en malayo**: al pesar 8,46 MB y ejecutarse en ONNX, se puede integrar en un servicio backend o en una aplicacion de escritorio para validar flujos conversacionales TTS antes de invertir en un modelo mayor.
- **Contenido para redes sociales y videos cortos**: la insercion de eventos como `[ketawa]` o `[terkejut]` permite generar clips con reacciones vocales sin edicion manual, util para creadores que producen contenido en malayo de forma automatizada.
- **Sistemas de respuesta vocal embebidos o de bajo consumo**: el tamano reducido del fichero ONNX cuantizado permite desplegarlo en dispositivos edge, Raspberry Pi o contenedores con poca memoria, donde un TTS basado en GPU no seria viable.
- **Videojuegos y experiencias interactivas con un personaje fijo**: la voz unica de Omar y sus estilos encajan en un NPC que debe expresar emociones (miedo, enfado, alegria) segun el estado de la partida, con la etiqueta correspondiente insertada dinamicamente por el motor del juego.
- **Accesibilidad y lectura de textos con enfasis emocional**: para aplicaciones de lectura en voz alta en malayo que necesiten transmitir el tono de un mensaje (por ejemplo, una notificacion de malas noticias con `[sedih]` o una alerta con `[terkejut]`), el control por etiquetas ofrece una via sencilla de modular la salida.
- **Generacion de datos de voz sintetica para pruebas**: util para crear corpus de audio de prueba en malayo con distintas emociones y eventos, destinados a validar sistemas de reconocimiento de voz o de analisis de sentimiento vocal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible; al ser un fichero ONNX de 8,46 MB cuantizado, la huella de memoria es minima y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- **GPU recomendadas**: no se especifican; el modelo esta pensado para inferencia en CPU. Cualquier GPU (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo, pero no se documenta aceleracion GPU especifica.
- **GPU consumer**: si, cabe en cualquier GPU consumer y en la mayoria de dispositivos con unos pocos cientos de MB de RAM libre.
- **Opciones de despliegue**: ONNX Runtime (via la libreria `kucing`), y potencialmente otros runtimes compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Formato | Contexto |
|---|---|---|---|---|---|---|
| Kucing TTS — Omar Expression 0.1 | TTS StyleTTS 2 | no disponible | malayo | Apache-2.0 | ONNX | no aplica |
| Coqui XTTS v2 | TTS multilingue con clonacion | no disponible | multilingue | Coqui Public Model License (no comercial) | varios | no aplica |
| Piper TTS | TTS ligero | no disponible | multilingue | MIT | ONNX | no aplica |
| StyleTTS 2 (original) | TTS | no disponible | ingles principalmente | MIT | PyTorch | no aplica |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de Suarify que permitan una comparacion cuantitativa con estas alternativas. Frente a Piper, ambos comparten el enfoque ligero en ONNX, pero Piper no ofrece control emocional por etiquetas. Frente a XTTS v2, el modelo de Suarify esta limitado al malayo y a una sola voz, pero su licencia Apache-2.0 permite uso comercial sin las restricciones de la licencia de Coqui.

## Limitaciones y advertencias

- **Idioma unico**: solo soporta malayo (`ms`); el texto en otros idiomas producira resultados incorrectos o ininteligibles.
- **Voz unica**: no hay seleccion de hablante ni clonacion; todas las salidas usan la voz de Omar.
- **Documentacion escasa**: la model card no detalla arquitectura exacta, numero de parametros, datos de entrenamiento ni proceso de evaluacion, lo que dificulta auditar su calidad.
- **Riesgo de alucinacion acustica**: como todo TTS, puede generar prosodia incorrecta, artefactos o pronunciaciones erroneas en palabras poco frecuentes o fuera del dominio de entrenamiento.
- **Sesgos**: no se documentan sesgos, pero al entrenarse presumiblemente con una voz y un corpus limitados, puede reflejar las caracteristicas del hablante y del registro utilizados.
- **Licencia**: Apache-2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- **Madurez**: con 54 descargas y 0 likes, es un modelo muy reciente y con poca validacion por parte de la comunidad; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.
- **Eventos no verbales**: los clips insertados por etiquetas de evento pueden sonar desconectados del texto si no se colocan con cuidado, y su calidad no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-expression-0.1
- Perfil del autor: https://huggingface.co/Suarify
- Paper de StyleTTS 2 (arquitectura de referencia): https://arxiv.org/abs/2306.07691
- Repositorio de StyleTTS 2: https://github.com/yl4579/StyleTTS2
- ONNX Runtime: https://onnxruntime.ai/
