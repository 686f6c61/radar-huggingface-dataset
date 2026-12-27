# NikitHamal/sakhiya-laya-en

## Resumen

Sakhiya Laya EN es un modelo de texto a voz (TTS) en ingles, desarrollado por Nikit Hamal dentro del proyecto Sakhiya, que convierte texto en audio mono a 24 kHz. Su rasgo diferencial es el tamano: 4,5 millones de parametros y tan solo 4,84 MB en GGUF Q8_0 (o 5,18 MB en ONNX INT8), lo que lo hace apto para sintesis en CPU sin GPU dedicada.

La arquitectura combina un codificador-decodificador neuronal con un sintetizador fuente-filtro ligero (`LayaSF`) que modela los parametros acusticos. Se distribuye en dos variantes de pesos: dos ficheros ONNX cuantizados a INT8 (codificador de fonemas y prosodia de 2,04 MB, y decodificador de parametros acusticos de 3,14 MB) y un paquete GGUF Q8_0 nativo.

Su relevancia actual reside en que habilita TTS embebido en navegador o en dispositivos con recursos muy limitados, con un SDK web (`sakhiya.js`) y una licencia propia que permite uso comercial con atribucion, aunque prohibe redistribuir pesos modificados o entrenar otros modelos de voz con sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acustico fuente-filtro (`LayaSF`) |
| Parametros totales | 4.554.605 (unos 4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS por fonemas, sin contexto textual definido) |
| Tipos de cuantizacion | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`) y GGUF (`model.q8_0.gguf`) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamanos de fichero | 2,04 MB (encoder ONNX) + 3,14 MB (decoder ONNX); 4,84 MB (GGUF Q8_0) |
| Libreria | ONNX |

## Arquitectura y entrenamiento

El modelo se estructura en dos etapas: un codificador neuronal de fonemas y prosodia que transforma la entrada textual en representaciones intermedias, y un decodificador que produce parametros acusticos. Esos parametros alimentan `LayaSF`, un sintetizador fuente-filtro implementado en DSP ligero (la implementacion de referencia es `docs/laya_sf.js` del repositorio Sakhiya), que genera la forma de onda final a 24 kHz mono.

La informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo se publica con cuantizacion INT8 para ONNX y Q8_0 para GGUF, lo que reduce el peso por debajo de los 5 MB en ambos formatos.

## Capacidades

- Sintesis de voz en ingles a partir de texto (pipeline `text-to-speech`).
- Salida de audio a 24 kHz mono.
- Codificacion de fonemas y prosodia mediante el codificador neuronal.
- Generacion de parametros acusticos mediante el decodificador neuronal.
- Sintesis final mediante el sintetizador fuente-filtro `LayaSF`.
- Ejecucion en CPU (segun la model card, sintesis a 24 kHz mono en CPU).
- Integracion en navegador mediante el SDK web `sakhiya.js` (`Sakhiya.load` y `voice.play`).
- Inferencia autoalojada con ONNX Runtime usando `config.json` para la tabla de simbolos foneticos y los parametros DSP.
- No se documentan capacidades de clonacion de voz, control emocional, vision, tool calling ni agentes.

## Casos de uso

- TTS en navegador sin backend: el SDK `sakhiya.js` permite cargar el modelo y reproducir texto con `voice.play("Hello, I am Sakhiya.")`, evitando costes de servidor y latencia de red.
- Asistentes locales en dispositivos de bajos recursos: con 4,84 MB en GGUF Q8_0 y sintesis en CPU, cabe en Raspberry Pi o microcontroladores con ONNX Runtime y sirve para avisos y lectura de texto.
- Accesibilidad web: lectura en voz alta de contenido dinamico en paginas donde no se quiere depender de las voces del sistema operativo ni de APIs en la nube.
- Pruebas automatizadas de interfaces de voz: generar clips de audio deterministas en pipelines de CI para validar interacciones de voz sin contratar servicios externos.
- Prototipado de agentes conversacionales: sustitucion rapida de la capa TTS durante el desarrollo de un asistente antes de pasar a un modelo de mayor calidad.
- Educacion e investigacion en sintesis de voz: el codigo del sintetizador fuente-filtro en JavaScript y los pesos ONNX permiten estudiar el pipeline completo codificador-decoder-DSP con una huella minima.
- Anuncios y notificaciones en aplicaciones de escritorio o extensiones: generar mensajes hablados cortos en ingles sin depender de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara metricas de tamano (4,5 M de parametros, 5,18 MB ONNX INT8, 4,84 MB GGUF Q8_0) y la frecuencia de muestreo de 24 kHz; no hay valores de MOS, WER ni comparativas de latencia.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuracion documentada, ya que la sintesis se ejecuta en CPU con pesos de 4,84-5,18 MB.
- GPU recomendadas: no disponible; no se documenta aceleracion por GPU.
- GPU de consumo: no es necesario; el modelo cabe en cualquier equipo con CPU moderna y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime con `laya_enc.int8.onnx` y `laya_dec.int8.onnx` mas `config.json`; GGUF Q8_0 con el sintetizador de referencia; SDK web `sakhiya.js` en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakhiya Laya EN | 4,5 M | No disponible | Ingles | Sakhiya Preview Model License v1.0 (uso comercial con atribucion) | ONNX INT8, GGUF Q8_0 | Hugging Face + SDK web |
| Piper (referencia de TTS en CPU) | No disponible en la informacion | No disponible | Multiples | No disponible en la informacion | ONNX | No disponible en la informacion |
| Coqui TTS / XTTS (referencia de TTS) | No disponible en la informacion | No disponible | Multiples | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos verificados en la informacion proporcionada para comparar parametros, contexto o rendimiento con alternativas concretas; la tabla anterior solo senala categorias de referencia y marca los campos no disponibles.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evidencia de soporte multilingue.
- Al ser un modelo de 4,5 M de parametros, la calidad de prosodia y naturalidad sera inferior a la de modelos TTS de mayor tamano; no hay datos de MOS que lo confirmen.
- Riesgo de alucinacion en TTS: no se documenta control de errores en la conversion de texto a fonemas ni en la prosodia.
- Licencia restrictiva: permite uso comercial con atribucion obligatoria (`Voice by Sakhiya` + enlace al repositorio), pero prohibe redistribuir pesos modificados, entrenar otros modelos de voz con sus salidas o pesos, y suplantar identidades.
- La model card no documenta sesgos por acento, genero o estilo de voz.
- Sin benchmarks publicados: no hay forma de validar objetivamente la calidad frente a alternativas.
- Dependencia de una implementacion externa del sintetizador fuente-filtro (`docs/laya_sf.js`) para reproducir el pipeline completo fuera del SDK web.
- Repositorio con tamano reportado de 0,0 GB en el Hub y 0 likes; comunidad muy reducida (221 descargas), lo que implica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya-en
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
