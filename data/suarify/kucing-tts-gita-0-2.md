# Suarify/kucing-tts-gita-0.2

## Resumen

Gita 0.2 es un modelo compacto de síntesis de voz (text-to-speech) para malayo, desarrollado por Suarify dentro del proyecto Kucing TTS. El modelo toma como referencia de timbre la voz Eleanor de Kitten TTS 2 y la clona al malayo mediante conversión de voz con Chatterbox; el decodificador es una cabeza source-filter Paradee entrenada sobre esos objetivos de voz, mientras que el front-end de texto es el G2P propio del proyecto. Su relevancia reside en su tamano extremadamente reducido (3,65 millones de parametros, unos 8,06 MB en formato ONNX cuantizado a int8) y en su velocidad de inferencia, que lo hacen apto para despliegue en CPU, navegador y dispositivos con recursos muy limitados.

No es un modelo de lenguaje generativo ni un transformer conversacional: es un sistema TTS completo y autocontenido, con licencia Apache 2.0 y soporte exclusivo del idioma malayo. La version 0.2 mantiene los pesos de 0.1 pero introduce un grafo compatible con WebGPU (sin operaciones float64 y con limites de slice int64 acotados), lo que habilita su ejecucion en el navegador mediante WASM y WebGPU.

El modelo se distribuye como paquete independiente: no incluye pesos, codigo ni vectores de voz de Kitten TTS, y el autor declara explicitamente que no esta afiliado ni respaldado por los autores de Kitten TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee (cabeza de sintesis) con front-end G2P para malayo; no es un transformer de lenguaje |
| Parametros totales | 3,65 M (aproximadamente 4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no gestiona contexto conversacional) |
| Tipos de cuantizacion | int8 en pesos, constantes en fp16, bases DFT generadas; artefacto `onnx/model_quantized.onnx` de 8,06 MB |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (modelo cuantizado); paquete completo de aproximadamente 8,7 MB con G2P, configuracion y codigo de inferencia |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del repositorio | 0,0 GB (aproximadamente 8,7 MB segun la model card) |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, un front-end de texto a fonemas (G2P) especifico para malayo, desarrollado dentro del propio proyecto. Por otro, un decodificador basado en una cabeza source-filter Paradee que genera la forma de onda a 24 kHz a partir de la representacion fonetica. La voz objetivo se obtiene clonando el vector de voz Eleanor de Kitten TTS 2 (`voices_en.npz["eleanor"][64]`) al malayo mediante conversion de voz con Chatterbox; el decodificador se entrena sobre el audio profesor resultante, clonado por el propio equipo.

El autor indica que no se redistribuye ningun peso, codigo ni vector de voz de Kitten TTS: lo unico tomado de Kitten es el audio de referencia sintetizado a partir de su vector de voz pico-en Eleanor, bajo licencia Apache 2.0 y con atribucion. El entrenamiento se realizo sobre audio profesor propio generado con Chatterbox, y la evaluacion se hizo sobre 40 frases malayas reservadas que nunca se usaron en entrenamiento. No se especifica el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un TTS de este tipo).

La innovacion tecnica principal de la version 0.2 es la compatibilidad con WebGPU: se eliminan operaciones float64 y se acotan los limites de slice int64, manteniendo los pesos sin cambios respecto a 0.1.

## Capacidades

