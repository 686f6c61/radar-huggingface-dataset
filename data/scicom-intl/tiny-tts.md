# Scicom-intl/Tiny-TTS

## Resumen

Tiny-TTS es un sistema de síntesis de voz (text-to-speech) expresivo desarrollado por Scicom-intl, diseñado para ejecutarse en un único núcleo de CPU a velocidades superiores al tiempo real. Se distribuye en dos variantes: `xl-without-malaysian`, con 48,3 millones de parámetros, 21 voces y 4 idiomas (inglés, alemán, español y francés); y `xl`, con 49,1 millones de parámetros, 23 voces y 7 idiomas, que añade malayo y dos voces malayas que también cubren manglish y singlish.

El modelo resuelve el problema del despliegue de TTS de calidad en entornos sin GPU, ofreciendo hasta 49 veces el tiempo real en un solo hilo de CPU con pesos de 8 bits (67 MB) en la variante `xl-without-malaysian`. Emplea una arquitectura de flow matching en dos etapas: un módulo `am` que genera el espectrograma mel y la curva de tono a partir del texto, y un módulo `voc` que produce audio a 24 kHz.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0, formato ONNX listo para producción y un conjunto amplio de voces con capacidades multilingües cruzadas: cualquier voz puede hablar cualquier idioma soportado por su carpeta. La publicación es muy reciente (diciembre de 2026) y el preprint con el diseño y las comparativas está anunciado pero aún no disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching en dos etapas (`am` texto a mel y tono; `voc` mel a audio a 24 kHz) |
| Parámetros totales | 48,3 M (`xl-without-malaysian`); 49,1 M (`xl`) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos en 32 bits (float32) y pesos en 8 bits |
| Idiomas soportados | `xl-without-malaysian`: en, de, es, fr. `xl`: en, de, es, fr, ms y en-my (manglish y singlish) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Voces | 21 (`xl-without-malaysian`); 23 (`xl`) |
| Frecuencia de salida | 24 kHz |
| Tamaño en disco | 194 MB en 32 bits y 67 MB en 8 bits (`xl-without-malaysian`); 197 MB y 71 MB (`xl`) |
| Tamaño del repositorio | 11,7 GB |

## Arquitectura y entrenamiento

Tiny-TTS se articula en dos modelos acoplados. El modelo `am` convierte texto en un espectrograma mel y una curva de tono; el modelo `voc` transforma esa representación intermedia en audio a 24 kHz. El diseño emplea flow matching como método de generación, lo que permite síntesis expresiva con muy pocos parámetros y ejecución eficiente en CPU mediante ONNX Runtime con un único hilo.

Los datos de entrenamiento provienen de dos fuentes. Las 21 voces de tipo Gemini se grabaron en inglés (30,6 h, 29.530 clips), alemán (30,2 h, 29.148 clips), español (31,9 h, 30.756 clips) y francés (23,7 h, 22.872 clips). Las voces malayas aportan 56,3 h de malayo y, en conjunto, `malay_female` suma 88,1 h de grabación (malayo, manglish y singlish) y `malay_male` 72,6 h. El entrenamiento cruzado permite que cada voz hable todos los idiomas de su carpeta: las voces Gemini aprenden malayo y manglish a partir de las voces malayas, y viceversa.

## Capacidades

- Síntesis de voz expresiva a partir de texto con control de tono mediante curva de pitch.
- Salida de audio a 24 kHz generada en CPU a más de tiempo real (hasta 49x en 8 bits y 32 bits para `xl-without-malaysian`).
- Multilingüe por voz: cada una de las 23 voces puede hablar todos los idiomas soportados por su carpeta.
- Soporte de malayo (`ms`), malasio e inglés de Singapur (`en-my`), que en este modelo se tratan como un único idioma, cubriendo manglish y singlish.
- Selección de voz por índice o nombre, con 21 voces Gemini más dos voces malayas (`malay_female` y `malay_male`).
- Ejecución en ONNX Runtime con un solo hilo de CPU, apta para entornos sin GPU.
- No se documentan capacidades de clonación de voz, tool calling, razonamiento ni visión.

## Casos de uso

- Atención al cliente telefónica y por voz en CPU: el modelo puede generar respuestas habladas en tiempo real incluso en servidores sin GPU, con 30-49x tiempo real en un hilo, lo que permite desplegar TTS en entornos de bajo coste y alta concurrencia.
- Narración de contenido en múltiples idiomas: con 21 o 23 voces disponibles y soporte de en, de, es y fr, es adecuado para doblar artículos, catálogos o material educativo sin necesidad de infraestructura GPU.
- Asistentes locales para kioscos y dispositivos embebidos: los pesos de 67-71 MB en 8 bits caben en dispositivos con poca memoria y se ejecutan en CPU, ideal para terminales de información ciudadana o puntos de atención presencial.
- Aplicaciones específicas para el mercado malasio y singapurense: las voces `malay_female` y `malay_male` cubren malayo, manglish y singlish, escenarios de atención ciudadana o contenidos locales donde el inglés de Malasia y Singapur debe sonar auténtico.
- Prototipado rápido de productos de voz: el tamaño reducido y la licencia Apache 2.0 permiten iterar en local sin costes de API ni dependencias de servicios externos de síntesis de voz.
- Generación de locuciones para vídeos y podcasts en cuatro idiomas: el control de pitch y la expresividad del flow matching permiten producir narraciones variadas con distintas voces seleccionables por índice.
- Integración en pipelines de accesibilidad: generación de audio para lectores de pantalla y contenido accesible en aplicaciones web, con la ventaja de ejecutarse en el cliente o en servidores modestos sin GPU.

