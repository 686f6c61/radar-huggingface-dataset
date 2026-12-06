# udgamlabs/Paar-en-gu

## Resumen

Paar English → Gujarati es un modelo de traducción automática neuronal desarrollado por Udgam Labs que traduce del inglés al guyaratí. Con 17,3 millones de parámetros, es un modelo Marian de tamaño muy reducido, destilado a partir de IndicTrans2 dist-200M, pensado para ejecutarse de forma totalmente offline en CPU convencional o incluso dentro de un navegador web mediante transformers.js. Su propuesta de valor es clara: ofrecer traducción de calidad razonable con una huella mínima (17,7 MB en int8) y una latencia de aproximadamente 34 ms por frase en un solo núcleo.

El modelo forma parte de una familia de doce pares inglés → lengua índica publicados por el mismo autor, todos con la misma arquitectura y enfoque de destilación. Está entrenado sobre frases en inglés traducidas por IndicTrans2 dist-200M y utiliza el corpus ai4bharat/IndicCorpV2 como fuente de datos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en la combinación de tamaño extremo, licencia permisiva y despliegue ubicuo: puede integrarse en aplicaciones de escritorio, extensiones de navegador o dispositivos de bajos recursos donde un modelo de traducción de cientos de millones de parámetros sería inviable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 17.170.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 127 piezas de SentencePiece por entrada (truncado) |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2 y ONNX) |
| Idiomas soportados | inglés (en), guyaratí (gu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, CTranslate2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder estándar para traducción automática, con tokenizador SentencePiece. Cuenta con 17,3 millones de parámetros, lo que lo sitúa en la categoría de modelos ultraligeros. El entrenamiento se basa en destilación: el modelo aprendió a partir de frases en inglés que IndicTrans2 dist-200M (211,8 millones de parámetros) había traducido al guyaratí, usando el corpus ai4bharat/IndicCorpV2 como fuente de datos. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no reside en la arquitectura, sino en la ingeniería de despliegue: se ofrecen builds optimizados en CTranslate2 int8 y ONNX int8 para transformers.js, con una degradación mínima respecto a los pesos fp32 (0,03 chrF++ en FLORES+ para CTranslate2, 0,06 chrF++ para ONNX). El modelo se evaluó con decodificación greedy (`num_beams=1`); no se probó búsqueda por haz.

## Capacidades

- Traducción de texto del inglés al guyaratí, una frase por entrada.
- Ejecución offline en CPU de un solo núcleo con latencia de aproximadamente 34 ms por frase.
- Despliegue en navegador web mediante transformers.js y ONNX int8 (28,7 MB descargados una vez).
- Integración con CTranslate2 para inferencia optimizada en CPU.
- Compatibilidad con la librería transformers de Hugging Face (MarianMTModel).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par inglés-guyaratí.

## Casos de uso

- Traducción en extensiones de navegador: el modelo puede ejecutarse íntegramente en el cliente mediante transformers.js, traduciendo contenido web del inglés al guyaratí sin enviar datos a servidores externos, gracias a sus 28,7 MB en int8.
- Aplicaciones de escritorio offline: herramientas de productividad o lectores de documentos que necesiten traducción integrada pueden incorporar el modelo con CTranslate2 int8 y funcionar sin conexión en equipos de bajos recursos.
- Atención al cliente en guyaratí: un sistema de soporte puede traducir respuestas generadas en inglés a guyaratí en tiempo real (34 ms por frase), manteniendo conversaciones fluidas con usuarios que prefieren ese idioma.
- Traducción de documentación técnica: pipelines de localización que procesen grandes volúmenes de texto pueden dividir párrafos en frases y traducirlos por lotes con el build de CTranslate2, aprovechando el bajo coste computacional.
- Dispositivos embebidos y IoT: con 17,7 MB en int8, el modelo cabe en dispositivos con memoria limitada para ofrecer traducción local en kioscos, terminales de autoservicio o asistentes de voz.
- Preprocesamiento en pipelines de datos: investigadores que trabajen con corpus en guyaratí pueden usar el modelo para generar traducciones preliminares o aumentar datos de entrenamiento de forma masiva y económica.
- Aplicaciones educativas: herramientas de aprendizaje de idiomas que necesiten traducciones rápidas y offline de frases cotidianas, con la advertencia de que las salidas no han sido revisadas por hablantes nativos.

## Benchmarks y rendimiento

Los resultados publicados por el autor emplean chrF++ (mayor es mejor), con NFC en ambos lados y el mismo conjunto de frases para todos los sistemas. Las diferencias son pareadas con 1.000 remuestreos bootstrap e intervalos de confianza del 95%, medidas entre el 3 y el 16 de noviembre de 2026.

| Conjunto de prueba (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (17,1 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 53,21 | 53,95 | no disponible | 52,55 |
| IN22-Conv | no disponible | no disponible | no disponible | diferencia de 2,11 a favor de Paar |

El modelo supera al modelo offline de Firefox en 0,66 chrF++ en FLORES+ y en 2,11 en IN22-Conv (conversación cotidiana). Queda por detrás de indicMT en 0,74 chrF++ en FLORES+ y 0,52 en IN22-Conv, pese a que indicMT es aproximadamente 8,6 veces mayor en descarga. No se dispone de resultados completos de IndicTrans2 dist-200M en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en fp32; aproximadamente 20 MB en int8. Cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: transformers (PyTorch), CTranslate2 (int8), ONNX Runtime / transformers.js (navegador y Node), llama.cpp no aplica (no es un modelo GGUF).
- Latencia: aproximadamente 34 ms por frase en un núcleo de Mac mini con el build int8 de CTranslate2.
- Throughput: no disponible de forma agregada; depende del número de núcleos y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES+ (chrF++) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Paar English → Gujarati | 17,3M | 127 piezas | 53,21 | Apache 2.0 | Hugging Face, CTranslate2, ONNX |
| indicMT | 153,8M | no disponible | 53,95 | no disponible | no disponible |
| IndicTrans2 dist-200M | 211,8M | no disponible | no disponible | no disponible | no disponible |
| Modelo offline de Firefox | 17,1 MB | no disponible | 52,55 | no disponible | Integrado en Firefox |

Paar ofrece el mejor equilibrio tamaño-calidad de la comparativa: supera al modelo de Firefox con un tamaño similar y se acerca a indicMT pese a ser 8,6 veces más pequeño en descarga. IndicTrans2 dist-200M es el modelo profesor del que se destiló Paar y sirve como referencia de calidad máxima, aunque con un coste computacional muy superior.

## Limitaciones y advertencias

- Solo traduce del inglés al guyaratí; no soporta la dirección inversa ni otros idiomas.
- Procesa una frase por entrada; es necesario dividir párrafos en frases antes de la inferencia. Las entradas se truncan a 127 piezas.
- Las salidas de ejemplo incluidas en la model card contienen errores gramaticales y de sentido (por ejemplo, "by 6:15" traducido como દ્વારા, "by means of", y el verbo "dies" aplicado a una batería como si fuera una persona). Ningún hablante nativo ha revisado las traducciones.
- Riesgo de alucinación y de traducciones literales en expresiones idiomáticas, horarios y formatos numéricos.
- No se han publicado evaluaciones de sesgo; al ser un modelo destilado de IndicTrans2, puede heredar sesgos presentes en los datos de origen.
- La decodificación evaluada es greedy; no se probó búsqueda por haz, por lo que el rendimiento con otras estrategias es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad en dominios especializados.
- No es adecuado para traducción de documentos largos sin segmentación previa ni para tareas que requieran razonamiento o contexto extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-gu
- Demo en navegador: https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning: https://github.com/udgamlabs/paar
- Página del proyecto: https://udgamlabs.com/models/paar
- Corpus de entrenamiento: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia (arXiv:2305.16307): https://arxiv.org/abs/2305.16307
- Modelos hermanos de la familia Paar: enlaces a los doce pares inglés → lengua índica disponibles en la model card del autor.
