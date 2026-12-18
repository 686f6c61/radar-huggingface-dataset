# XformAI-india/IndicTTS-Odia-xrt

## Resumen

IndicTTS-Odia-xrt es un paquete de pesos cuantizados del modelo de síntesis de voz Indic-TTS en odia, desarrollado originalmente por AI4Bharat y redistribuido en formato XRT por XformAI-india. El modelo subyacente es FastPitch con un vocoder HiFi-GAN y dos hablantes, orientado a convertir texto en odia en audio inteligible.

La relevancia de este repositorio no está en el modelo en sí, sino en el empaquetado: ofrece seis variantes de cuantización (16, 8, 6, 5, 4 y 3 bits) con tamaños que van de 137,6 MB a 41,3 MB, lo que permite ejecutar síntesis de voz en dispositivos con recursos limitados, incluidos teléfonos Android con GPU Mali-G77. El autor documenta métricas de inteligibilidad y de velocidad de inferencia en portátil y en un Dimensity 1200.

El repositorio tiene 0 descargas y 0 likes, fue creado el 1 de diciembre de 2026 y ocupa 0,4 GB. La licencia declarada es MIT, aunque el propio autor indica que los pesos son del modelo base y quedan sujetos a su licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (texto a espectrograma) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits en formato XRT |
| Idiomas soportados | odia |
| Licencia | MIT declarada; los pesos base sujetos a la licencia de AI4Bharat |
| Formato de pesos | XRT (archivos .xrt) |

Detalle de los paquetes disponibles:

| Archivo | Bits | Tamano | Palabras distintas (portatil) | Palabras distintas (telefono) | Diferencia espectral media vs. 16 bits | Velocidad en telefono (x respecto a reproduccion) |
|---|---|---|---|---|---|---|
| `indictts-odia-f16.xrt` | 16 | 137,6 MB | 2 de 23 | 2 de 9 | - | 1,3 |
| `indictts-odia-q8.xrt` | 8 | 73,6 MB | 3 de 23 | 2 de 9 | 1-4% | 2,2 |
| `indictts-odia-q6.xrt` | 6 | 65,4 MB | 3 de 23 | 2 de 9 | 3-6% | 2,1 |
| `indictts-odia-q5.xrt` | 5 | 57,4 MB | 3 de 23 | 2 de 9 | 3-8% | 2,2 |
| `indictts-odia-q4.xrt` | 4 | 49,3 MB | 2 de 23 | 2 de 9 | 9-13% | 2,1 |
| `indictts-odia-q3.xrt` | 3 | 41,3 MB | 2 de 23 | 2 de 9 | 27-35% | 2,1 |

## Arquitectura y entrenamiento

El modelo base es FastPitch, una arquitectura no autoregresiva de síntesis de voz que predice espectrogramas mel a partir de texto y los convierte en forma de onda mediante un vocoder HiFi-GAN. Soporta dos hablantes según la model card. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento ni el número de tokens o horas de audio utilizadas.

Las cuantizaciones de 6, 5, 4 y 3 bits se generaron el 5 de diciembre de 2026 a partir de los valores del paquete de 16 bits (no del de 8 bits), según indica el autor. La validación se realizó con cuatro frases en odia en un portátil y una frase en un teléfono Dimensity 1200, transcribiendo el audio con un reconocedor automático y comparando las palabras reconocidas. El autor advierte de que el reconocedor introduce sus propios errores y que la columna espectral es la que muestra la degradación real del audio.

## Capacidades

- Síntesis de voz en odia a partir de texto, con dos voces de hablante.
- Generación de audio en formato de voz natural mediante vocoder HiFi-GAN.
- Ejecución en dispositivos de gama media: el autor reporta inferencia con GPU Mali-G77 en un Dimensity 1200.
- Variantes de cuantización de 3 a 16 bits con distintos compromisos de tamaño y fidelidad espectral.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del TTS.
- No hay información sobre control de prosodia, emoción ni ajuste de velocidad.

## Casos de uso

