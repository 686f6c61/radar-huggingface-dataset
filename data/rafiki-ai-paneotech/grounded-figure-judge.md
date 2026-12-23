# rafiki-ai-paneotech/grounded-figure-judge

## Resumen

Grounded-figure judge es un clasificador de pares (evidencia, frase) publicado por Rafiki AI (PANEOTECH) para detectar cifras no fundamentadas en respuestas de agentes de IA. Dado un fragmento de evidencia (lineas de lista de precios, notas de producto, consejos agronomicos, plazos de entrega, recuentos de stock) y una frase de la respuesta del agente que contiene una cifra, el modelo determina si todas las cifras de la frase estan respaldadas por la evidencia para el mismo concepto. Distingue entre cifras copiadas, reformateadas ("KES 1,500" frente a "1500 shillings"), escritas en palabras ("two kilos" frente a "2 kg") o expresadas en otro idioma, y cifras cambiadas, intercambiadas entre items, inventadas o con unidad o escala incorrecta.

El modelo se construye sobre jhu-clsp/mmBERT-small (MIT), un encoder multilingue basado en ModernBERT, y se afina de extremo a extremo como clasificador de pares con un maximo de 256 tokens. Con unos 140,6 millones de parametros y pesos en safetensors float32 (563 MB), esta disenado para funcionar en CPU (mediana de 0,14 s por frase), lo que lo hace adecuado como segunda opinion en guardas de grounding de sistemas RAG y agentes en produccion.

