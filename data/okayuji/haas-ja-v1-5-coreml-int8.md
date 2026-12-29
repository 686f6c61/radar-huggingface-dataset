# okayuji/Haas-ja-v1.5-CoreML-INT8

## Resumen

Haas-ja-v1.5-CoreML-INT8 es un paquete de Core ML del modelo de reconocimiento automatico del habla en japones Haas-ja-v1.5, publicado por el usuario okayuji sobre el modelo base third-intelligence/Haas-ja-v1.5. Incluye un encoder cuantizado a INT8 que se ejecuta en el Apple Neural Engine, junto con las redes decoder y joint, el vocabulario y las constantes de preprocesado necesarias para construir un pipeline de dictado en dispositivo.

El modelo resuelve la transcripcion de audio en japones en Apple Silicon (macOS 14 o iOS 17 en adelante por el formato del paquete), con una arquitectura FastConformer y decodificacion TDT (Token-and-Duration Transducer). Es relevante porque ofrece una alternativa local, sin conectividad ni envio de audio a servidores, con un rendimiento de RTFx 246-247 y un CER del 3,349 % en FLEURS ja_jp test, muy cercano al de la referencia en fp32.

No incluye codigo de inferencia: esta pensado para desarrolladores que quieran este formato de archivos concreto y dispongan ya de un host compatible. Quien necesite inferencia lista para usar, estilo de salida conmutable o condicionamiento de hablante debe acudir al paquete oficial third-intelligence/Haas-ja-v1.5-CoreML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 15,04 s por segmento en el encoder; el audio largo se segmenta por ventanas segun frontend.json |
| Tipos de cuantizacion | encoder INT8 con cuantizacion lineal simetrica por canal, partiendo de FLOAT16; decoder, joint_enc y joint en FLOAT32 |
| Idiomas soportados | japones (ja) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | paquetes Core ML (.mlpackage), mas frontend.json, vocab.json y window.f32; tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El paquete se ha convertido desde el archivo oficial Haas-ja-v1.5.nemo con coremltools 9.0, siguiendo la configuracion de Sanami/haas-ja-coreml. El encoder es un FastConformer con ventana fija de 15,04 s, convertido inicialmente a FLOAT16 y cuantizado a pesos INT8 (lineal simetrica, por canal). El resto de componentes (decoder, joint_enc y joint) se mantienen en FLOAT32. La decodificacion es de tipo TDT, de ahi la etiqueta del modelo.

Haas-ja-v1.5 anade a la arquitectura de v1.0 un estilo de salida (verbatim o intended) y una condicion opcional de hablante. Este paquete contiene solo una ruta: intended, sin condicionamiento de hablante. En modo intended el modelo suma un vector aprendido de 640 valores a la entrada de la prediction network en cada paso; aqui ese vector se incorpora a todas las filas de la tabla de embeddings de etiquetas en decoder.mlpackage, lo que supone el mismo calculo y conserva exactamente operaciones, entradas, salidas, nombres y formas de tensor de v1.0. El estilo no puede cambiarse en tiempo de ejecucion.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, numero de tokens ni procedimiento de ajuste (RLHF, DPO u otros) del modelo base en los datos proporcionados.

## Capacidades

- Reconocimiento automatico del habla en japones (transcripcion de audio a texto).
- Ejecucion del encoder en el Apple Neural Engine mediante .cpuAndNeuralEngine; los otros tres paquetes se cargan con .cpuOnly.
- Procesado de audio largo mediante segmentacion en ventanas de 15,04 s definida en frontend.json.
- Estilo de salida intended: omite muletillas y falsos arranques (por ejemplo, えー). La primera revision del repositorio (uso de verbatim) puede recuperarse descargando la revision b880aab91454f333190d9993f4a671b987df6687.
- Compatibilidad de interfaz con okayuji/Haas-ja-v1.0-CoreML-INT8: mismo layout de archivos, mismas entradas y salidas del modelo.
- Inspeccion de la interfaz sin ejecutar inferencia con coremltools (load_spec sobre el mlmodel del encoder).
- Sin soporte de tool calling, agentes, vision, audio generativo ni otras modalidades: es un modelo ASR puro.

