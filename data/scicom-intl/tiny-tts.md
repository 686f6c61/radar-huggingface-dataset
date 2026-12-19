# Scicom-intl/Tiny-TTS

## Resumen

Tiny-TTS es un sistema de síntesis de voz (text-to-speech) desarrollado por Scicom-intl, distribuido en formato ONNX y diseñado para funcionar en un único núcleo de CPU. Se compone de dos módulos: `am`, que convierte texto en espectrograma mel y curva de tono, y `voc`, que genera audio a 24 kHz. Emplea una arquitectura de flow-matching y está disponible en cuatro variantes (`xl`, `xxl`, `xl-without-malaysian`, `xxl-without-malaysian`) con entre 48,3 y 76,4 millones de parámetros.

El modelo destaca por su eficiencia: la variante `xl` con pesos en 8 bits alcanza 31 veces tiempo real en un solo hilo de CPU con 71 MB de huella, y la `xxl` llega a 22 veces tiempo real con 98 MB. Soporta 21 voces Gemini en inglés, alemán, español y francés, y las variantes `xl` y `xxl` añaden dos voces malayas con malayo (`ms`) y malasio/singapurense (`en-my`), sumando 23 voces y 7 idiomas. El proyecto está en desarrollo activo: el autor indica que los modelos y las puntuaciones se reemplazan a medida que se entrenan versiones mejores.