Su relevancia actual radica en que las comprobaciones ingenuas de numeros ("aparece esta cifra en la evidencia?") fallan con cifras intercambiadas entre items y con unidades incorrectas, y marcan erroneamente cifras escritas en palabras o en otro idioma. Este juez aborda esos casos con un enfoque de emparejamiento semantico de cifra y concepto, con soporte para ingles, kiswahili y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) afinado como clasificador de pares |
| Parametros totales | 140.642.306 (~140,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (evidencia + frase) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en, sw (kiswahili), fr |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 563 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small (revision `abc32620`), un encoder multilingue de la familia ModernBERT, y se afina de extremo a extremo como clasificador de secuencias de pares: la evidencia entra primero y la frase despues, con truncamiento `only_first` a 256 tokens. La salida son dos etiquetas (`0 supported`, `1 unsupported`); se considera no soportada cuando P(label 1) alcanza o supera el umbral de 0,5 definido en `threshold.json`, elegido sobre un split de validacion.

El entrenamiento se realizo con 3.000 pares generados por un script con semilla (`code/make_figure_train.py`) a partir de plantillas de hechos y respuestas escritas a mano en ingles, kiswahili y frances (precios, dosis por acre, plazos de entrega, recuentos de stock, espaciado de plantas), con 0 a 3 hechos distractores y valores, articulos y lugares ficticios. No se usaron datos de clientes. La validacion (438 pares con las mismas plantillas) alcanzo 99 % de precision y 98 % de recall, cifra que el propio autor advierte que refleja lo plantillado de los datos y no la precision real. El entrenamiento fue de 3 epocas con AdamW, learning rate 4e-5, batch 16, max 256 tokens, con semilla, en CPU (27 minutos, `code/train_figure.py`).

Para evidencias largas, la model card indica mantener primero los pasajes con mas palabras en comun con la frase, hasta 700 caracteres (`code/figure_common.py`, funcion `pick_evidence`), ya que el modelo solo lee unos 256 tokens.

## Capacidades

- Clasificacion binaria de grounding numerico: determina si todas las cifras de una frase estan respaldadas por la evidencia para el mismo concepto.
- Deteccion de cifras cambiadas (1.500 frente a 1.800), intercambiadas entre items de la evidencia, inventadas (cifras para algo que la evidencia nunca cuantifica) y con unidad o escala incorrecta (kg frente a g, dias frente a semanas).
- Reconocimiento de cifras reformateadas ("KES 1,500" frente a "1500 shillings"), escritas en palabras ("two kilos" frente a "2 kg", "mifuko mitano" frente a "mifuko 5") o expresadas en otro idioma distinto al de la evidencia.
- Multilingue en ingles, kiswahili y frances, incluida la comparacion entre idiomas (frase en un idioma, evidencia en otro).
- Integrable como segunda opinion sobre una comprobacion de numeros por reglas: solo marca no soportada cuando ambos coinciden.
- No realiza aritmetica ni conversiones ("3 paquetes de 500 g hacen 1,5 kg" no es algo para lo que fue entrenado).
- No es un modelo generativo: no produce texto, solo una puntuacion de probabilidad de "unsupported".

## Casos de uso

- Guarda de grounding en agentes RAG sobre catalogos y listas de precios: el modelo recibe la linea de precio o nota de producto como evidencia y la frase de la respuesta con la cifra, y marca como no soportada cualquier cifra que no corresponda al mismo item, evitando que el agente comunique un precio intercambiado con el de otro producto.
- Segunda opinion antes de que una regla elimine una frase: segun la model card, usado como filtro sobre una comprobacion de numeros, conservo 16 de las 18 frases soportadas que la regla habria eliminado y no perdio ninguna de las detecciones correctas de la regla; util para no borrar respuestas validas escritas en palabras o en otro idioma.
- Atencion al cliente multilingue en mercados africanos: el modelo cubre ingles, kiswahili y frances, por lo que puede verificar respuestas de agentes sobre plazos de entrega, recuentos de stock o dosis de insumos agricolas cuando la evidencia y la respuesta estan en idiomas distintos.
- Verificacion de respuestas sobre stock y disponibilidad: dada una lista de recuentos de stock como evidencia, detecta cifras inventadas o intercambiadas entre productos antes de que el cliente las lea.
- Registro de dudas en pipelines de QA: en lugar de bloquear automaticamente, el modelo puede usarse para anotar frases con probabilidad alta de "unsupported" y enviarlas a revision humana, con latencia de CPU de 0,14 s por frase.
- Investigacion sobre grounding numerico en lenguas africanas: el modelo y su conjunto de evaluacion held-out (220 pares escritos a mano por otro autor para pequenos negocios africanos) sirven como referencia para estudiar la verificacion de cifras en kiswahili y frances.
- Filtro en pipelines de generacion aumentada por recuperacion para dominios de precios, notas de producto y consejos agronomicos, donde la evidencia se pasa como texto y la frase candidata se evalua antes de mostrarla.

## Benchmarks y rendimiento

Conjunto held-out (`data/heldout.jsonl`): 220 pares (evidencia, frase) escritos por otro autor para pequenos negocios africanos (tiendas, distribuidores de insumos agricolas, clinicas, escuelas, salones, transporte, SACCOs, hoteles, panaderias, farmacias), 110 soportados y 110 no soportados, en 88 / 77 / 55 (en / sw / fr), con cifras distractoras en la evidencia. Medido el 23 de diciembre de 2026; ninguna secuencia de seis palabras del conjunto aparece en los datos de entrenamiento (`leak-test.json`).

| Metodo | Precision (unsupported) | Recall (unsupported) | Exactitud | Frases soportadas marcadas erroneamente |
|---|---|---|---|---|
| Comprobacion de numeros (una cifra de la frase no aparece en la evidencia) | 0,75 | 0,48 | 66 % | 18 / 110 |
| Este modelo | 0,83 | 0,86 | 84 % | 20 / 110 |
| Ambos deben decir unsupported (juez como segunda opinion) | 0,96 | 0,48 | 73 % | 2 / 110 |

Exactitud por tipo (modelo / comprobacion de numeros): same 37/37 frente a 36/37, words 22/37 frente a 33/37, crosslang 31/36 frente a 23/36, changed 28/28 frente a 28/28, swapped 26/28 frente a 0/28, invented 27/27 frente a 25/27, unit 13/27 frente a 0/27. Por idioma (modelo): en 78/88, sw 61/77, fr 45/55.

## Requisitos de hardware

- Inferencia en CPU: mediana de 0,14 s por frase segun la model card; el entrenamiento completo se hizo en CPU en 27 minutos.
- VRAM estimada: no disponible de forma explicita; con 140,6 M de parametros en float32 (563 MB) cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, con un peso de 563 MB en float32 y aun menos si se cuantiza.
- Opciones de despliegue: transformers (requiere soporte de ModernBERT, version 4.48 o posterior; entrenado con 5.19.0), text-embeddings-inference (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput: latencia mediana de 0,14 s por frase en CPU; throughput no disponible.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. La model card compara el modelo unicamente con una linea base basada en reglas (comprobacion de numeros), no con otros clasificadores de grounding.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grounded-figure-judge | 140,6 M | 256 tokens | Clasificador de pares ModernBERT | MIT | Hugging Face |
| Comprobacion de numeros por reglas (linea base) | no aplica | no aplica | Reglas | no aplica | no aplica |
| Otros clasificadores de grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cifras escritas en palabras son su punto debil: 15 de 37 frases soportadas con cifras en palabras fueron marcadas erroneamente.
- Las unidades incorrectas solo se detectan en la mitad de los casos (13 de 27).
- Solo lee unos 256 tokens: con evidencias largas, el selector de pasajes debe encontrar el fragmento correcto; una cifra cuyo pasaje no se selecciona parecera no soportada.
- No realiza aritmetica ni conversiones; frases derivadas de calculos no se aceptan.
- Los datos de entrenamiento son sinteticos (negocios y valores ficticios) y el conjunto held-out, aunque escrito a mano, es pequeno; el autor recomienda medir sobre las respuestas propias antes de usarlo.
- No sirve para verificacion medica, legal ni financiera: comprueba la respuesta contra la evidencia proporcionada, no contra el mundo.
- Riesgo de alucinacion no aplicable directamente (es un clasificador, no generativo), pero si de falsos positivos y negativos en la deteccion.
- Uso recomendado por el autor: usarlo para evitar una eliminacion erronea o para registrar una duda, no como unica razon para cambiar lo que lee un cliente.
- Licencia MIT: permite uso comercial sin restricciones adicionales, con la obligacion de conservar el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/rafiki-ai-paneotech/grounded-figure-judge
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper: https://arxiv.org/abs/2509.06888
