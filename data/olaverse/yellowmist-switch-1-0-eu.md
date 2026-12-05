# olaverse/YellowMIST-Switch-1.0-EU

## Resumen

YellowMIST-Switch-1.0-EU es un modelo de identificacion de idioma a nivel de palabra (token classification) disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas idiomas dentro de la misma frase. Lo desarrolla olaverse y cubre 120 lenguas europeas en escritura latina, ademas de una etiqueta `other` para numeros, puntuacion y simbolos.

El modelo se construye como un fine-tuning de `olaverse/YellowMIST-Encoder-15M-EU`, un encoder de caracteres de aproximadamente 15 millones de parametros. Al operar a nivel de caracter en lugar de subpalabras, es robusto ante errores tipograficos, ausencia de tildes, abreviaturas y ortografias informales, algo habitual en conversaciones reales.

Su relevancia practica reside en el despliegue en dispositivo (on-device): con 15M de parametros y una version cuantizada a int8 en ONNX Runtime, puede ejecutarse en CPU sin GPU, lo que lo hace apto para aplicaciones moviles, navegador o entornos con recursos limitados que necesitan detectar el idioma de cada palabra en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) afinado para token classification |
| Parametros totales | 15.027.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la model card recomienda hasta ~250 caracteres por llamada |
| Tipos de cuantizacion | int8 (ONNX, `model.int8.onnx`); pesos safetensors en el repo |
| Idiomas soportados | 120 lenguas europeas en escritura latina (als, ang, arb, ast, bar, bos, bre, cat, ces, cor, cos, crh, csb, cym, dan, deu, ell, eng, epo, eus, fao, fin, fra, fry, fur, gla, gle, glg, glv, hrv, hsb, hun, isl, ita, lad, lat, lit, lld, lmo, ltz, lvs, mlt, nds, nld, nno, nob, oci, pol, por, rmy, roh, rom, ron, rus, scn, sco, slk, slv, spa, srd, srp, swe, tur, vec, vls, wln, zea, entre otras) mas `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye `model.int8.onnx`), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parametros y se afina con una etiqueta por caracter, que luego se promedia por palabra para obtener la prediccion final. Esta decision de diseno evita depender de un tokenizador de subpalabras y permite procesar ortografias no normalizadas, jerga, faltas de tilde y errores de tecleo sin degradacion del tokenizador.

El entrenamiento consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La composicion de los ejemplos mezcla tres patrones: la mitad son texto en un idioma principal con islas de una o dos palabras en otro idioma (habitualmente ingles, el patron real mas comun), el resto alternan tramos de palabras entre dos lenguas, y un 30% de los ejemplos son monolingues. Las lenguas se muestrean en proporcion al tamano de su corpus elevado a la potencia 0,3, lo que evita que las lenguas minoritarias se predigan en exceso como las mayoritarias. Las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles comparando su frecuencia relativa en ambos idiomas, en lugar de heredar la etiqueta del parrafo. Se introdujo ruido de estilo chat (minusculas, sin puntuacion, tildes ausentes) y los conjuntos LinCE se reservaron exclusivamente como test.

## Capacidades

- Identificacion del idioma a nivel de palabra en texto multilingue con cambio de codigo intraoracional.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Robustez ante variacion ortografica: funciona con caracteres, por lo que tolera errores tipograficos, ausencia de diacriticos y escritura informal.
- Etiquetado de numeros, puntuacion y simbolos bajo la clase `other`.
- Restriccion opcional del conjunto de lenguas candidatas (`langs`) para mejorar la precision cuando se conocen los idiomas del usuario.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Ejecucion en CPU mediante ONNX Runtime, incluida la version int8.
- Integracion con las librerias `yellowmist` en Python, JavaScript y CLI.

## Casos de uso

- Moderacion y enrutado en chats multilingues: el modelo etiqueta cada palabra con su idioma, lo que permite dirigir mensajes al equipo o al motor de traduccion adecuado segun la lengua dominante de cada fragmento.
- Atencion al cliente con cambio de codigo: en paises donde los usuarios mezclan lengua local e ingles o frances, el modelo identifica que palabras estan en cada idioma para activar respuestas o plantillas en la lengua correcta.
- Preprocesamiento para traduccion automatica: separar los segmentos por idioma antes de enviarlos a un traductor permite evitar que el motor traduzca fragmentos ya escritos en el idioma destino.
- Analitica de uso linguistico: medir la proporcion de palabras en cada lengua en conversaciones de una aplicacion permite estudiar patrones de cambio de codigo y preferencias linguisticas por region.
- Correccion y normalizacion ortografica: al conocer el idioma de cada palabra se pueden aplicar reglas de acentuacion, mayusculas o diccionarios especificos por lengua.
- Aplicaciones moviles y de navegador sin GPU: con 15M de parametros y ONNX int8, el modelo cabe en dispositivo y puede ejecutarse en tiempo real sin enviar texto a un servidor, lo que ayuda con la privacidad.
- Filtrado de contenido y deteccion de idioma en foros: identificar palabras en lenguas no permitidas o no soportadas dentro de mensajes mayoritariamente en otro idioma.

## Benchmarks y rendimiento

| Prueba | Metrica | Resultado |
|---|---|---|
| Texto mixto sintetico (documentos no vistos) | Precision por palabra | 90,8% |
| Texto mixto sintetico (documentos no vistos) | F1 de puntos de cambio | 0,816 |
| Mensajes etiquetados a mano, lenguas indicadas | Precision por palabra | 92,3% |
| Mensajes etiquetados a mano, lenguas indicadas | F1 de puntos de cambio | 0,875 |
| Mensajes etiquetados a mano, lenguas indicadas | Mensaje completo correcto | 80,0% |
| Mensajes etiquetados a mano, sin pista | Precision por palabra | 86,5% |
| Mensajes etiquetados a mano, sin pista | F1 de puntos de cambio | 0,909 |
| Mensajes etiquetados a mano, sin pista | Mensaje completo correcto | 70,0% |
| LinCE espanol-ingles (par restringido) | Precision por palabra | 95,2% (vs 88,8% de LID-608) |
| LinCE espanol-ingles (abierto) | Precision por palabra | 88,4% (vs 47,4% de LID-608) |

El conjunto de mensajes etiquetados a mano es pequeno, por lo que la model card advierte que variaciones de pocos puntos deben interpretarse como ruido. La comparacion con LID-608 en LinCE muestra una mejora sustancial, especialmente en el modo abierto (88,4% frente a 47,4%).

## Requisitos de hardware

- Inferencia en CPU: el modelo cuantizado a int8 en ONNX Runtime esta pensado para ejecutarse sin GPU.
- VRAM estimada: no aplica en CPU; en GPU, con 15M de parametros, la huella de pesos es de decenas de MB (unos 15 MB en int8 y unos 60 MB en fp32), mas activaciones minimas.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura si se desea.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles y navegador.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` (Python, JavaScript, CLI), PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| YellowMIST-Switch-1.0-EU | 15M | ~250 caracteres por llamada | Encoder de caracteres, LID por palabra, on-device | Apache 2.0 |
| LID-608 (referencia de la model card) | no disponible | no disponible | Identificador de idioma por palabra | no disponible |
| YellowMIST-Encoder-15M-EU (modelo base) | 15M | no disponible | Encoder de caracteres base | Apache 2.0 |

La model card solo proporciona comparacion directa con LID-608 en los conjuntos LinCE; no se dispone de datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El conjunto de evaluacion con mensajes etiquetados a mano es pequeno; los resultados deben tomarse con cautela.
- Cubre exclusivamente lenguas europeas en escritura latina; no soporta otras escrituras ni lenguas fuera de ese grupo.
- La ventana practica recomendada es de aproximadamente 250 caracteres por llamada, lo que limita el procesamiento de documentos largos en una sola pasada.
- El rendimiento mejora notablemente cuando se indican las lenguas del usuario (`langs`); sin pista, la precision por palabra cae del 92,3% al 86,5% en el conjunto manual.
- Posible confusion entre lenguas cercanas o minoritarias con pocos datos de entrenamiento.
- Riesgo de etiquetado incorrecto de palabras ambiguas o prestamos lexicos integrados en la lengua principal.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos del corpus YellowMIST si se redistribuye el modelo.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-EU
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-EU
- Cuaderno de fine-tuning: enlace truncado en la model card (`https://gi...`), no disponible completo en la informacion proporcionada.
