# WindyTranslate/phonepack-de-en

## Resumen

phonepack-de-en es un paquete de traduccion automatica aleman-ingles pensado para ejecucion en dispositivo (on-device), derivado del modelo WindyTranslate/translate-de-en en su revision `fb6f91b`. Lo publica WindyTranslate (Windstorm Labs) y consiste en los mismos pesos convertidos a formato ONNX y cuantizados a int8, con una unica copia compartida del embedding almacenada en `embed.bin`. El paquete completo ocupa 80,1 MB y el repositorio 0,1 GB, con todos los ficheros, sumas sha256, regla de tokenizacion y ajustes de decodificacion declarados en `pack.json`.

El modelo resuelve traduccion bidireccional limitada al par de idiomas aleman e ingles, sin dependencia de servidor ni conectividad, para el modo offline de la aplicacion Windy Traveler. Su relevancia actual es practica: demuestra como llevar un modelo de traduccion neuronal a un runtime movil con menos de 100 MB y calidad verificada en FLORES-200 devtest (chrF++ 64,81 y spBLEU 44,79 con beam 4, sobre las 1.012 frases del conjunto). Incluye `test_vectors.json` con 20 frases del devtest y sus token ids y salidas esperadas para validar cualquier port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de OPUS-MT; sin detalle adicional en la informacion disponible) |
| Parametros totales | No disponible (el paquete pesa 80,1 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con cuantizacion int8, embedding compartido en `embed.bin` |

## Arquitectura y entrenamiento

La informacion disponible indica que este paquete reutiliza los pesos de WindyTranslate/translate-de-en, que a su vez deriva del modelo OPUS-MT Helsinki-NLP/opus-mar-de-en de la Universidad de Helsinki. Windstorm Labs modifico los pesos originales y, en esta version, los convirtio a ONNX y los cuantizo a int8. No se detallan cambios de arquitectura respecto al modelo base, numero de capas, dimensiones de atencion ni longitud de contexto.

No se publica informacion sobre el conjunto de datos de entrenamiento, numero de tokens, composicion del corpus, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo unico documentado a nivel de entrenamiento y evaluacion es que el modelo traduce entre aleman e ingles y que su calidad se ha medido en FLORES-200 devtest con beam 4.

## Capacidades

- Traduccion automatica de aleman a ingles y de ingles a aleman.
- Ejecucion offline en dispositivo mediante ONNX en int8, sin servidor ni conexion a internet.
- Descodificacion configurable: los ajustes de decodificacion (incluido beam 4 en la medicion publicada) se declaran en `pack.json`.
- Tokenizacion reproducible: el paquete incluye la regla de tokenizacion necesaria para el runtime.
- Verificacion de ports: `test_vectors.json` contiene 20 frases de devtest con token ids y salidas esperadas.
- No se documentan tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Modo offline de una aplicacion de viaje (Windy Traveler): traducir frases y textos de interfaz entre aleman e ingles sin cobertura de red, usando un paquete de 80,1 MB que cabe en el almacenamiento de un movil.
- Traduccion de mensajes en aplicaciones de mensajeria: integrar el ONNX en el cliente para traducir conversaciones de aleman a ingles localmente, evitando enviar el texto a un servidor y cumpliendo requisitos de privacidad.
- Asistencia en aeropuertos y transporte: traduccion de carteles, avisos y textos cortos desde una aplicacion movil o un dispositivo dedicado, donde la latencia de red no es fiable.
- Traduccion de contenidos de producto y documentacion breve: procesar lotes de titulos, descripciones y avisos de aleman a ingles en un pipeline local, con revision humana posterior.
- Preprocesado para otras etapas de un pipeline NLP: normalizar texto aleman a ingles antes de indexar, moderar o clasificar, con coste de ejecucion muy bajo.
- Validacion de ports a nuevos runtimes: emplear `test_vectors.json` (20 frases con token ids y salidas esperadas) para comprobar la correccion de una implementacion del runtime ONNX.

## Benchmarks y rendimiento

| Conjunto | Metrica | phonepack-de-en (ONNX int8, beam 4) | CTranslate2 int8 del mismo modelo | spBLEU |
|---|---|---|---|---|
| FLORES-200 devtest (1.012 frases) | chrF++ | 64,81 | 64,75 | 44,79 |

La quality al está en el mismo nivel que el modelo del que procede; el paquete ONNX int8 obtiene 0,06 puntos mas de chrF++ que la conversion a CTranslate2 int8 sobre el mismo modelo. No se publican MMLU, HumanEval, GSM8K ni resultados paar otros benchmarks al no ser un modelo de proposito general.

## Requisitos de hardware

- VRAM/RAM de inferencia: el paquete pesa 80,1 MB en int8, por lo que el peso en memoria de los tensores es inferior a 100 MB; la memoria total necesaria depende del runtime ONNX (no cuantificada en la informacion disponible).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y dispositivos moviles con ONNX.
- GPU de consumo: no se requiere GPU; cabe en CPU de escritorio, moviles y dispositivos embebidos.
- Opciones de despliegue: runtime ONNX (onnxruntime, ONNX Runtime Mobile). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato ONNX de este paquete.
- Latencia y throughput: no disponibles. La unica medicion publicada es de calidad (chrF++ 64,81, spBLEU 44,79, beam 4).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Idiomas | Calidad | Licencia |
|---|---|---|---|---|---|
| phonepack-de-en (este) | ONNX int8 | 80,1 MB | de, en | FLORES-200 devtest chrF++ 64,81; spBLEU 44,79 (beam 4) | Apache-2.0 |
| WindyTranslate/translate-de-en | No disponible | No disponible | de, en | Mismo modelo del que procede el paquete; no se publica metrica propia en la informacion | Apache-2.0 |
| Conversion CTranslate2 int8 del mismo modelo | CTranslate2 int8 | No disponible | de, en | FLORES-200 devtest chrF++ 64,75 | Apache-2.0 |
| Helsinki-NLP/opus-mt-de-en | Modelo OPUS-MT original | No disponible | de, en | No disponible en la informacion | Apache-2.0 |

## Limitaciones y advertencias

- La propia model card advierte que la traduccion automatica necesita revision humana para cualquier contenido relevante.
- Solo cubre aleman e ingles; no hay soporte para otros idiomas.
- No se ha documentado la longitud maxima de entrada ni el comportamiento con textos largos.
- No se publican datos de sesgos, dominios de entrenamiento ni tasas de alucinacion; al ser un modelo de traduccion, puede producir terminologia incorrecta o inventar contenido en textos legales, medicos o tecnicos.
- El paquete llega a digiti de una app concreta (Windy Traveler); la model card no detalla la version de runtime ONNX, operadores ni layout requeridos por el pack.
- Licencia Apache-2.0 con obligaciones de atribucion: incluye el aviso textual obligatorio sobre Helsinki-NLP/opus-mt-de-en y Windstorm Labs; deben mantenerse en cualquier redistribucion.
- Es un port cuantizado (int8) y convertido (ONNX) de los pesos: cambios futuros de la revision del modelo base no se reflejan automaticamente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/WindyTranslate/phonepack-de-en
- Modelo base: https://huggingface.co/WindyTranslate/translate-de-en
- Pagina del modelo base en el sitio del autor: https://windytranslate.com/models/translate-de-en
- Windstorm Labs: https://windstormlabs.com
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
