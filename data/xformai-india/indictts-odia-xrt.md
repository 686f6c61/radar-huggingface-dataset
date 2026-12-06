# XformAI-india/IndicTTS-Odia-xrt

## Resumen

IndicTTS-Odia-xrt es un conjunto de paquetes de pesos cuantizados del modelo de sintesis de voz Indic-TTS en odia desarrollado por AI4Bharat. No se trata de un modelo entrenado desde cero por XformAI-india, sino de una redistribucion empaquetada en formato XRT de los checkpoints originales de AI4Bharat (release v1-checkpoints-release), que combinan una arquitectura FastPitch para la generacion de mel-espectrogramas con un vocoder HiFi-GAN para la sintesis de forma de onda. El modelo soporta dos hablantes y esta orientado exclusivamente al odia, una lengua indoaria hablada principalmente en el estado de Odisha.

La relevancia de este repositorio reside en la cuantizacion: ofrece seis variantes de precision (16, 8, 6, 5, 4 y 3 bits) que reducen el tamano del paquete desde 137,6 MB en 16 bits hasta 41,3 MB en 3 bits, pensadas para inferencia en dispositivos de bajos recursos como portatiles y telefonos moviles con SoC Dimensity 1200. El autor documenta una evaluacion subjetiva mediante reconocimiento automatico del habla sobre cuatro frases en odia, comparando las palabras reconocidas frente al paquete de 16 bits.

El repositorio tiene un tamano total de 0,4 GB, licencia MIT y fue publicado en diciembre de 2026. No incluye pipeline declarado en Hugging Face ni metadatos de idioma en la ficha, aunque por el nombre y la model card el unico idioma soportado es el odia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (generacion de mel-espectrogramas) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (formato XRT) |
| Idiomas soportados | Odia |
| Licencia | MIT |
| Formato de pesos | XRT (paquetes `indictts-odia-f16.xrt`, `-q8`, `-q6`, `-q5`, `-q4`, `-q3`) |
| Hablantes | 2 |
| Tamano de paquete | 137,6 MB (16 bits) a 41,3 MB (3 bits) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Indic-TTS de AI4Bharat: un generador acustico FastPitch que transforma texto en mel-espectrogramas y un vocoder HiFi-GAN que convierte esos espectrogramas en forma de onda de audio. FastPitch es un transformer no autoregresivo con prediccion de duracion y pitch, adecuado para sintesis rapida y paralelizable; HiFi-GAN aporta la reconstruccion de alta fidelidad de la senal. El modelo original fue entrenado por AI4Bharat sobre corpus de voz en odia con dos hablantes, aunque los detalles exactos de datos de entrenamiento (horas de audio, composicion del corpus, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio no esta en el entrenamiento sino en el empaquetado y la cuantizacion. Los paquetes de 6, 5, 4 y 3 bits se generaron el 2026-12-05 a partir de los valores del paquete de 16 bits, no del de 8 bits, segun indica la model card. El autor reporta que la velocidad en telefono movil es aproximadamente 2,1-2,2 veces la velocidad de reproduccion para los paquetes de 8 a 3 bits, frente a 1,3 veces en el paquete de 16 bits, lo que indica margen de inferencia en tiempo real en hardware movil.

## Capacidades

- Sintesis de voz (text-to-speech) en odia a partir de texto de entrada.
- Dos voces o hablantes distintos incluidos en el modelo base.
- Generacion de audio en tiempo real en hardware movil (Dimensity 1200) con los paquetes de 8 bits o inferiores.
- Ejecucion en portatiles convencionales con los paquetes cuantizados de menor tamano.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico.
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al odia; no se documentan otros idiomas.

## Casos de uso

- Lectura de contenido en odia para accesibilidad: convertir articulos, noticias o documentos en audio para personas con discapacidad visual o dificultades de lectura, usando el paquete de 16 bits en servidor para maxima calidad.
- Asistentes de voz embebidos en aplicaciones moviles: integrar el paquete de 8 o 6 bits en una app Android para respuestas habladas en odia sin depender de la nube, gracias a su tamano inferior a 75 MB y su velocidad de inferencia superior a la de reproduccion.
- Interfaces conversacionales para servicios publicos en Odisha: generar avisos, menus telefonicos o respuestas automatizadas en odia con dos voces diferenciadas para turnos de locutor y usuario.
- Sistemas de navegacion y anuncios por voz en vehiculos: sintetizar indicaciones de ruta en odia en tiempo real con latencia baja en hardware empotrado.
- Educacion y aprendizaje de idiomas: producir material auditivo en odia para cursos, ejercicios de pronunciacion o audiolibros, eligiendo la cuantizacion segun la fidelidad requerida.
- Prototipado rapido de productos de voz: usar el paquete de 3 bits (41,3 MB) para pruebas de concepto en entornos con recursos muy limitados, aceptando la perdida de calidad espectral documentada.
- Generacion de audiolibros o podcasts en odia por lotes: desplegar el paquete de 16 bits en servidor con GPU para producir audio de alta fidelidad a mayor escala.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar de TTS (MOS, WER, MCD) sino una evaluacion propia basada en reconocimiento automatico del habla sobre cuatro frases en odia. Se reproduce a continuacion.

| Paquete | Bits | Tamano | Palabras distintas (portatil) | Palabras distintas (telefono) | Diferencia espectral media vs. 16 bits | Velocidad en telefono |
|---|---|---|---|---|---|---|
| `indictts-odia-f16.xrt` | 16 | 137,6 MB | 2 de 23 | 2 de 9 | referencia | 1,3x |
| `indictts-odia-q8.xrt` | 8 | 73,6 MB | 3 de 23 | 2 de 9 | 1-4% | 2,2x |
| `indictts-odia-q6.xrt` | 6 | 65,4 MB | 3 de 23 | 2 de 9 | 3-6% | 2,1x |
| `indictts-odia-q5.xrt` | 5 | 57,4 MB | 3 de 23 | 2 de 9 | 3-8% | 2,2x |
| `indictts-odia-q4.xrt` | 4 | 49,3 MB | 2 de 23 | 2 de 9 | 9-13% | 2,1x |
| `indictts-odia-q3.xrt` | 3 | 41,3 MB | 2 de 23 | 2 de 9 | 27-35% | 2,1x |

El propio autor advierte que el reconocedor comete errores propios, por lo que la fila de 16 bits es el nivel de referencia con el que comparar las demas. La columna espectral muestra que el paquete de 3 bits se aleja notablemente del original (27-35%) y deberia escucharse antes de usarse. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los paquetes (41-138 MB) la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en portatil y en SoC movil Dimensity 1200, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria; tambien en CPU y en movil.
- Opciones de despliegue: el formato XRT es propio del ecosistema de XformAI; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a TTS). El modelo base puede desplegarse con el codigo de AI4Bharat Indic-TTS.
- Latencia y throughput: en telefono movil los paquetes de 8 a 3 bits inferiores a 2,2 veces la velocidad de reproduccion, lo que permite sintesis en tiempo real; el paquete de 16 bits va a 1,3 veces la velocidad de reproduccion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicTTS-Odia-xrt (este) | FastPitch + HiFi-GAN, cuantizado XRT | Odia | 41-138 MB por paquete | MIT | Hugging Face (XformAI-india) |
| Indic-TTS original (AI4Bharat) | FastPitch + HiFi-GAN | Multiples idiomas indios, incluido odia | no disponible | no disponible en la informacion | GitHub AI4Bharat, release v1-checkpoints-release |
| Coqui TTS / XTTS | Transformer + vocoder | Multilingue | cientos de MB a GB | MPL-2.0 / CPML segun version | Hugging Face, GitHub |
| Piper TTS | VITS | Multilingue (incluye algunas lenguas indias) | decenas de MB | MIT | GitHub, Hugging Face |