- Sintesis de voz en malayo a partir de texto, con salida float32 a 24 kHz.
- Clonacion de timbre: reproduce la voz Eleanor de Kitten TTS 2 adaptada al malayo.
- Inferencia en CPU muy rapida (aproximadamente 24x tiempo real en un solo hilo con ONNX Runtime).
- Ejecucion en navegador mediante WASM (aproximadamente 4,4x tiempo real) y grafo preparado para WebGPU.
- Paquete autocontenido: incluye G2P, configuracion y codigo de inferencia, con API Python (`Gita`) y script `infer.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al malayo.

## Casos de uso

- Lectura de contenido en malayo: convertir articulos, noticias o documentacion a audio para consumo pasivo, aprovechando el reducido tamano del modelo y su velocidad en CPU.
- Asistentes de voz embebidos: integrar el TTS en aplicaciones de escritorio o moviles con recursos limitados, ya que el artefacto ONNX ocupa apenas 8,06 MB y corre a 24x tiempo real en un hilo de CPU.
- Accesibilidad web: sintetizar texto malayo en el navegador mediante WASM o WebGPU sin depender de servicios en la nube, usando el grafo compatible con WebGPU de la version 0.2.
- Sistemas de anuncios y avisos automatizados: generar mensajes hablados en malayo para transporte publico, comercios o domotica, con latencia baja y sin GPU.
- Prototipado de interfaces de voz: validar flujos de conversacion y prompts de audio en malayo antes de invertir en modelos TTS de mayor tamano, gracias a la licencia Apache 2.0 y a la facilidad de despliegue.
- Investigacion en TTS de bajo recursos: usar el modelo como linea base reproducible para experimentos de clonacion de voz y evaluacion con CER sobre malayo.
- Generacion de audiolibros o podcasts de bajo coste: procesar lotes de texto en CPU con throughput alto y sin infraestructura especializada.

## Benchmarks y rendimiento

Evaluacion con Whisper large-v3 sobre 40 frases malayas reservadas (nunca usadas en entrenamiento):

| Metrica | Gita 0.2 (estudiante) | Profesor (referencia) |
|---|---|---|
| CER medio | 8,43 % | 11,64 % |
| CER mediana | 4,0 % | 4,85 % |

| Metrica de velocidad | Valor |
|---|---|
| CPU, un hilo, ONNX Runtime | Aproximadamente 24x tiempo real |
| Navegador, WASM | Aproximadamente 4,4x tiempo real |

El autor advierte que se mide CER y no WER, y que la transcripcion con Whisper es un proxy imperfecto de la percepcion humana. No se han publicado resultados de benchmarks adicionales (MOS, similitud de hablante, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo ONNX cuantizado ocupa 8,06 MB y puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; cualquier GPU compatible con WebGPU puede acelerar la inferencia en navegador.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; el cuello de botella es la memoria del sistema, no la VRAM.
- Opciones de despliegue: ONNX Runtime (CPU), navegador via WASM y WebGPU, API Python del paquete `kucing` (`Gita`), script `infer.py` y demo Gradio en Hugging Face Spaces.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y aproximadamente 4,4x en WASM; no se dispone de datos de latencia absoluta por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gita 0.2 (Suarify) | 3,65 M | Malayo | ONNX int8 | Apache 2.0 | TTS compacto, 24x tiempo real en CPU, CER medio 8,43 % |
| Kitten TTS 2 (Eleanor) | No disponible | Ingles | No disponible | Apache 2.0 | Fuente del vector de voz de referencia; no es un modelo malayo |
| Alternativas TTS multilingues de gran tamano | No disponible | Multiples | No disponible | Variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada; la comparativa se limita a la relacion documentada con Kitten TTS 2.

## Limitaciones y advertencias

- Solo soporta malayo; no es multilingue ni acepta texto en otros idiomas.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni agentes.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o con grafias no estandar, dependiente del G2P del proyecto.
- El CER se midio con Whisper large-v3 como proxy; no hay evaluacion de calidad perceptual (MOS) ni de similitud de hablante publicada.
- La voz clonada deriva del vector Eleanor de Kitten TTS 2; el autor declara no redistribuir pesos ni vectores de Kitten, pero el uso comercial de la voz clonada debe evaluarse con cautela.
- Licencia Apache 2.0 permite uso comercial con atribucion; no concede derechos sobre marcas ni implica respaldo de los autores de Kitten TTS.
- Modelo no afiliado ni respaldado por los autores de Kitten TTS; "Kitten TTS" y los nombres de voz se usan solo como atribucion factual.
- Repositorio de 0,0 GB segun Hugging Face y 34 descargas: ecosistema muy pequeno, con soporte comunitario limitado.
- No se especifican datos de entrenamiento (numero de horas, composicion del corpus), lo que dificulta evaluar cobertura y sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-0.2
- Demo Gradio: https://huggingface.co/spaces/Suarify/kucing-tts-gita-0.2
- Kitten TTS (referencia de voz, Apache 2.0): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