Es relevante ahora porque demuestra que es posible obtener TTS expresivo con calidad cercana a grabaciones reales (SOTA-MOS de 2,80 frente a 2,96 de las grabaciones en los clips Gemini) en hardware muy limitado, lo que abre la puerta a despliegues en dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching, dos modulos (`am` texto a mel+tono, `voc` mel a audio 24 kHz) |
| Parametros totales | 48,3 M (`xl-without-malaysian`), 49,1 M (`xl`), 76,4 M (`xxl-without-malaysian`), 76,0 M (`xxl`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 32-bit floats y pesos de 8 bits |
| Idiomas soportados | en, de, es, fr, ms; en-my (malasio y singapurense) en variantes `xl`/`xxl` |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Voces | 21 (variantes sin malayo) o 23 (variantes `xl`/`xxl`) |
| Frecuencia de muestreo | 24 kHz |
| Tamano del repo | 9,4 GB |

## Arquitectura y entrenamiento

El sistema se divide en dos modelos ONNX: `am`, responsable de transformar el texto en un espectrograma mel y una curva de tono, y `voc`, que convierte ese espectrograma en audio a 24 kHz. La model card menciona flow-matching como técnica generativa, aunque no se detalla la topología interna (transformer, difusión, etc.). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

Las voces Gemini (21 en total, con nombres como Achernar, Algenib o Charon) se entrenaron con entre 2,5 y 6,9 horas de habla por voz repartidas entre inglés, alemán, español y francés. Las dos voces malayas añaden datos de malayo y manglish. Un detalle técnico notable es que todas las voces pueden hablar todos los idiomas: las voces Gemini aprenden malayo y manglish a partir de las voces malayas, y viceversa. La evaluación emplea Whisper large-v3-turbo para el WER en los clips Gemini y un endpoint privado de STT de Scicom para los clips malayos, con predicción de MOS mediante SOTA-MOS.

## Capacidades

- Generación de voz expresiva a partir de texto en 7 idiomas (en, de, es, fr, ms, en-my).
- 21 voces Gemini más 2 voces malayas en las variantes `xl` y `xxl`.
- Control de idioma mediante el parámetro `lang`.
- Síntesis en tiempo real en un solo núcleo de CPU (hasta 49x tiempo real con pesos de 8 bits en `xl-without-malaysian`).
- Audio de salida a 24 kHz.
- Capacidad multilingüe cruzada: cualquier voz puede hablar cualquier idioma soportado.
- Soporte de manglish y singlish (unificados como `en-my`).
- No se menciona soporte de tool calling, agentes ni visión.

## Casos de uso

- **Atención al cliente en dispositivos sin GPU**: el modelo puede generar respuestas habladas en tiempo real en un solo núcleo de CPU con 67-98 MB de memoria, lo que permite integrarlo en cajas de voz, terminales de punto de venta o centralitas telefónicas sin infraestructura GPU.
- **Audiolibros y contenido accesible**: con 21 voces y cuatro idiomas europeos, se puede narrar texto largo con voces diferenciadas, manteniendo una calidad SOTA-MOS de 2,80-2,83 frente a 2,96-3,00 de grabaciones reales.
- **Síntesis para el sudeste asiático**: las variantes `xl` y `xxl` cubren malayo, manglish y singlish, útiles para aplicaciones de comercio electrónico, banca o salud dirigidas a Malasia y Singapur.
- **Asistentes de voz embebidos en IoT**: el bajo consumo (49x tiempo real en 8 bits con 67 MB) permite ejecutar TTS local en Raspberry Pi o dispositivos similares sin depender de la nube.
- **Prototipado rápido de interfaces de voz**: al estar en ONNX, se integra directamente con ONNX Runtime en Python, C++ o JavaScript, lo que acelera el desarrollo de demos y pruebas de concepto.
- **Locución multilingüe automatizada**: una misma voz puede alternar entre inglés, alemán, español y francés, útil para vídeos corporativos o guiones que mezclan idiomas.
- **Generación de audio para videojuegos**: las 23 voces y la síntesis rápida permiten diálogos dinámicos en tiempo real sin coste de servidor.

## Benchmarks y rendimiento

Resultados de SOTA-MOS y WER publicados en la model card. Las grabaciones reales se incluyen como referencia.

| Variante | Clips | Idioma | WER (%) | SOTA-MOS | Grabaciones WER (%) | Grabaciones SOTA-MOS |
|---|---|---|---:|---:|---:|---:|
| `xl-without-malaysian` | Gemini, 400 | Inglés | 3,55 | 2,73 | 3,55 | 2,88 |
| `xl-without-malaysian` | Gemini, 400 | Alemán | 4,97 | 2,83 | 5,28 | 3,00 |
| `xl-without-malaysian` | Gemini, 400 | Español | 2,75 | 2,82 | 4,38 | 2,97 |
| `xl-without-malaysian` | Gemini, 400 | Francés | 6,00 | 2,82 | 5,63 | 2,97 |
| `xl-without-malaysian` | Gemini, 400 | Todos | 4,31 | 2,80 | 4,71 | 2,96 |
| `xl` | Gemini, 400 | Todos | 4,80 | 2,81 | 4,71 | 2,96 |
| `xl` | Malayos, 200 | Malayo | 10,58 | 3,23 | 9,42 | 3,39 |
| `xl` | Malayos, 200 | Manglish | 11,10 | 3,12 | 9,99 | 3,27 |
| `xl` | Malayos, 200 | Ambos | 10,88 | 3,18 | 9,75 | 3,33 |
| `xxl-without-malaysian` | Gemini, 400 | Todos | 4,64 | 2,78 | 4,71 | 2,96 |
| `xxl` | Gemini, 400 | Todos | 4,96 | 2,82 | 4,71 | 2,96 |
| `xxl` | Malayos, 200 | Ambos | 11,12 | 3,15 | 9,75 | 3,33 |

Velocidad en un núcleo de CPU (ONNX Runtime, un hilo, texto a audio 24 kHz):

| Variante | 32-bit floats | 8-bit weights |
|---|---|---|
| `xl-without-malaysian` | 23x tiempo real, 194 MB | 49x tiempo real, 67 MB |
| `xl` | 16x tiempo real, 197 MB | 31x tiempo real, 71 MB |
| `xxl-without-malaysian` | 13x tiempo real, 306 MB | 31x tiempo real, 96 MB |
| `xxl` | 10x tiempo real, 305 MB | 22x tiempo real, 98 MB |

## Requisitos de hardware

- **VRAM/RAM estimada**: entre 67 MB y 98 MB con pesos de 8 bits, y entre 194 MB y 306 MB con 32-bit floats. No requiere GPU.
- **GPU recomendadas**: no aplica; el modelo está optimizado para CPU. Cualquier GPU puede ejecutarlo vía ONNX Runtime, pero no es su caso de uso principal.
- **Cabe en consumer GPU**: sí, en cualquier GPU, aunque el diseño apunta a ejecución en CPU.
- **Opciones de despliegue**: ONNX Runtime (un hilo, un núcleo), integrable en Python, C++, JavaScript y otros lenguajes con bindings de ONNX.
- **Latencia y throughput**: hasta 49x tiempo real con `xl-without-malaysian` en 8 bits y 23x en 32 bits; `xxl` alcanza 31x y 13x respectivamente, siempre en un único núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tiny-TTS (`xl`) | 49,1 M | no disponible | no disponible | ONNX, repo de 9,4 GB | 23 voces, 7 idiomas, 31x tiempo real en CPU (8 bits) |
| Piper | no disponible | no disponible | MIT (según fuentes públicas) | ONNX, ampliamente usado | TTS ligero en CPU, sin flow-matching |
| Coqui XTTS-v2 | ~467 M | no disponible | Coqui Public Model License | Disponible en Hugging Face | Clonación de voz, requiere más recursos |
| Kokoro | ~82 M | no disponible | Apache 2.0 (según fuentes públicas) | ONNX y PyTorch | TTS ligero, enfoque en inglés |

No se dispone de datos comparativos directos de benchmarks entre Tiny-TTS y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Licencia no disponible**: no se especifica la licencia, lo que impide determinar si el uso comercial está permitido. Es un riesgo importante para producción.
- **Proyecto en desarrollo**: el autor advierte que los modelos, las puntuaciones y la model card se reemplazan continuamente; la API y los pesos pueden cambiar sin aviso.
- **WER elevado en malayo y manglish**: 10,58 % y 11,10 % respectivamente en `xl`, frente a 3-6 % en los idiomas europeos, lo que indica menor precisión en esas lenguas.
- **Calidad inferior a grabaciones reales**: la SOTA-MOS es de 2,80-2,83 frente a 2,96-3,00 de las grabaciones, con una brecha de 0,13-0,20 puntos.
- **Dependencia de Whisper y STT privado para evaluación**: el WER se calcula con herramientas externas, lo que introduce incertidumbre en la comparación.
- **Sin información sobre sesgos**: no se documentan sesgos de género, acento o idioma en la model card.
- **Riesgo de alucinación en TTS**: como todo sistema generativo de audio, puede producir artefactos o pronunciaciones incorrectas en texto fuera de dominio.
- **Sin soporte de clonación de voz**: no se menciona capacidad de clonar voces nuevas a partir de muestras.
- **Contexto y longitud de texto**: no se especifica la longitud máxima de texto por inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/Tiny-TTS
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
