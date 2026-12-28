# Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2

## Resumen

Kuih TTS Yvonneta (v0.2) es un modelo text-to-speech (TTS) en formato ONNX de 9,3 MB en cuantización int8, entrenado para una voz femenina que habla Singlish y que cambia de forma natural entre inglés de Singapur, malayo, mandarín y tamil romanizado. Lo publica el usuario Suarify en Hugging Face en el marco del proyecto Kuih TTS y se distribuye con licencia Apache-2.0.

El modelo resuelve el problema del code-switching en entornos del sudeste asiático: frases donde se mezclan inglés, malayo y chino en el mismo enunciado (por ejemplo, "Eh, you free tomorrow or not? We go makan together lah."). Su objetivo es ofrecer una síntesis de voz de muy baja huella que funcione en CPU sin necesidad de GPU, con una salida mono a 24 kHz.

Es relevante ahora por su tamaño extremo y su enfoque en code-switching, un caso poco cubierto por los TTS generalistas centrados en inglés. No hay datos publicados sobre la arquitectura interna (tipo de red, número de parámetros) más allá de la descripción del autor de que se trata de un "small student model" entrenado mediante clonación de una voz de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de tipo "student model" que incluye un decodificador de voz; la arquitectura interna concreta (transformer, flow matching, etc.) es no disponible |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB y el peso int8 ONNX es de 9,3 MB) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en, ms, zh, ta (con code-switching entre ellos; tamil en forma romanizada) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8), 24 kHz, mono |

## Arquitectura y entrenamiento

La informacion disponible indica que se clono una voz de referencia sobre frases en inglés de Singapur, malayo, mandarín y tamil romanizado, y que a partir de esos clips se entreno un modelo estudiante pequeno. La versión v0.2 corresponde a un entrenamiento adicional del decodificador de voz respecto a v0.1, que redujo errores en Singlish mientras mantuvo aproximadamente el rendimiento en mandarín, aunque empeoró la tasa de error en tamil (de 0,29 a 0,33).

No se especifican el número de tokens de entrenamiento, la composición del conjunto de datos, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención, códec de audio empleado). La única precisión técnica es que el tamil se convierte a forma romanizada antes de la lectura, lo que implica que se pierden algunas diferencias fonéticas propias del alfabeto tamil.

## Capacidades

- Síntesis de voz femenina en Singlish con code-switching natural entre inglés, malayo, mandarín y tamil romanizado.
- Salida de audio mono a 24 kHz generada mediante ONNX en CPU.
- Preservación de mezclas de idiomas dentro de una misma frase (p. ej. mandarín con palabras en inglés como "Meeting改到星期一下午三点，请大家update一下").
- Manejo de expresiones coloquiales propias del sudeste asiático ("lah", "makan", "boleh", "machan") en los ejemplos publicados.
- Ejecución ligera (9,3 MB int8) con dependencias mínimas: onnxruntime, soundfile, numpy, misaki 0.9.4, jieba y pypinyin.
- No se documentan capacidades de clonación de voz del usuario final, control de prosodia, emociones ni streaming.

## Casos de uso

- Atención al cliente y avisos telefónicos automatizados en Singapur y Malasia: el modelo pronuncia de forma natural frases como confirmaciones de citas ("your appointment is confirmed for three thirty this afternoon") con acento local, lo que mejora la aceptación frente a voces TTS anglosajonas.
- Anuncios y sistemas de megafonía en comercios y transporte: la síntesis de mensajes en malayo, mandarín o Singlish permite atender a clientes multilingües con un solo motor TTS de 9 MB desplegable en un servidor o dispositivo empotrado.
- Asistentes de voz para administraciones y servicios públicos en zonas con población multilingüe: al admitir mezclas reales como "Meeting改到星期一下午三点，请大家update一下", puede leer avisos administrativos con terminología inglesa incrustada en chino o malayo.
- Integración en aplicaciones móviles o Edge: gracias al formato ONNX int8 y a su tamaño, se puede incrustar en apps para leer notificaciones y mensajes en contextos de conectividad limitada.
- Accesibilidad para usuarios necesitados de lectura de pantalla en comunidades Singlish: lectura en voz alta de mensajes de texto y correos electrónicos con mezcla de idiomas, un escenario donde los TTS monolingües fallan al cambiar de idioma.
- Doblaje y locución para vídeos cortos y contenidos digitales informales: al reflejar el habla coloquial de Singapur y Malasia (p. ej. "Eh, you free tomorrow or not?"), es útil para contenidos dirigidos a audiencias locales.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 120 frases no usadas en entrenamiento, con estimación automática de naturalidad (UTMOS22, escala 1-5) y error de caracteres a partir de reconocimiento automático de voz (mediana):

| Líneas | Naturalidad (UTMOS22) | Error de caracteres |
|---|---|---|
| Todas (120) | 3,18 | 0,09 |
| Singlish (60) | 3,29 | 0,07 |
| Mandarín (18) | 3,27 | 0,15 |
| Tamil (23) | 2,95 | 0,33 |

No se comparan estos resultados con otros modelos TTS en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo está preparado para ejecutarse en CPU mediante onnxruntime; la VRAM no aplica en el caso base.
- GPU recomendadas: no aplica para el funcionamiento documentado; en caso de usar GPU con onnxruntime, no se especifican modelos recomendados (no disponible).
- Compatibilidad con GPU de consumo: no se describe un requisito de GPU; el enfoque es CPU-first.
- Opciones de despliegue: onnxruntime (librería declarada) junto con soundfile y numpy; la conversión de texto a fonemas para chino y malayo usa misaki 0.9.4, jieba y pypinyin. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El enfoque específico de Singlish con code-switching inglés/malayo/mandarín/tamil romanizado y un tamaño de 9,3 MB int8 es inusual, y la ficha no aporta alternativas con las que contrastarlo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yvonneta v0.2 | no disponible (9,3 MB int8) | no disponible | UTMOS22 3,18; CER 0,09 global | Apache-2.0 | ONNX en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El tamil es el idioma más débil: CER mediano de 0,33 y naturalidad de 2,95, y el autor indica que no ha sido revisado por un hablante nativo.
- El tamil se aprende y sintetiza a partir de texto romanizado, por lo que se pierden diferencias fonéticas propias del alfabeto tamil.
- Algunas jergas y nombres propios pueden pronunciarse de forma incorrecta.
- En comparación con v0.1, v0.2 empeora el tamil (0,29 a 0,33 de error), por lo que conviene comparar ambas versiones si el caso de uso prioriza ese idioma.
- No hay datos sobre sesgos de voz, cobertura de acentos fuera de Singapur/Malasia ni comportamiento fuera de los cuatro idiomas declarados.
- Aunque la licencia Apache-2.0 permite uso comercial, los términos completos y créditos están en el repositorio GitHub suarify/kuih-tts (archivos LICENSE y NOTICE), que conviene revisar.
- La naturalidad y el error de caracteres son métricas automáticas (UTMOS22 y ASR), no evaluaciones humanas; pueden no reflejar la calidad percibida real.
- No se publican datos sobre longitud máxima de texto por inferencia ni sobre comportamiento con entradas de audio o streaming.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2/resolve/main/samples/01.wav (y siguientes 02.wav a 08.wav)
