# Prahaladha/hima-tts-nano-hi-ONNX

## Resumen
hima-tts-nano-hi-ONNX es la conversion a formato ONNX del modelo de sintesis de voz hima-tts-nano-hi, un TTS en hindi de 62 millones de parametros desarrollado por el autor independiente Prahaladha. El objetivo del proyecto es permitir inferencia de voz rapida en cualquier CPU (Windows, Linux y macOS) sin dependencia de PyTorch, lo que reduce la friccion de despliegue en entornos donde no hay GPU o no se quiere instalar el stack de PyTorch.

El modelo conserva las seis voces integradas del original (Meera, Sneha y Nandini femeninas; Siddharth, Ishaan y Nikhil masculinas), admite clonacion de voz a partir de una grabacion mediante el repo base en PyTorch, y genera audio float32 a 24 kHz. La version int8 ocupa 84 MB frente a los 273 MB de fp32, es aproximadamente 1,4 veces mas rapida en CPU y mantiene una precision de lectura equivalente, segun la evaluacion del autor sobre 1.202 frases.

Es relevante porque demuestra que un TTS pequeno y especializado en hindi puede ejecutarse en tiempo real en hardware modesto, incluso en el navegador mediante onnxruntime-web, algo poco habitual en modelos de voz de calidad aceptable para este idioma. El repo pesa 0,7 GB e incluye los grafos ONNX, el decodificador de audio, el tokenizer y el codigo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con grafo ONNX (modelo base hima-tts-nano-hi); no se detalla la topologia interna en la informacion disponible |
| Parametros totales | 62 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | hindi (hi) e ingles (en) |
| Licencia | other (sin detalle de terminos en la informacion disponible) |
| Formato de pesos | ONNX (grafos base, voices y decoder) y safetensors (prefix y voices) |

## Arquitectura y entrenamiento
El modelo base es un TTS de 62M de parametros especializado en hindi, con seis voces integradas y capacidad de generar voces aleatorias o clonar una voz a partir de un archivo de audio. La conversion a ONNX separa el sistema en varios grafos: `onnx/base/` y `onnx/voices/` contienen el modelo en fp32 e int8, `onnx/decoder.onnx` y `onnx/decoder_int8.onnx` transforman la salida del modelo en audio, y `prefix.safetensors` guarda los pocos pesos que el codigo usa antes de los grafos. El tokenizer es un `tokenizer.model` (formato SentencePiece) y el modulo `text/` normaliza numeros, fechas y cantidades a palabras.

En la cuantizacion int8, los pesos matriciales del modelo de voz se almacenan en 8 bits, salvo unas pocas capas pequenas de entrada y salida de la cabeza de flujo que permanecen en float32; en el decodificador de audio las ponderaciones de atencion son de 8 bits y las convoluciones se mantienen en float32. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Sintesis de voz en hindi con seis voces integradas: Meera, Sneha, Nandini, Siddharth, Ishaan y Nikhil.
- Generacion de una voz aleatoria nueva si no se especifica ninguna, con control mediante semilla (`seed=`) para reproducir la misma toma.
- Clonacion de voz a partir de una grabacion WAV, usando el repo base en PyTorch para exportar el archivo `.safetensors` de la voz.
- Salida de audio float32 a 24 kHz.
- Normalizacion de texto para numeros, fechas y cantidades antes de la sintesis.
- Inferencia en CPU sin PyTorch, en Windows, Linux y macOS, y en navegador mediante onnxruntime-web.
- Soporte de dos precisiones (fp32 e int8) seleccionables en tiempo de carga.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso
- Lectura de articulos y noticias en hindi: el modelo convierte texto en audio a 15,4 veces tiempo real con int8 en un Apple M4 Pro, lo que permite generar un boletin completo en segundos.
- Asistentes de voz para aplicaciones moviles o de escritorio: al no requerir PyTorch y caber en 84 MB en int8, puede empaquetarse dentro de una app de escritorio o un servicio ligero en CPU.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido web o de documentos en hindi con voces masculinas y femeninas seleccionables.
- Audiolibros y contenido educativo: la clonacion de voz permite mantener una voz consistente a lo largo de un curso o narracion, guardando el perfil en un `.safetensors`.
- Demos web interactivas: la ejecucion en navegador con onnxruntime-web (2,3 veces tiempo real en int8 con un hilo WASM) habilita un TTS en cliente sin backend.
- Generacion de avisos y notificaciones automatizadas: la normalizacion de numeros, fechas y cantidades del modulo `text/` facilita leer importes o fechas en hindi de forma natural.
- Prototipado de sistemas de atencion al cliente en hindi: un TTS ligero en CPU permite iterar rapidamente sobre guiones y respuestas sin infraestructura GPU.

