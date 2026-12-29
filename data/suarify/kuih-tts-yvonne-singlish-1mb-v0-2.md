# Suarify/kuih-tts-yvonne-singlish-1mb-v0.2

## Resumen
kuih-tts-yvonne-singlish-1mb-v0.2 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify que genera una voz femenina en singlish (ingles de Singapur) a partir de un unico archivo ONNX de 985 KB. El modelo se ejecuta en CPU, produce audio mono a 24 kHz y esta disenado especificamente para el registro coloquial de Singapur, incluyendo expresiones como "can lah" o "alamak".

Su relevancia reside en el compromiso entre tamano y calidad: segun la model card, en un conjunto de prueba de 100 lineas no vistas durante el entrenamiento obtiene la misma puntuacion UTMOS22 (3,20 sobre 5) y el mismo error caracter medio (10,4 %) que el modelo del que deriva, Yvonne 9 MB v0.2, con un archivo casi diez veces menor. Ademas, procesa audio a 35 veces el tiempo real en un solo hilo de CPU (Ryzen 7 7730U), frente a 24 veces del modelo de 9 MB.

La arquitectura combina un componente de sintesis de audio y un componente de texto entrenados por separado, con pesos empaquetados a 8 bits (audio) y mayoritariamente 4 bits (texto), que se desempaquetan una vez al cargar el archivo. El modelo es de acceso publico bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos componentes: modulo de audio (0,57 M pesos) y modulo de texto (0,52 M pesos); pesos empaquetados a 8 bits (audio) y mayoritariamente 4 bits (texto), desempaquetados al cargar |
| Parametros totales | Aproximadamente 1,09 M de pesos (0,57 M de audio + 0,52 M de texto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech); entrada por `input_ids` de longitud T variable |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (componente de audio) y mayoritariamente 4 bits (componente de texto) en el propio archivo ONNX |
| Idiomas soportados | Ingles (singlish) y malayo (ms); la model card menciona comprobaciones limitadas en mandarin y lineas mixtas; sin tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 985 KB); vocabulario Kokoro v1.1 |

## Arquitectura y entrenamiento
El modelo se construye en dos fases a partir del modelo Yvonne 9 MB v0.2. Primero, el modelo de 9 MB leyo unas 11 000 lineas, generando 23 horas de audio con tiempos y tono conocidos con exactitud. Sobre ese audio se entreno un pequeno componente de sonido (0,57 M de pesos), primero con perdidas espectrales y despues con una etapa adversarial. A continuacion se entreno un componente de texto (0,52 M de pesos) para reproducir los mismos tiempos, tono y caracteristicas que el modelo de 9 MB.

Los pesos se empaquetan a 8 bits en el componente de audio y mayoritariamente a 4 bits en el de texto, y se desempaquetan una sola vez al cargar el archivo ONNX. Segun el autor, esta es una nueva aproximacion que sustituye al enfoque de v0.1: no es un modelo reempaquetado, sino uno nuevo.

La interfaz de inferencia acepta cuatro entradas: `input_ids` (int64, forma [1,T], identificadores del vocabulario Kokoro v1.1 generados por el frontend), `speed` (float32 [1], donde 1 es velocidad normal y valores mayores aceleran), `pitch` (float32 [1], semitonos arriba o abajo, por defecto 0) y `range` (float32 [1], movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo).

## Capacidades
- Sintesis de voz femenina en singlish con prosodia ajustable mediante los parametros `speed`, `pitch` y `range`.
- Generacion de audio mono a 24 kHz desde texto con identificadores del vocabulario Kokoro v1.1.
- Inferencia en CPU con `onnxruntime`, sin necesidad de GPU.
- Manejo del registro coloquial de Singapur (expresiones como "can lah", "alamak", "makan").
- Soporte limitado de malayo, mandarin y lineas mixtas, comprobado solo sobre 10 lineas por categoria segun la model card.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo text-to-speech puro.

