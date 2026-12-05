# olaverse/YellowMIST-Switch-1.0-CY

## Resumen

YellowMIST-Switch-1.0-CY es un modelo de identificacion de idioma a nivel de palabra disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas idiomas dentro de la misma frase. Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. El modelo cubre 55 idiomas de escritura cirilica mas una clase `other` para numeros, puntuacion y simbolos, y esta pensado para ejecutarse en dispositivo (on-device) con un coste computacional minimo.

Tecnicamente es un encoder de caracteres de unos 15 millones de parametros, afinado a partir de olaverse/YellowMIST-Encoder-15M-CY. En lugar de tokenizar palabras, procesa caracteres y asigna una etiqueta de idioma por caracter, promediando despues por palabra. Esta decision de diseno lo hace robusto frente a erratas, ausencia de marcas diacriticas, jerga y variaciones ortograficas que romperian un tokenizador convencional.

Su relevancia actual radica en que la mayoria de los detectores de idioma estan entrenados sobre texto monolingue limpio y fallan en el habla real de chat, donde el cambio de idioma es la norma en comunidades bilingues. YellowMIST-Switch aborda ese caso concreto con un modelo lo bastante pequeno para correr en CPU mediante ONNX Runtime, lo que lo hace apto para aplicaciones moviles y web sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de caracter (base: YellowMIST-Encoder-15M-CY) |
| Parametros totales | 15.019.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | INT8 (model.int8.onnx incluido); pesos PyTorch en safetensors |
| Idiomas soportados | 55 idiomas de escritura cirilica mas `other` (abk, abq, ady, agx, alt, ava, azj, bak, bel, bul, bxr, che, chu, chv, crh, dar, gag, inh, kaa, kaz, kbd, khk, kir, kjh, koi, kpv, krc, kum, lbe, lez, mdf, mhr, mkd, mrj, myv, nog, orv, oss, rmy, ron, rue, rus, sah, srp, tab, tat, tgk, tuk, tyv, udm, uig, ukr, uzn, xal, yrk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante INT8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder transformer que opera sobre caracteres en lugar de subpalabras. Cada caracter de la secuencia recibe una etiqueta de idioma y la prediccion final por palabra se obtiene promediando los logits de los caracteres que la componen. La entrada se normaliza en NFC y se procesa en ventanas de aproximadamente 250 caracteres. La arquitectura base es un encoder de 15 millones de parametros (YellowMIST-Encoder-15M-CY), afinado para la tarea de etiquetado de idioma a nivel de caracter.

El entrenamiento consistio en 6000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La composicion de los ejemplos mezcla varios patrones: la mitad son texto en un idioma principal con islas de una o dos palabras de otro idioma (mayoritariamente ruso, el patron real mas comun), el resto alternan tramos de palabras entre dos idiomas, y un 30 por ciento de los ejemplos son monolingues. Los idiomas se muestrean en proporcion al tamano de su corpus elevado a la potencia 0.3, lo que evita que las lenguas minoritarias queden infrapredichas frente a las mayoritarias. Se aplico ruido de estilo chat: sin puntuacion y en minusculas donde el alfabeto distingue mayusculas. Todo el texto de entrenamiento proviene del corpus YellowMIST; los conjuntos LinCE se usaron unicamente como test.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo, con deteccion del punto exacto donde se produce el cambio.
- Asignacion de etiqueta `other` a numeros, puntuacion y simbolos.
- Robustez ortografica: al leer caracteres, tolera erratas, ausencia de marcas diacriticas, jerga y variaciones de escritura.
- Soporte de 55 idiomas de escritura cirilica, incluidas lenguas minoritarias de Rusia, Asia Central y los Balcanes.
- Modo con pista de idiomas (`langs`): el usuario declara que idiomas escribe y el modelo restringe la prediccion a ese conjunto, lo que eleva notablemente la precision.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Ejecucion en CPU mediante ONNX Runtime, apta para dispositivo.
- No soporta tool calling, agentes, vision ni audio; es exclusivamente un clasificador de tokens.

## Casos de uso

- Moderacion y enrutado de chat multilingue: en una aplicacion de mensajeria con usuarios que mezclan ruso con lenguas locales, el modelo etiqueta cada palabra para decidir a que cola de moderacion o a que modelo de traduccion enviar el mensaje.
- Traduccion selectiva por segmento: al conocer que palabras estan en que idioma, un pipeline puede traducir solo las islas en lengua extranjera y preservar el resto del texto, algo habitual en comunidades bilingues.
- Analitica de code-switching: medir la frecuencia y el punto de cambio de idioma en corpus de redes sociales para estudios sociolinguisticos o de mercado.
- Correccion y normalizacion ortografica: identificar el idioma de cada palabra permite aplicar el corrector o el diccionario adecuado en textos con erratas y sin diacriticos.
- Busqueda y recuperacion multilingue: indexar documentos por idioma a nivel de palabra para mejorar la recuperacion en corpus donde un mismo documento mezcla lenguas cirilicas.
- Procesamiento on-device en apps moviles: al ser un modelo de 15M de parametros en INT8 y correr en CPU con ONNX Runtime, puede integrarse en aplicaciones sin conexion ni backend GPU.
- Preprocesado para LLM: etiquetar el idioma por palabra antes de enviar texto a un modelo grande para condicionar el prompt o filtrar segmentos.

## Benchmarks y rendimiento

| Prueba | Precision por palabra | F1 en punto de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | 91,3 % | 0,860 | no disponible |
| Mensajes etiquetados a mano, idiomas declarados | 91,3 % | 0,750 | 81,8 % |
| Mensajes etiquetados a mano, sin pista de idioma | 63,0 % | 0,600 | 36,4 % |

El conjunto de mensajes etiquetados a mano es pequeno, por lo que el autor advierte que variaciones de pocos puntos son ruido. No existe un conjunto publico de test de code-switching que cubra un par de idiomas dentro de este grupo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo INT8 ocupa del orden de decenas de MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier dispositivo consumer, incluidos moviles y navegador via ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` (Python, npm, CLI), PyTorch para reentrenamiento o exportacion.
- Latencia y throughput: no disponibles de forma numerica; el autor lo describe como modelo on-device de coste minimo, con ventanas de unos 250 caracteres por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-CY | 15M | ~250 caracteres | 55 cirilicos + other | Apache 2.0 | Code-switching a nivel de palabra, on-device |
| fastText lid.176 | no disponible | no disponible | 176 | MIT | Identificacion de idioma por documento/linea |
| GlotLID | no disponible | no disponible | mas de 2000 | Apache 2.0 | Identificacion de idioma multilingue a nivel de linea |
| CLD3 (Chromium) | no disponible | no disponible | ~100 | BSD | Deteccion de idioma en navegador |

Los detectores generalistas como fastText o GlotLID estan orientados a texto monolingue y no ofrecen etiquetado por palabra ni deteccion de puntos de cambio; YellowMIST-Switch se especializa precisamente en ese escenario. No se dispone de comparativas numericas directas publicadas por el autor frente a estas alternativas.

## Limitaciones y advertencias

- Solo cubre escritura cirilica; no procesa texto en alfabeto latino, arabe u otros.
- La precision cae drasticamente sin pista de idioma (63 % frente a 91,3 %), por lo que en produccion conviene declarar siempre los idiomas del usuario.
- El conjunto de evaluacion con mensajes reales es muy pequeno; las cifras deben tomarse con cautela.
- Ventana de contexto corta (~250 caracteres), lo que obliga a trocear textos largos.
- Riesgo de confusion entre lenguas cirilicas cercanas o de baja representacion, especialmente sin pista.
- No hay conjunto publico de referencia para pares de idiomas dentro del grupo, lo que dificulta la validacion externa.
- Alucinacion en sentido estricto no aplica (es un clasificador), pero puede asignar idiomas incorrectos en palabras ambiguas o prestamos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST si se redistribuyen datos derivados.
- No soporta mayusculas/minusculas como senal, ya que se entreno con texto en minusculas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-CY
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-CY
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paquete Dew (entrenamiento): https://pypi.org/project/dew-lm
