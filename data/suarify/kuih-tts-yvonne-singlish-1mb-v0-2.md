# Suarify/kuih-tts-yvonne-singlish-1mb-v0.2

## Resumen

`kuih-tts-yvonne-singlish-1mb-v0.2` es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify que reproduce una voz femenina en singlish (ingles de Singapur) a partir de un unico fichero ONNX de 985 KB. El modelo genera audio mono a 24 kHz y esta disenado para ejecutarse en CPU sin GPU, con una velocidad declarada de 35x tiempo real en un solo hilo de Ryzen 7 7730U, lo que lo situa en la categoria de TTS ultraligero para despliegue en dispositivos.

Se trata de la version 0.2 de la linea Yvonne de 1 MB, obtenida por destilacion del modelo Yvonne de 9 MB (v0.2) mediante un esquema de dos componentes: una parte acustica de 0,57 M de pesos y una parte de texto de 0,52 M de pesos. Segun la model card, iguala al modelo de 9 MB en UTMOS22 (3,20) y en error de caracteres medio por reconocimiento automatico (10,4%) sobre un conjunto de prueba de 100 lineas no vistas durante el entrenamiento.

Su relevancia actual radica en la combinacion de tamano (menos de 1 MB), coste computacional minimo y licencia Apache-2.0 para uso comercial, lo que permite integrar sintesis de voz en aplicaciones con recursos muy limitados o en entornos sin acelerador. El ambito linguistico es reducido: esta construido principalmente para singlish, con soporte declarado de ingles y malayo, y sin soporte de tamil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en dos partes (acustica + texto) exportado a ONNX; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1,09 M (0,57 M en la parte acustica + 0,52 M en la parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de sintesis de voz; entrada por linea de texto) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte acustica) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el fichero |
| Idiomas soportados | Ingles (singlish) y malayo; mandarín y lineas mixtas verificados de forma limitada; sin tamil |
| Licencia | Apache-2.0 (con posible licencia upstream declarada en el frontmatter; el frontmatter publicado indica Apache-2.0) |
| Formato de pesos | ONNX (fichero unico de 985 KB) |
| Frecuencia de muestreo | 24 kHz, mono |
| Vocabulario de entrada | Kokoro v1.1, ids generados por el frontend incluido |
| Entradas del modelo | `input_ids` (int64 [1,T]), `speed` (float32 [1]), `pitch` (float32 [1], semitonos), `range` (float32 [1]) |
| Version | 0.2 |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

La model card describe un esquema de entrenamiento en dos etapas sobre datos generados por el modelo Yvonne de 9 MB. Primero, el modelo de 9 MB leyo aproximadamente 11.000 lineas, produciendo 23 horas de audio con tiempos y tono conocidos con exactitud. Sobre ese audio se entreno la parte acustica (0,57 M de pesos) con perdidas espectrales y, posteriormente, con una etapa adversarial. Despues se entreno la parte de texto (0,52 M de pesos) para reproducir los mismos tiempos, tono y caracteristicas que el modelo de 9 MB. Los pesos se empaquetan a 8 bits en la parte acustica y a 4 bits en la mayor parte de la parte de texto, y se desempaquetan una sola vez al cargar el fichero.

Segun el autor, esta version reemplaza el enfoque empleado en v0.1 y constituye un modelo nuevo, no un reempaquetado del anterior. La informacion disponible no detalla el tipo de bloque neuronal (transformer, convolucional, etc.) de cada parte, ni el numero de tokens de entrenamiento en terminos de datos texto-audio mas alla de las 23 horas indicadas. El modelo acepta controles explicitos de velocidad, tono (en semitonos, con valor por defecto 0) y rango de movimiento tonal (1 normal, 0,5 mas plano, 1,5 mas vivo).

## Capacidades