La comparativa con Coqui y Piper es orientativa por categoria (TTS ligero); no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete de 3 bits presenta una desviacion espectral del 27-35% respecto al de 16 bits; el autor recomienda escucharlo antes de usarlo en produccion.
- La evaluacion se basa en solo cuatro frases en odia y en un reconocedor automatico con errores propios; no constituye una validacion robusta de calidad.
- El modelo solo soporta odia y dos hablantes; no es adecuado para otros idiomas ni para clonacion de voz arbitraria.
- Riesgo de alucinacion acustica: como todo TTS, puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento (nombres propios, terminos tecnicos, numeros).
- Sesgos: no se documentan sesgos de genero, dialecto o prosodia; al provenir de un corpus limitado, la variedad de acentos odia puede ser reducida.
- Licencia MIT para el empaquetado, pero los pesos subyacentes pertenecen al modelo base de AI4Bharat y quedan sujetos a su licencia original, que no se detalla en la informacion disponible; conviene verificar antes de uso comercial.
- El formato XRT es propietario y puede requerir el runtime de XformAI; no hay garantia de compatibilidad con herramientas TTS estandar.
- No hay metadatos de idioma declarados en la ficha de Hugging Face ni pipeline asignado, lo que puede dificultar el descubrimiento y la integracion automatica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/IndicTTS-Odia-xrt
- Repositorio original de AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Release de checkpoints v1 (or.zip): referenciada en la model card dentro del repositorio de GitHub de AI4Bharat
- Perfil del autor: https://huggingface.co/XformAI-india