## Casos de uso
- Atencion al cliente automatizada en Singapur: el modelo genera respuestas habladas con el registro local del cliente, lo que reduce la distancia percibida frente a voces genericas en ingles britanico o estadounidense.
- Sistemas de respuesta de voz interactiva (IVR) en CPU: al procesarse a 35 veces el tiempo real en un solo hilo, permite desplegar locuciones en servidores sin GPU y con coste de computo bajo.
- Locuciones de aplicaciones moviles y dispositivos empotrados: el archivo ONNX de 985 KB cabe en dispositivos con memoria muy limitada y no requiere conexion a servicios en la nube.
- Audiolibros y contenido en plataformas locales: la voz de 24 kHz y la prosodia ajustable (tono y rango) permiten narrar textos con variaciones de velocidad y enfasis.
- Accesibilidad y lectura de texto en voz alta: integracion en lectores de pantalla o asistentes para usuarios que prefieren el registro singlish al ingles estandar.
- Generacion de muestras y prototipos de produccion: el modelo puede usarse para validar guiones de voz antes de grabar con locutores humanos, con las 10 muestras publicadas como referencia de calidad.
- Educacion de idiomas: practicar frases en malayo o en singlish con el parametro `speed` ajustado para distintos niveles de dificultad.

## Benchmarks y rendimiento

| Metrica | Yvonne 1 MB v0.2 (este modelo) | Yvonne 9 MB v0.2 |
|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,20 | 3,20 |
| Error caracter medio por reconocimiento de voz | 10,4 % | 10,4 % |
| Error caracter mediano | 8,0 % | 6,9 % |
| Tamano de archivo | 985 KB | 9,3 MB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 35x tiempo real | 24x tiempo real |

Sobre las 60 lineas de singlish del conjunto de prueba: UTMOS 3,30 (modelo de 9 MB: 3,33) y error caracter medio del 11,3 % (modelo de 9 MB: 9,8 %). El conjunto de prueba son 100 lineas no vistas en entrenamiento: 60 de singlish y 40 de malayo, mandarin y mixtas. La model card advierte que UTMOS mide calidad de sonido, no acento, y que las puntuaciones dependen de las lineas de prueba, por lo que solo deben compararse dentro de esta tabla.

## Requisitos de hardware
- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU con `onnxruntime` (un modelo de 985 KB no requiere GPU).
- GPU recomendadas: no disponibles ni necesarias; cualquier CPU puede ejecutarlo, y la model card no documenta requisitos de GPU.
- Cabe en cualquier dispositivo: 985 KB de archivo ONNX.
- Despliegue: `onnxruntime` con las dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin` (segun el ejemplo de instalacion de la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que es un modelo TTS.
- Latencia y throughput: 35 veces el tiempo real en 1 hilo de CPU sobre un Ryzen 7 7730U, segun el autor.

Advertencia: el repositorio figura con un tamano de 0,0 GB en la ficha de Hugging Face pese a que la model card indica un archivo de 985 KB, lo que sugiere que los pesos pueden no estar completamente subidos o que la ficha aun no se ha actualizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yvonne-singlish-1mb-v0.2 | ~1,09 M de pesos (0,57 M audio + 0,52 M texto) | No aplica (TTS) | UTMOS22 3,20; error caracter medio 10,4 %; 35x tiempo real en CPU | Apache-2.0 | Publico en Hugging Face |
| Yvonne 9 MB v0.2 (modelo base) | 9 MB de pesos | No aplica (TTS) | UTMOS22 3,20; error caracter medio 10,4 %; 24x tiempo real en CPU | No disponible en la informacion proporcionada | Publico en Hugging Face |
| Kuih TTS v0.1 | No disponible | No disponible | No disponible | No disponible | Publico en Hugging Face, segun la model card |

## Limitaciones y advertencias
- Sesgos conocidos: el modelo esta entrenado para el acento y el registro del singlish de Singapur; puede sonar inadecuado para auditorios de ingles estandar.
- Riesgo de alucinacion: no aplica como tal, pero la model card advierte que algunas expresiones coloquiales pueden pronunciarse de forma errónea.
- Limitaciones de idioma: el modelo esta disenado para singlish; malayo, mandarin y lineas mixtas solo se comprobaron en 10 lineas por categoria, por lo que la calidad en esos idiomas no esta garantizada. No soporta tamil.
- Restricciones de licencia: Apache-2.0, libre para uso comercial y no comercial, salvo donde se declare una licencia de origen en el frontmatter de la model card y en los archivos `LICENSE` y `NOTICE` del repositorio de GitHub.
- Caveat de produccion: el repositorio figura con 0,0 GB de tamano y 0 descargas en el momento de la consulta; conviene verificar que los pesos y el codigo de inferencia esten efectivamente disponibles antes de integrar el modelo.
- La model card advierte que las puntuaciones UTMOS miden calidad de sonido, no fidelidad de acento, y que no son comparables con tablas externas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Modelo base Yvonne 9 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de voz: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2/resolve/main/samples/01.wav (y archivos 02.wav a 10.wav en la misma ruta)
