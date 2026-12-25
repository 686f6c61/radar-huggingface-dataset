# WindyTranslate/phonepack-en-de

## Resumen

WindyTranslate/phonepack-en-de es un paquete de traduccion automatica ingles-aleman disenado para ejecucion en dispositivo ("on-device"), publicado por WindyTranslate (Windstorm Labs) el 17 de octubre de 2026 y actualizado el 22 de diciembre de 2026. Se trata de una version convertida a ONNX y cuantizada a int8 del modelo WindyTranslate/translate-en-de (commit `751ef36`), a su vez derivado del modelo OPUS-MT Helsinki-NLP/opus-mt-en-de de la Universidad de Helsinki.

El paquete resuelve el problema de desplegar traduccion neuronal en entornos sin conexion, como el modo offline de la aplicacion Windy Traveler. Con un peso total de descarga de 80,1 MB y un repositorio de 0,1 GB, incluye los pesos ONNX int8 con una unica copia de los embeddings compartidos (`embed.bin`) y un manifiesto `pack.json` que describe ficheros con sus hashes sha256, la regla del tokenizador y los parametros de decodificacion, de modo que un runtime no necesita dependencias externas mas alla de ONNX Runtime.

Su relevancia actual reside en que demuestra que un modelo de traduccion de calidad razonable (chrF++ 60,72 y spBLEU 42,45 en FLORES-200 devtest con beam 4) cabe en 80 MB y puede ejecutarse en movil o navegador. No es un modelo nuevo entrenado desde cero: es un artefacto de despliegue derivado, con la misma arquitectura y los mismos pesos que el modelo base, solo cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq de traduccion neuronal (heredada de OPUS-MT Helsinki-NLP/opus-mt-en-de); detalles de capas y dimensiones no disponibles |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB y la descarga del paquete es de 80,1 MB en int8) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX); referencia comparativa con CTranslate2 int8 en la model card |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | CC-BY-4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | ONNX, con embeddings compartidos en `embed.bin` y manifiesto `pack.json` |

## Arquitectura y entrenamiento

El paquete hereda la arquitectura Transformer encoder-decoder de OPUS-MT (Helsinki-NLP/opus-mt-en-de), orientada a traduccion automatica neuronal unidireccional ingles-aleman. No se dispone de informacion sobre numero de capas, dimensiones internas, cabezas de atencion ni longitud maxima de secuencia en la informacion proporcionada.

El entrenamiento original corresponde al modelo OPUS-MT de Helsinki-NLP, entrenado por el Language Technology Research Group de la Universidad de Helsinki sobre corpus paralelos de OPUS. Windstorm Labs (WindyTranslate) modifico los pesos upstream para producir `translate-en-de` y, posteriormente, genero este paquete mediante conversion a ONNX y cuantizacion a int8, con una optimizacion adicional: almacenar una unica copia de los embeddings compartidos entre encoder y decoder en `embed.bin`. No se documenta en la informacion disponible si hubo RLHF, DPO ni datos adicionales de ajuste fino, ni el numero de tokens de entrenamiento.

Como controles de calidad del artefacto, el repositorio incluye `test_vectors.json` con 20 frases de FLORES-200 devtest y sus identificadores de token y salidas esperadas, pensados para validar una implementacion o port del runtime. El manifiesto `pack.json` incluye la regla del tokenizador, los ajustes de decodificacion y los sha256 de cada fichero.

## Capacidades

- Traduccion automatica neuronal ingles-aleman (pipeline `translation`).
- Ejecucion completamente offline en dispositivo gracias al formato ONNX int8 y al empaquetado autocontenido.
- Decodificacion con busqueda por haz: los resultados publicados se midieron con beam 4.
- Autoverificacion de ports mediante los vectores de prueba incluidos (`test_vectors.json`).
- Compatibilidad con runtimes ONNX estandar, sin dependencias propietarias.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada estrictamente al par ingles-aleman.

## Casos de uso

