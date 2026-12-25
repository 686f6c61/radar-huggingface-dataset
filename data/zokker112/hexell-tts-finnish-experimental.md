# Zokker112/hexell-tts-finnish-experimental

## Resumen

Hexell-TTS Finnish (experimental) es un modelo de sintesis de voz (text-to-speech) para finlandes construido por el autor independiente Zokker112 sobre la arquitectura Matcha-TTS. Se distribuye con licencia MIT y dos voces predefinidas: Aino (femenina, por defecto) y Urho (masculina). El modelo es una version 0.1 de caracter experimental, con un modelo acustico de 20,8 millones de parametros entrenado durante 200 000 pasos sobre entrada de caracteres (40 simbolos).

El modelo resuelve la generacion de voz finlandesa en local, sin depender de servicios en la nube, y anade al modelo acustico original un modelo de duracion propio, un vocoder HiFi-GAN y una etapa opcional de limpieza con Resemble Enhance. Es relevante para desarrolladores que necesitan TTS finlandes autoalojado con licencia permisiva, aunque su calidad es irregular y esta documentada como tal por el autor.

El repositorio ocupa 0,2 GB y no incluye los pesos de Resemble Enhance (713 MB), que se descargan en el primer uso si se activa la limpieza. El modelo no es una nueva arquitectura de TTS, sino una adaptacion y entrenamiento de Matcha-TTS para finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching) con modelo de duracion adicional y vocoder HiFi-GAN |
| Parametros totales | 20,8 M (modelo acustico); total del pipeline no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres; el autor recomienda frases de menos de 15 segundos de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio con `inference.py`, `requirements.txt` y pesos descargables; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El pipeline se compone de un modelo acustico Matcha-TTS de 20,8 M de parametros entrenado 200 000 pasos con entrada a nivel de caracter (40 simbolos), un modelo de duracion anadido especificamente para este experimento (flow), un vocoder HiFi-GAN y una etapa opcional de limpieza mediante Resemble Enhance. Matcha-TTS es una arquitectura de flow matching para sintesis acustica, no un transformer autorregresivo convencional ni un modelo híbrido SSM.

No se han publicado datos sobre el numero de tokens de audio o texto empleados en el entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El autor indica que las grabaciones de entrenamiento no son de calidad de estudio y que el modelo ha aprendido parte de ese ruido. El proceso de limpieza con Resemble Enhance reduce la mayor parte del ruido, aunque no toda. La salida con limpieza es de 44 100 Hz; sin limpieza, de 22 050 Hz y mas rapida.

## Capacidades

- Sintesis de voz en finlandes con dos voces: Aino (femenina, por defecto) y Urho (masculina).
- Generacion de audio a partir de texto en finlandes estandar y coloquial (hay muestras de ambos registros).
- Lectura de numeros, fechas y precios (muestra especifica de este caso), aunque los numeros flexionados se leen en forma base.
- Control de velocidad mediante el parametro `speed` (valores mayores que 1 ralentizan).
- Control de variacion ritmica mediante `variation` (0-1, por defecto 0,8), temperatura (`temperature`, por defecto 0,45) y pasos del decoder ODE (`steps`, por defecto 10).
- Limpieza de audio opcional con Resemble Enhance (`enhance`, por defecto activado).
- Lectura de ficheros de texto completos mediante `--file` para generar audio largo.
- No dispone de risa ni sonidos no verbales, ni de control de emocion.
- No tiene capacidades de tool calling, agentes ni razonamiento; es un modelo puramente de texto a voz.

## Casos de uso

- Narracion de contenido editorial en finlandes: el modelo soporta textos narrativos (hay muestras de narracion con ambas voces) y permite generar audios de articulos o cuentos con un script local; conviene dividir el texto en frases de menos de 15 segundos para evitar degradacion.
- Lectura de avisos y locuciones institucionales: la muestra de numeros, fechas y precios indica que puede leer comunicados con importes y fechas, aunque los numeros flexionados salen en forma base y habria que probar el resultado.
- Prototipado de interfaces de voz en finlandes: con licencia MIT y ejecucion local, es adecuado para pruebas de concepto de asistentes o IVR en fase de desarrollo, sin coste de API.
- Generacion de audiolibros de bajo coste: el script `inference.py --file text.txt` permite procesar textos largos y la voz Urho esta orientada a narracion; la calidad irregular obliga a revisar cada capitulo.
- Doblaje o locucion de apoyo para contenido en finlandes coloquial: el modelo dispone de ejemplos coloquiales con Aino, util para videos informales o redes sociales.
- Investigacion y experimentacion con Matcha-TTS en finlandes: al ser un experimento abierto con licencia MIT, sirve como base para fine-tuning o para comparar con otros sistemas TTS finlandeses.
- Generacion rapida de muestras de audio sin postprocesado: con `--no-enhance` se obtiene audio a 22 050 Hz con velocidad 17x en RTX 4070 Super, adecuado para iterar rapido sobre guiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo publica mediciones de velocidad para unos 7 segundos de audio (1x = tiempo real):

