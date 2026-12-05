# olaverse/YellowMIST-Switch-1.0-AP

## Resumen

YellowMIST-Switch-1.0-AP es un modelo de identificacion de idioma a nivel de palabra disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que un hablante alterna entre una lengua local y otra dominante (tipicamente ingles) a mitad de frase. Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. Es un modelo diminuto de 15 millones de parametros (15.040.640 exactos segun los pesos en safetensors) construido sobre el encoder de caracteres YellowMIST-Encoder-15M-AP, afinado para etiquetar cada caracter con un idioma y promediar la prediccion por palabra.

Su relevancia reside en dos decisiones de diseno: opera a nivel de caracter, por lo que no depende de un tokenizador y resiste erratas, ausencia de tildes o jerga; y esta pensado para ejecucion en dispositivo (on-device) mediante ONNX Runtime en CPU, con un repositorio de solo 0,3 GB. Esta variante concreta cubre el grupo Asia-Pacifico en escritura latina, con 111 idiomas mas una clase `other` para numeros, puntuacion y simbolos.

El modelo resuelve un problema practico de las aplicaciones multilingues: saber que idioma tiene cada palabra de un mensaje mixto para poder aplicar correccion, traduccion selectiva, resaltado o analisis linguistico. No es un modelo generativo ni un LLM: es un clasificador de tokens (pipeline `token-classification`) orientado a un unico cometido muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) afinado para etiquetado por caracter, agregado por palabra |
| Parametros totales | 15.040.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | INT8 (se distribuye `model.int8.onnx`); pesos en safetensors en precision original |
| Idiomas soportados | 111 idiomas de Asia-Pacifico en escritura latina, mas `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de YellowMIST-Encoder-15M-AP, un encoder de caracteres de 15 millones de parametros. Sobre esa base se realiza un ajuste fino con una etiqueta por caracter; la prediccion final por palabra se obtiene promediando los logits de los caracteres que la componen. Al trabajar sobre caracteres, el modelo no necesita vocabulario subword y tolera variaciones ortograficas, ausencia de marcas tonales y erratas.

El entrenamiento consta de 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mixtos son texto en una lengua principal con islas de una o dos palabras de otra lengua (mayoritariamente ingles, el patron real mas comun); el resto alterna tramos de palabras entre dos idiomas, y un 30% de los ejemplos son monolingues. Las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles comparando la frecuencia de cada palabra en ingles frente a la lengua del parrafo, en lugar de asignar la lengua del contexto. Los idiomas se muestrean en proporcion al tamano de su texto elevado a la potencia 0,3, de modo que las lenguas muy pequenas no se sobre-representan. Se anade ruido de estilo chat: minusculas, sin puntuacion y, en grupos de escritura latina, sin marcas tonales. Todo el texto de entrenamiento procede del corpus YellowMIST; los conjuntos LinCE se usan solo como prueba.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo, con una etiqueta por palabra.
- Etiquetado por caracter internamente, lo que le permite manejar erratas, jerga y ortografia no estandar.
- Cobertura de 111 idiomas de Asia-Pacifico en escritura latina, mas la clase `other` para digitos, puntuacion y simbolos.
- Funcionamiento en dispositivo mediante ONNX Runtime en CPU, sin GPU.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Posibilidad de restringir la prediccion a un conjunto de idiomas conocidos (`langs`), lo que aumenta notablemente la precision.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Correccion ortografica selectiva en apps de mensajeria: el modelo etiqueta cada palabra para que el corrector solo actue sobre las palabras de la lengua local y no sobre las incrustaciones en ingles, evitando falsos positivos.
- Traduccion selectiva de islas linguisticas: en un chat donde el usuario escribe en indonesio con palabras en ingles, el modelo permite traducir solo los terminos en ingles y dejar intacto el resto.
- Analisis linguistico de corpus code-switched: investigadores pueden medir la proporcion de cambio de codigo y localizar los puntos de conmutacion (switch points) en conversaciones reales recogidas en campo.
- Modulos de accesibilidad y lectura asistida: resaltar visualmente cada idioma con un color distinto para usuarios que aprenden una segunda lengua o que procesan mensajes mixtos.
- Enrutamiento en pipelines de PLN: decidir a que modelo o corrector derivar cada palabra o tramo segun su idioma detectado antes de aplicar analisis morfologico o sintactico.
- Procesamiento en el dispositivo de mensajes de chat: al ejecutarse en CPU con un modelo de 0,3 GB, puede integrarse en aplicaciones moviles o de escritorio sin enviar texto a un servidor, lo que ayuda con la privacidad.
- Etiquetado previo en tareas de mineria de opiniones multilingue: separar palabras por idioma antes de aplicar analizadores de sentimiento especificos de cada lengua.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Conjunto | Metrica | Resultado |
|---|---|---|
| Texto mixto sintetico (documentos reservados) | Precision por palabra | 90,1% |
| Texto mixto sintetico (documentos reservados) | F1 de punto de conmutacion | 0,789 |
| Mensajes etiquetados a mano, idiomas indicados | Precision por palabra | 77,9% |
| Mensajes etiquetados a mano, idiomas indicados | F1 de punto de conmutacion | 0,526 |
| Mensajes etiquetados a mano, idiomas indicados | Mensaje completo correcto | 25,0% |
| Mensajes etiquetados a mano, sin pista de idiomas | Precision por palabra | 38,2% |
| Mensajes etiquetados a mano, sin pista de idiomas | F1 de punto de conmutacion | 0,471 |
| Mensajes etiquetados a mano, sin pista de idiomas | Mensaje completo correcto | 8,3% |

Comparacion con el identificador de idioma LID-608 sobre conjuntos de validacion LinCE (precision por palabra):

| Par | Este modelo (restringido al par) | LID-608 (restringido al par) | Este modelo (abierto) | LID-608 (abierto) |
|---|---|---|---|---|
| Hindi-Ingles (romanizado) | 94,1% | 88,4% | 58,1% | 50,5% |
| Nepali-Ingles | 84,2% | 90,0% | 72,4% | 40,1% |

El conjunto de mensajes etiquetados a mano es muy pequeno (12 mensajes), por lo que el autor advierte que variaciones de pocos puntos deben tratarse como ruido.

## Requisitos de hardware

- Inferencia en CPU: el modelo se ejecuta con ONNX Runtime en CPU, sin necesidad de GPU.
- VRAM estimada: no requiere VRAM; el modelo INT8 ocupa del orden de decenas de MB en memoria.
- GPU recomendadas: no aplica; no esta pensado para GPU.
- Cabe en cualquier dispositivo consumer: moviles, portatiles y equipos de escritorio, dado el tamano del repositorio (0,3 GB) y los 15 millones de parametros.
- Opciones de despliegue: libreria `yellowmist` (Python, JavaScript y CLI), o directamente ONNX Runtime cargando `model.int8.onnx`, `onnx.json` y `vocab.json`.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible; el diseno on-device sugiere latencias bajas para entradas de hasta unos 250 caracteres por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-AP | 15,04 M | ~250 caracteres por llamada | Identificacion de idioma por palabra, on-device, 111 idiomas AP | Apache 2.0 | Hugging Face, libreria yellowmist |
| LID-608 (referencia del autor) | No disponible | No disponible | Identificador de idioma por palabra usado como linea base | No disponible | No disponible |
| YellowMIST-Encoder-15M-AP (modelo base) | 15 M | No disponible | Encoder de caracteres sin ajuste para code-switching | Apache 2.0 | Hugging Face |

No se dispone de datos publicados de otros modelos comparables de identificacion de idioma por palabra en el mismo rango de tamano dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La precision cae drasticamente cuando no se indica el conjunto de idiomas del usuario: del 77,9% al 38,2% en los mensajes etiquetados a mano. Se recomienda encarecidamente pasar `langs`.
- El conjunto de evaluacion manual es muy pequeno (12 mensajes), por lo que las metricas tienen alta incertidumbre.
- La ventana de entrada es de aproximadamente 250 caracteres por llamada; textos mas largos requieren troceado.
- En el par Nepali-Ingles restringido al par, el modelo queda por debajo de la linea base LID-608 (84,2% frente a 90,0%).
- La cobertura se limita a 111 idiomas de Asia-Pacifico en escritura latina; no cubre otras regiones ni otras escrituras en esta variante.
- No se han publicado analisis de sesgos en la informacion disponible.
- Riesgo de confusion entre lenguas cercanas o con ortografia solapada, especialmente en modo abierto.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene validar el rendimiento en el dominio concreto antes de desplegar en produccion.
- El modelo solo clasifica idioma por palabra; no genera texto ni realiza otras tareas de PLN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-AP
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AP
