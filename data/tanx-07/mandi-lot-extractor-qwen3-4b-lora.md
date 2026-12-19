# TanX-07/mandi-lot-extractor-qwen3-4b-lora

## Resumen

Mandi Lot Extractor es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Base, desarrollado por el usuario TanX-07, que convierte mensajes breves de agricultores o comisionistas indios (en hindi, marathi, telugu, hinglish o ingles, a menudo con mezcla de codigos) en un unico objeto JSON que describe un lote de producto agricola. El esquema extraido incluye los campos commodity, variety, quantity, unit, bag_weight_kg, weight_kg, grade, asking_price_inr_per_quintal, mandi y ambiguities.

El adaptador se entrena con 1.594 filas sinteticas de tipo prompt/completion generadas con las herramientas Adaption Invent a Dataset y Translate, y cubre diez cultivos: soja, trigo, maiz, algodon, cebolla, chana, cacahuete, curcuma, tur y arroz. La propuesta es relevante porque aborda la extraccion estructurada de informacion en lenguas indias de bajos recursos y con codigo mezclado, un escenario poco cubierto por los modelos generalistas, y lo hace con un adaptador ligero (0,5 GB de repositorio) sobre un modelo de 4.000 millones de parametros.

El modelo esta pensado para uso con revision humana: las banderas de ambiguidades indican que campos debe confirmar una persona, y no debe emplearse para recomendaciones de precios, decisiones comerciales o crediticias sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (modelo base Qwen3-4B-Base; el adaptador LoRA tiene rango 64 y alpha 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi), marathi (mr), telugu (te); incluye hinglish y codigo mezclado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer decoder-only, mediante LoRA con rango 64, alpha 128 y dropout 0,0 sobre todas las proyecciones de atencion y MLP (q, k, v, o, gate, up, down). El entrenamiento se realizo con Adaption AutoScientist en modo raw, con 4 epocas, tasa de aprendizaje 5e-5 con schedule coseno (warmup 0,05, ratio minimo 0,1), max grad norm 1,0, weight decay 0,01, batch size "max" y sin calculo de perdida sobre las entradas (train_on_inputs false). La ejecucion se permitio hasta 3 iteraciones y se detuvo tras 1 al alcanzar una win rate interna de 0,9012 frente a un objetivo de 0,7.

Los datos de entrenamiento son 1.594 filas SFT: 1.500 ejemplos en ingles/hinglish generados con Invent a Dataset, depurados a 921 filas con validadores deterministas (texto de persona o meta, cultivos fuera de alcance, contradicciones entre etiquetas y banderas, aritmetica de pesos, limites de precio), y traducidos a hindi, marathi y telugu con Translate. Las etiquetas se restauraron desde las filas fuente verificadas y se revalidaron, quedando 883 originales, 241 en telugu, 236 en hindi y 234 en marathi, sin entradas duplicadas. La cobertura por cultivo es: soja 227, trigo 207, maiz 160, algodon 160, cebolla 155, chana 152, cacahuete 135, curcuma 121, tur 120 y arroz 117, mas 40 filas sin cultivo resoluble. 500 filas llevan al menos una bandera de ambiguedad. Los datos son sinteticos y no se han contrastado con mensajes reales de agricultores.

