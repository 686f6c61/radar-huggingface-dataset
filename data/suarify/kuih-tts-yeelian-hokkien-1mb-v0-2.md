# Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2

## Resumen

kuih-tts-yeelian-hokkien-1mb-v0.2 es un modelo de síntesis de voz (text-to-speech) en hokkien, desarrollado por Suarify, que genera audio de 24 kHz en un único archivo ONNX de 985 KB ejecutable íntegramente en CPU. Acepta como entrada caracteres chinos tradicionales o simplificados y produce una voz femenina denominada Yeelian. Es relevante porque demuestra que es posible comprimir un sistema TTS para una lengua de bajos recursos, con más de 1 millón de hablantes y poca cobertura en herramientas convencionales, en un despliegue minúsculo (menos de 1 MB) que funciona sin GPU.

El modelo no es un transformer de propósito general, sino un sistema TTS compacto de dos partes: una parte de texto (0,52 M de pesos, mayoritariamente a 4 bits) y una parte de sonido (0,57 M de pesos, a 8 bits), empaquetadas en un solo fichero. La decodificación tiene lugar a 24 kHz en mono y la síntesis se acelera mediante parámetros de velocidad, tono y rango de tono. El autor lo distribuye con licencia Apache-2.0 y sin token de acceso, lo que lo hace adecuado para integraciones locales y de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema TTS ONNX de dos etapas: frontend G2P (Kokoro v1.1 vocab) y decodificador acústico; pesos empaquetados a 8 bits (sonido) y 4 bits (texto) |
| Parámetros totales | Aprox. 1,09 M (0,57 M en la parte de sonido + 0,52 M en la parte de texto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS, no de lenguaje); la duración está limitada por la frase de entrada |
| Tipos de cuantización | Intrínseca: 8 bits (sonido) y 4 bits (texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Hokkien (`nan`); entrada en caracteres chinos tradicionales o simplificados |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único archivo de 985 KB) |

## Arquitectura y entrenamiento

El sistema se compone de un frontend de conversión grafema-a-fonema (G2P) para hokkien y una red acústica de decodificación compacta. Se parte de la arquitectura Kuih TTS del propio autor, inspirada en Kokoro v1.1 para el vocabulario de entrada: la entrada del modelo son `input_ids` de tipo `int64` con forma `[1, T]` generados por el frontend, acompañados de parámetros escalares `speed`, `pitch` (en semitonos) y `range` (movimiento de tono). La salida es audio mono a 24 kHz.

El entrenamiento se realizó en dos fases documentadas por el autor: la parte de sonido partió de Yeeling 1 MB y se adaptó a esta voz con aproximadamente 600 líneas leídas por el modelo de 9 MB; después la parte de texto aprendió el timing, el tono y las características del modelo de 9 MB a partir de 6.000 líneas. Los pesos se empaquetan en 8 bits (sonido) y en su mayoría 4 bits (texto) y se desempaquetan una sola vez al cargar el fichero. La verificación se hizo con MERaLiON-3-3B-ASR y el audio docente procede de MERaLiON-OmniVoice-Hokkien-TTS; el G2P proviene de `sivasub987/paradee-hokkien-tts` (Apache-2.0) con léxico del Diccionario de Minnan de Taiwán vía `g0v/moedict-data-twblg` (CC BY-SA 4.0).

## Capacidades

- Síntesis de voz femenina (voz Yeelian) a 24 kHz en mono.
- Acepta hokkien escrito en caracteres chinos tradicionales o simplificados; el frontend convierte grafemas a fonemas vía G2P.
- Control de velocidad (factor >1 acelera), tono en semitonos y rango de movimiento de tono (por defecto 1; 0.5 más plano, 1.5 más animado).
- Ejecución en CPU con ONNX Runtime, sin GPU ni dependencias de cálculo intensivo.
- Modelo de un solo archivo (985 KB) con pesos desempacados al cargar.
- Inferencia muy rápida en un hilo de CPU: 32x tiempo real en Ryzen 7 7730U (56x en la variante Fast).
- No soporta tool calling, agentes, visión, razonamiento multi-paso ni otras modalidades; es exclusivamente TTS en hokkien.

## Casos de uso

- Locución de avisos para transporte público o comercios locales en zonas de habla hokkien: el modelo funciona en CPU y con 985 KB de pesos, por lo que puede incrustarse en dispositivos de bajo coste y generar frases cortas en tiempo real (32x tiempo real en un núcleo de CPU).
- Lectura de contenidos en hokkien para aplicaciones educativas o de preservación lingüística: permite convertir material escrito (por ejemplo, vocabulario o cuentos) a audio sin depender de servicios en la nube ni de hablantes nativos para cada grabación.
- Accesibilidad en dispositivos de asistencia: al requerir solo CPU y ONNX Runtime, se puede integrar en ordenadores de placa reducida o móviles para leer en voz alta mensajes cortos a personas mayores que usan hokkien.
- Integración en pipelines de generación de audio sintético: la presencia de parámetros de velocidad, tono y rango permite automatizar la creación de variantes de una misma locución y ajustar la locución en lotes sin intervención humana.
- Composición de voces en un entorno de servidor: al ser un ONNX único, se puede cargar en procesos ligeros junto con el frontend G2P y servir peticiones independientes (por ejemplo, colas de avisos) sin GPU.
- Prototipado de sistemas TTS multilingües: sirve como componente de voz hokkien dentro de un pipeline mayor (por ejemplo, una aplicación de atención al público con varios idiomas) donde solo se necesita una voz sintética local para hokkien.
- Evaluación de modelos G2P y de conversión grafo-fonema: al estar el frontend separado, el modelo también puede usarse como banco de pruebas para verificar la calidad de la transcripción y del audio resultante en hokkien.

