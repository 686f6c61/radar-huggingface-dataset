# ryusei-46/phonon-voices-en

## Resumen

Phonon voices en es un repositorio de voces en inglés para el sistema de síntesis de voz Phonon, desarrollado originalmente por Gradium. No se trata de un modelo de lenguaje ni de un TTS completo, sino de una colección de 37 ficheros de voz en formato safetensors que se combinan con el modelo Phonon 31M English para generar habla. Este repositorio concreto es una copia sin modificaciones de los ficheros de voz ingleses del repositorio original gradium/phonon-voices, fijada en un commit concreto.

El autor, ryusei-46, mantiene esta copia como fuente de descarga estable para una herramienta de lectura de texto en navegador (Media Tools, sección de texto a voz). Cada fichero de voz ocupa exactamente 256.136 bytes y se distribuye bajo licencia Apache 2.0. El repositorio no incluye el listado de voces (`voices.jsonl`), las muestras de audio ni las voces de otros idiomas presentes en el repositorio original.

La relevancia de esta ficha es limitada: se trata de un artefacto de distribución de pesos de voz, no de un modelo entrenado de forma independiente. Cualquier evaluación técnica del sistema Phonon debe remitirse al modelo base Phonon 31M English y al repositorio original de Gradium.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ficheros de voz para el modelo TTS Phonon 31M English) |
| Parametros totales | no disponible (cada fichero de voz ocupa 256.136 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino 37 ficheros de voz (`voices/*.safetensors`) copiados byte a byte del repositorio gradium/phonon-voices en el commit `0ee17205f254b5abc43b266c8a0f215565c352f7`. Cada fichero tiene un tamaño idéntico de 256.136 bytes, lo que sugiere una estructura de embedding de voz o de condicionamiento de hablante de dimensión fija, aunque la model card no detalla la arquitectura interna de dichos tensores.

El entrenamiento del sistema subyacente corresponde a Gradium y al modelo Phonon 31M English, no a este repositorio. La model card no proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La única información verificable es la integridad de los ficheros mediante hashes SHA-256, que el autor lista uno a uno para cada voz.

## Capacidades

- Síntesis de voz en inglés: proporciona 37 identidades de voz distintas que, combinadas con Phonon 31M English, permiten generar habla en inglés.
- Voces con nombres propios y perfiles diferenciados: Zoey, Juniper, Everly, Harper, Hadley, Delia, Easton, Micah, Trevor, Russell, Preston, Miles, Maeve, Freya, Pippa, Elodie-Rose, Imogen, Lottie, Alfie, Hugh, Edwin, Spencer, Toby, Teddy, Bryony, entre otras.
- Voces de estilo narrativo o de personaje: Captain Silas Blackwater, Morwenna of the Deep, Old Mortlake, Azgorath, Fennick the Young Elf, The Thing Under the Stairs, Vyrmathrax the Ancient, Grub the Ogre, Master Aldric, The Snow Queen, Sir Bramwell, Fairy Godmother.
- Integración en herramientas de lectura en navegador: el autor indica que se usa en Media Tools para texto a voz.
- No se documentan capacidades de tool calling, agentes, razonamiento, visión, audio de entrada ni modo thinking.
- No se documenta soporte multilingüe más allá del inglés en este repositorio.

## Casos de uso

- Lectura de texto en navegador: el caso de uso declarado por el autor es una herramienta web (Media Tools) que fija esta copia como fuente de descarga de las voces para leer texto en inglés en el navegador.
- Audiolibros y narración: las voces con nombres de personaje (Old Mortlake, The Snow Queen, Grub the Ogre) permiten asignar timbres distintos a narrador y personajes en una producción de audio.
- Asistentes de voz para aplicaciones en inglés: al ser ficheros de voz ligeros (256 KB cada uno), se pueden empaquetar junto al modelo base para dar una identidad de voz consistente a un asistente.
- Prototipado de interfaces de voz: la licencia Apache 2.0 facilita incorporar las voces en demos y pruebas de concepto sin fricción legal.
- Contenido educativo y accesibilidad: lectura en voz alta de materiales en inglés para usuarios con discapacidad visual o dificultades de lectura.
- Doblaje y locución sintética de bajo coste: generación de pistas de voz en inglés para vídeos y presentaciones usando una identidad de voz fija y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Phonon 31M English, no de los ficheros de voz.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI) para Phonon en esta model card.
- Latencia y throughput: no disponible.
- Almacenamiento: cada fichero de voz ocupa 256.136 bytes; el conjunto de 37 voces ocupa aproximadamente 9,5 MB, por lo que el coste de almacenamiento es despreciable.

## Comparativa con modelos similares

| Modelo | Tipo | Voces | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryusei-46/phonon-voices-en | Copia de ficheros de voz | 37 | en | Apache 2.0 | Hugging Face |
| gradium/phonon-voices | Repositorio original de voces | no disponible (incluye varios idiomas) | varios | Apache 2.0 | Hugging Face |
| gradium/phonon-31m-en | Modelo TTS base | no aplica | en | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento que permitan comparar la calidad de estas voces con alternativas como Piper, Coqui TTS o XTTS. La comparación se limita a aspectos de licencia, idioma y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base Phonon 31M English las voces no generan audio.
- Solo inglés: el repositorio contiene únicamente las 37 voces inglesas; no incluye voces de otros idiomas del repositorio original.
- Repositorio incompleto respecto al original: faltan `voices.jsonl` (listado de voces) y `samples/` (muestras de audio), lo que complica la verificación auditiva de cada voz.
- Sin datos de rendimiento ni de calidad: no hay benchmarks, métricas de naturalidad (MOS) ni evaluaciones objetivas publicadas.
- Riesgo de desactualización: al ser una copia fijada a un commit, no recibirá las actualizaciones o correcciones que Gradium haga en el repositorio original.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Phonon 31M English, cuya licencia no se detalla en esta ficha.
- Sin información sobre sesgos: no se documentan sesgos de género, acento o prosodia en las voces distribuidas.
- Trazabilidad: la integridad de los ficheros se puede verificar con los hashes SHA-256 listados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryusei-46/phonon-voices-en
- Repositorio original de voces (Gradium): https://huggingface.co/gradium/phonon-voices
- Modelo base Phonon 31M English: https://huggingface.co/gradium/phonon-31m-en
- Copia del modelo base por el mismo autor: https://huggingface.co/ryusei-46/phonon-31m-en
- Herramienta de texto a voz del autor: https://media.tools.ryusei.io/audio/text-to-speech
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