- Traduccion offline en moviles y aplicaciones de viaje: el paquete de 80,1 MB puede embeberse en una app como Windy Traveler y traducir texto ingles a aleman sin conexion, con un coste de almacenamiento minimo y sin llamadas a servidor.
- Traduccion en navegador mediante ONNX Runtime Web o WASM: para formularios, correos o contenido de usuario en aplicaciones web que deben funcionar sin backend de traduccion.
- Procesado por lotes en dispositivos de borde: traduccion de articulos, fichas de producto o mensajes en dispositivos con CPU, sin GPU y con memoria limitada, aprovechando la cuantizacion int8.
- Integracion en sistemas empotrados y kioscos: pantallas de atencion al publico en aeropuertos, hoteles o estaciones donde se traducen indicaciones o consultas basicas en local.
- Preprocesado dentro de un pipeline multilingue: precaucion antes de un modelo posterior en aleman (clasificacion, resumen, busqueda), traduciendo en local y enviando solo el texto traducido al servidor.
- Traduccion de mensajeria y correo en clientes de escritorio: conversion de hilos de conversacion en ingreso al pais, con criterio de revision humana en contenidos sensibles, tal como advierte el propio autor.
- Validacion de ports e inferencia reproducible: los 20 vectores de prueba permiten certificar que una implementacion XML/ONNX de un tercero produce los mismos tokens y salidas que la referencia.
- Servicio de traduccion a baja latencia en LAN: despliegue con ONNX Runtime en un microservicio interno para traducir documentacion tecnica del ingles al aleman sin salida a Internet.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones | Referencia comparativa |
|---|---|---|---|
| FLORES-200 devtest, chrF++ | 60,72 | 1.012 frases, beam 4, int8 ONNX | CTranslate2 int8 del mismo modelo: 60,95 |
| FLORES-200 devtest, spBLEU | 42,45 | 1.012 frases, beam 4, int8 ONNX | No disponible |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 80,1 MB de descarga para el paquete int8; el repositorio completo ocupa 0,1 GB. Puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; al tratarse de un modelo on-device de 80 MB, el destino principal son CPU moviles y de escritorio. Cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventajas relevantes para este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU consumer por requisito de memoria; no obstante, el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java, C#, Web/WASM) y cualquier runtime que consuma ONNX; CTranslate2 int8 se cita como referencia comparativa, no como formato de este paquete. No se documenta formato GGUF, por lo que llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles de forma especifica; la medicion publicada es de calidad (chrF++ y spBLEU) con beam 4, no de velocidad.
- Almacenamiento de embeddings: una unica copia compartida en `embed.bin`, por lo que el runtime debe soportar la reutilizacion de la matriz de embeddings entre encoder y decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/phonepack-en-de | No disponible (paquete de 80,1 MB en int8) | No disponible | chrF++ 60,72 / spBLEU 42,45 en FLORES-200 devtest | CC-BY-4.0 | ONNX int8, repo de 0,1 GB |
| WindyTranslate/translate-en-de (base) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Modelo base en Hugging Face |
| CTranslate2 int8 de translate-en-de | No disponible | No disponible | chrF++ 60,95 en FLORES-200 devtest | No disponible | Referencia citada por el autor |
| OPUS-MT Helsinki-NLP/opus-mt-en-de | No disponible | No disponible | No disponible en la informacion proporcionada | CC-BY-4.0 (segun atribucion del paquete) | Modelo upstream en Helsinki-NLP (Universidad de Helsinki) |

## Limitaciones y advertencias

- Es un artefacto derivado, no un modelo de nueva generacion: hereda sesgos y limitaciones de OPUS-MT (datos OPUS, corpus genericos) sin ajuste adicional documentado.
- Riesgo de alucinacion y traduccion incorrecta: el propio autor advierte que "machine translation needs a human check for anything that matters"; no debe usarse sin revision en contextos legales, medicos o legales-segun-normativa.
- Cobertura limitada a ingles y aleman; cualquier otro idioma queda fuera de alcance.
- La cuantizacion int8 introduce una ligera perdida de calidad respecto al modelo en mayor precision (chrF++ 60,72 frente a 60,95 en CTranslate2 int8; no se publica la referencia float del base).
- Requisitos de atribucion obligatorios por CC-BY-4.0: debe conservarse el texto de atribucion a WindyTranslate, Windstorm Labs y al modelo OPUS-MT de Helsinki-NLP, ademas de indicar que Windstorm Labs modifico los pesos upstream.
- Para uso comercial: CC-BY-4.0 permite uso comercial con atribucion; sin embargo, se debe verificar que la licencia del modelo base y del upstream sea compatible (el paquete declara CC-BY-4.0 para la cadena completa).
- Las cotas de calidad solo se han publicado sobre FLORES-200 devtest; no hay evaluacion en dominios especializados (tecnico, juridico, medico, coloquial) ni en textos con ruido ortografico.
- No dispone de mecanismos de seguridad, filtros ni temperatura determinista documentados; el comportamiento de decodificacion depende de `pack.json`.
- Advertencia tecnica de empaquetado: el port del runtime debe soportar embeddings compartidos (`embed.bin`) y respetar los sha256 de `pack.json`; no hacerlo puede producir salidas divergentes de los vectores de prueba.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/WindyTranslate/phonepack-en-de
- Modelo base: https://huggingface.co/WindyTranslate/translate-en-de
- Pagina del modelo en WindyTranslate: https://windytranslate.com/models/translate-en-de
- Windstorm Labs: https://windstormlabs.com
- Modelo upstream OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Benchmark FLORES-200: no disponible en la informacion proporcionada.
