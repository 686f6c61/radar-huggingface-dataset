# XformAI-india/Indic-Parler-TTS-xrt

## Resumen

Indic-Parler-TTS-xrt es un empaquetado del modelo Indic Parler-TTS de AI4Bharat, adaptado por XformAI-india para el runtime on-device XRT. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base a un formato monolítico optimizado para inferencia en dispositivos móviles. El paquete incluye en un único fichero el tokenizador de texto, el decodificador de 24 capas, el decodificador del códec DAC a 44,1 kHz y dos voces predefinidas (femenina y masculina).

La innovación principal de este empaquetado es la eliminación del codificador de descripciones en tiempo de inferencia: la descripción textual de la voz se procesa una sola vez durante la creación del paquete y el resultado se almacena embebido, de modo que el dispositivo final no necesita cargar ese componente. Esto reduce el peso y la complejidad del despliegue en teléfonos.

El modelo cubre principalmente lenguas índicas con pocos recursos TTS: urdu (ur), konkani (kok), cachemir (ks), sindhi (sd) y santali (sat). Está publicado con licencia Apache-2.0 y un tamaño de repositorio de 3,3 GB, aunque el único paquete disponible actualmente (q4) ocupa 462 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parler-TTS (transformer decoder de 24 capas + codec DAC 44,1 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (unico paquete disponible); se anuncian 16, 8, 6, 5 y 3 bits como futuros |
| Idiomas soportados | ur, kok, ks, sd, sat (el modelo base soporta 21 idiomas en total) |
| Licencia | Apache-2.0 |
| Formato de pesos | .xrt (formato propietario del runtime XRT) |

## Arquitectura y entrenamiento

El modelo base Indic Parler-TTS de AI4Bharat es un sistema text-to-speech basado en la arquitectura Parler-TTS, que combina un decodificador autorregresivo tipo transformer con un codec de audio DAC que opera a 44,1 kHz. En la arquitectura original, un codificador de descripciones textuales condiciona la generación para controlar características de la voz (género, velocidad, tono, calidad de grabación). En este empaquetado para XRT, ese codificador se elimina del grafo de inferencia: las descripciones de las dos voces incluidas se procesan una sola vez durante la creación del paquete y sus representaciones latentes quedan fijas en el fichero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización a 4 bits mantiene la capa de salida en 16 bits, decisión justificada por el autor: redondear esa capa a 4 bits degradaba la calidad hasta el punto de que la voz no llegaba a terminar las frases. Las diferencias relativas medidas frente a una implementación en PyTorch de la definición publicada son del 1,7 % en las puntuaciones y del 0,7 % en la señal de audio del codec para el paquete de 4 bits.

## Capacidades

- Síntesis de voz (text-to-speech) en cinco lenguas índicas: urdu, konkani, cachemir, sindhi y santali.
- Dos voces predefinidas: voz 0 (femenina) y voz 1 (masculina), con descripciones fijas de estilo (ligeramente expresiva, velocidad y tono moderados, alta calidad de grabación).
- Salida de audio a 44,1 kHz mediante el codec DAC.
- Inferencia on-device: el paquete es autocontenido y no requiere el codificador de descripciones.
- Soporte de escritura en distintos sistemas: devanagari (konkani, sindhi), ol chiki (santali) y alfabeto árabe (urdu, cachemir).
- No se menciona soporte de tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- **Accesibilidad en lenguas minoritarias**: generar lectura en voz alta de contenido digital en konkani, santali o cachemir, lenguas para las que existen pocos sistemas TTS disponibles. El paquete de 462 MB cabe en un teléfono y funciona sin conexión.
- **Aplicaciones móviles offline**: integrar síntesis de voz en apps Android o iOS que deban funcionar sin red, usando el runtime XRT con 4 hilos de ejecución.
- **Lectura de notificaciones y mensajes**: convertir texto a voz en urdu o sindhi (en devanagari) para interfaces de asistencia personal en dispositivos de gama media.
- **Sistemas de anuncios públicos**: generar avisos pregrabados en lenguas regionales de India para estaciones, aeropuertos o servicios públicos, donde la latencia no es crítica.
- **Prototipado de asistentes conversacionales**: usar las dos voces disponibles como base para experimentar con diálogo voz a voz en lenguas índicas, aceptando la latencia actual (varios segundos por frase).
- **Investigación en TTS multilingüe**: evaluar el comportamiento de un modelo Parler-TTS cuantizado a 4 bits en lenguas de bajos recursos, comparando con la implementación completa en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, WER, MCD) en la información disponible. El autor proporciona las siguientes mediciones:

| Métrica | Resultado |
|---|---|
| Diferencia relativa en puntuaciones (4 bits vs. PyTorch) | 1,7 % |
| Diferencia relativa en audio del codec (4 bits vs. PyTorch) | 0,7 % |
| Diferencia relativa en puntuaciones (16 bits vs. PyTorch) | 0,006 % |
| Diferencia relativa en audio del codec (16 bits vs. PyTorch) | 0,011 % |