| Plataforma | Con limpieza | Sin limpieza |
|---|---|---|
| RTX 4070 Super | 5x (unos 3,3 GB de VRAM) | 17x |
| CPU de sobremesa | 0,2x (no practico) | 3x |

## Requisitos de hardware

- VRAM estimada: unos 3,3 GB en GPU con la etapa de limpieza activada (medido en RTX 4070 Super); sin limpieza el consumo no se indica, pero al ser un modelo de 20,8 M de parametros deberia ser inferior.
- GPU recomendadas: el autor recomienda GPU en general; se ha medido en RTX 4070 Super. No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: cabe en GPU de consumo como la RTX 4070 Super; no hay datos especificos para RTX 4090 u otras.
- CPU: es posible sin limpieza (3x tiempo real en CPU de sobremesa), pero con limpieza cae a 0,2x y no resulta practico.
- Opciones de despliegue: script propio `inference.py` con PyTorch y torchaudio (instalacion CUDA 12.8 o build de CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5x tiempo real con limpieza y 17x sin limpieza en RTX 4070 Super; sin limpieza la salida es de 22 050 Hz en lugar de 44 100 Hz.
- Espacio en disco: repositorio de 0,2 GB mas 713 MB adicionales de pesos de Resemble Enhance si se activa la limpieza.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para confrontar este modelo con alternativas. Como referencia estructural, el propio autor indica que se basa en Matcha-TTS, por lo que la comparacion tecnica principal seria con el modelo original de Matcha-TTS y con otros sistemas TTS finlandeses de codigo abierto, pero no hay datos disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexell-TTS Finnish experimental | 20,8 M (modelo acustico) | no disponible | sin benchmarks; 5x/17x tiempo real en RTX 4070 Super | MIT | Hugging Face (Zokker112) |
| Matcha-TTS | no disponible | no disponible | no disponible | no disponible | GitHub de referencia |
| Otros TTS finlandeses | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad irregular: la misma frase puede sonar bien en una ejecucion y peor en la siguiente; el autor recomienda repetir o reformular.
- Sonidos poco claros: algunas consonantes simples se atenuan o se emborronan.
- Frases largas: las frases de mas de unos 15 segundos de audio empeoran; hay que partirlas con puntuacion.
- Numeros flexionados: se leen en forma base (por ejemplo, "3. kerroksen" se lee "kolmas" en lugar de "kolmannen").
- Nombres extranjeros y abreviaturas: se pronuncian mayoritariamente a la manera finlandesa.
- Ruido residual: las grabaciones de entrenamiento no son de estudio y el modelo aprendio parte de ese ruido; la limpieza elimina la mayoria pero no todo.
- Sin risa, sonidos no verbales ni control emocional.
- Solo finlandes: no soporta otros idiomas.
- Estado experimental (version 0.1): no apto para produccion sin revision humana del audio.
- Licencia MIT: permite uso comercial, pero al ser un experimento no hay garantias de calidad ni soporte.
- La etapa de limpieza descarga 713 MB de pesos de Resemble Enhance en el primer uso; sin conexion o sin este paso la calidad baja y la frecuencia de muestreo se reduce a 22 050 Hz.
- En CPU con limpieza activada el rendimiento es de 0,2x tiempo real, no practico para uso interactivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zokker112/hexell-tts-finnish-experimental
- Matcha-TTS (arquitectura base): https://github.com/shivammehta25/Matcha-TTS
- Resemble Enhance (etapa de limpieza): https://huggingface.co/ResembleAI/resemble-enhance
- Muestras de audio: https://huggingface.co/Zokker112/hexell-tts-finnish-experimental/resolve/main/samples/aino_standard.mp3 (y el resto de ficheros de la carpeta `samples/` del repositorio)
