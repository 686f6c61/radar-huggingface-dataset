# WindyTranslate/phonepack-en-fr

## Resumen

WindyTranslate/phonepack-en-fr es un paquete de traduccion ingles-frances para ejecucion en dispositivo, publicado por WindyTranslate como version cuantizada en int8 y convertida a ONNX del modelo de traduccion WindyTranslate/translate-tc-big-en-fr (revision 5454d15). El paquete esta pensado para el modo sin conexion de Windy Traveler, de modo que un runtime local puede traducir sin acceso a red.

La distribucion ocupa 243,4 MB en el repositorio y comparte una unica copia de la matriz de embeddings (embed.bin), junto con un fichero pack.json que describe ficheros, sumas sha256, reglas del tokenizador y parametros de decodificacion. Se trata de un modelo de traduccion automatica neuronal (NMT) de tipo transformer, derivado de la familia OPUS-MT de Helsinki-NLP.

Es relevante porque empaqueta un modelo de traduccion grande en un formato de despliegue unico y auto-descrito para entornos con recursos limitados, y porque publica metricas medidas sobre FLORES-200 y vectores de prueba (test_vectors.json) que permiten validar portabilidades a otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion automatica neuronal (derivado de OPUS-MT); detalles de capas y dimensiones no disponibles |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB en int8 con embeddings compartidos) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (cuantizacion del modelo base a ONNX int8) |
| Idiomas soportados | Ingles (en) como origen y frances (fr) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX int8, con embeddings compartidos en embed.bin y manifiesto pack.json |

## Arquitectura y entrenamiento

El modelo base es WindyTranslate/translate-tc-big-en-fr, a su vez derivado del modelo OPUS-MT Helsinki-NLP/opus-mj-tc-big-en-fr de Helsinki-NLP (Language Technology Research Group, Universidad de Helsinki). La arquitectura concreta de capas, dimensiones y datos de entrenamiento del modelo base no se detallan en la model card proporcionada: no se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de post-entrenamiento como RLHF o DPO.

La innovacion de este paquete es de despliegue, no de arquitectura: los pesos se convierten a ONNX y se cuantizan a int8 por Windstorm Labs, con la matriz de embeddings almacenada una sola vez. El paquete incluye pack.json con las sumas sha256 de cada fichero, la regla del tokenizador y los ajustes de decodificacion, de modo que un runtime puede replicar la inferencia de forma determinista. Las mediciones publicadas usan beam search de anchura 4.

## Capacidades

- Traduccion automatica de texto de ingles a frances, unidireccional.
- Inferencia en dispositivo y sin conexion a red, con pesos en ONNX int8.
- Decodificacion con beam search (evaluada con beam 4).
- Manifiesto de paquete auto-descrito (pack.json) con hashes, tokenizador y parametros de decodificacion.
- Vectores de prueba (test_vectors.json) con 20 frases del devtest de FLORES-200 y sus ids de token y salidas esperadas, para verificar portabilidades.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Traduccion de interfaz y contenidos en aplicaciones moviles sin conexion: el paquete permite a Windy Traveler traducir textos de la aplicacion en modo offline con un peso de descarga de 243,4 MB.
- Traduccion de mensajes y correos en dispositivos con red intermitente: al residir los pesos en el dispositivo, no requiere llamadas a una API externa ni mantener latencia de red.
- Asistencia a viajeros en localizaciones sin cobertura: senales, avisos y textos cortos de ingles a frances resueltos localmente.
- Traduccion local de documentacion y notas en aplicaciones de escritorio: integrable mediante un runtime ONNX o un runtime que consuma los ficheros descritos en pack.json.
- Verificacion de portabilidades e integraciones: los 20 vectores de prueba con ids de token y salidas esperadas permiten validar una nueva implementacion del runtime antes de desplegarla.
- Traduccion de contenido en entornos con requisitos de privacidad: el texto no sale del dispositivo porque todo el procesamiento se hace en local.
- Procesamiento por lotes en dispositivos de borde: la cuantizacion int8 reduce el consumo de memoria y el tamano de descarga frente al modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| chrF++ (FLORES-200 devtest) | 70,68 | 1.012 frases, beam 4, version ONNX int8 de este paquete |
| chrF++ (FLORES-200 devtest) | 70,57 | CTranslate2 int8 del mismo modelo, como referencia |
| spBLEU (FLORES-200 devtest) | 56,78 | 1.012 frases, beam 4, version ONNX int8 de este paquete |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: tamano de descarga de 243,4 MB en int8 con embeddings compartidos; los requisitos exactos de memoria en ejecucion no estan disponibles.
- GPU: no se especifican GPUs recomendadas en la informacion proporcionada.
- GPU de consumo: por el tamano del paquete y el formato ONNX int8, es apto para ejecucion en hardware de consumo; el modelo no declara requisitos minimos concretos.
- Despliegue: formato ONNX int8 con manifiesto pack.json; no se documentan integraciones concretas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y rendimiento: no disponibles.
- Referencia de comparacion: la propia model card menciona CTranslate2 int8 del mismo modelo como alternativa de ejecucion con resultado cercano (chrF++ 70,57 frente a 70,68).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/phonepack-en-fr | No disponible (0,2 GB en int8) | No disponible | chrF++ 70,68 y spBLEU 56,78 en FLORES-200 devtest (beam 4) | CC-BY-4.0 | Hugging Face |
| WindyTranslate/translate-tc-big-en-fr | No disponible | No disponible | No disponible en la informacion proporcionada | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-fr | No disponible | No disponible | No disponible en la informacion proporcionada | CC-BY-4.0 | Hugging Face |

Los tres modelos pertenecen a la misma linea de derivacion: el paquete aqui descrito es una conversion ONNX int8 del modelo WindyTranslate, que a su vez deriva del modelo OPUS-MT de Helsinki-NLP. No se dispone de datos suficientes para comparar arquitectura, contexto o rendimiento con alternativas de otras familias.

## Limitaciones y advertencias

- La model card advierte explicitamente de que la traduccion automatica requiere revision humana para cualquier contenido que importe.
- El modelo solo traduce de ingles a frances; no cubre la direccion inversa ni otros pares de idiomas.
- No se documentan sesgos conocidos ni el comportamiento ante dominios especializados, jerga o texto informal.
- Riesgo de alucinacion y de errores de traduccion en textos ambiguos: no se publican tasas de error por dominio.
- La longitud de contexto no esta documentada, por lo que no se recomienda asumir ventanas largas sin verificacion previa.
- Licencia CC-BY-4.0: el uso comercial esta permitido, pero exige atribucion a WindyTranslate, Windstorm Labs y Helsinki-NLP segun el texto de atribucion de la model card.
- El paquete depende de ficheros auxiliares (pack.json, embed.bin): cualquier despliegue debe validar las sumas sha256 incluidas.
- La cuantizacion int8 cambia ligeramente el resultado frente al modelo base; la model card reporta la metrica medida para esta version.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/phonepack-en-fr
- Modelo base: https://huggingface.co/WindyTranslate/translate-tc-big-en-fr
- Pagina del modelo base: https://windytranslate.com/models/translate-tc-big-en-fr
- Modelo upstream OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- Windstorm Labs: https://windstormlabs.com
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
