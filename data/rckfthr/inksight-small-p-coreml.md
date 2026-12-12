# rckfthr/InkSight-Small-p-CoreML

## Resumen

InkSight-Small-p-CoreML es una conversion no oficial a Core ML del modelo InkSight-Small-p de Google Research, publicada por el usuario rckfthr. InkSight es un modelo vision-lenguaje que resuelve el problema de la conversion offline-a-online de escritura manual: recibe una fotografia de una palabra escrita a mano y devuelve tanto la palabra transcrita como la secuencia de trazos de boligrafo (digital ink) que la generaron. Esta conversion empaqueta el modelo para ejecutarse integramente en el Neural Engine de dispositivos Apple (iOS 18+, macOS 15+).

La relevancia de esta ficha radica en que demuestra un caso practico de despliegue en el dispositivo (on-device) de un modelo de vision-lenguaje, con cuantizacion a 8 bits, vocabulario recortado y una arquitectura de decodificador sin estado pensada para aprovechar la NPU de Apple. El resultado ocupa 282 MB en total y procesa una palabra en unos 3 segundos en un iPhone 16 Pro Max.

La arquitectura subyacente combina un codificador de imagen tipo ViT con un decodificador autorregresivo (estilo transformer) que genera tokens de tinta y de texto. El contexto de la conversion esta limitado a una palabra por llamada y a escritura de alfabeto latino para la parte de reconocimiento de texto, aunque el trazado de trazos funciona para cualquier sistema de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador ViT + decodificador autorregresivo transformer (conversion Core ML del modelo original) |
| Parametros totales | no disponible (el repo ocupa 0,3 GB; pesos cuantizados a 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (una palabra por llamada; vocabulario de 1.468 tokens) |
| Tipos de cuantizacion | 8 bits por canal (lineal); se probaron versiones de 4 bits (170 MB) con peor precision |
| Idiomas soportados | Ingles (reconoce tambien frances, espanol y otros alfabetos latinos); el trazado de trazos funciona para cualquier escritura |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage), mas tablas auxiliares en fp16 (embed.bin, reltab.bin) y vocab.json |

## Arquitectura y entrenamiento

La conversion parte del SavedModel jax2tf de Google, que fue reconstruido capa por capa en PyTorch. El sistema se divide en dos paquetes Core ML: un codificador (`InkSightEncoder.mlpackage`, 185 MB) que combina un codificador de imagen ViT con un codificador de texto y produce las claves y valores de atencion cruzada (`crossK`, `crossV`) para cada una de las 12 capas del decodificador; y un decodificador (`InkSightDecoder.mlpackage`, 96 MB) que ejecuta un unico paso de decodificacion con formas fijas y sin estado Core ML. El decodificador deja al llamador la gestion de la cache clave/valor, la busqueda de embeddings y el sesgo de posicion relativa, de modo que todas las operaciones se ejecutan en el Neural Engine.

