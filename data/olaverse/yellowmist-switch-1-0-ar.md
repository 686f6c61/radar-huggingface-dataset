# olaverse/YellowMIST-Switch-1.0-AR

## Resumen

YellowMIST-Switch-1.0-AR es un modelo de identificacion de idioma a nivel de palabra, disenado especificamente para texto con cambio de codigo (code-switching) en lenguas de escritura arabe. Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema concreto: determinar que idioma corresponde a cada palabra en mensajes donde el usuario mezcla una lengua local con ingles, frances u otra lengua a mitad de frase, algo habitual en conversaciones reales de chat.

Tecnicamente es un encoder de caracteres de aproximadamente 15 millones de parametros (15.006.312 segun los pesos en safetensors), afinado con una etiqueta por caracter y agregacion por palabra. Al operar a nivel de caracter prescinde de tokenizador, de modo que jerga, erratas o marcas diacriticas ausentes no rompen el analisis. Cubre 23 lenguas de escritura arabe mas una clase `other` para numeros, puntuacion y simbolos.

Su relevancia actual radica en el despliegue en dispositivo: el modelo se ejecuta con ONNX Runtime en CPU, con un peso de repositorio de unos 0,3 GB, lo que lo hace viable en movil o navegador. La model card indica que el modelo se ha trasladado al repositorio `olaverse/YellowMIST-Switch-1.0`, carpeta `AR/`, y que este repositorio se mantiene por compatibilidad con versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-AR) |
| Parametros totales | 15.006.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta ~250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | INT8 (model.int8.onnx); pesos safetensors y ONNX |
| Idiomas soportados | 23 lenguas de escritura arabe mas clase `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `olaverse/YellowMIST-Encoder-15M-AR`, un encoder de caracteres de 15 millones de parametros, y se afina como clasificador de etiquetas por caracter (token classification a nivel de caracter), promediando despues las probabilidades por palabra para obtener la etiqueta final. La entrada se compone de caracteres normalizados en NFC, con un token especial de fin de texto y espacios como separadores; la salida es una distribucion sobre las lenguas del grupo mas la clase `other`. Al no depender de un tokenizador subword, el modelo es robusto ante variaciones ortograficas.

El entrenamiento consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclan texto de una lengua principal con islas de una o dos palabras de otra lengua (patron real mas frecuente, mayoritariamente arabe); el resto alterna tramos de palabras entre dos lenguas, y un 30 % de los ejemplos son monolingues. Las lenguas se muestrean en proporcion al tamano de su texto elevado a la potencia 0,3, lo que evita que las lenguas minoritarias se predigan en exceso. Se introduce ruido de estilo chat: sin puntuacion y en minusculas donde el sistema de escritura distingue mayusculas. Los conjuntos LinCE se usan solo como prueba y no se almacenan en el repositorio.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo.
- Deteccion de puntos de cambio de lengua (switch points) dentro de una misma frase.
- Clasificacion entre 23 lenguas de escritura arabe mas la clase `other` para numeros, puntuacion y simbolos.
- Funcionamiento a nivel de caracter: tolera erratas, jerga y diacriticos ausentes.
- Inferencia en dispositivo mediante ONNX Runtime sobre CPU.
- Restriccion opcional del conjunto de lenguas candidatas (`langs`) para mejorar la precision.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de lengua se detectan.
- Integracion con la libreria `yellowmist` en Python, JavaScript y CLI.
- No soporta tool calling, agentes, vision ni audio; es un clasificador, no un generador.

## Casos de uso

- Moderacion y enrutado en apps de chat multilingues: detectar en que lengua esta cada palabra de un mensaje para dirigirlo al filtro o al motor de respuesta adecuado, aprovechando que el modelo corre en CPU sin salir del dispositivo.
- Correccion ortografica y normalizacion por lengua: al conocer el idioma de cada palabra, un corrector puede aplicar diccionarios y reglas distintas a cada tramo del texto.
- Analitica de uso linguistico: medir la proporcion real de cambio de codigo en mensajes de usuarios para segmentar poblaciones y ajustar la experiencia de producto.
- Traduccion asistida de mensajes mixtos: separar las islas de lengua extranjera antes de traducirlas, manteniendo el resto del mensaje intacto.
- Procesamiento en movil sin conectividad: al ejecutarse con ONNX Runtime en CPU y ocupar unos 0,3 GB, encaja en apps que no pueden enviar texto a un servidor por privacidad.
- Preprocesado para pipelines de NLP: etiquetar idioma por palabra como paso previo a modelos de resumen, busqueda o clasificacion que asumen entrada monolingue.
- Investigacion en code-switching: generar etiquetas a nivel de palabra sobre corpus propios para analisis linguistico o para construir conjuntos de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin comparacion con modelos de terceros salvo el baseline LID-608 del propio autor):

| Conjunto | Metrica | Este modelo | Baseline LID-608 |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | Exactitud por palabra | 89,9 % | no disponible |
| Texto mixto sintetico (documentos reservados) | F1 de punto de cambio | 0,881 | no disponible |
| Mensajes etiquetados a mano, lenguas indicadas | Exactitud por palabra | 71,2 % | no disponible |
| Mensajes etiquetados a mano, lenguas indicadas | F1 de punto de cambio | 0,364 | no disponible |
| Mensajes etiquetados a mano, sin pista | Exactitud por palabra | 55,8 % | no disponible |
| Mensajes etiquetados a mano, sin pista | F1 de punto de cambio | 0,588 | no disponible |
| LinCE MSA–Arabe egipcio, par restringido | Exactitud por palabra | 77,2 % | 76,6 % |
| LinCE MSA–Arabe egipcio, abierto | Exactitud por palabra | 54,8 % | 50,6 % |

La model card advierte que el conjunto de mensajes etiquetados a mano es pequeno (11 mensajes), por lo que variaciones de pocos puntos deben tratarse como ruido.

## Requisitos de hardware

- Inferencia en CPU: el modelo se ejecuta con ONNX Runtime sobre CPU; no requiere GPU.
- VRAM estimada: no aplica en el modo recomendado (CPU). Con pesos int8 el modelo ocupa del orden de decenas de MB en memoria, dentro de un repositorio de 0,3 GB.
- GPU recomendadas: no aplica; cualquier GPU consumer sirve si se quiere acelerar, pero no es el escenario previsto.
- Cabe en cualquier dispositivo con CPU moderna, incluidos moviles y navegador mediante ONNX Runtime Web.
- Opciones de despliegue: libreria `yellowmist` (Python, npm y CLI), ONNX Runtime directamente, o exportacion propia a ONNX desde PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card limita cada llamada a unos 250 caracteres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-AR | 15 M | ~250 caracteres por llamada | Identificacion de idioma por palabra, escritura arabe | Apache 2.0 | En dispositivo, ONNX int8 |
| LID-608 (baseline del autor) | no disponible | no disponible | Identificador de idioma por palabra aislada | no disponible | Peor en LinCE MSA–Arabe egipcio segun la model card |
| Otros modelos YellowMIST-Switch por region | no disponible | no disponible | Mismo diseno, otras escrituras o regiones | Apache 2.0 | El autor publica una variante por grupo de escritura o region |

No se dispone de comparaciones con identificadores de idioma genericos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de evaluacion manual muy reducido (11 mensajes): las cifras de exactitud tienen alta incertidumbre.
- El F1 de punto de cambio cae a 0,364 cuando se indican las lenguas candidatas, frente a 0,588 sin pista: el comportamiento depende del modo de uso.
- La exactitud en modo abierto sobre LinCE es del 54,8 %, claramente inferior al modo restringido al par.
- Cobertura limitada a 23 lenguas de escritura arabe; no cubre otras escrituras ni lenguas fuera de ese grupo.
- Longitud maxima de unos 250 caracteres por llamada, lo que obliga a trocear textos largos.
- Entrenado con ruido de estilo chat (sin puntuacion, minusculas): puede degradarse en texto formal con puntuacion abundante.
- Riesgo de confusion entre lenguas cercanas del mismo grupo, especialmente en palabras cortas o prestamos.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y atribucion.
- El repositorio esta marcado como trasladado a `olaverse/YellowMIST-Switch-1.0`; las versiones nuevas de la libreria cargan desde alli.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-AR
- Repositorio nuevo (carpeta AR): https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/AR
- Encoder base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AR
- Repositorio de la libreria: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
