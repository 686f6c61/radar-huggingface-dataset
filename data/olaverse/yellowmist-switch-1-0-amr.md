# olaverse/YellowMIST-Switch-1.0-AMR

## Resumen

YellowMIST-Switch-1.0-AMR es un modelo de identificacion de idioma a nivel de palabra disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas idiomas dentro de una misma frase. Lo desarrolla olaverse y esta especializado en el grupo regional de las Americas en escritura latina, cubriendo 42 idiomas, muchos de ellos indigenas americanos y criollos (nahuatl, quechua, guarani, mapudungun, haitiano, papiamento, etc.), ademas del ingles y el frances como lenguas de contacto habituales.

El modelo es un encoder de caracteres de aproximadamente 15 millones de parametros, afinado a partir de `olaverse/YellowMIST-Encoder-15M-AMR`. La tarea es token-classification: asigna una etiqueta de idioma a cada caracter y luego promedia las puntuaciones por palabra, de modo que funciona con cualquier ortografia, incluidas faltas de tono, abreviaturas de chat y errores tipograficos, sin depender de un tokenizador subword.

Su relevancia practica radica en que es un modelo diminuto pensado para ejecucion en dispositivo (ONNX Runtime sobre CPU), con licencia Apache 2.0 y pesos exportados a ONNX en int8. Esto lo hace adecuado para integrarse en aplicaciones moviles o de escritorio que necesitan detectar el idioma de cada palabra en tiempo real sin enviar texto a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de caracter (base: YellowMIST-Encoder-15M-AMR) |
| Parametros totales | 15.035.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun el ejemplo de uso del autor) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos safetensors en el repo |
| Idiomas soportados | 42 idiomas: agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap, mas etiqueta `other` para numeros, puntuacion y simbolos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (incluida version int8), vocab.json, onnx.json |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parametros y se afina como clasificador por caracter: cada caracter recibe una etiqueta de idioma y la prediccion final por palabra se obtiene promediando las puntuaciones de sus caracteres. Esta decision de diseno elimina la dependencia de un tokenizador subword y hace que el modelo sea robusto ante variaciones ortograficas, marcas de tono ausentes y abreviaturas informales tipicas de la mensajeria.

El entrenamiento consistio en 6.000 pasos de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclados son texto en un idioma principal con islas de una o dos palabras de otro idioma (mayoritariamente ingles), que es el patron real mas frecuente; el resto alterna tramos de palabras entre dos idiomas, y un 30% de los ejemplos son monolingues. Las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles mediante comparacion de frecuencias relativas del termino en cada idioma, en lugar de asignarles el idioma del parrafo. Los idiomas se muestrean en proporcion al tamano de su texto elevado a 0,3, lo que evita que las lenguas minoritarias se predigan con la misma frecuencia que las mayoritarias. Se introdujo ruido de estilo chat (minusculas, ausencia de puntuacion y de marcas de tono) durante el entrenamiento.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Funcionamiento con cualquier ortografia: no depende de tokenizador, tolera errores tipograficos y falta de diacriticos.
- Etiquetado de numeros, puntuacion y simbolos bajo la clase `other`.
- Filtrado por lista de idiomas candidatos (`langs`), que mejora notablemente la precision frente a elegir entre todos los idiomas del grupo.
- Parametro `sensitivity` (0-1) para ajustar la agresividad en la deteccion de cambios de idioma.
- Ejecucion en dispositivo mediante ONNX Runtime sobre CPU, sin GPU.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente discriminativo de etiquetado.

## Casos de uso