El proceso de conversion incluyo varias optimizaciones tecnicas: el reescalado de los flujos residuales (x1/4 en el codificador, x1/16 en el decodificador) y la reescritura de RMSNorm para evitar desbordamientos en coma flotante de 16 bits; la conversion con coremltools 9 para iOS 18; el recorte del vocabulario de salida de 31.828 a 1.468 tokens (piezas de alfabeto latino, digitos, puntuacion, los 451 tokens de tinta y los de control), lo que ahorra unos 45 MB; y la cuantizacion a 8 bits por canal. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el proceso de alineacion (RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Reconocimiento de escritura manual: transcribe una imagen de una palabra escrita a mano a texto.
- Derendering (offline-to-online): reconstruye la secuencia de trazos de boligrafo que genero la palabra, en coordenadas de pixel de la imagen.
- Procesamiento de imagenes en formato RGB de 224x224 normalizadas en el rango [-1, 1].
- Soporte de escritura impresa y cursiva, con mejor rendimiento en imprenta moderna y digitos que en cursiva antigua.
- Trazado de trazos valido para cualquier sistema de escritura (se conservan todos los tokens de tinta), aunque el reconocimiento de texto esta limitado al alfabeto latino.
- Ejecucion on-device en el Neural Engine de Apple, sin necesidad de conexion a red.
- Integracion mediante paquete Swift (`InkSightTracer`) que gestiona cache, embeddings y sesgos.
- No dispone de tool calling, function calling, modo agente ni capacidades de audio o vision general mas alla de la tarea especifica.

## Casos de uso

- Digitalizacion de notas manuscritas en apps de iOS: el modelo convierte fotos de palabras en trazos vectoriales editables, lo que permite incorporar escritura manual a aplicaciones de toma de notas sin enviar datos a la nube, gracias a sus 282 MB y su ejecucion en el Neural Engine.
- Reconocimiento de formularios y documentos en el dispositivo: combinado con la deteccion de rectangulos de texto de Vision para segmentar palabras, se puede transcribir campos manuscritos en entornos con requisitos de privacidad.
- Reconstruccion de caligrafia para animacion o fuentes personalizadas: los trazos devueltos permiten reproducir la escritura de una persona como secuencia de puntos, util para generar animaciones de escritura o fuentes basadas en muestras.
- Accesibilidad: transcripcion de notas manuscritas para usuarios con dificultades de lectura, ejecutandose localmente en el iPhone sin coste de inferencia en servidor.
- Herramientas educativas de caligrafia: el trazado de trazos permite comparar la escritura del alumno con un modelo de referencia y ofrecer retroalimentacion sobre el orden y la forma de los trazos.
- Procesamiento por lotes en macOS: en un Mac con chip M4 el modelo procesa cada token en unos 4 ms, lo que permite digitalizar lotes de imagenes de palabras en un pipeline de escritorio.
- Investigacion en interaccion persona-ordenador: el modelo sirve como componente de un sistema mayor que segmenta palabras con Vision y llama al tracer por cada una, manteniendo todo el procesamiento en el dispositivo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Fidelidad frente al modelo original (8 bits vs precision completa) | 0,94 px de distancia mediana de trazo; texto identico en 14 de 14 palabras de prueba |
| Consistencia iPhone vs Mac | 20 de 20 palabras leidas igual en iPhone 16 Pro Max que en Mac; trazos dentro de 1,1 px mediana (1,9 px peor caso) |
| Velocidad en iPhone 16 Pro Max | ~9,5 ms por token; 3,0 s por palabra de media (mediana 3,0 s); 18-19 de 20 palabras por debajo de 5 s |
| Velocidad en Apple M4 | ~4 ms por token |
| Memoria en iPhone 16 Pro Max | ~450 MB de huella maxima de la app (420-465 MB) |
| Tamano total | 282 MB (codificador 185 MB, decodificador 96 MB, tablas 2,5 MB) |
| Tiempo de carga | 0,5 s en condiciones normales; 18-77 s la primera vez tras la instalacion, mientras iOS prepara el modelo |
| Fotos reales (22 palabras de Wikimedia Commons) | 90% de los pixeles de tinta cerca de un trazo trazado; 98% de los puntos trazados sobre tinta |

## Requisitos de hardware

- VRAM/memoria: ~450 MB de huella maxima en iPhone 16 Pro Max; el modelo completo ocupa 282 MB en disco.
- GPU/NPU recomendadas: Neural Engine de Apple con iOS 18+ o macOS 15+; probado en iPhone 16 Pro Max y en un Mac con chip M4.
- Cabe en hardware de consumo Apple; no esta pensado para GPU NVIDIA ni para despliegue en servidor. No se dispone de datos para A100, H100 ni RTX 4090.
- Opciones de despliegue: Core ML con el paquete Swift `InkSightTracer` del repositorio github.com/peteabu/inksight-coreml; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~3,0 s por palabra en iPhone 16 Pro Max y ~4 ms por token en M4; los dispositivos mas antiguos seran mas lentos.
- Las versiones de 4 bits (170 MB) no fueron mas rapidas porque la velocidad depende del numero de pasos de decodificacion, no del tamano de los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| InkSight-Small-p-CoreML (esta ficha) | no disponible (282 MB cuantizado) | una palabra por llamada | Apache 2.0 | Hugging Face + paquete Swift | Conversion Core ML para Neural Engine |
| InkSight-Small-p (original, Derendering) | no disponible | una palabra por llamada | Apache 2.0 | Hugging Face | Precision completa; base de esta conversion |
| Modelos OCR genericos (p. ej. TrOCR) | no disponible | variable | variable | Hugging Face | Solo transcriben texto, no reconstruyen trazos |

La comparativa con alternativas de la misma categoria es limitada porque la informacion proporcionada solo cubre el modelo original y esta conversion. No se dispone de datos de benchmarks de modelos OCR genericos en esta documentacion.

## Limitaciones y advertencias

- Solo reconoce texto en alfabeto latino (ingles, frances, espanol y similares); no lee chino, arabe, cirilico ni otros sistemas, aunque el trazado de trazos si funciona para cualquier escritura.
- Procesa una unica palabra por llamada; para una pagina completa hay que segmentar previamente las cajas de palabra (por ejemplo con Vision).
- El reconocimiento es bueno en imprenta moderna y digitos, y mas debil en cursiva antigua; el desenfoque perjudica mas que el estilo de escritura.
- Los recortes muy ajustados pueden provocar paradas prematuras o bucles; el paquete Swift lo detecta y reintenta con un borde.
- Solo probado en iPhone 16 Pro Max y Mac M4; en dispositivos mas antiguos sera mas lento.
- La primera carga tras la instalacion puede tardar entre 18 y 77 s mientras iOS prepara el modelo para el Neural Engine.
- Riesgo de alucinacion en la transcripcion de texto con caligrafias atipicas o imagenes de baja calidad; no se han publicado tasas de error especificas.
- La model card original de Google pide no usar InkSight para fines que invadan la privacidad, como falsificar la escritura de una persona; esta restriccion se aplica tambien a la conversion.
- Conversion no oficial, no respaldada por Google; los pesos estan modificados (Core ML, reescalado, vocabulario recortado, cuantizacion a 8 bits).
- No se dispone de informacion sobre sesgos demograficos o de estilo del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rckfthr/InkSight-Small-p-CoreML
- Modelo base original: https://huggingface.co/Derendering/InkSight-Small-p
- Codigo, paquete Swift y scripts de conversion: https://github.com/peteabu/inksight-coreml
- Repositorio oficial de Google Research: https://github.com/google-research/inksight
- Paper de referencia (InkSight, Mitrevski et al. 2025): no disponible como enlace en la informacion proporcionada
