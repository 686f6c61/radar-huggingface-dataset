# Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1

## Resumen
Kuih TTS · Yeelian Hokkien 1MB v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que convierte texto en hanzi tradicional o simplificado en audio de 24 kHz mono de hokkien de Singapur y Malasia. Se distribuye como un único archivo ONNX de 986.120 bytes (menos de 1 MB) y requiere diccionarios de pronunciación compartidos de 10,53 MB adicionales.

El modelo es una adaptación compacta del decodificador residual de 144 canales de Kuih Yeeling 1MB, reentrenado con objetivos de temporización y acústicos extraídos de la voz original Yeelian Hokkien 9MB sobre 740 prompts, seguida de calibración de pesos de baja precisión y limitación de picos. Su interés reside en el despliegue en entornos con restricciones severas de almacenamiento y memoria (dispositivos embebidos, navegador, móvil) manteniendo una diferencia media absoluta de duración del 2,87 % frente a la voz original de 9 MB en diez frases de demostración.

La licencia declarada es Apache-2.0, aunque el frontend incorpora dependencias con términos no comerciales y el modelo deriva de audio docente generado con MERaLiON-OmniVoice-Hokkien-TTS (A*STAR), lo que exige revisar los avisos de terceros antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales (adaptado de Kuih Yeeling 1MB); arquitectura completa del backbone no disponible |
| Parametros totales | No disponible (el archivo ONNX ocupa 986.120 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS); longitud maxima de texto por inferencia no disponible |
| Tipos de cuantizacion | Pesos ONNX con calibracion de baja precision (nivel de bit no especificado) |
| Idiomas soportados | Hokkien de Singapur y Malasia, con entrada en hanzi tradicional o simplificado; codigo de idioma declarado en la model card: nan |
| Licencia | Apache-2.0, con excepciones por licencias upstream (frontend Paradee-Hokkien con terminos no comerciales; MERaLiON Public Licence) |
| Formato de pesos | ONNX (`kuih-tts-yeelian-hokkien-1mb-v0.1.onnx`) |

## Arquitectura y entrenamiento
El modelo reutiliza un decodificador residual de 144 canales procedente de Kuih Yeeling 1MB, adaptado para producir la voz Yeelian. El entrenamiento se realizo sobre 740 prompts con objetivos de temporizacion y acusticos derivados de la voz original Yeelian Hokkien 9MB, a la que se imita en duracion y perfil acustico. Posteriormente se aplico una calibracion de pesos de baja precision y limitacion de picos para reducir el tamano del artefacto ONNX hasta 986.120 bytes.

La salida es audio mono a 24 kHz a partir de texto en hanzi. El pipeline completo incluye un frontend de conversion de texto a fonemas basado en Paradee-Hokkien (de Sivasubramanian Ramanathan) y los diccionarios de pronunciacion compartidos (10,53 MB), que no forman parte del archivo de pesos. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. El autor advierte explicitamente que la evaluacion realizada mide solo temporizacion: la precision de pronunciacion y la naturalidad, especialmente tonos y finales de silaba, requieren revision por escucha.

## Capacidades
- Sintesis de voz (text-to-speech) a partir de hanzi tradicional o simplificado en hokkien de Singapur y Malasia.
- Salida de audio a 24 kHz, canal mono.
- Control de prosodia basico: tono (en semitonos), rango y velocidad (multiplicadores).
- Ejecucion local mediante libreria ONNX y script `synth.py` incluido en el repositorio.
- Medidas de control de picos aplicadas durante la generacion.
- No se documentan capacidades de clonacion de voz, vision, audio de entrada, tool calling, razonamiento agentico ni streaming.

## Casos de uso
- Asistente de voz en dispositivos embebidos: el archivo ONNX de 986.120 bytes cabe en microcontroladores y SoC con pocos MB de flash; el modelo puede generar avisos y respuestas habladas en hokkien sin conexion, siempre que se reserve espacio para los diccionarios (10,53 MB) y el runtime ONNX.
- Aplicaciones web en el navegador: al ser un artefacto ONNX pequeno, puede ejecutarse via ONNX Runtime Web para leer instrucciones o conversaciones en hokkien en comunidades de habla hokkien de Singapur y Malasia sin enviar texto a servidores externos.
- Accesibilidad y preservacion linguistica: sintesis de noticias, articulos o textos comunitarios en hanzi para usuarios con presbicia o dificultades de lectura en hokkien, aprovechando el tamano reducido para empotrarlo en aplicaciones moviles de bajo consumo de almacenamiento.
- Sistemas de megafonia y avisos automaticos: generacion de locuciones para transporte, comercio o instalaciones publicas en zonas donde el hokkien es lengua habitual, con variacion de velocidad y rango para adaptarse a distintos contextos de ruido.
- Prototipado de interfaces conversacionales: integracion como capa de salida de voz en asistencia al cliente en hokkien, con el script `synth.py` para pruebas de concepto rapidas y el frontend Paradee-Hokkien para la normalizacion de texto a phonemas.
- Modulos de lectura para aplicaciones educativas: lectura en voz alta de frases de ejemplo en hanzi para enseñar hokkien de Singapur y Malasia, usando los parametros de tono y velocidad para ajustar la locucion a nivel principiante.
- Generacion de contenido en lote sin GPU: al ser un modelo tan pequeno y ejecutarse en CPU, permite producir audios masivos (por ejemplo, las 740 prompts o conjuntos mas grandes) a coste energetico minimo en un portatil.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo aportado por el autor es la diferencia media absoluta de duracion del 2,87 % frente a la voz original de 9 MB en diez frases de demostracion, que mide solo temporizacion. Las comprobaciones de sintesis y amplitud cubrieron 60 prompts.