## Benchmarks y rendimiento

Los datos de calidad publicados por el autor (evaluación sobre 125 líneas en hokkien no usadas en entrenamiento, 42 de ellas evaluadas con ASR):

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 (este modelo) | 9 MB v0.1 |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1.79 | 1.79 | 1.71 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0.95 | 0.95 | 1 |
| Líneas entendidas por MERaLiON-3-3B-ASR (CER ≤ 35 %) | 22 de 42 | no ejecutado | 18 de 42 |
| Error medio de caracteres en las mismas líneas | 67 % | no ejecutado | 77 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 56x tiempo real | 32x tiempo real | 22x tiempo real |
| Tamaño de fichero | 992 KB | 985 KB | 9.3 MB |

No se han publicado resultados de benchmarks en la información disponible para métricas de entrenamiento estándar (MMLU, HumanEval, GSM8K u otras), ya que no aplican a un modelo TTS. El propio autor advierte que UTMOS mide calidad de sonido, no acento ni tonos, que las puntuaciones dependen de las líneas de test y que la velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM: no aplica; inferencia sobre CPU.
- GPU: no necesaria. El modelo no aprovecha GPU en su configuración documentada; se ejecuta con ONNX Runtime.
- CPU: el autor reporta 32x tiempo real en un solo hilo de Ryzen 7 7730U y 56x en la variante Fast 0.2; por tanto, es viable en CPU portátil y de escritorio de gama media.
- Cabe en cualquier dispositivo con entorno Python (dependencias: `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented`), incluidos Raspberry Pi y otros sistemas ARM, aunque no se han publicado cifras específicas.
- Despliegue: fichero ONNX único ejecutable con ONNX Runtime; no consta integración con vLLM, TGI, llama.cpp, Ollama ni motores de LLM (no son aplicables).
- Latencia y throughput: 32x tiempo real en una CPU de portátil con un hilo (Ryzen 7 7730U); 56x en la variante Fast 0.2; no se ha medido en navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Calidad / notas |
|---|---|---|---|---|
| kuih-tts-yeelian-hokkien-1mb-v0.2 | 1,09 M (0,57 M sonido + 0,52 M texto) | ONNX, 985 KB | Apache-2.0 | UTMOS 1.79; 32x tiempo real en CPU |
| kuih-tts-yeelian-hokkien-1mb-fast-0.2 | 1,09 M | ONNX, 992 KB | Apache-2.0 | UTMOS 1.79; 56x tiempo real en CPU; misma voz |
| kuih-tts-yeeling-rojak-1mb-v0.2 | 1 MB aprox. | ONNX | Apache-2.0 | Otra voz base; no disponible su evaluación comparativa en la información |
| kuih-tts-yeelian-hokkien-9mb-v0.1 | 9,3 MB aprox. | ONNX | Apache-2.0 | UTMOS 1.71; 22x tiempo real; ASR CER medio 77 % |

## Limitaciones y advertencias

- Solo habla hokkien; no admite otros idiomas ni mezcla de idiomas.
- No ha sido revisado por un hablante nativo de hokkien, según el propio autor.
- UTMOS22 es bajo (1,79 sobre 5) tanto en esta versión como en el modelo de 9 MB de la misma voz.
- El verificador ASR (MERaLiON-3-3B-ASR) confunde a menudo el hokkien con otro idioma y la muestra de evaluación es pequeña (42 líneas), por lo que las comparaciones de inteligibilidad deben considerarse aproximadas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco claras.
- La licencia Apache-2.0 cubre los pesos y el código propios, pero las fuentes upstream deben respetarse: el G2P es Apache-2.0 y el léxico del diccionario de Minnan de Taiwán es CC BY-SA 4.0 (obligación de atribución y compartir-al-igual en ese componente).
- El modelo se entrega "AS IS", sin garantías ni responsabilidad del autor; no se recomienda para usos críticos sin validación previa por hablantes.
- Los datos de evaluación de velocidad no cubren navegador ni otros hilos de CPU distintos del Ryzen 7 7730U.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2
- Variante Fast 1 MB 0.2: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.2
- Variante 9 MB 0.1: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- Voz base Yeeling Rojak 1 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Repositorio GitHub de Suarify/kuih-tts: https://github.com/suarify/kuih-tts
- G2P para hokkien (paradee-hokkien-tts): https://github.com/sivasub987/paradee-hokkien-tts
- Diccionario de Minnan de Taiwán (moedict-data-twblg): https://github.com/g0v/moedict-data-twblg
- Muestras de voz: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2/tree/main/samples
