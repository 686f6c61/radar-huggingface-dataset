# Suarify/kuih-tts-yazir-rojak-1mb-v0.2

## Resumen
Kuih TTS Yazir 1 MB v0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que genera voz masculina en un único archivo ONNX de 985 KB. Está orientado al habla "rojak" de Malasia, es decir, mezclas de inglés local, malayo y mandarín, y funciona íntegramente en CPU con audio mono a 24 kHz. Su relevancia actual radica en el tamaño extremadamente reducido (menos de 1 MB de pesos empaquetados) y en su capacidad de ejecutarse en cualquier máquina sin GPU, lo que lo hace adecuado para dispositivos embebidos, navegador o despliegues de bajo coste. La arquitectura es una red generativa de voz del linaje Kokoro v1.1, dividida en una parte de texto (0,52 M de pesos) y una parte de sonido (0,57 M de pesos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red TTS tipo Kokoro v1.1, dividida en frontend de texto (0,52 M de pesos) y generador de audio (0,57 M de pesos) |
| Parametros totales | 1,09 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no basado en contexto de tokens) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Inglés local, malayo y mandarín (incluye mezclas entre ellos); sin tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 985 KB) |

Datos adicionales: frecuencia de muestreo de 24 kHz, mono, ejecución en CPU. Entradas del modelo: `input_ids` (int64 [1,T]), `speed` (float32 [1]), `pitch` (float32 [1], semitonos) y `range` (float32 [1]).

## Arquitectura y entrenamiento
El modelo se compone de un frontend de texto de 0,52 M de pesos y un generador de sonido de 0,57 M de pesos, empaquetados en un único ONNX con pesos a 8 bits (sonido) y mayoritariamente a 4 bits (texto). La parte de sonido partió del modelo Yogesh 1 MB y se adaptó a esta voz con aproximadamente 600 líneas leídas por la variante de 9 MB, seguida de una breve etapa adversarial para afinar el resultado. Después, la parte de texto aprendió el timing, tono y características de la variante de 9 MB a partir de 5.000 líneas de entrenamiento. El modelo consume identificadores del vocabulario Kokoro v1.1 generados por el directorio `frontend/`.

La evaluación se realizó sobre 90 líneas no utilizadas en entrenamiento: 20 de inglés local, 20 de malayo, 20 de mandarín, 15 de inglés y malayo y 15 de mandarín e inglés. No se documentan datos sobre uso de RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades
- Síntesis de voz masculina en un archivo ONNX de 985 KB, a 24 kHz mono.
- Soporte de malayo, inglés local y mandarín, incluyendo mezclas tipo "rojak" entre los tres idiomas (inglés + malayo, mandarín + inglés).
- Control de velocidad (`speed`, 1 es normal), tono (`pitch`, en semitonos) y rango de movimiento de tono (`range`).
- Ejecución en CPU sin GPU; una hebra de CPU, 27x tiempo real según el autor en un Ryzen 7 7730U.
- No soporta tamil.
- No dispone de capacidad de generación de texto, razonamiento, código, visión ni tool calling; es exclusivamente un modelo TTS.

## Casos de uso
- Avisos de voz en kioscos y sistemas embebidos: al ocupar 985 KB y ejecutarse en CPU, puede desplegarse en hardware con pocos recursos para leer avisos en malayo, inglés local o mandarín.
- Atención al cliente en Malasia: el modelo reproduce frases de mezcla entre inglés, malayo y mandarín, adecuadas para respuestas automáticas de comercio electrónico o call centers.
- Conducción y navegación: mensajes breves en tiempo real con control de `speed` y `pitch` para adaptar el ritmo e inflexión según el contexto.
- Prototipado rápido en navegador: al ser un ONNX de menos de 1 MB, se integra en aplicaciones web o móviles sin acceso a GPU (el autor indica que la velocidad en navegador no está medida).
- Contenido educativo o accesible en contextos lingüísticamente mixtos: lectura de material en inglés, malayo y mandarín para comunidades multilingües.
- Pruebas de accesibilidad con bajo presupuesto de cómputo: su reducido tamaño permite ejecutarlo en portátiles, Raspberry Pi u otros dispositivos de bajo consumo sin infraestructura adicional.

