# Scicom-intl/Tiny-TTS

## Resumen

Tiny-TTS es un sistema de síntesis de voz (text-to-speech) expresivo desarrollado por Scicom-intl, orientado a inferencia en una única CPU. No es un modelo de lenguaje generativo, sino un pipeline acústico de dos etapas: un modelo `am` que convierte texto en espectrograma mel y curva de tono (pitch), y un vocoder `voc` que genera audio final a 24 kHz. La familia se distribuye en dos variantes: `xl-without-malaysian` (21 voces, 4 idiomas, 48,3 M de parámetros) y `xl` (23 voces, 6 códigos de idioma, 49,1 M de parámetros).

El modelo se sirve en formato ONNX y su principal argumento de diseño es el binomio de tamaño y velocidad: con pesos en float32 la variante `xl` alcanza 15 veces tiempo real en un único núcleo de CPU, y con pesos cuantizados a 8 bits sube a 29 veces tiempo real con 71 MB de almacenamiento. La variante base (`xl-without-malaysian`) rinde 23 veces tiempo real en float32 (194 MB) y 49 veces en 8 bits (67 MB).

Además de inglés, alemán, español y francés, la variante `xl` incorpora malayo (`ms`) y el registro `en-my` que agrupa Manglish y Singlish, con dos voces malayas específicas entrenadas con 88,1 h y 72,6 h de habla. El repositorio ocupa 11,1 GB y publica curvas de MOS predicho (SOTA-MOS) y tasas de error de palabra (WER) sobre clips de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: modelo acústico (texto a espectrograma mel y curva de pitch) con flow-matching, más vocoder a 24 kHz |
| Parametros totales | 48,3 M (`xl-without-malaysian`); 49,1 M (`xl`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: es un modelo de síntesis de voz) |
| Tipos de cuantizacion | float32 y pesos en 8 bits (ONNX) |
| Idiomas soportados | `en`, `de`, `es`, `fr` (ambas variantes); `ms` y `en-my` (Manglish/Singlish) solo en `xl` |
| Licencia | no disponible |
| Formato de pesos | ONNX (`library_name: onnx`) |

## Arquitectura y entrenamiento

El sistema sigue un esquema clásico de TTS neuronal en dos módulos desacoplados. El módulo `am` transforma la secuencia de texto en una representación acústica intermedia: un espectrograma mel acompañado de una curva de pitch, con modulación de expresividad. El módulo `voc` convierte ese espectrograma en audio de 24 kHz. La model card cita explícitamente `flow-matching` como innovación técnica del modelo acústico, y etiqueta el conjunto como `expressive`.

Los datos de entrenamiento proceden de dos fuentes. Las 21 voces de Gemini aportan entre 23,7 y 31,9 horas por idioma: 30,6 h de inglés (29.530 clips), 30,2 h de alemán (29.148 clips), 31,9 h de español (30.756 clips) y 23,7 h de francés (22.872 clips). Las dos voces malayas suman 56,3 h de malayo (28.277 clips) y 104,4 h de Manglish y Singlish. El tiempo total de habla por voz oscila entre 2,5 h (Alnilam) y 88,1 h (malay_female).

Un detalle de diseño relevante es el entrenamiento cruzado de voces e idiomas: en `xl`, cada voz puede pronunciar cualquier idioma soportado por su carpeta. Las voces Gemini aprenden malayo y Manglish a partir de las voces malayas, mientras que las voces malayas aprenden alemán, español y francés a partir de las de Gemini. El código de idioma se pasa mediante el parámetro `lang`.

## Capacidades

