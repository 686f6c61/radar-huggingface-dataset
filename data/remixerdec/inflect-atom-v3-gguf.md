# remixerdec/Inflect-Atom-v3-GGUF

## Resumen

Inflect-Atom-v3-GGUF es la version cuantizada en GGUF del modelo de sintesis de voz Inflect-Atom-v3, publicado originalmente por Owen Song bajo licencia Apache-2.0 y convertido por el usuario remixerdec para el runtime C++/GGML NanoVoice.cpp. El nucleo de sintesis tiene tan solo 157.190 parametros y no emplea un vocoder neuronal: la red predice tono y envolventes armonicas y de ruido, y una etapa determinista de procesamiento digital de senal (DSP) genera audio a 24 kHz.

Su relevancia radica en que permite sintesis de voz multihablante (seis voces en ingles) completamente en local, sin Python, PyTorch, spaCy ni eSpeak en inferencia, con pesos que ocupan entre 0,09 MB (Q2_K) y 0,64 MB (F32), lo que lo hace apto para microcontroladores como el ESP32-S3 en modo de streaming en tiempo real. Es una opcion orientada a IA en el borde (edge AI) y dispositivos embebidos, no a calidad de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena (predictor de tono y envolventes) con etapa DSP determinista de sintesis de forma de onda; sin vocoder neuronal |
| Parametros totales | 157.202 (157.190 segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | F32 (sin perdida), Q4_0 calibrado (ruta de duracion en F16), Q2_K calibrado (encoder, decoder, predictor de tono y cabezas en Q2_K; resto de la ruta de duracion en Q4_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime GGML / NanoVoice.cpp), con ficheros f32, q4_0 y q2_k; lexico adicional en formato `lexicon.nvl` (1,99 MB) |

## Arquitectura y entrenamiento

La arquitectura separa dos fases. La primera es una red neuronal de 157.190 parametros (embeddings de fonema y de hablante, un encoder, una GRU, un predictor de duracion, un decoder, un predictor de tono y cabezas de salida) que predice la duracion de cada fonema, la frecuencia fundamental (F0) y las envolventes armonica y de ruido. La segunda es una etapa DSP determinista que renderiza las muestras de audio a 24 kHz a partir de esas predicciones. No hay vocoder neural entrenado, lo que reduce drasticamente los requisitos de computo y memoria.

Los ficheros GGUF se derivan del modelo PyTorch original mediante `quantize_atom.py`. El F32 conserva los tensores originales byte a byte (misma salida que PyTorch con los mismos tokens de fonema y ruido). Las cuantizaciones estan calibradas: codigos y escalas se eligen para minimizar el error de salida de cada capa sobre entradas grabadas, y el runtime las expande a F32 al cargar. En Q4_0 la ruta de duracion se mantiene en F16 porque las duraciones se redondean a frames enteros; en Q2_K el 61 % de los pesos (convolucion del encoder, decoder, predictor de tono y cabezas de salida) se almacena en Q2_K y el resto de la ruta de duracion en Q4_0. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni fases de RLHF o DPO del modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles con seis voces: `cassidy`, `mark`, `hope`, `james` y dos voces mas listadas en la model card.
- Generacion de audio a 24 kHz mediante etapa DSP determinista (sin vocoder neuronal).
- Soporte multihablante: seleccion de voz mediante embedding de hablante.
- Funcionamiento en streaming en tiempo real optimizado para ESP32-S3.
- Inferencia en CPU sin dependencias Python, PyTorch, spaCy ni eSpeak; usa un lexico de pronunciacion (`lexicon.nvl`) leido bajo demanda.
- Ejecucion en microcontroladores y dispositivos con huella de memoria minima (0,09–0,64 MB de pesos).
- No soporta tool calling, razonamiento de multiples pasos, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz embebidos en el ESP32-S3: el modelo puede generar avisos y respuestas habladas en ingles en tiempo real con pesos de hasta 0,09 MB en Q2_K, sin depender de la nube.
- Interfaces de voz para dispositivos IoT: integracion de retroalimentacion auditiva en microcontroladores con restricciones severas de memoria y sin sistema operativo completo.
- Sintesis de voz offline en aplicaciones de escritorio: el runtime C++/GGML permite incrustar TTS en aplicaciones nativas ligeras que no pueden incluir Python ni PyTorch.
- Sistemas de accesibilidad en hardware dedicado: lectores de pantalla o avisos hablados para dispositivos fisicos que requieren funcionamiento autonomo y sin conectividad.
- Prototipado de juguetes y dispositivos interactivos: seis voces distintas permiten asignar personalidades sonoras diferentes a un mismo dispositivo con un presupuesto de memoria minimo.
- Generacion de audio en pipelines de embebido con CI/CD: al ser un fichero GGUF pequeno y determinista, se puede validar bit a bit frente a los tensores PyTorch originales en pruebas automatizadas.
- Investigacion en sintesis ligera: como referencia reproducible para comparar arquitecturas neuronales pequenas combinadas con DSP frente a vocoders neuronales.

## Benchmarks y rendimiento

Datos de calidad del repo GGUF frente a las muestras del modelo original (sobre las seis voces de ejemplo):

| Fichero | Contenido | Tamano | Duraciones cambiadas | MCD | Mel80 L1 | F0 RMSE | F0 Corr |
|---|---|---:|---:|---:|---:|---:|---:|
| `f32` | F32 sin perdida, seis voces | 0,64 MB | — | 0,82 dB | 0,402 | 5,28 Hz | 0,971 |
| `q4_0` | Q4_0 calibrado, ruta de duracion en F16 | 0,24 MB | 0 % | 0,93 dB | 0,461 | 8,58 Hz | 0,917 |
| `q2_k` | Q2_K calibrado, resto de duracion en Q4_0 | 0,09 MB | 26 % | 1,67 dB | 0,802 | 10,74 Hz | 0,909 |

Las duraciones se midieron frente a F32 sobre 11.280 fonemas (50 frases por voz); no cuenta como cambio un fonema situado dentro del redondeo de un limite de frame. MCD, Mel80 L1 y F0 se miden frente a las muestras originales del modelo, por lo que incluyen diferencias de frontend y ruido.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 0,09 MB (Q2_K) y 0,64 MB (F32) de pesos, expandidos a F32 en carga; el consumo total depende del runtime y del buffer de audio, del orden de kilobytes a megas.
- GPU recomendadas: no es necesario GPU; el modelo esta pensado para CPU y microcontroladores (ESP32-S3).
- Cabe en hardware consumer y en microcontroladores: es un modelo de edge AI, sin requisitos de GPU.
- Opciones de despliegue: runtime NanoVoice.cpp (C++/GGML); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: optimizado para streaming en tiempo real en ESP32-S3; no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (misma categoria: TTS de menos de 1 MB para microcontroladores).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inflect-Atom-v3-GGUF (Q4_0) | 157.190 | No aplica | MCD 0,93 dB sobre el original; F0 Corr 0,917 | Apache-2.0 | HF / GitHub NanoVoice.cpp |
| Alternativas TTS edge/microcontrolador | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La calidad es la propia de una sintesis DSP de 157.190 parametros: los valores de MCD (0,82–1,67 dB) y F0 RMSE (5,28–10,74 Hz) indican fidelidad limitada frente a TTS neuronal de mayor tamano.
- En Q2_K el 26 % de las duraciones de fonema cambian frente a F32 y el MCD empeora de 0,82 a 1,67 dB; Q4_0 mantiene el 0 % de duraciones cambiadas y es preferible en aplicaciones sensibles a la prosodia.
- Los resultados frente al original incluyen diferencias de frontend de texto a fonemas y de ruido, no solo de cuantizacion.
- Modelo de sintesis de voz, no de lenguaje: no ofrece razonamiento, tool calling ni generacion de texto.
- Riesgo de alucinacion no aplicable a este tipo de modelo, pero si de errores de pronunciacion derivados del lexico (`lexicon.nvl`) y de la conversion de texto a fonemas.
- Licencia Apache-2.0 del modelo original: permite uso comercial, pero conviene conservar los avisos de atribucion del autor original (Owen Song) y de la conversion (remixerdec).
- En produccion, validar la salida frente a la version F32 si la prosodia es critica, por la sensibilidad de la ruta de duracion a la cuantizacion.

## Enlaces

- Repo GGUF: https://huggingface.co/remixerdec/Inflect-Atom-v3-GGUF
- Modelo base: https://huggingface.co/owensong/Inflect-Atom-v3
- Inflect-Mini-v3 (modelo hermano): https://huggingface.co/owensong/Inflect-Mini-v3
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Script de cuantizacion: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/quantize_atom.py
- Autor original (Owen Song): https://huggingface.co/owensong
- Comunidad/novedades: https://t.me/genaimon