## Requisitos de hardware
- VRAM estimada: no disponible. El modelo en disco ocupa 986.120 bytes y se ejecuta mediante ONNX, por lo que el consumo tipico de memoria sera del orden de decenas o centenas de MB, dominado por el runtime y los diccionarios (10,53 MB), no por los pesos.
- GPU recomendadas: no disponible. El tamano reducido permite ejecucion en CPU; solo se menciona el runtime ONNX, sin recomendaciones de GPU concretas.
- Cabida en GPU de consumo: si. Cualquier GPU de consumo con soporte ONNX (incluidas GPUs integradas) puede ejecutarlo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime con el frontend y `synth.py` del repositorio; `requirements.txt` incluido. No se citan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo TTS.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tiempo real ni factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeelian Hokkien 1MB v0.1 | 986.120 bytes en ONNX (no disponible en parametros) | No aplica | 2,87 % de diferencia media de duracion vs. la voz de 9 MB; sin benchmarks publicados | Apache-2.0 con restricciones upstream | Publico en Hugging Face |
| Kuih TTS Yeelian Hokkien 9MB v0.1 | ~9 MB en disco | No aplica | Referencia de calidad para el modelo 1MB | No disponible en la informacion proporcionada | Publico en Hugging Face (enlazado como voz original) |
| MERaLiON-OmniVoice-Hokkien-TTS (A*STAR) | No disponible | No disponible | Modelo docente usado para generar el audio de entrenamiento | MERaLiON Public Licence v3 | Publico en Hugging Face |

## Limitaciones y advertencias
- El autor declara explicitamente que la precision de pronunciacion y la naturalidad no se han validado objetivamente: tonos y finales de silaba requieren revision por escucha, por lo que no se recomienda uso en produccion sin evaluacion propia.
- La metrica de 2,87 % mide solo temporizacion y no la calidad acustica ni la inteligibilidad.
- El modelo esta restringido al hokkien de Singapur y Malasia con entrada en hanzi; no admite pinyin, romanizacion POJ ni otros idiomas.
- El repositorio figura con tamano 0,0 GB y 0 descargas en la informacion proporcionada, y el archivo de pesos de 986.120 bytes es significativamente menor que los 9 MB de la voz original; el propio autor advierte sobre riesgos de calidad respecto a la version completa.
- La licencia Apache-2.0 queda condicionada por los avisos de terceros: Paradee-Hokkien incluye terminos upstream no comerciales y el modelo es una obra derivada de audio generado con MERaLiON-OmniVoice-Hokkien-TTS bajo MERaLiON Public Licence v3; deben consultarse `LICENSE` y `NOTICE` en el repositorio GitHub antes de un uso comercial.
- Los diccionarios de pronunciacion (10,53 MB) y las dependencias de Python y runtime no estan incluidos en el tamano del archivo ONNX y anaden almacenamiento al despliegue.
- El modelo se distribuye "AS IS", sin garantia de ningun tipo, y los creadores declinan responsabilidad por reclamaciones derivadas del uso.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento fuera del dominio de texto hanzi previsto.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1)
- [Repositorio GitHub suarify/kuih-tts](https://github.com/suarify/kuih-tts)
- [Voz original Kuih TTS Yeelian Hokkien 9MB v0.1](https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1)
- [MERaLiON-OmniVoice-Hokkien-TTS (A*STAR)](https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS)
- [MERaLiON Public Licence v3 (PDF)](https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS/resolve/main/MERaLiON-Public-Licence-v3.pdf)
- [Comprativa de muestras A/B](https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1/blob/main/samples/Yeelian_AB.wav)
- [Diez muestras compactas](https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1/blob/main/samples/Yeelian_1MB.wav)
- [Archivo de validacion](https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1/blob/main/validation.json)
