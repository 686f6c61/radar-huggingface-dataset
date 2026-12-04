# OrbiqProject/drama-3-OMOE

## Resumen

Drama-3 OMOE es una versión cuantizada de `fishaudio/drama-3`, un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot y generación de habla emocional. Lo desarrolla OrbiqProject (OrbiqLabs) empaquetando el modelo base de Fish Audio en el formato propietario `.omoe` v1 para su motor de inferencia `orbiq-engine`. El modelo base es un transformer disperso de tipo MoE con 35.900 millones de parámetros totales y 256 expertos enrutados por capa en cada una de sus 40 capas.

La propuesta central de esta ficha es la eficiencia extrema en memoria: la receta primaria `OQ2_M` comprime los expertos enrutados a aproximadamente 2,02 bits por peso mediante una técnica lookup-free (`Q2_IHT_F12`), mantiene las capas densas y el experto compartido en torno a 4,06 bpw, y preserva en FP16 sin pérdida el vocoder DAC de 44,1 kHz, el tokenizer, los codebooks de audio y las cabezas MTP. El resultado son 9,68 GiB de pesos que permiten ejecutar el modelo completo en una GPU consumer de 6 GB.

Es relevante ahora porque demuestra que un modelo de voz de casi 36.000 millones de parámetros puede desplegarse en hardware de gama baja sin podar expertos ni usar datos de calibración, a velocidades de 2,2× tiempo real en una RTX 2060 y 2,8× en una NVIDIA L4. El repositorio incluye una única copia compartida del vocoder y el tokenizer, de modo que alternar entre niveles de cuantización no duplica esos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso MoE (mixture of experts) con 40 capas y 256 expertos enrutados por capa, experto compartido (`shared_expert`) y cabezas MTP; vocoder DAC de 44,1 kHz |
| Parametros totales | 35.900 millones (modelo base) |
| Parametros activos | no disponible (el modelo base es MoE disperso; la model card no detalla el recuento activo por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `OQ2_M` (expertos enrutados ~2,02 bpw, densas y shared ~4,06 bpw, codebooks y MTP en FP16); `OQ4_L` planificada (~4,06 bpw en todas las partes, 23,67 dB) |
| Idiomas soportados | en, vi, zh, ja, ko, es, pt, ar, ru, fr, de, it, tr, nl, pl, hi, th, id (18 idiomas declarados) |
| Licencia | fish-audio-research-license (licencia de investigación de Fish Audio; uso comercial restringido) |
| Formato de pesos | `.omoe` v1 (formato propietario de orbiq-engine); vocoder en `codec.pth`; tokenizer y `config.json` compartidos |
| Tamano del repositorio | 22,7 GB |
| Tamano de pesos `OQ2_M` | 9,68 GiB (10,39 GB) |
| Tarea (pipeline) | text-to-speech |

## Arquitectura y entrenamiento

El modelo base `fishaudio/drama-3` es un transformer de mezcla de expertos dispersa con 35.900 millones de parámetros totales, organizado en 40 capas, cada una con 256 expertos enrutados más un experto compartido siempre activo. Incorpora además cabezas MTP (multi-token prediction) y codebooks de audio, y se apoya en un vocoder DAC que opera a 44,1 kHz. La salida es audio de voz sintetizada con control de emoción y capacidad de clonación zero-shot a partir de una referencia corta.

Esta versión cuantizada no reentrena el modelo: aplica compresión post-entrenamiento sobre los pesos del base. La receta `OQ2_M` usa `Q2_IHT_F12` (aproximadamente 2,02 bits por peso, sin tabla de búsqueda o lookup-free) para los expertos enrutados y `Q4_KWT_L16` (aproximadamente 4,06 bpw) para las capas densas y el experto compartido. Los codebooks de audio y las cabezas MTP se conservan en FP16 sin pérdida. Destaca que no se emplean datos de calibración ni se poda ningún experto: se mantienen las 40 capas y los 256 expertos enrutados íntegros. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) con salida de audio a 44,1 kHz mediante vocoder DAC.
- Clonación de voz zero-shot a partir de una referencia de 5 a 15 segundos con su transcripción exacta.
- Generación de habla emocional: la model card demuestra emociones como excitación, enfado, narración de suspense, alegría y narración rápida.
- Soporte multi-hablante (`multi-speaker`) en una misma generación.
- Cobertura multilingüe en 18 idiomas: inglés, vietnamita, chino, japonés, coreano, español, portugués, árabe, ruso, francés, alemán, italiano, turco, neerlandés, polaco, hindi, tailandés e indonesio.
- Control de generación mediante parámetros de muestreo (`temperature`, `top_k`, `top_p`, `rep_penalty`, `seed`).
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada o modo thinking; el pipeline declarado es exclusivamente text-to-speech.

## Casos de uso