## Casos de uso

- Dictado en dispositivo para macOS: integrado en una aplicacion de escritorio tipo KeyVoice para Mac, transcribe voz en japones localmente en Apple Silicon sin enviar audio a la nube, gracias al encoder INT8 en Neural Engine y a la carga posterior rapida (0,07-0,08 s si el modelo compilado se conserva en la misma ruta).
- Procesamiento por lotes de grabaciones largas: el pipeline segmenta el audio en ventanas de 15,04 s y decodifica con TDT a RTFx 246-247, por lo que es adecuado para transcribir horas de audio archivado en tiempo casi real invertido (minutos de audio por segundo de proceso).
- Hosts ya desarrollados para Haas-ja-v1.0-CoreML-INT8: al mantener el mismo layout, entradas y salidas, los desarrolladores pueden sustituir el paquete sin reescribir su pipeline ni adaptar nombres o formas de tensor.
- Aplicaciones de notas de reunion en iOS/macOS: la compatibilidad con iOS 17 y macOS 14 en adelante permite dictado sin conexion en entornos con privacidad estricta donde no se autoriza salida de audio.
- Sistemas de transcripcion con control de estilo del texto: el modo intended elimina muletillas y falsos arranques, lo que reduce el postprocesado en produccion de subtitulos o actas limpias.
- Evaluacion comparativa de ASR japones: el paquete sirve como referencia reproducible con CER medido sobre las 650 emisiones de FLEURS ja_jp test, util para comparar el impacto de la cuantizacion INT8 frente al modelo en fp32 (diferencia de 0,019 puntos porcentuales en CER estricto con las mismas ventanas).

## Benchmarks y rendimiento

Condiciones: Apple M4 Max, 128 GB, macOS 27.3 (26C62), medido el 2026-12-26 con un entorno de pruebas en Python (coremltools 9.0), encoder en CPU_AND_NE y el resto en CPU_ONLY. CER sobre las 650 emisiones de FLEURS ja_jp test puntuado con jacer v1.2.0.

| Sistema | CER estricto | CER flex | CER kana |
|---|---|---|---|
| Estos paquetes (INT8) | 3,349 % | 2,623 % | 2,238 % |
| Referencia en modo intended (PyTorch fp32, CPU, mismas ventanas) | 3,330 % | 2,614 % | 2,233 % |
| Primera revision de este repositorio (estilo verbatim) | 3,413 % | 2,685 % | 2,272 % |
| Model card oficial (asr-ja-bench v2.0, verbatim, no medido aqui) | 3,34 % | 2,68 % | 2,22 % |
| Conjunto v1.0 de okayuji (mismo entorno y Mac) | 3,664 % | 2,957 % | 2,330 % |

| Metrica | Valor | Notas |
|---|---|---|
| Velocidad global, 50 emisiones FLEURS | RTFx 246-247 | segundos de audio por segundo de proceso, dos ejecuciones |
| Encoder, una ventana de 15,04 s | 28,3-28,4 ms | mediana de 30 |
| Primera carga del encoder en una maquina | 8,6 s | incluye preparacion en dispositivo para el Neural Engine |
| Cargas posteriores del encoder | 0,07-0,08 s | si el modelo compilado se mantiene en la misma ruta |

Ejemplo cualitativo: en una emision de 6,36 s de FLEURS (ja_jp test, 12677001980660723842.wav) la salida coincide token a token (19 tokens) con la referencia PyTorch fp32 en modo intended: "群島や湖では、必ずしもヨットは必要ありません。"

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente, con macOS 14 o iOS 17 en adelante por el formato del paquete. Medido solo en un Mac (M4 Max, 128 GB, macOS 27.3).
- El encoder (INT8) puede ejecutarse en Apple Neural Engine con la opcion de computo .cpuAndNeuralEngine; decoder, joint_enc y joint se cargan con .cpuOnly.
- No cabe ni esta disenado para GPU NVIDIA u otros aceleradores; no hay variantes GGUF ni para vLLM, llama.cpp, Ollama o TGI.
- Tamano del repositorio: 0,6 GB, lo que determina el espacio de almacenamiento necesario en dispositivo.
- Rendimiento medido: 28,3-28,4 ms por ventana de 15,04 s en el encoder; RTFx 246-247 en el conjunto de 50 emisiones; primera carga 8,6 s y cargas posteriores 0,07-0,08 s.
- VRAM no aplicable: el despliegue es en memoria unificada de Apple Silicon; no se publican cifras de memoria en uso.