- Sintesis de voz femenina en singlish a 24 kHz mono, orientada a acentos y expresiones propias del ingles de Singapur.
- Generacion de audio a partir de texto con control de velocidad (`speed`), tono (`pitch`, en semitonos) y rango tonal (`range`).
- Ejecucion en CPU sin necesidad de GPU, con rendimiento declarado de 35x tiempo real en un hilo de CPU Ryzen 7 7730U.
- Soporte parcial de malayo y de lineas mixtas; la model card indica que mandarín y lineas mixtas se comprobaron solo con 10 lineas cada una.
- Frontend de texto incluido basado en el vocabulario Kokoro v1.1 (requiere `misaki==0.9.4`, `jieba` y `pypinyin` para el procesamiento previo).
- No se declaran capacidades de clonacion de voz, control de emocion mas alla del rango tonal, ni sintesis multihablante.
- No hay soporte de tool calling, agentes ni razonamiento, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Avisos y recordatorios por voz en aplicaciones moviles o de escritorio: el fichero ONNX de menos de 1 MB puede empaquetarse dentro de la app y sintetizar mensajes en CPU, sin depender de servicios en la nube, con la ventaja de que el usuario no envia texto a terceros.
- Sistemas de megafonia o anuncios en comercios y transporte en Singapur y Malasia: frases como las de los ejemplos de la model card (avisos de citas, recordatorios de pago, informacion de trayectos) se ajustan al dominio de entrenamiento y la ejecucion en CPU permite desplegar en equipos de bajo coste.
- Atencion al cliente automatizada con respuestas pregrabadas dinamicas: el control de velocidad y tono permite adaptar el ritmo de locucion a menus telefonicos o IVR basicos en singlish, aunque no se declara integracion con motores de dialogo.
- Accesibilidad en pantallas y dispositivos de gama baja: al ocupar 985 KB y funcionar con ONNX Runtime, puede integrarse en lectores de pantalla embebidos en dispositivos con poca memoria, sintetizando texto corto en tiempo real.
- Prototipado rapido de interfaces conversacionales en singlish: los cuatro parametros de entrada (`input_ids`, `speed`, `pitch`, `range`) permiten experimentar con prosodia sin reentrenar, util para pruebas de experiencia de usuario con hablantes locales.
- Generacion de locuciones para videojuegos o contenidos en singlish con recursos limitados: la velocidad de 35x tiempo real en un hilo permite generar lotes de lineas sin GPU, aunque la variedad expresiva depende solo de los tres controles de prosodia disponibles.
- Investigacion en destilacion de modelos TTS: la model card documenta el proceso de destilacion desde un modelo de 9 MB a uno de 1 MB con pesos de 4 y 8 bits, lo que lo convierte en una referencia reproducible para estudiar compresion de TTS.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan esta version con el modelo Yvonne de 9 MB (v0.2) sobre 100 lineas no usadas en entrenamiento (60 en singlish; 40 en malayo, mandarín y mixtas).

| Metrica | Yvonne 1 MB v0.2 | Yvonne 9 MB v0.2 |
|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,20 | 3,20 |
| Error de caracteres medio por ASR | 10,4% | 10,4% |
| Error de caracteres mediano por ASR | 8,0% | 6,9% |
| Tamano de fichero | 985 KB | 9,3 MB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 35x tiempo real | 24x tiempo real |
| UTMOS22 en las 60 lineas de singlish | 3,30 | 3,33 |
| Error de caracteres medio en las 60 lineas de singlish | 11,3% | 9,8% |

El autor advierte de que UTMOS mide calidad de sonido y no acento, y que las puntuaciones dependen de las lineas de prueba, por lo que solo deben compararse dentro de esta tabla. No se han publicado resultados de benchmarks adicionales (por ejemplo MOS de escucha humana) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no requiere GPU y se ejecuta en CPU mediante ONNX Runtime.
- Memoria: el fichero de pesos ocupa 985 KB; el consumo total dependera de ONNX Runtime, del frontend de texto (misaki, jieba, pypinyin) y del buffer de audio generado.
- GPU recomendadas: no aplica; no se documenta ejecucion en GPU.
- Caben en GPU consumer: no aplica, aunque por tamano podria ejecutarse en cualquier GPU si el runtime lo soportase, extremo no documentado.
- Opciones de despliegue: ONNX Runtime (se muestra `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin` y un script `synth.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput: 35x tiempo real en un hilo de CPU Ryzen 7 7730U, frente a 24x tiempo real del modelo de 9 MB. No se publican cifras de latencia por frase ni de throughput en otros procesadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yvonne-singlish-1mb-v0.2 | 1,09 M | No aplica | UTMOS22 3,20; CER medio 10,4% | Apache-2.0 | Hugging Face, ONNX, 985 KB |
| kuih-tts-yvonne-singlish-9mb-v0.2 | No disponible (fichero de 9,3 MB) | No aplica | UTMOS22 3,20; CER medio 10,4% | No especificada en la informacion disponible | Hugging Face, referenciado en la model card |
| Otros modelos TTS de singlish | No disponible | No aplica | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita al modelo de 9 MB del mismo autor, que sirvio de base para la destilacion. No se dispone de datos de otros modelos TTS de singlish o de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado especificamente para singlish: el ingles de otros acentos y el malayo fuera de ese dominio pueden degradarse; la model card indica que malayo, mandarín y lineas mixtas se comprobaron solo con 10 lineas cada una.
- No hay soporte de tamil.
- Ciertas expresiones de jerga pueden sintetizarse de forma incorrecta, segun reconoce el autor.
- El error de caracteres mediano (8,0%) es peor que el del modelo de 9 MB (6,9%), aunque la media coincide.
- UTMOS22 no evalua el acento ni la inteligibilidad percibida por hablantes nativos; faltan evaluaciones MOS humanas.
- El modelo se destilo a partir de un modelo de 9 MB, por lo que hereda sus posibles sesgos de voz, prosodia y cobertura linguistica.
- Licencia Apache-2.0 con la salvedad de que el autor remite a `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts` por si hubiera licencias upstream adicionales; conviene revisarlos antes de uso comercial.
- El modelo se entrega "AS IS", sin garantia ni responsabilidad por parte de Suarify.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- La documentacion no especifica la arquitectura interna ni el proceso de entrenamiento en detalle suficiente para reproducirlo sin acceso al repositorio de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Modelo base de 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.2
- Repositorio de codigo y licencias: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2/resolve/main/samples/01.wav (y del 02.wav al 10.wav en la misma ruta)
