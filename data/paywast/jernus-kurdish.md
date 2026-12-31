# paywast/jernus-kurdish

## Resumen

Jêrnûs (kurdish-talk / kurdish-talk-2) es un paquete de modelos ONNX para reconocimiento automático de voz (ASR) en kurdo central (sorani, código `ckb`), desarrollado por el usuario paywast para la aplicación Android Jêrnûs y el teclado iKurd. Deriva del modelo Sorani ASR de Rawa Hazhar, a su vez construido sobre w2v-BERT 2.0 de Meta, y se distribuye en formato ONNX para inferencia en el propio dispositivo.

El aporte principal es la conversión y cuantización del modelo original (2,4 GB) a matrices de 4 bits mediante `MatMulNBits`, reduciendo el fichero base a 330 MB y las variantes entrenadas con conversaciones reales a entre 394 MB y 479 MB. Además, las variantes `kurdish-talk.onnx` y `kurdish-talk-2.onnx` se han ajustado con 16 y 45 horas respectivamente de audio conversacional de las regiones de Slemani y Hewlêr, mejorando el error de palabra sobre habla coloquial.

Su relevancia radica en que habilita ASR offline de bajo coste computacional para una lengua minoritaria poco cubierta, con modelos de lenguaje n-gramas (Kneser-Ney) que corrigen la salida del reconocedor. Todo con licencias permisivas (MIT para los ficheros base, CC BY-SA 4.0 para las variantes con CORDI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre w2v-BERT 2.0 (transformer convolucional) convertido a ONNX |
| Parametros totales | no disponible (fichero base de 2,4 GB antes de cuantizar) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada `[1, time, 160]`, features de 16 kHz con 80 bandas mel y dos tramas agrupadas) |
| Tipos de cuantizacion | 4 bits `MatMulNBits`: bloques de 128 (kurdish.onnx, 330 MB); bloques de 32 (kurdish-talk.onnx, 394 MB); bloques de 16 (kurdish-talk-2.onnx, 479 MB) |
| Idiomas soportados | kurdo central (sorani, ckb) |
| Licencia | MIT (ficheros base); CC BY-SA 4.0 (kurdish-talk.onnx y kurdish-talk-2.onnx por uso de CORDI) |
| Formato de pesos | ONNX (ONNX Runtime 1.22 o superior) + modelos n-gramas `write.lm` y `talk.lm` en formato propio de la app |

## Arquitectura y entrenamiento

El modelo original es `RawaHazhar/sorani-asr`, un sistema CTC construido a partir de w2v-BERT 2.0 de Meta. La conversión a ONNX reescribe los filtros convolucionales de anchura 1 y 3 como matrices y tabula las posiciones relativas de la atención en lugar de calcularlas para cada par, según el autor sin alterar los resultados. La salida `y` tiene forma `[1, moments, 78]` en log-probabilidades, con una trama cada 40 ms; el índice 75 corresponde al token en blanco y el 73 al espacio.

El modelo original se entrenó con Common Voice (CC0) y FLEURS (CC BY 4.0). Las variantes `kurdish-talk.onnx` (16 horas) y `kurdish-talk-2.onnx` (45 horas) se ajustaron con conversaciones de CORDI (CC BY-SA 4.0) y algunas frases leídas de FLEURS; en la primera solo se entrenaron las 10 capas superiores de las 24 totales, el adaptador y la capa final, mientras que la segunda promedia los pesos antes y después del ajuste. Los modelos `write.lm` y `talk.lm` son n-gramas de hasta cuatro palabras con suavizado Kneser-Ney modificado, contados sobre el kurdo central de FineWeb-2 (ODC-By 1.0) y sobre las transcripciones de CORDI respectivamente.

## Capacidades

- Reconocimiento automático de voz en kurdo central (sorani) mediante CTC, con entrada de audio a 16 kHz y features de SeamlessM4TFeatureExtractor.
- Inferencia offline en dispositivo mediante ONNX Runtime 1.22 o superior.
- Variantes específicas para habla leída (`kurdish.onnx`) y para conversación coloquial real (`kurdish-talk.onnx`, `kurdish-talk-2.onnx`).
- Reetiquetado opcional con modelos de lenguaje n-gramas (`write.lm` para texto escrito, `talk.lm` para transcripciones conversacionales) para reducir errores de palabra.
- Integración en aplicaciones Android: app Jêrnûs y teclado iKurd.
- No soporta tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- **Transcripción offline en Android**: la app Jêrnûs descarga el fichero una única vez y reconoce voz en el dispositivo sin conexión, con un paquete de 330 MB en el caso base.
- **Teclado por voz en kurdo central**: el teclado iKurd usa `kurdish-talk.onnx` para dictado de conversaciones cotidianas, con mejor rendimiento en habla coloquial que el modelo base.
- **Transcripción de grabaciones de conversaciones en Slemani y Hewlêr**: `kurdish-talk-2.onnx` está ajustado con 45 horas de audio de estas regiones, con WER de 48,6 % y 69,5 % en la medición del autor sobre clips de película.
- **Subtitulado de material educativo leído**: `kurdish.onnx` alcanza un 24,3 % de WER en FLEURS (44 frases, sin modelo de lenguaje), adecuado para grabaciones con dicción clara.
- **Preprocesado de corpus para investigación**: transcripción automática de grabaciones en kurdo central para alimentar datasets de ASR o NLP, dado el escaso cubrimiento de esta lengua.
- **Corrección de salida con n-gramas**: el uso combinado de `talk.lm` con `kurdish-talk-2.onnx` permite reducir el error de palabra sobre conversaciones, según la tabla del autor.