## Benchmarks y rendimiento

Los resultados publicados corresponden a WER (%) y SOTA-MOS calculados sobre clips de prueba, comparados con grabaciones humanas de referencia.

`xl-without-malaysian` (clips de voces Gemini, 400 clips de prueba):

| Idioma | WER (%) | SOTA-MOS | Grabaciones: WER (%) | Grabaciones: SOTA-MOS |
|---|---:|---:|---:|---:|
| Inglés | 1,75 | 2,76 | 3,55 | 2,88 |
| Alemán | 4,23 | 2,85 | 5,28 | 3,00 |
| Español | 2,38 | 2,83 | 4,38 | 2,97 |
| Francés | 4,41 | 2,83 | 5,63 | 2,97 |
| Todos (cuatro idiomas) | 3,18 | 2,82 | 4,71 | 2,96 |

`xl` (clips de voces Gemini y clips malayos):

| Clips | Idioma | WER (%) | SOTA-MOS | Grabaciones: WER (%) | Grabaciones: SOTA-MOS |
|---|---|---:|---:|---:|---:|
| Gemini, 400 clips | Inglés | 1,48 | 2,73 | 3,55 | 2,88 |
| Gemini, 400 clips | Alemán | 3,90 | 2,81 | 5,28 | 3,00 |
| Gemini, 400 clips | Español | 2,31 | 2,83 | 4,38 | 2,97 |
| Gemini, 400 clips | Francés | 3,76 | 2,81 | 5,63 | 2,97 |
| Gemini, 400 clips | Todos (cuatro) | 2,85 | 2,79 | 4,71 | 2,96 |
| Malayos, 100 clips | Malayo | 4,23 | 3,29 | 9,42 | 3,39 |
| Malayos, 100 clips | Manglish | 10,12 | 3,12 | 9,99 | 3,27 |
| Malayos, 100 clips | Ambos | 7,66 | 3,20 | 9,75 | 3,33 |

Velocidad en un núcleo de CPU (ONNX Runtime, un hilo):

| Variante | 32 bits | 8 bits |
|---|---|---|
| `xl-without-malaysian` | 23x tiempo real, 194 MB | 49x tiempo real, 67 MB |
| `xl` | 15x tiempo real, 197 MB | 30x tiempo real, 71 MB |

El WER se midió con Whisper large-v3-turbo para los clips Gemini y con el endpoint privado de STT de Scicom para los clips malayos; la MOS predicha proviene de SOTA-MOS.

## Requisitos de hardware

- CPU: el modelo está diseñado para ejecutarse en un solo núcleo de CPU con ONNX Runtime y un hilo; no requiere GPU.
- Memoria: los pesos en 8 bits ocupan 67 MB (`xl-without-malaysian`) o 71 MB (`xl`); en 32 bits, 194 MB y 197 MB respectivamente.
- GPU: no necesaria; no se publican requisitos de VRAM para GPU.
- Cabe en GPU de consumo: no disponible (no es un requisito del diseño).
- Despliegue: ONNX Runtime en CPU; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 15-49x tiempo real según variante y precisión, con un hilo de CPU (texto a audio a 24 kHz).

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos en la documentación proporcionada; el preprint que incluirá las comparativas está anunciado pero no publicado. Como referencia estructural:

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny-TTS `xl-without-malaysian` | 48,3 M | 4 (en, de, es, fr) | Apache 2.0 | Hugging Face, ONNX |
| Tiny-TTS `xl` | 49,1 M | 7 (en, de, es, fr, ms, en-my, manglish/singlish) | Apache 2.0 | Hugging Face, ONNX |
| Otros modelos TTS comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card está asociada a un preprint aún no publicado; las comparativas formales y el detalle del diseño no están disponibles todavía.
- El WER en manglish (10,12 %) es notablemente alto frente al resto de idiomas, lo que refleja menor precisión en ese registro.
- Las métricas SOTA-MOS son predicciones, no evaluaciones humanas directas.
- El modelo está entrenado para idiomas concretos; el rendimiento fuera de en, de, es, fr, ms y en-my no está documentado.
- No se documentan riesgos específicos de sesgo, aunque al estar entrenado con voces sintéticas y grabaciones concretas puede heredar sesgos de esos datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero la síntesis puede producir errores de pronunciación, números o correos (la model card indica que números, dinero y correos se leyeron de ambas formas en la evaluación).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del dataset de las voces Gemini y de las grabaciones malayas, no detallados en la información proporcionada.
- La variante `xl` no admite los idiomas malayos si se elige la variante sin voces malayas; la selección de carpeta determina el conjunto de idiomas y voces disponibles.
- La model card no detalla restricciones de contexto de texto de entrada ni límites de longitud de síntesis.
- El repositorio ocupa 11,7 GB, lo que puede complicar la descarga y el despliegue aunque las variantes individuales sean pequeñas.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/Tiny-TTS
- Preprint: anunciado como "incoming" en la model card, sin enlace disponible
- Repositorio de código: no disponible
- Demos: no disponible
- Otros enlaces relevantes: no disponible