- Doblaje y localización de contenido: el modelo cubre 18 idiomas y permite generar una misma línea en distintos idiomas conservando una voz de referencia clonada, útil para doblar vídeos o audiolibros sin regrabar con actores por idioma.
- Audiolibros y narración expresiva: la generación emocional (enfado, suspense, alegría) y el modo narración permiten producir capítulos con prosodia variable a partir de texto, usando una referencia de 5 a 15 segundos para fijar la voz del narrador.
- Asistentes de voz y agentes conversacionales: la síntesis multi-hablante y multilingüe sirve para dar voz a personajes o turnos de diálogo en aplicaciones de atención al cliente o asistentes, aunque requiere integrar el modelo en un pipeline de STT y lógica de diálogo.
- Prototipado en hardware de gama baja: con 9,68 GiB en `OQ2_M` y ejecución a 2,2× tiempo real en una RTX 2060 de 6 GB, es viable desarrollar y probar demos de voz en equipos consumer sin GPU de datacenter.
- Producción en GPU de inferencia económica: en una NVIDIA L4 rinde a 2,8× tiempo real, lo que permite desplegar servicios de TTS en instancias cloud de bajo coste con el motor `orbiq-engine`.
- Generación de voces para videojuegos y contenido interactivo: la clonación zero-shot con referencias cortas facilita crear voces de personajes consistentes y emociones distintas por escena sin entrenamiento específico.
- Accesibilidad y lectura de texto: conversión de texto a voz natural en varios idiomas para lectores de pantalla o sistemas de accesibilidad, con control de emoción para mejorar la comprensión.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento disponibles son de velocidad de inferencia y de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Velocidad en RTX 2060 (6 GB), `OQ2_M` | 2,2× tiempo real |
| Velocidad en NVIDIA L4, `OQ2_M` | 2,8× tiempo real |
| Tamano de pesos `OQ2_M` | 9,68 GiB (10,39 GB) |
| Fidelidad de cuantizacion `OQ4_L` (expertos) | 23,67 dB |
| Fidelidad de cuantizacion `OQ2_M` (expertos) | ~2,02 bpw, sin dato de dB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `OQ2_M` ocupa 9,68 GiB de pesos; con overhead de contexto y buffers conviene contar con 10 a 12 GB de VRAM. El autor indica que corre en GPUs de 6 a 16 GB, lo que sugiere gestión agresiva de memoria fuera de los pesos.
- GPU recomendadas: NVIDIA L4 (tier S, 2,8× tiempo real), RTX 2060 de 6 GB (tier H, 2,2× tiempo real). Para `OQ4_L` planificada se apunta a 24 GB o más.
- Cabe en GPU consumer: sí, en una RTX 2060 de 6 GB con `OQ2_M`; también en tarjetas de 8, 12 y 16 GB.
- Opciones de despliegue: exclusivamente mediante `orbiq-engine` (formato `.omoe` v1). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,2× tiempo real en RTX 2060 y 2,8× en L4 con `OQ2_M`; no se detallan cifras de latencia por petición ni throughput concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Drama-3 OMOE (`OQ2_M`) | 35,9B totales (MoE) | no disponible | fish-audio-research-license | Hugging Face, formato `.omoe` | Cuantizado a ~2 bpw en expertos; corre en 6 GB |
| `fishaudio/drama-3` (base) | 35,9B totales (MoE) | no disponible | fish-audio-research-license | Hugging Face | Pesos sin cuantizar; requiere más VRAM |
| Alternativas TTS open source de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (TTS con clonación zero-shot) en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a esta variante cuantizada.

## Limitaciones y advertencias

- Licencia `fish-audio-research-license`: es una licencia de investigación; el uso comercial está restringido y debe revisarse el fichero LICENSE antes de cualquier despliegue en producción.
- Dependencia de un motor propietario: los pesos en formato `.omoe` v1 solo se ejecutan con `orbiq-engine`; no hay soporte documentado para runtimes estándar como llama.cpp, vLLM u Ollama.
- Calidad dependiente de la referencia: sin `reference_wav` limpio de 5 a 15 segundos y su `reference_text` exacto, la prosodia se degrada; el autor advierte que el vietnamita tiende a una entrega plana y monótona sin referencia.
- Riesgo de alucinación de audio: como todo modelo generativo de voz, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas, especialmente en textos fuera de distribución o idiomas con menos representación.
- Sesgos: no se documentan análisis de sesgo de voz (género, acento, edad) en la información disponible; la clonación de voz conlleva riesgos de suplantación y requiere consentimiento y controles de uso.
- Idiomas: aunque se declaran 18, la model card solo demuestra muestras en inglés, vietnamita, español, chino y japonés; la calidad en el resto no está verificada públicamente.
- Datos incompletos: no se especifican longitud de contexto, parámetros activos por token, composición del dataset de entrenamiento ni métricas de calidad objetivas (MOS, similitud de hablante).
- Estado del repositorio: `OQ4_L` figura como planificada, no disponible; solo `OQ2_M` está publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrbiqProject/drama-3-OMOE
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Motor de inferencia orbiq-engine: https://github.com/OrbiqLabs/orbiq-engine
- Muestras de audio (referencia y salida): https://huggingface.co/OrbiqProject/drama-3-OMOE/tree/main/samples
- Fichero de licencia: https://huggingface.co/OrbiqProject/drama-3-OMOE/blob/main/LICENSE
