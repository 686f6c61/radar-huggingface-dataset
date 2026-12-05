# Suarify/kucing-tts-elena-0.1

## Resumen

Elena es un modelo compacto de sintesis de voz (text-to-speech) en malayo, desarrollado por Suarify dentro del proyecto Kucing TTS. Su objetivo es generar audio inteligible en malayo a partir de texto, partiendo de una voz de referencia en ingles (la voz Eleanor de Kitten TTS 2) que se clona al malayo mediante conversion de voz con Chatterbox. El decodificador es una cabeza source-filter Paradee entrenada sobre esos objetivos de voz clonados, y el front-end de texto es el modulo G2P del propio proyecto.

La relevancia del modelo esta en su tamano: 3,65 millones de parametros (aproximadamente 4M), con un fichero ONNX cuantizado de 8,06 MB y un repositorio total de unos 8,7 MB. Esto permite inferencia en CPU a velocidades muy altas (unas 24 veces tiempo real en un solo hilo con ONNX Runtime) y en navegador via WASM (unas 4,4 veces tiempo real), lo que lo hace adecuado para despliegues en el borde o en entornos con recursos muy limitados.

Es importante subrayar que, segun la model card, no se redistribuye ningun peso, codigo ni vector de voz de Kitten TTS: solo se uso audio de referencia sintetizado a partir de su voz Eleanor (licencia Apache-2.0) como objetivo de clonacion. Elena es un modelo independiente de Suarify, no un producto oficial de Kitten TTS. La licencia del paquete es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee (cabeza de sintesis) con front-end G2P para malayo; paquete ONNX |
| Parametros totales | 3,65 M (aproximadamente 4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | int8 en pesos, constantes fp16, bases DFT generadas (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelo cuantizado); paquete con G2P, config y codigo de inferencia |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del fichero ONNX | 8,06 MB |
| Tamano total del repositorio | aproximadamente 8,7 MB |

## Arquitectura y entrenamiento

Elena emplea un decodificador source-filter Paradee, una cabeza de sintesis que separa la fuente glotal del filtro vocal, entrenada sobre objetivos de audio en malayo clonados con Chatterbox a partir de la voz Eleanor de Kitten TTS 2. El front-end de texto es el modulo G2P (grafema a fonema) del proyecto Kucing, encargado de convertir texto malayo en la representacion fonetica que consume el decodificador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; son datos no disponibles.

La innovacion principal es la eficiencia extrema: un modelo de unos 4M de parametros que cabe en 8,06 MB en int8 y se ejecuta en CPU o en navegador. La model card especifica que no se incluyen pesos, codigo ni vectores de voz de Kitten TTS; solo se uso audio de referencia sintetizado a partir de su vector de voz Eleanor como objetivo de clonacion, y el decodificador se entreno sobre audio profesor en malayo clonado con Chatterbox por el propio equipo.

## Capacidades

- Sintesis de voz en malayo a partir de texto, con salida float32 a 24 kHz.
- Conversion de grafema a fonema (G2P) para el front-end de texto malayo.
- Clonacion de timbre: reproduce el timbre de la voz Eleanor de Kitten TTS 2 adaptado al malayo.
- Inferencia en CPU con ONNX Runtime (unas 24x tiempo real en un hilo).
- Inferencia en navegador mediante WASM (unas 4,4x tiempo real).
- Uso programatico mediante la clase `Elena` del paquete `kucing` o el script `infer.py`.
- No dispone de tool calling, capacidades de agente, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en malayo en aplicaciones moviles: el modelo cabe en 8,06 MB y corre en CPU, por lo que puede empaquetarse en apps Android o iOS para leer articulos, notificaciones o mensajes sin conexion.
- Asistentes de voz embebidos: con inferencia en navegador via WASM (4,4x tiempo real), puede integrarse en una web para dar respuestas habladas en malayo sin enviar texto a un servidor.
- Audiolibros y podcasts automatizados: la velocidad de 24x tiempo real en un solo hilo de CPU permite generar horas de audio en minutos con hardware modesto.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de interfaces y documentos en malayo en dispositivos de bajo consumo, donde modelos TTS grandes no caben.
- Avisos y anuncios en sistemas de transporte o comercio: sintesis de mensajes cortos y repetitivos en malayo con latencia baja y sin GPU.
- Prototipado rapido de productos de voz: la licencia Apache-2.0 y el tamano reducido facilitan experimentar e integrar el modelo en pipelines de investigacion y demos.

## Benchmarks y rendimiento

Evaluacion con Whisper large-v3 sobre 40 frases en malayo no vistas en entrenamiento (metricas CER, no WER):

| Metrica | Elena (estudiante) | Profesor (referencia) |
|---|---|---|
| CER medio | 8,43 % | 11,64 % |
| CER mediana | 4,0 % | 4,85 % |

| Metrica de velocidad | Valor |
|---|---|
| Inferencia en CPU (1 hilo, ONNX Runtime) | aproximadamente 24x tiempo real |
| Inferencia en navegador (WASM) | aproximadamente 4,4x tiempo real |

La propia model card advierte que la transcripcion con Whisper es un proxy imperfecto de la escucha humana.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo es de 8,06 MB en int8 y esta pensado para CPU.
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y navegadores.
- Opciones de despliegue: ONNX Runtime (CPU), WASM en navegador, la clase `Elena` del paquete `kucing` y el script `infer.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en WASM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los sistemas TTS neuronales habituales (por ejemplo, los basados en arquitecturas tipo VITS o Tacotron) manejan ordenes de magnitud mas de parametros y requieren GPU para inferencia en tiempo real, mientras que Elena prioriza el tamano minimo y la ejecucion en CPU. No hay cifras comparativas verificadas disponibles.

## Limitaciones y advertencias

- Solo soporta malayo (ms); no se declaran otros idiomas.
- El CER medio del 8,43 % indica que la inteligibilidad no es perfecta; puede haber errores en palabras poco frecuentes o nombres propios.
- La evaluacion se hizo con Whisper large-v3, que no equivale a la percepcion humana; el rendimiento real puede diferir.
- El timbre deriva de una voz sintetizada en ingles clonada al malayo, por lo que puede sonar artificial o con trazas de acento no nativo.
- No se dispone de informacion sobre sesgos de genero, dialecto o registro del corpus de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero la model card aclara que no se concede derecho sobre las marcas de Kitten TTS ni implica respaldo de sus autores; "Kitten TTS" y los nombres de voces pertenecen a sus respectivos propietarios.
- El modelo no es un producto oficial de Kitten TTS y no esta afiliado a sus autores.
- Para produccion, conviene validar la calidad subjetiva con hablantes nativos de malayo y comprobar el comportamiento en textos largos, ya que no se declara limite de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-0.1
- Demo Gradio: https://huggingface.co/spaces/Suarify/kucing-tts-elena-0.1
