# olaverse/YellowMIST-Switch-1.0-EU

## Resumen

YellowMIST-Switch-1.0-EU es un modelo de identificacion de idioma a nivel de palabra (token classification) disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas idiomas dentro de la misma frase. Lo desarrolla el autor olaverse y se distribuye con licencia Apache 2.0. El modelo cubre 120 idiomas europeos en escritura latina, mas una etiqueta `other` para numeros, puntuacion y simbolos.

Tecnicamente es un encoder de caracteres de aproximadamente 15 millones de parametros (15.027.209 segun los pesos en safetensors), afinado a partir de `olaverse/YellowMIST-Encoder-15M-EU`. Al operar a nivel de caracter en lugar de con un tokenizador subword, tolera errores ortograficos, ausencia de signos diacriticos, jerga y variaciones de escritura sin degradarse. La prediccion por caracter se agrega despues por palabra para obtener una etiqueta de idioma por termino.

Su relevancia practica esta en el despliegue en dispositivo (on-device): el modelo es lo bastante pequeno para ejecutarse en CPU con ONNX Runtime, lo que permite clasificar idioma por palabra en aplicaciones moviles o de escritorio sin enviar texto a un servidor. La model card indica que el modelo se ha trasladado al repositorio `olaverse/YellowMIST-Switch-1.0`, carpeta `EU/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-EU), clasificacion por caracter agregada por palabra |
| Parametros totales | 15.027.209 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | INT8 (fichero `model.int8.onnx`); pesos PyTorch y safetensors en el repo |
| Idiomas soportados | 120 idiomas europeos en escritura latina, mas `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parametros y se afina como tarea de etiquetado por caracter (token classification a nivel de caracter), con una etiqueta de idioma por cada caracter y un promedio posterior por palabra. Esta decision de diseno elimina la dependencia de un tokenizador subword y hace que la entrada sea robusta ante erratas, ausencia de tildes o signos diacriticos y variaciones coloquiales.

El entrenamiento consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclados son texto en un idioma principal con islas de una o dos palabras de otro idioma (mayoritariamente ingles, el patron real mas frecuente); el resto alterna tramos de palabras entre dos idiomas, y un 30% de los ejemplos son monolingues. Las palabras inglesas dentro de parrafos de otros idiomas se etiquetan como ingles comparando su frecuencia de aparicion en ambos idiomas, en lugar de heredar el idioma del parrafo. Los idiomas se muestrean en proporcion al tamano de su texto elevado a 0,3, lo que evita que los idiomas minoritarios se confundan sistematicamente con los mayoritarios. Se anadio ruido de estilo chat (minusculas, sin puntuacion, sin tonos). Los conjuntos LinCE se usaron solo como test.

## Capacidades

- Identificacion de idioma por palabra en texto con cambio de codigo, con deteccion del punto de cambio (switch-point).
- Etiquetado de 120 idiomas europeos en escritura latina mas la clase `other` para digitos, puntuacion y simbolos.
- Funcionamiento con cualquier ortografia: jerga, erratas y falta de diacriticos no rompen la tokenizacion al ser a nivel de caracter.
- Restriccion opcional a un conjunto de idiomas candidatos (`langs`), lo que aumenta notablemente la precision frente a la busqueda abierta entre todos los idiomas del grupo.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Ejecucion en CPU mediante ONNX Runtime, pensada para despliegue on-device.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni soporta tool calling ni agentes.

## Casos de uso

- Normalizacion de texto multilingue en pipelines de NLP: antes de aplicar un modelo de traduccion o un analisis morfologico, usar YellowMIST-Switch para segmentar por idioma cada palabra y enrutar cada tramo al recurso adecuado.
- Aplicaciones de chat multilingue en dispositivo: detectar en tiempo real que palabras de un mensaje estan en otro idioma para aplicar correccion ortografica, traduccion o subtitulado solo a esos terminos, sin salir del dispositivo.
- Moderacion y analitica de contenido: clasificar por idioma mensajes de usuarios que mezclan lengua local e ingles para alimentar metricas de uso linguistico o filtros especificos por idioma.
- Procesamiento de lenguaje minoritario: al cubrir idiomas europeos de bajos recursos (asturiano, sardo, friulano, sami, etc.), permite construir herramientas que respeten y detecten estas lenguas en textos reales mezclados con lenguas mayoritarias.
- Preprocesado para ASR y TTS: etiquetar por palabra la salida de un reconocedor de voz para elegir el modelo de sintesis o la pronunciacion correcta en cada tramo.
- Extraccion de terminos prestados: identificar islas de ingles dentro de textos en otras lenguas para estudios lexicograficos o para construir diccionarios de prestamos.
- Filtrado y limpieza de corpus: separar por idioma documentos mezclados antes de entrenar otros modelos, usando la etiqueta `other` para descartar ruido no linguistico.