## Benchmarks y rendimiento
Rendimiento medido por el autor en CPU Apple M4 Pro sobre 48 frases:

| Metrica | fp32 | int8 |
|---|---|---|
| Velocidad, 4 hilos | 10,3x tiempo real | 15,4x tiempo real |
| Velocidad, 1 hilo | 6,5x tiempo real | 10,8x tiempo real |
| Tamano de archivos por conjunto de voces | 273 MB | 84 MB |
| Navegador (onnxruntime-web, 1 hilo WASM) | 2,9x tiempo real | 2,3x tiempo real |

Precision de lectura sobre 1.202 frases (1.002 con las seis voces, 200 con voces aleatorias), transcritas por dos reconocedores de voz (Sarvam saaras v4 y Hima ASR); menor es mejor:

| Letras erroneas | fp32 | int8 |
|---|---|---|
| Voces integradas, Sarvam saaras v4 | 2,94% | 2,56% |
| Voces integradas, Hima ASR | 3,77% | 3,36% |
| Voces aleatorias, Sarvam saaras v4 | 1,48% | 1,61% |
| Voces aleatorias, Hima ASR | 1,95% | 1,82% |

La diferencia linea a linea entre int8 y fp32 es de -0,20 puntos en Sarvam (intervalo de confianza del 95%: -0,86 a +0,43), lo que el autor interpreta como misma precision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica en el caso de uso principal, ya que el modelo esta pensado para CPU; no se especifica un requisito de VRAM para GPU.
- GPU recomendadas: no disponibles; el autor no documenta despliegue en GPU.
- Consumer GPU: no se documenta compatibilidad ni rendimiento en GPU de consumo.
- CPU: funciona en Windows, Linux y macOS; medido en Apple M4 Pro con 1 y 4 hilos.
- Almacenamiento: 84 MB por conjunto de voces en int8 y 273 MB en fp32, dentro de un repo total de 0,7 GB.
- Opciones de despliegue: onnxruntime en Python mediante el paquete `hima_onnx` incluido, y onnxruntime-web 1.23 en navegador.
- Latencia y throughput: 15,4x tiempo real en int8 con 4 hilos y 10,8x con 1 hilo en M4 Pro; 2,3x tiempo real en navegador con int8 y 2,9x con fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| hima-tts-nano-hi-ONNX | 62M | hi, en | ONNX, CPU y navegador | other | Foco en hindi, seis voces y clonacion |
| hima-tts-nano-hi (base) | 62M | hi, en | PyTorch / safetensors | other | Requiere PyTorch; permite exportar voces |
| Alternativas TTS multilingues de gran tamano | no disponible | varios | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos TTS concretos en parametros, contexto o benchmarks; los datos de esta ficha se limitan a lo publicado por el autor.

## Limitaciones y advertencias
- La licencia es "other" y no se detallan sus terminos en la informacion disponible; es imprescindible revisarla antes de un uso comercial.
- El modelo esta orientado al hindi; el soporte de ingles aparece en los metadatos pero no se documenta su calidad.
- No se especifican sesgos conocidos, pero al ser un TTS entrenado con datos no descritos, la representacion de acentos, generos y registros puede estar limitada.
- Riesgo de alucinacion o mala pronunciacion en palabras fuera del vocabulario o en texto mixto hindi-ingles; el autor evalua letras erroneas entre el 1,48% y el 3,77% segun voz y reconocedor.
- La clonacion de voz requiere el repo base en PyTorch y plantea riesgos de uso indebido (suplantacion); no se documentan salvaguardas.
- En navegador, int8 es mas lento que fp32 con WASM, por lo que la eleccion de precision debe ajustarse al entorno.
- No se documentan limites de longitud de texto de entrada ni comportamiento con entradas muy largas.
- No hay datos publicados sobre robustez ante ruido, dominio o idiomas distintos del hindi.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Prahaladha/hima-tts-nano-hi-ONNX
- Modelo base: https://huggingface.co/Prahaladha/hima-tts-nano-hi
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
