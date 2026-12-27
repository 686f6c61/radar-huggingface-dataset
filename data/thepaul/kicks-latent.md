# thepaul/kicks-latent

## Resumen

kicks-latent es un paquete de pesos publicado por el autor thepaul (repositorio klaibercore/kicks) que contiene tres diffusion transformers pequenos para generar sonidos de bateria (bombo, caja y charles) a partir de cinco controles deslizantes, junto con el decoder que comparten. Los archivos estan exportados en el formato que consume la demo WebGPU del proyecto, de modo que la inferencia puede ejecutarse en el navegador.

El sistema no sintetiza audio de forma directa: un encoder congelado de DAC convierte cada golpe de entrenamiento en 128 frames de 72 numeros y un transformer aprende por flow matching a escribir esos frames desde ruido. Diez pasos de Heun con guia 1.5 producen un golpe y un decoder ajustado en bateria lo convierte en 65.536 muestras mono a 44.1 kHz (1,5 segundos).

Su relevancia es acotada pero concreta: es un ejemplo reproducible de generacion de audio latente de baja latencia (tres redes de 33,3 millones de parametros cada una, 37 MB por modelo) con pesos cuantizados a 8 bits y una implementacion WebGPU que reproduce exactamente las salidas de PyTorch. El autor advierte explicitamente de que **nadie ha evaluado estos sonidos en una prueba de escucha ciega**.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con entrenamiento por flow matching (tres redes: kick, snare, hihat) mas decoder compartido derivado de DAC |
| Parametros totales | 33,3 millones por transformer (3 transformers) + 54,2 millones del decoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto); cada golpe son 128 frames de 72 numeros |
| Tipos de cuantizacion | Pesos en 8 bits con una escala por salida; biases, escalas y capas pequenas de lectura de sliders en float32 |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | MIT (decoder derivado del de DAC, tambien MIT) |
| Formato de pesos | `.bin` propio del proyecto (`kick.bin`, `snare.bin`, `hihat.bin`, `decoder.bin`, ~37 MB cada transformer y 54 MB el decoder) mas `manifest.json` con forma, tipo, posicion y checksum de cada tensor |

El tamano total del repositorio es de 0,2 GB. El pipeline de la ficha de Hugging Face no esta declarado.

## Arquitectura y entrenamiento

Cada uno de los tres modelos (bombo, caja y charles) es un transformer de 12 capas y anchura 384 que opera sobre 128 frames de 72 numeros. El encoder utilizado para construir el espacio latente es el de DAC (Descript Audio Codec), congelado durante el entrenamiento. El transformer se entrena con flow matching para transformar ruido en frames latentes condicionados por cinco sliders; la generacion usa diez pasos del integrador de Heun con guia 1.5. El decoder, de 54,2 millones de parametros, parte de los pesos de DAC y se ajusta sobre bateria para reconstruir 65.536 muestras mono a 44.1 kHz. Los valores de los sliders se introducen como su posicion dentro de la distribucion de los sonidos de entrenamiento, de modo que 0,5 corresponde siempre a la mediana.

Los datos de entrenamiento son 23.927 one-shots de la coleccion personal del autor (bombos, cajas y charles). El registro de la coleccion no documenta la fuente ni la licencia de cada muestra y las muestras no se publican; tampoco se detectaron duplicados cercanos ni golpes procedentes del mismo pack. El autor indica que el resultado mediano queda mas lejos de su golpe de entrenamiento mas cercano de lo que estan los golpes reales no vistos, por lo que los modelos no se limitan a repetir la coleccion.

## Capacidades

- Generacion de audio de bateria: produce un golpe de bombo, caja o charles de 1,5 segundos, mono, a 44,1 kHz, a partir de cinco sliders.
- Control continuo por sliders: la correlacion de rango entre el valor pedido y el medido es de 0,87 (kick), 0,92 (snare) y 0,91 (hihat).
- Difusion guiada: 10 pasos de Heun con guia 1,5 por golpe.
- Reproducibilidad por semilla: con la misma semilla, el motor WebGPU genera el mismo golpe que PyTorch; en media precision, la diferencia para un bombo de prueba queda 69 dB por debajo del sonido.
- Ejecucion en navegador via WebGPU con los archivos `.bin` y `manifest.json`.
- Exportacion desde checkpoints de PyTorch mediante `scripts/export_web.py`.
- No soporta texto, vision, tool calling, agentes ni conversacion multilingue: no es un LLM.

## Casos de uso