Las convenciones que sigue el modelo incluyen: 1 maund = 40 kg (valor fijo, aunque varia regionalmente); una bolsa solo tiene peso si el mensaje lo indica; un precio sin unidad ("rate 4200") se interpreta como rupias por quintal, y los precios por kilo, maund o tonelada se convierten; un precio por otra unidad devuelve null y la bandera price_unit_unclear; nunca se adivina, un valor ausente es null con bandera de ambiguedad; las autocorrecciones usan el valor final.

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre en un objeto JSON con diez campos sobre lotes agricolas.
- Generacion de JSON valido en el 97,9% de los casos sin prompt de reglas y 91,7% con prompt de reglas, segun la evaluacion del autor.
- Comprension multilingue con codigo mezclado: ingles, hindi, marathi, telugu y hinglish.
- Deteccion explicita de ambiguedades mediante la lista ambiguities (por ejemplo, bag_weight_missing o price_unit_unclear).
- Normalizacion de unidades y precios a rupias por quintal, con conversion de per-kg, per-maund y per-tonne.
- Resolucion de autocorrecciones del hablante usando el valor final.
- No soporta tool calling, function calling, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Registro de llegadas a mandi: el modelo transforma mensajes de WhatsApp o notas de voz transcritas en registros estructurados de llegada de producto, con campos de cultivo, cantidad, peso y precio listos para insertar en una base de datos.
- Creacion de listados de venta: a partir de un mensaje de un agricultor ("kanda 50 bori hai, 18 rupay kilo"), genera el JSON de listado con precio normalizado a rupias por quintal y banderas de ambiguedad para que el operador confirme datos faltantes.
- Emparejamiento comprador-vendedor: los campos commodity, grade, mandi y asking_price_inr_per_quintal permiten filtrar y cruzar lotes con demandas de compradores de forma automatizada.
- Revision humana asistida: la lista ambiguities (presente en el 68,8% de los aciertos con prompt de reglas) indica al operador que campos confirmar antes de publicar el lote, reduciendo errores en produccion.
- Digitalizacion de notas de voz transcritas: el modelo procesa texto, por lo que puede encadenarse detras de un sistema de speech-to-text para convertir notas de voz de agricultores en registros estructurados, siempre que se revise el resultado.
- Analisis de precios declarados: al normalizar todos los precios a rupias por quintal, permite agregar y comparar precios solicitados por cultivo y region en paneles internos, sin que el modelo emita recomendaciones de precio.
- Clasificacion de cultivos y variedades: los campos commodity y variety permiten etiquetar mensajes entrantes para enrutarlos a los equipos o sistemas correspondientes.

## Benchmarks y rendimiento

Evaluacion sobre 192 mensajes de prueba escritos a mano (73 hinglish, 39 marathi, 32 hindi, 28 telugu, 20 ingles), sin solapamiento exacto con los datos de entrenamiento. "Campos nucleares correctos" significa commodity, weight_kg, grade y precio solicitado correctos (numeros con tolerancia del 0,5%).

| Modelo | JSON valido | Campos nucleares correctos | Commodity | weight_kg | Precio/quintal | Banderas de ambiguedad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Base con prompt de esquema y reglas | 99,5% | 37,5% | 58,3% | 74,5% | 80,7% | 26,0% |
| + este adaptador, solo mensaje raw | 97,9% | 41,7% | 60,9% | 84,4% | 73,4% | 72,9% |
| + este adaptador, con prompt de reglas (mismo prompt que la linea base) | 91,7% | 50,5% | 69,3% | 82,3% | 73,4% | 68,8% |

Campos nucleares correctos por idioma (linea base frente a adaptador con prompt de reglas):

| Idioma | n | Linea base | + adaptador, prompt de reglas |
|---|---|---|---|
| Hindi | 32 | 53,1% | 78,1% |
| Hinglish | 73 | 31,5% | 47,9% |
| Marathi | 39 | 33,3% | 46,2% |
| Telugu | 28 | 7,1% | 21,4% |
| Ingles | 20 | 85,0% | 65,0% |

Mejora principal con el mismo prompt: campos nucleares correctos 37,5% a 50,5% (+13,0 puntos, +35% relativo); banderas de ambiguedad 26,0% a 68,8%; commodity +11,0, unit +10,4, mandi +8,4, weight_kg +7,8 puntos.