- Síntesis de voz expresiva a 24 kHz a partir de texto plano.
- Control de voz por identificador entero (0-20 para las 21 voces Gemini; 21 y 22 para `malay_female` y `malay_male`), con timbres que abarcan un rango de pitch medio de 116 Hz a 262 Hz.
- Multilingüe en cuatro idiomas europeos (inglés, alemán, español, francés) en ambas variantes.
- Soporte de malayo (`ms`) y de inglés de Malasia/Singapur (`en-my`, cubriendo Manglish y Singlish) en la variante `xl`.
- Cruce de voces e idiomas: cada voz puede hablar cualquier idioma disponible en su variante.
- Inferencia optimizada para CPU con ONNX Runtime, con 15-23x tiempo real en float32 y 29-49x en pesos de 8 bits a un solo hilo.
- Modo de pesos cuantizados a 8 bits para despliegue con huella muy reducida (67-71 MB).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Locución embebida en dispositivos sin GPU: con 67-71 MB en pesos de 8 bits y 29-49x tiempo real en un núcleo, el modelo puede generar avisos, menús y confirmaciones en tiempo real dentro de un dispositivo IoT, un router o un panel industrial.
- Audiolibros y boletines en varios idiomas: las 21 voces Gemini cubren inglés, alemán, español y francés con 5-7 h de material por voz, lo que permite narrar un mismo contenido con timbres distintos en una pasarela de batch sin acelerador.
- Atención al cliente en el sudeste asiático: la variante `xl` genera malayo, Manglish y Singlish con dos voces nativas, adecuadas para mensajes de IVR y notificaciones a usuarios de Malasia y Singapur.
- Accesibilidad y lectura de pantalla en escritorio: el despliegue en CPU permite integrar la síntesis dentro de aplicaciones de escritorio o navegador sin requerir CUDA ni GPU dedicada.
- Generación de audio para prototipado y pruebas de producto: el vocoder produce WAV de 24 kHz a partir de texto, útil para maquetas de apps, pruebas de usabilidad y contenido temporal antes de contratar locución humana.
- Sistemas de megafonía y señalización dinámica: al poder ajustar voz e idioma en tiempo de ejecución, el modelo sirve para anuncios en estaciones, aeropuertos o comercios con distintos perfiles de locutor.
- Investigación en TTS de bajo coste: al publicar los parámetros, las horas de entrenamiento por voz y las métricas WER/SOTA-MOS por idioma, el modelo sirve como referencia reproducible para estudiar el equilibrio entre tamaño y calidad acústica.

## Benchmarks y rendimiento

La model card publica WER (medido con Whisper large-v3-turbo en los clips de Gemini y con el endpoint privado de STT de Scicom en los clips malayos) y SOTA-MOS predicho, ambos comparados con las grabaciones humanas de referencia.

**`xl-without-malaysian`**

| Clips | Idioma | WER (%) | SOTA-MOS | Grabaciones: WER (%) | Grabaciones: SOTA-MOS |
|---|---|---:|---:|---:|---:|
| Voces Gemini, 400 clips | Inglés | 3,55 | 2,73 | 3,55 | 2,88 |
| Voces Gemini, 400 clips | Alemán | 4,97 | 2,83 | 5,28 | 3,00 |
| Voces Gemini, 400 clips | Español | 2,75 | 2,82 | 4,38 | 2,97 |
| Voces Gemini, 400 clips | Francés | 6,00 | 2,82 | 5,63 | 2,97 |
| Voces Gemini, 400 clips | Los cuatro | 4,31 | 2,80 | 4,71 | 2,96 |

**`xl`**

| Clips | Idioma | WER (%) | SOTA-MOS | Grabaciones: WER (%) | Grabaciones: SOTA-MOS |
|---|---|---:|---:|---:|---:|
| Voces Gemini, 400 clips | Inglés | 3,93 | 2,73 | 3,55 | 2,88 |
| Voces Gemini, 400 clips | Alemán | 5,43 | 2,83 | 5,28 | 3,00 |
| Voces Gemini, 400 clips | Español | 3,06 | 2,86 | 4,38 | 2,97 |
| Voces Gemini, 400 clips | Francés | 4,91 | 2,85 | 5,63 | 2,97 |
| Voces Gemini, 400 clips | Los cuatro | 4,32 | 2,82 | 4,71 | 2,96 |
| Voces malayas, 100 clips | Malayo | 9,42 | 3,31 | 9,42 | 3,39 |
| Voces malayas, 100 clips | Manglish | 9,85 | 3,19 | 9,99 | 3,27 |
| Voces malayas, 100 clips | Ambos | 9,67 | 3,25 | 9,75 | 3,33 |