- Lectura de noticias y artículos en odia: el modelo convierte texto en audio para aplicaciones de accesibilidad o consumo de contenido en dispositivos móviles, donde el paquete de 4 u 8 bits ocupa menos de 75 MB.
- Asistentes de voz en aplicaciones Android: la inferencia con GPU en un Dimensity 1200 tarda 1,72 s para el paquete de 8 bits en una frase, lo que permite respuestas habladas en tiempo casi real.
- Sistemas de megafonía y avisos en odia: integración en aplicaciones de transporte, comercio o servicios públicos que necesitan anuncios pregrabados o dinámicos en odia.
- Aplicaciones educativas de aprendizaje de lectura: síntesis de texto en odia para apoyo a estudiantes o personas con dificultades de lectura.
- Atención al cliente automatizada en odia: generación de respuestas de voz en sistemas IVR para poblaciones que hablan odia, usando el paquete de 16 bits para máxima calidad.
- Dispositivos embebidos con memoria limitada: el paquete de 3 bits (41,3 MB) permite desplegar TTS en hardware con restricciones de almacenamiento, aunque el autor recomienda escucharlo antes de usarlo por su degradación espectral del 27-35%.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor proporciona métricas propias de inteligibilidad y rendimiento:

| Metrica | f16 | q8 | q6 | q5 | q4 | q3 |
|---|---|---|---|---|---|---|
| Palabras distintas en portatil | 2/23 | 3/23 | 3/23 | 3/23 | 2/23 | 2/23 |
| Palabras distintas en telefono | 2/9 | 2/9 | 2/9 | 2/9 | 2/9 | 2/9 |
| Diferencia espectral vs. f16 | - | 1-4% | 3-6% | 3-8% | 9-13% | 27-35% |
| Velocidad en telefono (x) | 1,3 | 2,2 | 2,1 | 2,2 | 2,1 | 2,1 |

Tiempos de inferencia en Dimensity 1200 (Mali-G77), una frase, 2 de diciembre de 2026:

| Paquete | CPU | GPU |
|---|---|---|
| 16 bits | 3,62 s | 2,30 s |
| 8 bits | 2,13 s | 1,72 s |

En la aplicación, una frase en odia hablada al micrófono y leída de vuelta tardó 1,04 s con GPU y 2,99 s con CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los paquetes va de 41,3 MB (3 bits) a 137,6 MB (16 bits), por lo que el consumo de memoria es bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: no hay datos específicos; el autor valida en GPU Mali-G77 de un Dimensity 1200 y en un portátil no especificado.
- Cabe en GPU consumer: sí, dado el tamaño reducido de los paquetes; también en CPU.
- Opciones de despliegue: el formato XRT es específico del ecosistema del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El modelo base FastPitch + HiFi-GAN puede desplegarse con el repositorio de AI4Bharat.
- Latencia y throughput: en Dimensity 1200, 1,72 s (8 bits, GPU) y 2,30 s (16 bits, GPU) por frase; velocidad de reproducción 2,2x en el paquete de 8 bits en teléfono, lo que indica margen para síntesis en tiempo real.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicTTS-Odia-xrt | FastPitch + HiFi-GAN | odia | 41,3-137,6 MB (cuantizado) | MIT declarada (pesos base con licencia de AI4Bharat) | Hugging Face |
| Indic-TTS (AI4Bharat, base) | FastPitch + HiFi-GAN | varias lenguas indias | no disponible | licencia de AI4Bharat | GitHub AI4Bharat |
| Otros TTS en odia | no disponible | odia | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El paquete de 3 bits presenta una diferencia espectral del 27-35% respecto al de 16 bits; el autor recomienda escucharlo antes de usarlo.
- La validación de inteligibilidad se hizo con un reconocedor automático que introduce errores propios; los números de palabras distintas no son una medida absoluta de calidad.
- Solo se soporta odia; no hay información sobre otros idiomas.
- La licencia MIT está declarada en el repositorio, pero el autor indica que los pesos son del modelo base y quedan sujetos a su licencia original, lo que puede afectar al uso comercial.
- No hay información sobre sesgos, prosodia, emociones ni control de hablante más allá de los dos hablantes indicados.
- El formato XRT es propietario del ecosistema del autor; la portabilidad a otros runtimes no está documentada.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica que no ha sido validado por la comunidad.
- No se han publicado benchmarks estándar ni comparativas con otros modelos TTS en odia.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/IndicTTS-Odia-xrt
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
