# NikitHamal/shrota-tiny-v9

## Resumen
Shrota Tiny v9 es un modelo de reconocimiento automático del habla (ASR) en nepalí desarrollado por Nikit Hamal. Se trata de un Conformer-CTC en streaming de 27,7 millones de parámetros, distribuido en formato ONNX con cuantización INT8, que procesa el audio en fragmentos de 320 ms y reconoce voz en nepalí con salida en escritura devanagari. La tarea que resuelve es la transcripción en tiempo real de voz en un idioma con pocos recursos como el nepalí, con un peso reducido de 31,13 MB que permite ejecutarlo incluso en navegador.

Su relevancia actual reside en que combina streaming de baja latencia (unos 7,9 ms por fragmento, aproximadamente 40 veces más rápido que el tiempo real en CPU) con un decodificador que incorpora un modelo de lenguaje de 3-gramas en nepalí de 29,61 MB. Esto ofrece una alternativa local, sin dependencia de APIs externas, para aplicaciones de voz en nepalí sobre hardware modesto.

El repositorio contiene tanto el modelo acústico offline (model.int8.onnx) como el variante de streaming (model.stream.int8.onnx), además del modelo de lenguaje, el tokenizador, las estadísticas CMVN y los hiperparámetros de decodificación. El modelo tiene 41 descargas en el Hub y una licencia CC BY 4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC en streaming (14 capas, d_model=288, 4 cabezas, kernel 31) |
| Parametros totales | 27.946.707 (27,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; fragmentos de streaming de 320 ms (8 frames submuestreados, 32 fragmentos de historial) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | nepalí (ne), salida en devanagari |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (offline y streaming), GGUF también presente en los tags del repositorio |
| Entrada de audio | PCM mono a 16.000 Hz, espectrograma log-mel de 80 bins más CMVN |
| Decodificador | CTC voraz o búsqueda de prefijos con haz de 16 más modelo de lenguaje 3-gramas en nepalí |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un Conformer-CTC de 14 capas con dimensión de modelo de 288, 4 cabezas de atención y kernel de convolución de 31. La entrada es audio PCM mono a 16 kHz convertido en un espectrograma log-mel de 80 bins al que se aplica normalización CMVN con las estadísticas incluidas en cmvn.json. La arquitectura está diseñada en dos variantes: un modelo acústico offline (model.int8.onnx) y un modelo acústico de streaming (model.stream.int8.onnx) que opera con fragmentos de 320 ms correspondientes a 8 frames submuestreados y mantiene una caché de 32 fragmentos de contexto a la izquierda.

La decodificación se puede hacer de forma voraz o mediante búsqueda de prefijos con haz de 16 y un modelo de lenguaje de 3-gramas en nepalí (lm.bin.gz, podado). La model card no detalla el número de horas de audio de entrenamiento, la composición del dataset ni si hubo entrenamiento con RLHF o similar; los conjuntos de evaluación empleados en los benchmarks son OpenSLR54, FLEURS (ne_np), Common Voice 17 e IndicVoices.

## Capacidades
- Reconocimiento automático del habla en nepalí con salida en escritura devanagari.
- Decodificación offline (fragmento completo) y streaming con fragmentos de 320 ms.
- Inferencia mediante ONNX Runtime en Python, C++, Node.js y ONNX Runtime Web.
- Decodificación CTC voraz y búsqueda de prefijos con haz de 16 combinada con modelo de lenguaje de 3-gramas en nepalí.
- Conversión de devanagari a forma romanizada mediante código de referencia del repositorio.
- Salida de log-probabilidades CTC que permite integrar decodificadores personalizados.
- Capacidad multilingüe: no disponible; el modelo está entrenado exclusivamente para nepalí.
- Soporte de tool calling, agentes o visión: no disponible (es un modelo exclusivamente de ASR).

## Casos de uso
- Dictado y transcripción en tiempo real en aplicaciones de navegador: los 31 MB del modelo INT8 y el streaming de 320 ms permiten integrarlo vía ONNX Runtime Web en una página web sin backend, transcribiendo voz en nepalí localmente.
- Subtitulado de audio y vídeo: el modelo de streaming procesa fragmentos cada 320 ms con aproximadamente 7,9 ms de cálculo en CPU, adecuado para generar subtítulos sincronizados de contenido hablado en nepalí.
- Transcripción de llamadas o reuniones offline: el modelo acústico offline se puede aplicar a grabaciones completas para notas de reuniones o transcripción de entrevistas en nepalí en entornos sin conexión.
- Integración en aplicaciones móviles o embebidas: el tamaño reducido (30,99 MB en streaming) y el procesamiento en CPU a unas 40 veces el tiempo real facilitan el despliegue en dispositivos con recursos limitados.
- Atención al cliente en nepalí: junto con un modelo de lenguaje posterior, las transcripciones de la conversación pueden alimentar sistemas de enrutamiento o extracción de información; el modelo ASR aporta la transcripción de la llamada en tiempo real.
- Búsqueda por voz en catálogos o sistemas internos: el reconocimiento en streaming permite convertir consultas habladas en texto para búsqueda en aplicaciones locales.
- Sistemas de accesibilidad para hablantes de nepalí: entrada por voz en herramientas de productividad o correo sin conexión, gracias a la licencia CC BY 4.0 que permite uso comercial con atribución.
- Integración en pipelines de procesamiento por lotes: con ONNX Runtime en Python o C++, se pueden procesar grandes volúmenes de audio en nepalí en servidores CPU sin requerir GPU.

## Benchmarks y rendimiento
Los resultados publicados en la model card son WER (%) normalizado estricto sobre particiones de test en nepalí no vistas, con normalización de texto idéntica entre sistemas. Menor es mejor.

| Conjunto | Clips de test | WER voraz | WER haz + LM 3-gramas | CER haz + LM |
|---|---:|---:|---:|---:|
| OpenSLR54 test | 1.518 | 20,84 % | 19,89 % | 6,34 % |
| FLEURS (ne_np) | 726 | 33,65 % | 31,96 % | 11,60 % |
| Common Voice 17 | 283 | 34,35 % | 32,67 % | 9,26 % |
| IndicVoices (text-disjoint) | 2.181 | 35,90 % | 34,79 % | 13,35 % |
| IndicVoices (official valid) | 125 | 36,45 % | 34,53 % | 14,55 % |

No se han publicado comparativas con otros modelos en la información disponible. Como dato de rendimiento computacional, la model card indica que el modelo calcula fragmentos de 320 ms en aproximadamente 7,9 ms, unas 40 veces más rápido que el tiempo real en CPU.

## Requisitos de hardware
- Inferencia en CPU: el modelo en INT8 (31 MB) procesa fragmentos de streaming en aproximadamente 7,9 ms, unas 40 veces más rápido que el tiempo real, por lo que no requiere GPU.
- VRAM estimada para inferencia: no disponible; el peso del modelo (31 MB) cabría holgadamente en cualquier GPU, pero no se publican requisitos de VRAM.
- GPU recomendadas: no disponible; al ser un modelo de 27,7 M de parámetros en ONNX de 31 MB, cualquier GPU o CPU moderna puede ejecutarlo.
- Compatibilidad con GPU consumer: sí, cualquier GPU consumer puede ejecutar el modelo por su tamaño, aunque la model card no especifica GPU concretas.
- Opciones de despliegue: ONNX Runtime en Python, C++ y Node.js, y ONNX Runtime Web en navegador. La inferencia offline usa model.int8.onnx; la de streaming usa model.stream.int8.onnx.
- Latencia y throughput: aproximadamente 7,9 ms por fragmento de 320 ms en CPU (unas 40 veces tiempo real); no se publican cifras de throughput global ni de latencia en GPU.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos comparativos con otros modelos ASR en nepalí (parámetros, contexto, rendimiento o licencia). La model card solo aporta resultados propios sobre OpenSLR54, FLEURS, Common Voice 17 e IndicVoices sin comparar con sistemas externos.

| Modelo | Parametros | Contexto/streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shrota Tiny v9 | 27,7 M | 320 ms streaming | WER 19,89 % (OpenSLR54) | CC BY 4.0 | ONNX + GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Idioma único: solo reconoce nepalí; no hay soporte multilingüe ni de otros idiomas indoeuropeos o de India.
- Riesgo de alucinación y errores: el WER oscila entre el 19,89 % (OpenSLR54) y el 34,79 % (IndicVoices text-disjoint), por lo que la calidad de transcripción presenta errores notables en condiciones reales y con acentos o dominios no vistos.
- Sensibilidad a la normalización y al audio de entrada: requiere audio mono a 16 kHz y las estadísticas CMVN del repositorio; el uso de features distintas produce errores de reconocimiento.
- Contexto limitado: el streaming mantiene 32 fragmentos de contexto izquierdo (fragmentos de 320 ms) y no se ha verificado su rendimiento en grabaciones de duración muy larga.
- Sesgos no documentados: la model card no detalla sesgos de género, dialectales ni de dominio; las particiones de evaluación muestran degradación en datasets con mayor diversidad.
- Requisito de atribución para uso comercial: la licencia CC BY 4.0 permite uso, conversión, ajuste fino y uso comercial siempre que se acredite a Shrota por Nikit Hamal (https://github.com/NikitHamal/asr) y se indique qué se ha modificado.
- Detalles de entrenamiento ausentes: no se publican horas de audio, composición del dataset ni técnicas de regularización o ajuste fino, lo que dificulta estimar la robustez fuera de los conjuntos de evaluación.
- Repositorio con poca tracción: 41 descargas y ninguna valoración en el Hub, y creación el 20 de diciembre de 2026, por lo que la madurez y el soporte de la comunidad son limitados.
- Recursos dependientes: para obtener la decodificación con modelo de lenguaje hay que cargar el archivo lm.bin.gz (29,61 MB) y gestionar la búsqueda de prefijos; la decodificación voraz es más ligera pero con mayor WER.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NikitHamal/shrota-tiny-v9
- Repositorio de referencia: https://github.com/NikitHamal/asr
- Demo en vivo: https://nikithamal.github.io/asr/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