## Benchmarks y rendimiento

Mediciones del autor sobre el fichero de teléfono, 170 clips no usados en el ajuste, con `talk.lm` sin conocimiento de esas grabaciones. La primera cifra es WER estricto; la segunda cuenta solo palabras realmente distintas (sin variantes ortográficas ni divisiones):

| Tarea | Jêrnûs 2.0 | Jêrnûs 2.1 |
|---|---|---|
| Frases leídas | 15,8 % · 5,2 % | 16,0 % · 5,0 % |
| Películas, Slemani | 63,8 % · 58,4 % | 48,6 % · 40,6 % |
| Películas, Hewlêr | 80,7 % · 73,1 % | 69,5 % · 56,6 % |

Otros datos puntuales mencionados: en 44 frases de FLEURS development, sin modelo de lenguaje, el WER pasó del 24,0 % al 24,3 % tras la cuantización a 4 bits del modelo base. En `kurdish-talk.onnx` (16 horas), Slemani pasó de 63,8 % a 51,6 % y Hewlêr de 80,7 % a 69,5 %. El autor advierte que el conjunto de prueba es pequeño y sus transcripciones son aproximadas.

## Requisitos de hardware

- Tamaño del repositorio: 1,5 GB; ficheros individuales entre 330 MB y 479 MB según variante.
- Pensado para inferencia en dispositivo Android con ONNX Runtime 1.22 o superior, sin GPU dedicada.
- VRAM estimada: no disponible; por tamaño de fichero debería ejecutarse en CPU en cualquier dispositivo moderno con ~1 GB de RAM libre, aunque el dato exacto no está publicado.
- GPU recomendadas: no aplica para el caso de uso previsto; no hay datos sobre despliegue en A100, H100 o RTX.
- Opciones de despliegue: ONNX Runtime (única librería declarada).
- Latencia y throughput: no disponibles; la salida tiene una trama cada 40 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|
| paywast/jernus-kurdish (kurdish.onnx) | no disponible (330 MB cuantizado a 4 bits) | `[1, time, 160]` a 16 kHz | WER 24,3 % en 44 frases FLEURS | MIT |
| RawaHazhar/sorani-asr | no disponible (2,4 GB sin cuantizar) | igual | WER 24,0 % en las mismas frases | MIT |
| kurdish-talk-2.onnx | no disponible (479 MB cuantizado a 4 bits) | igual | WER 48,6 % / 69,5 % en películas (Slemani / Hewlêr) | CC BY-SA 4.0 |

No se dispone de comparativas con otros sistemas ASR en kurdo central en la información proporcionada.

## Limitaciones y advertencias

- Idioma único (kurdo central, `ckb`); no reconoce otras variantes del kurdo ni otros idiomas.
- El rendimiento sobre conversaciones reales empeora notablemente respecto a habla leída: hasta 69,5 % de WER en películas de Hewlêr.
- El conjunto de evaluación del autor es de 170 clips con transcripciones aproximadas y los ajustes finales se eligieron sobre ellos, por lo que cabe esperar peor rendimiento en grabaciones nuevas.
- `kurdish-talk.onnx` y `kurdish-talk-2.onnx` están bajo CC BY-SA 4.0 por uso de CORDI: conllevan obligación de compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinación y errores ortográficos: la propia tabla distingue WER estricto de errores reales, lo que indica variantes de escritura frecuentes.
- Requiere exactamente el extractor de características de SeamlessM4TFeatureExtractor; cualquier cambio en el preprocesado puede degradar la salida.
- No hay datos publicados de sesgo ni de rendimiento por género, edad o acento.
- Al ser la cuantización a bloques de 16, 32 y 128 bits efectivos de 4, el fichero base requiere compactación previa si se desea reproducir; no se documenta cuantización a otros bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paywast/jernus-kurdish
- Modelo base: https://huggingface.co/RawaHazhar/sorani-asr
- Modelo original sobre el que se basa: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset CORDI: https://github.com/sinaahmadi/CORDI
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
