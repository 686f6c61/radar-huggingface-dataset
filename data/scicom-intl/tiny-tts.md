# Scicom-intl/Tiny-TTS

## Resumen

Tiny-TTS es un sistema de síntesis de voz (text-to-speech) expresivo desarrollado por Scicom-intl, diseñado para ejecutarse en un único núcleo de CPU. Se distribuye como cuatro variantes de modelos ONNX que cubren entre 48,3 y 76,4 millones de parámetros, con soporte para inglés, alemán, español, francés y malayo (incluyendo variantes Manglish y Singlish). El modelo se presenta como una alternativa ligera y desplegable en entornos sin GPU, manteniendo una calidad de voz expresiva.

La arquitectura se divide en dos componentes: un modelo acústico (`am`) que convierte texto en espectrograma mel y curva de tono, y un vocoder (`voc`) que transforma esas representaciones en audio a 24 kHz. Emplea flow matching como técnica de generación, lo que permite una síntesis de alta calidad con un coste computacional reducido. Cada modelo publicado es el promedio de varias ejecuciones de entrenamiento, lo que estabiliza los pesos finales.

El proyecto se encuentra en estado "en progreso" según su model card: los modelos, puntuaciones y documentación se reemplazan a medida que se entrenan versiones mejores. Esto lo hace relevante para quienes buscan TTS ligero y multilingüe en CPU, pero conviene tratarlo como un artefacto en evolución y no como una versión final estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico (texto a mel + curva de tono) con flow matching + vocoder (mel a audio 24 kHz); ONNX |
| Parametros totales | 48,3 M (`xl`, `xl-without-malaysian`) / 76,4 M (`xxl`, `xxl-without-malaysian`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 32-bit float y en 8-bit (según tabla de la model card) |
| Idiomas soportados | Inglés, alemán, español, francés, malayo (`ms`); Manglish y Singlish como `en-my` |
| Licencia | No disponible |
| Formato de pesos | ONNX (repo de 5,5 GB) |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas: un modelo acústico (`am`) que mapea texto a un espectrograma mel y a una curva de tono, y un vocoder (`voc`) que convierte esas representaciones en audio a 24 kHz. La generación se basa en flow matching, una técnica de modelado generativo que aprende un campo de velocidades para transformar ruido en la distribución objetivo, lo que permite síntesis expresiva con pocos pasos de inferencia. Los modelos se distribuyen en formato ONNX y están optimizados para ejecución en CPU con ONNX Runtime en un solo hilo.

Los datos de entrenamiento incluyen voces de Gemini (21 voces) para las variantes `-without-malaysian`, y dos voces malayas adicionales para las variantes `xl` y `xxl`, que añaden malayo y Manglish/Singlish. Cada voz tiene entre 2,5 y 6,9 horas de habla de entrenamiento repartidas entre los idiomas. Los pesos publicados son el promedio de varias ejecuciones de entrenamiento. No se especifica en la información disponible el número total de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz expresiva a partir de texto, con control de voz mediante índice de hablante y código de idioma (`lang`).
- Soporte multilingüe: inglés, alemán, español, francés y malayo; Manglish y Singlish tratados como `en-my`.
- Cada voz puede hablar todos los idiomas: las voces Gemini aprenden malayo y Manglish de las voces malayas, y las voces malayas aprenden alemán, español y francés de las voces Gemini.
- Generación de curva de tono (pitch) además del espectrograma mel, lo que aporta expresividad.
- Ejecución en CPU: 23x–49x tiempo real en `xl` y 12x–31x tiempo real en `xxl` según cuantización.
- No se menciona soporte de tool calling, agentes ni multi-step reasoning (no aplica a un modelo TTS).
- No se mencionan capacidades de visión ni audio de entrada.

## Casos de uso

- Lectura de documentos en entornos sin GPU: el modelo `xl` en 8-bit (67 MB) puede generar audio a 49x tiempo real en un solo núcleo de CPU, adecuado para convertir textos largos en audio en servidores modestos.
- Asistentes de voz embebidos: con 48,3 M de parámetros y pesos de 67 MB en 8-bit, cabe en dispositivos con recursos limitados y permite síntesis local sin depender de la nube.
- Atención al cliente automatizada: las variantes `xl` y `xxl` cubren inglés, alemán, español, francés y malayo, lo que permite respuestas de voz en varios idiomas con una sola instancia.
- Accesibilidad: generación de audio para personas con discapacidad visual a partir de texto en español, inglés, alemán o francés, con velocidad de 23x–49x tiempo real en CPU.
- Localización de contenido: las 23 voces y 7 idiomas de las variantes `xl`/`xxl` permiten doblar o narrar contenido en malayo, Manglish y Singlish además de los idiomas europeos.
- Prototipado rápido de aplicaciones TTS: el formato ONNX y la ejecución en CPU facilitan la integración en pipelines de CI/CD y pruebas automatizadas sin infraestructura GPU.
- Generación de audiolibros o pódcasts sintéticos: la curva de tono y el flow matching aportan expresividad, y el throughput en CPU permite procesar lotes de texto en paralelo en varios núcleos.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER en % y SOTA-MOS; clips Gemini de 400 test clips salvo indicación):