- Teclados y correctores multilingues en movil: el modelo identifica el idioma de cada palabra mientras el usuario escribe y permite cambiar de diccionario o de sugerencias automaticamente, ejecutandose en CPU con ONNX int8 sin salir del dispositivo.
- Moderacion y enrutamiento de mensajes en plataformas de chat: permite dirigir cada mensaje al equipo o al modelo de respuesta adecuado segun el idioma detectado, incluso en mensajes que mezclan nahuatl con ingles.
- Analitica linguistica de comunidades indigenas: cuantificar el uso real de lenguas como el quechua o el guarani dentro de textos donde aparecen mezcladas con espanol o portugues, algo que los detectores de idioma por documento no resuelven.
- Accesibilidad y traduccion asistida: segmentar un mensaje mixto por idioma antes de enviarlo a un sistema de traduccion, de modo que cada tramo se traduzca desde su lengua de origen correcta.
- Investigacion sociolinguistica: medir la frecuencia y posicion de los cambios de codigo en corpus de mensajes, gracias a la salida por palabra y al F1 de puntos de cambio.
- Preprocesado para pipelines de NLP de bajos recursos: etiquetar palabras de lenguas minoritarias en corpus no anotados para construir conjuntos de entrenamiento o para filtrar datos antes de entrenar otros modelos.
- Aplicaciones offline en zonas con conectividad limitada: al ser un modelo de 15M de parametros ejecutable en CPU, puede desplegarse en dispositivos modestos sin conexion.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Precision por palabra | F1 de puntos de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | 95,6% | 0,868 | no disponible |
| Mensajes etiquetados a mano, idiomas indicados | 100,0% | 1,000 | 100,0% |
| Mensajes etiquetados a mano, sin pista de idioma | 82,9% | 1,000 | 75,0% |

El autor advierte que el conjunto etiquetado a mano consta solo de 8 mensajes cortos, por lo que variaciones de pocos puntos deben considerarse ruido. No existe un conjunto publico de evaluacion de cambio de codigo que cubra un par de idiomas dentro de este grupo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int8 cabe holgadamente en memoria de cualquier dispositivo (pesos del orden de decenas de MB, repo total de 0,3 GB).
- GPU recomendadas: no aplica; el autor indica ejecucion con ONNX Runtime sobre CPU.
- Cabe en cualquier GPU de consumo, pero no es necesario usarla.
- Opciones de despliegue: libreria `yellowmist` (Python, npm y CLI), ONNX Runtime directamente, exportacion a ONNX desde el cuaderno de afinado.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un encoder de 15M de parametros y llamadas de aproximadamente 250 caracteres, se espera latencia de milisegundos en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-AMR | 15M | ~250 caracteres por llamada | Identificacion de idioma por caracter/palabra, 42 idiomas americanos | Apache 2.0 | On-device, ONNX int8 |
| fastText lid.176 | no disponible | documento/frase | Identificacion de idioma por frase, 176 idiomas | MIT | No resuelve cambio de codigo a nivel de palabra |
| GlotLID | no disponible | documento | Identificacion de idioma de amplia cobertura | Apache 2.0 | Orientado a documentos, no a palabra |
| LinCE (referencia de evaluacion) | no disponible | no disponible | Benchmark de code-switching | no disponible | Usado solo como test por el autor, no como modelo |

No se dispone de comparaciones directas de rendimiento con estos modelos en la informacion proporcionada; la comparativa anterior es cualitativa y de categoria.

## Limitaciones y advertencias

- Cubre unicamente el grupo regional de las Americas en escritura latina; no es un detector de idioma universal.
- La ventana practica es de aproximadamente 250 caracteres por llamada, segun el ejemplo del autor.
- La evaluacion con mensajes reales se basa en solo 8 mensajes, por lo que las cifras tienen alta incertidumbre estadistica.
- Sin indicar los idiomas candidatos (`langs`), la precision cae del 100% al 82,9% en el conjunto manual; el uso correcto exige declarar las lenguas del usuario.
- Riesgo de confusion entre lenguas cercanas o de muy poco texto de entrenamiento, aunque el muestreo ponderado mitiga el sesgo hacia lenguas mayoritarias.
- No es un modelo generativo: no produce texto ni razona; cualquier expectativa de ese tipo queda fuera de su alcance.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST y de los datos de origen para usos derivados.
- El modelo se creo en diciembre de 2026 segun los metadatos del repositorio; verificar la version y los cambios respecto a futuras revisiones antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-AMR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AMR
- Repositorio del proyecto: https://github.com/Olaverse-Labs/yellowmist
- Cuaderno de afinado: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
