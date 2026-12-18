# XformAI-india/Indic-Parler-TTS-xrt

## Resumen

Indic-Parler-TTS-xrt es un empaquetado del modelo text-to-speech Indic Parler-TTS de AI4Bharat, adaptado por XformAI-india para el runtime en dispositivo XRT. El paquete integra en un unico fichero el tokenizador de texto, el decodificador de 24 capas, el decodificador del codec DAC a 44,1 kHz y dos voces predefinidas (femenina y masculina), eliminando la necesidad de cargar el codificador de descripciones en tiempo de inferencia.

El modelo aborda la sintesis de voz para cinco idiomas indios de bajos recursos: urdu, konkani, kashmiri, sindhi y santali. Su relevancia radica en que ofrece una alternativa ligera y cuantizada (desde 412 MB en 3 bits hasta 1,16 GB en 16 bits) para ejecucion en telefonos moviles, cubriendo idiomas que carecen de otras voces sinteticas disponibles. La arquitectura subyacente es Parler-TTS, un transformer autorregresivo de 24 capas acoplado a un codec DAC, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parler-TTS (transformer autorregresivo de 24 capas + codec DAC 44,1 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (formato XRT); capa de salida siempre en 16 bits |
| Idiomas soportados | urdu (ur), konkani (kok), kashmiri (ks), sindhi (sd), santali (sat); el modelo base soporta 21 idiomas en total |
| Licencia | Apache-2.0 |
| Formato de pesos | XRT (runtime en dispositivo); tamano del repo 3,7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de ai4bharat/indic-parler-tts empaquetado para el runtime XRT. La arquitectura Parler-TTS combina un transformer autorregresivo de 24 capas que genera tokens de audio a partir de texto y una descripcion de voz, con un codec DAC a 44,1 kHz que convierte esos tokens en forma de onda. En este empaquetado, la descripcion de voz se procesa una sola vez durante la creacion del paquete y su representacion codificada queda almacenada, por lo que el dispositivo no necesita cargar el codificador de descripciones.

Se almacenan dos voces: la voz 0 (`woman`) y la voz 1 (`man`), ambas descritas como hablantes con habla ligeramente expresiva y animada, velocidad y tono moderados, y grabacion de muy alta calidad con voz clara y cercana. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune. La innovacion tecnica principal es la cuantizacion del modelo completo a 3-16 bits manteniendo la capa de salida en 16 bits, ya que redondear esa capa a 4 bits degradaba la salida hasta impedir que la voz terminase las frases.

## Capacidades

- Sintesis de voz (text-to-speech) en cinco idiomas indios: urdu, konkani, kashmiri, sindhi y santali.
- Dos voces predefinidas seleccionables por indice (0 para femenina, 1 para masculina).
- Salida de audio a 44,1 kHz mediante el codec DAC.
- Ejecucion en dispositivo (on-device) en telefonos moviles mediante el runtime XRT.
- Soporte de multiples niveles de cuantizacion para ajustar el equilibrio entre tamano y calidad.
- No dispone de soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento, al tratarse de un modelo especifico de TTS.

## Casos de uso

- Accesibilidad en telefonos moviles para hablantes de konkani, sindhi, santali, urdu y kashmiri: el paquete de 4 bits (462 MB) cabe en un dispositivo movil y permite leer en voz alta notificaciones, mensajes o contenido de pantalla sin conexion.
- Sistemas de navegacion y avisos por voz en vehiculos o aplicaciones de transporte para comunidades que hablan estos idiomas, usando la voz masculina o femenina segun preferencia del usuario.
- Lectura de noticias y articulos en linea en idiomas indios de bajos recursos: el modelo convierte texto en audio a 44,1 kHz con calidad de grabacion cercana, adecuado para aplicaciones de periodismo hablado.
- Asistentes de voz para personas con discapacidad visual en regiones donde estos idiomas son predominantes, aprovechando la ejecucion local sin depender de servicios en la nube.
- Aplicaciones educativas de aprendizaje de idiomas: el modelo puede generar pronunciaciones de referencia en konkani, santali o sindhi para ejercicios de escucha.
- Integracion en sistemas de megafonia o anuncios publicos en estaciones, aeropuertos o edificios publicos donde se requiera sintesis en estos idiomas sin infraestructura de servidor.
- Prototipado de interfaces conversacionales en dispositivos de bajo consumo: el paquete de 8 bits (614 MB) ofrece un equilibrio entre calidad (0,5% de diferencia relativa frente a PyTorch) y huella de memoria.

## Benchmarks y rendimiento

Diferencias relativas frente a una implementacion en PyTorch de la definicion publicada, sobre la misma entrada sintetica:

| Paquete | Diferencia relativa en scores | Diferencia relativa en audio del codec |
|---|---|---|
| 16 bits | 0,006% | 0,011% |
| 8 bits | 0,5% | no disponible |
| 6 bits | 0,6% | no disponible |
| 5 bits | 1,0% | no disponible |
| 4 bits | 1,7% | 0,7% |
| 3 bits | 5,0% | no disponible |

Prueba de intelligibilidad con el reconocedor IndicConformer del mismo idioma (portatil, voz 0, una o dos frases por idioma):

| Idioma | Escritura | Resultado |
|---|---|---|
| Konkani | Devanagari | palabra por palabra correcta |
| Santali | Ol Chiki | una palabra con ortografia distinta |
| Sindhi | Devanagari | una palabra distinta en una frase, dos en la otra |
| Urdu | letras arabes | una o dos palabras distintas |
| Kashmiri | letras arabes | dos a cuatro palabras distintas (los creadores del modelo lo listan como no oficial) |

Rendimiento en dispositivo: paquete de 4 bits, 4 hilos, telefono con Dimensity 1200: 4,0 s de habla generados en 9,5 s y 3,4 s en 8,3 s. Es varias veces mas lento que las voces pequenas de un solo idioma.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun el paquete: 16 bits 1,16 GB; 8 bits 614 MB; 6 bits 563 MB; 5 bits 512 MB; 4 bits 462 MB; 3 bits 412 MB.
- Ejecucion en dispositivo movil verificada en telefono con SoC MediaTek Dimensity 1200, 4 hilos.
- No se especifican GPU de escritorio recomendadas; el runtime XRT esta orientado a dispositivos.
- No cabe en GPU consumer como formato nativo XRT; para PyTorch se requeriria el modelo base ai4bharat/indic-parler-tts, cuyo peso no se detalla en la informacion disponible.
- Opciones de despliegue: runtime XRT (comando `xrt indic-parler-tts-q4.xrt speak "..." --speaker 0 --threads 4 --out out.wav`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,0 s de audio en 9,5 s y 3,4 s en 8,3 s con paquete de 4 bits y 4 hilos en Dimensity 1200 (factor de tiempo real aproximado de 2,4-2,5x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic-Parler-TTS-xrt | no disponible | no disponible | 5 (ur, kok, ks, sd, sat) | Apache-2.0 | Hugging Face (XRT) |
| ai4bharat/indic-parler-tts | no disponible | no disponible | 21 idiomas indios | Apache-2.0 | Hugging Face |
| Voces pequenas de un solo idioma (mencionadas por el autor) | no disponible | no disponible | 1 | no disponible | no disponible |

El modelo base Indic Parler-TTS cubre 21 idiomas indios, mientras que este empaquetado XRT se limita a los cinco idiomas probados con los paquetes. El autor indica que el modelo es varias veces mas lento que las voces pequenas de un solo idioma, pero se justifica para los idiomas que no tienen otra opcion. No se dispone de datos de benchmarks comparativos con otros sistemas TTS.

## Limitaciones y advertencias

- El paquete de 3 bits no produce habla inteligible: sus scores se alejan un 5% de la referencia y las frases de prueba se reconocieron como otras palabras en konkani, sindhi y urdu. Usar 4 bits o mas.
- El sindhi escrito en letras arabes no se pronuncia correctamente; el modelo fue entrenado con sindhi en Devanagari.
- El kashmiri esta listado como idioma no oficial por los creadores del modelo y presenta dos a cuatro palabras distintas por frase en las pruebas.
- Solo se probaron los cinco idiomas indicados con estos paquetes; aunque el modelo base habla 16 idiomas mas, no se verifico su funcionamiento en este empaquetado.
- La velocidad es varias veces inferior a la de voces pequenas de un solo idioma (factor de tiempo real de aproximadamente 2,4x en Dimensity 1200).
- Las pruebas de intelligibilidad son preliminares: una o dos frases por idioma, no constituyen una tasa de error de palabras.
- La capa de salida debe mantenerse en 16 bits; redondearla a 4 bits impide que la voz termine las frases.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en un modelo TTS el riesgo se traduce en pronunciacion incorrecta) ni restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Indic-Parler-TTS-xrt
- Modelo base: https://huggingface.co/ai4bharat/indic-parler-tts