| Modelo | Idioma | WER (%) | SOTA-MOS | Grabaciones: WER (%) | Grabaciones: SOTA-MOS |
|---|---|---:|---:|---:|---:|
| `xl-without-malaysian` | Inglés | 3,55 | 2,73 | 3,55 | 2,88 |
| `xl-without-malaysian` | Alemán | 4,97 | 2,83 | 5,28 | 3,00 |
| `xl-without-malaysian` | Español | 2,75 | 2,82 | 4,38 | 2,97 |
| `xl-without-malaysian` | Francés | 6,00 | 2,82 | 5,63 | 2,97 |
| `xl-without-malaysian` | Los cuatro | 4,31 | 2,80 | 4,71 | 2,96 |
| `xl` | Los cuatro | 4,77 | 2,79 | 4,71 | 2,96 |
| `xl` | Malayo | 10,96 | 3,18 | 9,42 | 3,39 |
| `xl` | Manglish | 10,54 | 3,08 | 9,99 | 3,27 |
| `xxl-without-malaysian` | Los cuatro | 4,64 | 2,78 | 4,71 | 2,96 |
| `xxl` | Los cuatro | 4,99 | 2,82 | 4,71 | 2,96 |
| `xxl` | Malayo | 11,54 | 3,18 | 9,42 | 3,39 |
| `xxl` | Manglish | 10,54 | 3,10 | 9,99 | 3,27 |

WER calculado con Whisper large-v3-turbo para los clips Gemini y con el endpoint STT privado de Scicom para los malayos. SOTA-MOS predicho por SOTA-MOS. Cada media se eligió sobre clips de desarrollo retenidos, no sobre los clips de test.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en un único núcleo de CPU con ONNX Runtime (un hilo).
- VRAM estimada: no aplica (ejecución en CPU); el consumo de memoria ronda los 67 MB (`xl` 8-bit), 96 MB (`xxl` 8-bit), 194 MB (`xl` 32-bit) y 306 MB (`xxl` 32-bit) de pesos.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y no requiere GPU.
- Cabe en cualquier equipo consumer: los pesos en 8-bit (67–96 MB) son aptos para dispositivos de bajos recursos.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: 23x–49x tiempo real en `xl` y 12x–31x tiempo real en `xxl`, según cuantización, en un núcleo de CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La model card no incluye una comparativa con alternativas de la misma categoría (TTS ligero en CPU). Se indica "no disponible".

## Limitaciones y advertencias

- El proyecto está "en progreso": los modelos, puntuaciones y la model card se reemplazan a medida que se entrenan versiones mejores, por lo que la API y los resultados pueden cambiar sin aviso.
- La licencia no está disponible en la información proporcionada; no se puede confirmar el uso comercial sin consultar al autor.
- El WER en malayo y Manglish es notablemente superior (10,5–11,5 %) que en los idiomas europeos (2,75–6,28 %), lo que indica menor calidad en esas variantes.
- Añadir las voces malayas empeora ligeramente el WER de las voces Gemini (por ejemplo, inglés pasa de 3,55 % a 4,18 % en `xl`).
- Los SOTA-MOS son puntuaciones predichas, no evaluaciones MOS humanas, por lo que deben interpretarse con cautela.
- No se especifican sesgos conocidos, riesgo de alucinación (no aplica a TTS en el sentido habitual) ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad.
- El tamaño del repo (5,5 GB) incluye los cuatro modelos y ambas cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/Tiny-TTS
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