## Comparativa con modelos similares

| Modelo | Formato / acelerador | Tamano | CER FLEURS ja_jp (estricto) | Licencia | Notas |
|---|---|---|---|---|---|
| okayuji/Haas-ja-v1.5-CoreML-INT8 (este) | Core ML, Apple Neural Engine | Repo 0,6 GB | 3,349 % (medido aqui) | Apache-2.0 | Solo estilo intended, sin condicionamiento de hablante, sin codigo de inferencia |
| okayuji/Haas-ja-v1.0-CoreML-INT8 | Core ML, Apple Neural Engine | no disponible | 3,664 % (mismo entorno) | Apache-2.0 | Generacion anterior; este paquete mejora el CER y conserva el layout |
| third-intelligence/Haas-ja-v1.5-CoreML (oficial) | Core ML | no disponible | no disponible | no disponible | Inferencia lista para usar, estilo conmutable, focus mode y streaming; formato diferente |
| Haas-ja-v1.5 (modelo base .nemo, PyTorch) | NeMo / PyTorch, CPU o GPU | no disponible | 3,330 % (fp32, mismas ventanas) | Apache-2.0 (heredada) | Referencia de precision; mayor coste que la version INT8 en Neural Engine |

## Limitaciones y advertencias

- No incluye codigo de inferencia: no sirve para ejecutar reconocimiento solo con esta descarga. Requiere un host propio que implemente la carga y el pipeline segun frontend.json.
- El estilo de salida queda fijado en intended y no puede cambiarse en tiempo de ejecucion. Para verbatim hay que usar la revision b880aab91454f333190d9993f4a671b987df6687.
- No incluye condicionamiento de hablante (focus mode) ni streaming; esas funciones solo estan en el paquete oficial third-intelligence/Haas-ja-v1.5-CoreML, con formato distinto.
- Solo japones. No se ha entrenado ni evaluado para otros idiomas en la informacion disponible.
- Medido en un unico equipo (M4 Max, macOS 27.3): el rendimiento en otros chips Apple puede diferir y no hay cifras publicadas.
- Dependencia de plataforma: requiere Apple Silicon y macOS 14 o iOS 17 o superiores; inutilizable en Linux, Windows o aceleradores no Apple.
- Para audio mas alla de 15,04 s el encoder trabaja por ventanas; la segmentacion y las reglas de decodificacion dependen de frontend.json, por lo que un host mal implementado puede degradar la precision.
- Riesgo de alucinacion propio de los sistemas ASR: en audio ruidoso o silencios largos puede insertar texto no pronunciado; las cifras de CER publicadas corresponden a FLEURS, limpio y de lectura.
- Licencia Apache-2.0: uso comercial permitido, con atribucion y aviso de licencia. Deben revisarse tambien las condiciones del modelo base.
- La cuantizacion INT8 introduce una pequena perdida frente a fp32 (3,349 % frente a 3,330 % de CER estricto).
- La descarga esta poco validada por la comunidad (88 descargas, 0 likes) y la carga inicial de 8,6 s puede afectar a arranques frecuentes si no se conserva el modelo compilado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/okayuji/Haas-ja-v1.5-CoreML-INT8
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Paquete oficial Core ML con inferencia lista: https://huggingface.co/third-intelligence/Haas-ja-v1.5-CoreML
- Generacion anterior con el mismo layout: https://huggingface.co/okayuji/Haas-ja-v1.0-CoreML-INT8
- Configuracion de conversion Core ML: https://huggingface.co/Sanami/haas-ja-coreml
- Revision con estilo verbatim: https://huggingface.co/okayuji/Haas-ja-v1.5-CoreML-INT8/tree/b880aab91454f333190d9993f4a671b987df6687