## Benchmarks y rendimiento

Resultados publicados en la model card (no se han verificado de forma independiente):

| Conjunto | Metrica | Resultado |
|---|---|---|
| Texto mixto sintetico (documentos held-out) | Precision por palabra | 90,8% |
| Texto mixto sintetico (documentos held-out) | F1 de punto de cambio | 0,816 |
| Mensajes etiquetados a mano, idiomas indicados | Precision por palabra | 92,3% |
| Mensajes etiquetados a mano, idiomas indicados | F1 de punto de cambio | 0,875 |
| Mensajes etiquetados a mano, idiomas indicados | Mensaje completo correcto | 80,0% |
| Mensajes etiquetados a mano, sin pista de idiomas | Precision por palabra | 86,5% |
| Mensajes etiquetados a mano, sin pista de idiomas | F1 de punto de cambio | 0,909 |
| Mensajes etiquetados a mano, sin pista de idiomas | Mensaje completo correcto | 70,0% |

Comparacion en LinCE (validacion, precision por palabra):

| Par | Este modelo, restringido al par | LID-608, restringido al par | Este modelo, abierto | LID-608, abierto |
|---|---|---|---|---|
| Espanol–Ingles | 95,2% | 88,8% | 88,4% | 47,4% |

La propia model card advierte que el conjunto de mensajes etiquetados a mano es pequeno y que variaciones de pocos puntos deben tratarse como ruido.

## Requisitos de hardware

- VRAM: practicamente nula; el modelo INT8 de 15M de parametros ocupa del orden de decenas de MB y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU mediante ONNX Runtime. Cualquier GPU consumer (por ejemplo RTX 4090) lo ejecutaria con holgura, pero es innecesaria.
- Cabe en cualquier dispositivo consumer, incluidos moviles y navegadores, por su tamano.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), libreria `yellowmist` en Python, JavaScript y CLI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 15M en CPU se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-EU | 15M | ~250 caracteres por llamada | Identificacion de idioma por palabra, code-switching | Apache 2.0 | Hugging Face |
| LID-608 (referencia del autor) | no disponible | no disponible | Identificacion de idioma por palabra | no disponible | no disponible |
| Modelos de identificacion de idioma tipo fastText / GlotLID | no disponible | no disponible | Identificacion de idioma a nivel de documento o frase | variable | no disponible |

La model card solo aporta comparacion cuantitativa frente a LID-608 en el par espanol–ingles de LinCE. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a idiomas europeos en escritura latina; no cubre otras escrituras ni idiomas fuera de ese grupo.
- Ventana de aproximadamente 250 caracteres por llamada; textos mas largos deben trocearse.
- El conjunto de evaluacion con mensajes etiquetados a mano es pequeno, por lo que las cifras tienen margen de error.
- Riesgo de confusion entre idiomas cercanos o de bajos recursos, especialmente en modo abierto (sin restringir a los idiomas del usuario).
- La deteccion de islas de ingles dentro de otros idiomas depende de heuristicas de frecuencia y puede fallar con prestamos ya lexicalizados.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni como asistente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del corpus YellowMIST y de los conjuntos de evaluacion si se redistribuyen derivados.
- El repositorio ha sido trasladado a `olaverse/YellowMIST-Switch-1.0` (carpeta `EU/`); este repo se mantiene por compatibilidad con versiones antiguas de la libreria, por lo que conviene apuntar a la ubicacion nueva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-EU
- Repositorio nuevo (carpeta EU): https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/EU
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-EU
- Libreria yellowmist (PyPI): https://pypi.org/project/yellowmist/
- Libreria yellowmist (npm): https://www.npmjs.com/package/yellowmist