Regresiones reportadas por el autor: el precio por quintal baja de 80,7% a 73,4% (posiblemente por etiquetas sinteticas de precio por maund en los datos de entrenamiento, no confirmado); la validez JSON cae a 91,7% con el prompt de reglas (97,9% sin el); el ingles baja de 85% a 65% con n = 20, donde un mensaje equivale a 5 puntos; el telugu sigue siendo debil. Una ejecucion posterior con 384 tokens nuevos y un post-validador determinista (recalcular weight_kg, reconciliar banderas, nombres canonicos de cultivo) dio puntuaciones identicas, por lo que los errores restantes son de lectura de cantidades, unidades y precios, no de truncamiento ni aritmetica.

Configuracion de evaluacion: Kaggle Tesla T4, decodificacion greedy, batch 8, max 256 tokens nuevos; aproximadamente 3,7 s por mensaje con batch 8. La linea base es un modelo base preentrenado, no instruction-tuned, por lo que subestima lo que un buen prompt sobre un modelo instruct podria lograr.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 0,5 GB en el repositorio; el modelo base Qwen3-4B-Base requiere memoria adicional segun el tipo de cuantizacion, dato no publicado.
- GPU recomendadas: no disponible. La evaluacion del autor se ejecuto en una Kaggle Tesla T4.
- Cabe en GPU de consumo: no disponible de forma explicita; por el tamano del modelo base (4B) y la T4 empleada en la evaluacion, es plausible en GPU de consumo con cuantizacion, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: no disponible. El modelo se distribuye como adaptador PEFT/LoRA sobre Qwen3-4B-Base y se carga con la libreria peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: aproximadamente 3,7 s por mensaje con batch 8 y decodificacion greedy en Tesla T4, max 256 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mandi Lot Extractor (Qwen3-4B-Base + LoRA) | 4B (base) + adaptador LoRA | No disponible | 50,5% campos nucleares correctos con prompt de reglas | Apache 2.0 | Hugging Face (TanX-07) |
| Qwen3-4B-Base con prompt de esquema y reglas | 4B | No disponible | 37,5% campos nucleares correctos | Apache 2.0 | Hugging Face (Qwen) |
| Otros modelos de extraccion de informacion agricola multilingue en lenguas indias | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible otros modelos comparables especificos para extraccion de lotes agricolas en lenguas indias. La unica comparativa publicada es frente al modelo base Qwen3-4B-Base con prompt.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos: la redaccion es mas limpia que las transcripciones reales de notas de voz, por lo que el rendimiento en produccion con mensajes reales puede ser inferior.
- Riesgo de alucinacion controlado parcialmente: el modelo devuelve null con bandera de ambiguedad en lugar de adivinar, pero la validez JSON baja al 91,7% con el prompt de reglas.
- Precio por quintal: regresion de 80,7% a 73,4% frente a la linea base, posiblemente por etiquetas sinteticas de precio por maund; no confirmado.
- Ingles: regresion de 85% a 65% con n = 20, muestra pequena.
- Telugu: rendimiento debil (21,4% de campos nucleares correctos), muy por debajo de hindi (78,1%).
- Cobertura limitada a diez cultivos (soja, trigo, maiz, algodon, cebolla, chana, cacahuete, curcuma, tur y arroz); los cultivos fuera de ese conjunto quedan fuera de alcance.
- Solo texto: no procesa audio, por lo que los errores de reconocimiento de voz no estan cubiertos.
- Fuera de alcance: asesoramiento o descubrimiento de precios, decisiones comerciales o crediticias, y cualquier uso donde una extraccion erronea pueda causar dano financiero sin revision humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revision humana en el flujo de trabajo por los errores de extraccion documentados.
- 1 maund se fija en 40 kg, aunque los valores regionales varian.
- La win rate de 0,9012 de AutoScientist es una metrica interna de la plataforma, no la precision de la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/TanX-07/mandi-lot-extractor-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Notebook de evaluacion (linea base frente a fine-tuned): https://www.kaggle.com/code/tanmaykayande07/mandi-lot-extractor-baseline-vs-fine-tuned-eval
- Adaption AutoScientist, Invent a Dataset y Translate: no disponible (sin URL en la informacion proporcionada)