Prueba de inteligibilidad con el reconocedor IndicConformer (portátil, voz 0, una o dos frases por lengua):

| Lengua | Escritura | Resultado de la transcripción |
|---|---|---|
| Konkani | Devanagari | palabra por palabra |
| Santali | Ol Chiki | una palabra con ortografía distinta |
| Sindhi | Devanagari | una palabra distinta en una frase, dos en la otra |
| Urdu | Alfabeto árabe | una o dos palabras distintas |
| Cachemir | Alfabeto árabe | dos a cuatro palabras distintas |

Rendimiento en dispositivo (paquete de 4 bits, 4 hilos, MediaTek Dimensity 1200): 4,0 s de audio generados en 9,5 s y 3,4 s en 8,3 s, es decir, entre 2,4 y 2,5 veces más lento que tiempo real.

## Requisitos de hardware

- **VRAM/RAM estimada**: el paquete de 4 bits ocupa 462 MB en disco; en memoria, el runtime XRT carga el decodificador y el codec, por lo que se estima un consumo de RAM del orden de 500 MB a 1 GB (no confirmado por el autor).
- **GPU recomendadas**: no aplica; el modelo está diseñado para ejecución en CPU en dispositivos móviles. En escritorio puede ejecutarse en CPU sin GPU dedicada.
- **Consumer GPU**: no requiere GPU. Funciona en CPU de teléfonos de gama media (probado en Dimensity 1200).
- **Opciones de despliegue**: exclusivamente el runtime XRT mediante el comando `xrt indic-parler-tts-q4.xrt speak ...`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato .xrt es propietario y el modelo es TTS, no un LLM.
- **Latencia y throughput**: aproximadamente 2,4-2,5× tiempo real en Dimensity 1200 con 4 hilos. El autor indica que es varias veces más lento que las voces pequeñas de un solo idioma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas índicos | Licencia | Formato |
|---|---|---|---|---|---|
| Indic-Parler-TTS-xrt | no disponible | no disponible | 5 (ur, kok, ks, sd, sat) | Apache-2.0 | .xrt (on-device) |
| ai4bharat/indic-parler-tts | no disponible | no disponible | 21 | Apache-2.0 | safetensors (PyTorch) |
| Parler-TTS (original, HuggingFace) | ~0,9B (variante mini) | no disponible | inglés principalmente | Apache-2.0 | safetensors |
| Voces TTS comerciales (Google, Azure) | no disponible | no disponible | amplio | propietaria | API cloud |

La comparación con voces comerciales no es directa: este paquete prioriza funcionamiento offline y lenguas sin cobertura comercial. Frente al modelo base de AI4Bharat, pierde flexibilidad (solo dos voces fijas, sin control por descripción) pero gana portabilidad y elimina la dependencia del codificador de descripciones.

## Limitaciones y advertencias

- **Sindhi en alfabeto árabe no se pronuncia correctamente**: el modelo fue entrenado con sindhi en devanagari; usar la escritura árabe produce errores de pronunciación.
- **Cachemir es una lengua no oficial en el modelo base**: el propio autor de Indic Parler-TTS la clasifica como no oficial, y las pruebas de inteligibilidad muestran entre dos y cuatro palabras erróneas por frase.
- **Solo dos voces fijas**: no es posible controlar el estilo, la velocidad o el tono mediante descripciones en tiempo de inferencia, a diferencia del modelo base.
- **Latencia elevada**: entre 2,4 y 2,5 veces más lento que tiempo real en un Dimensity 1200; no apto para conversación en tiempo real sin optimizaciones adicionales.
- **Cuantización agresiva**: el paquete de 4 bits introduce un 1,7 % de diferencia en puntuaciones frente a PyTorch; las versiones de 8, 6, 5 y 3 bits aún no están disponibles.
- **Cobertura limitada**: solo se probaron cinco lenguas con estos paquetes, aunque el modelo base soporta 21; el resto no está validado en formato XRT.
- **Riesgo de alucinación**: no se han publicado evaluaciones sistemáticas de errores de pronunciación o entonación más allá de las pruebas puntuales con IndicConformer.
- **Licencia Apache-2.0**: permite uso comercial, pero el formato .xrt y el runtime XRT son específicos de XformAI; la portabilidad a otros entornos no está garantizada.
- **Sin datos de sesgos**: no se dispone de información sobre sesgos de género, dialectales o de calidad entre las dos voces incluidas.

## Enlaces

- [Hugging Face: XformAI-india/Indic-Parler-TTS-xrt](https://huggingface.co/XformAI-india/Indic-Parler-TTS-xrt)
- [Modelo base: ai4bharat/indic-parler-tts](https://huggingface.co/ai4bharat/indic-parler-tts)
- [Parler-TTS (repositorio original de HuggingFace)](https://github.com/huggingface/parler-tts)
- [AI4Bharat](https://ai4bharat.org/)