**Rendimiento en CPU (ONNX Runtime, un hilo, texto a audio de 24 kHz)**

| Variante | Parámetros | Float32 (velocidad / tamaño) | 8 bits (velocidad / tamaño) |
|---|---:|---|---|
| `xl-without-malaysian` | 48,3 M | 23x tiempo real / 194 MB | 49x tiempo real / 67 MB |
| `xl` | 49,1 M | 15x tiempo real / 197 MB | 29x tiempo real / 71 MB |

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal. Con ONNX Runtime y un único hilo, la variante `xl` genera audio a 15x tiempo real en float32 y 29x en pesos de 8 bits; `xl-without-malaysian` llega a 23x y 49x respectivamente.
- Memoria: el peso de los ficheros ONNX es de 67-71 MB en 8 bits y 194-197 MB en float32, por lo que la huella de memoria es muy baja y compatible con dispositivos embebidos.
- GPU: no se menciona ninguna GPU recomendada; el diseño está optimizado para CPU y no hay datos de rendimiento en A100, H100 o RTX 4090.
- GPU de consumo: no es necesario; el modelo está pensado para ejecutarse sin acelerador. Cabe en cualquier CPU moderna, incluidas Raspberry Pi y similares, aunque no se publican mediciones específicas por dispositivo.
- Opciones de despliegue: ONNX Runtime es la vía documentada. La librería indicada es `onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de TTS.
- Latencia y throughput: el único dato publicado es el factor de tiempo real por núcleo arriba indicado; no hay cifras de latencia absoluta.

## Comparativa con modelos similares

No hay datos en la información disponible sobre modelos comparables (por ejemplo, otros TTS ONNX para CPU como Piper o Kokoro), ni sobre sus parámetros, contexto, licencia o resultados. Por tanto, la comparativa queda como no disponible.

| Modelo | Parámetros | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Scicom-intl/Tiny-TTS `xl` | 49,1 M | `en`, `de`, `es`, `fr`, `ms`, `en-my` | no disponible | 15x RT float32, 29x RT 8 bits en 1 núcleo | Hugging Face, ONNX |
| Alternativas de TTS en CPU | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está indicada en la información proporcionada; no se puede asumir uso comercial libre sin consultar al autor.
- El WER en malayo y Manglish (9,42 % y 9,85 %) es notablemente superior al de los idiomas europeos (2,75 %-6,00 %), por lo que la calidad de pronunciación y transcripción es menor en esas lenguas.
- El SOTA-MOS del modelo (2,73-3,31) queda por debajo del de las grabaciones humanas (2,88-3,39) en todas las categorías evaluadas, lo que indica una brecha de naturalidad perceptible.
- La variante `xl` degrada ligeramente la métrica en los idiomas europeos frente a `xl-without-malaysian` (por ejemplo, WER de inglés pasa de 3,55 % a 3,93 %), un compromiso a tener en cuenta al elegir variante.
- Manglish y Singlish se agrupan bajo un único código `en-my` y no se distinguen entre sí.
- La cuantización a 8 bits reduce el tamaño y acelera la inferencia, pero la model card no publica métricas de calidad WER/MOS para los pesos cuantizados, solo para float32.
- El repositorio ocupa 11,1 GB, muy superior al peso de los modelos indicados, presumiblemente por incluir figuras, clips y otros artefactos; conviene revisar los ficheros antes de descargar.
- No hay información sobre sesgos, toxicidad, seguridad de contenido ni comportamiento con entradas adversas.
- Es un modelo de TTS: no procesa texto largo con razonamiento, no tiene ventana de contexto definida y no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/Tiny-TTS
- Preprint mencionado en la model card: referencia sin enlace disponible en la información proporcionada
- Repositorio, demo o blog del autor: no disponible en la información proporcionada