## Benchmarks y rendimiento
Evaluación sobre 90 líneas no vistas en entrenamiento (20 inglés local, 20 malayo, 20 mandarín, 15 inglés+malayo, 15 mandarín+inglés):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,52 | 2,52 | 2,96 | 2,15 |
| Error de carácter de reconocimiento de voz (media) | 6,4 % | 7,1 % | 7,5 % | 11,8 % |
| Error de carácter, líneas de mandarín | 15,0 % | 16,2 % | 14,9 % | 24,5 % |
| Error de carácter, líneas de inglés local | 3,4 % | 3,8 % | 5,6 % | 6,8 % |
| Velocidad, 1 hebra de CPU (Ryzen 7 7730U) | 68x tiempo real | 27x | 20x | no ejecutado |
| Tamaño de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

El autor advierte que UTMOS mide calidad de sonido, no el acento ni los tonos, y que las puntuaciones dependen de las líneas de prueba, por lo que la comparación solo es válida dentro de esta tabla. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada: no requiere VRAM; funciona en CPU con menos de 1 MB de pesos en memoria.
- GPU recomendadas: no son necesarias; puede ejecutarse en cualquier CPU.
- Cabe en cualquier GPU consumer o integrada, así como en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 27x tiempo real en una hebra de CPU en un Ryzen 7 7730U; la versión Fast 0.2 alcanza 68x y la de 9 MB 20x. La velocidad en navegador no está medida.

## Comparativa con modelos similares

| Modelo | Parametros (pesos) | Idiomas | UTMOS22 | Error de carácter (media) | Velocidad (1 hebra CPU) | Tamaño | Licencia |
|---|---|---|---|---|---|---|---|
| Kuih TTS Yazir 1 MB v0.2 | 1,09 M | inglés local, malayo, mandarín | 2,52 | 7,1 % | 27x tiempo real | 985 KB | Apache-2.0 |
| Kuih TTS Yazir 1 MB Fast 0.2 | no disponible | inglés local, malayo, mandarín | 2,52 | 6,4 % | 68x tiempo real | 992 KB | Apache-2.0 |
| Kuih TTS Yazir 9 MB v0.1 | no disponible | inglés local, malayo, mandarín | 2,96 | 7,5 % | 20x tiempo real | 9,3 MB | Apache-2.0 |
| Kuih TTS Yazir 1 MB v0.1 | no disponible | inglés local, malayo, mandarín | 2,15 | 11,8 % | no ejecutado | 986 KB | Apache-2.0 |

## Limitaciones y advertencias
- La calidad de sonido es inferior a la de la variante de 9 MB v0.1 (UTMOS22 2,52 frente a 2,96); para mayor calidad sonora se recomienda la versión de 9 MB.
- No soporta tamil.
- Algunas expresiones de jerga pueden sintetizarse incorrectamente.
- El error de carácter en mandarín es notablemente superior al de inglés local (16,2 % frente a 3,8 %).
- UTMOS no evalúa acento ni tonos, y las puntuaciones dependen del conjunto de prueba; no son comparables fuera de la tabla proporcionada.
- El autor no incluye datos sobre sesgos, alucinación (poco aplicable en TTS) ni restricciones adicionales de licencia; la licencia Apache-2.0 permite uso comercial y no comercial, salvo que un upstream declare otra licencia en el frontmatter de la model card.
- La velocidad en navegador no está medida, por lo que no puede garantizarse el rendimiento en ese entorno.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.2
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.2
- Variante de 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Modelo base Yogesh 1 MB: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.2/resolve/main/samples/01.wav (01 a 10 en la misma carpeta)