- Diseno rapido de kits en produccion musical: generacion de uno-shots de bombo, caja y charles ajustando cinco sliders en tiempo real dentro del navegador, sin depender de librerias de samples con licencias opacas.
- Prototipado en aplicaciones web de musica: la demo WebGPU demuestra que los tres transformers y el decoder caben en un navegador, lo que permite ofrecer sintesis neuronal de bateria sin backend.
- Ideacion de percusion para beatmakers: obtener variantes de un golpe modificando los sliders y eligiendo semilla, util para explorar timbres antes de grabar o mezclar.
- Investigacion en generacion de audio latente: el par encoder DAC congelado + transformer con flow matching y cuantizacion a 8 bits con una escala por salida sirve como referencia reproducible con codigo de entrenamiento publicado.
- Educacion y demos tecnicas: la coincidencia bit a bit (salvo redondeo, 69 dB por debajo) entre la implementacion WebGPU y PyTorch lo convierte en un caso practico para ensenar portabilidad de modelos cuantizados.
- Pruebas de cuantizacion: el proyecto compara las metricas con los pesos originales y con los archivos de 8 bits (por ejemplo, 98,2 frente a 98,2 de similitud en kick y 97,6 frente a 97,4 en snare), lo que permite estudiar el impacto de la cuantizacion en modelos de difusion.

## Benchmarks y rendimiento

Las medidas publicadas por el autor corresponden a 64 ajustes de sliders por tambor, tomados de golpes que ningun modelo vio ni se usaron para seleccionar:

| Tambor | Similitud, pesos originales | Similitud, estos archivos | Golpes reales no vistos | Sliders seguidos, originales | Sliders seguidos, estos archivos |
|---|---|---|---|---|---|
| Kick | 98,2 | 98,2 | 95,9 | 0,87 | 0,87 |
| Snare | 97,6 | 97,4 | 97,6 | 0,92 | 0,92 |
| Hi-hat | 96,0 | 96,0 | 96,3 | 0,91 | 0,91 |

La metrica de similitud es una puntuacion del proyecto de 0 a 100 contra 1.500 golpes de entrenamiento que comprueba si cada medida cae en el rango habitual; no indica si un golpe suena bien. No hay resultados de benchmarks estandar (MMLU, HumanEval, etc.) aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: un transformer pesa 37 MB y el decoder 54 MB; el conjunto completo ocupa aproximadamente 165 MB de pesos, por lo que en una GPU cabe sin dificultad. No se publican cifras de VRAM pico durante la inferencia.
- GPU recomendadas: cualquier GPU con soporte de WebGPU sirve para la demo en navegador; en servidor no se indica un modelo recomendado.
- Compatibilidad con GPU de consumo: si, con margen amplio, gracias al tamano (0,2 GB de repositorio) y a la cuantizacion de 8 bits.
- Opciones de despliegue: demo WebGPU del proyecto y ejecucion en PyTorch a partir de los checkpoints (el exportador `scripts/export_web.py` documenta el formato). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste es de 10 pasos de Heun por golpe, mas la pasada del decoder.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kicks-latent (este) | Diffusion transformer + flow matching, decoder DAC ajustado | 33,3 M por transformer, 54,2 M decoder | Bombo, caja y charles de 1,5 s mono a 44,1 kHz | MIT | Pesos en Hugging Face y demo WebGPU |
| DAC (Descript Audio Codec) | Codec neuronal con encoder y decoder | No disponible en la informacion proporcionada | Compresion y reconstruccion de audio generico | MIT | Codigo publico en GitHub |
| Generadores de audio por difusion de dominio general | No disponible | No disponible | Audio general | No disponible | No disponible |

El autor no publica comparativas frente a otros modelos de generacion de percusion; solo reporta las metricas internas frente a los pesos originales y frente a golpes reales.

## Limitaciones y advertencias

- Ningun sonido ha sido evaluado en prueba de escucha ciega: la similitud de 0-100 mide la posicion de las stats dentro del rango habitual, no la calidad perceptiva.
- Combinaciones de sliders poco frecuentes en bateria real hacen que los modelos se desvien mas.
- Cada salida es un unico golpe de 1,5 s, mono, sin polifonia ni secuenciacion.
- Los bombos generados se parecen entre si algo mas de lo que se parecen los bombos reales.
- La procedencia y licencia de las 23.927 muestras de entrenamiento no esta documentada, lo que supone un riesgo juridico para uso comercial aunque los pesos se publiquen bajo MIT.
- El formato `.bin` es propio y cuantizado a 8 bits; no es compatible directamente con toolchains estandar como GGUF.
- Al ser un modelo de audio, no admite texto, idiomas, tool calling ni razonamiento multietapa.
- Sesgos conocidos: no informados; el desequilibrio del dataset personal del autor puede reflejarse en el espacio latente.
- Riesgo de alucinacion: no aplica en su sentido habitual; el riesgo equivalente es generar golpes con medidas dentro de rango pero timbre anomalo.

## Enlaces

- Hugging Face: https://huggingface.co/thepaul/kicks-latent
- Repositorio de codigo, entrenamiento y registro completo: https://github.com/klaibercore/kicks
- Demo WebGPU: https://klaibercore.github.io/portfolio/projects/kicks/#neural
- DAC (encoder congelado y base del decoder): https://github.com/descriptinc/descript-audio-codec
