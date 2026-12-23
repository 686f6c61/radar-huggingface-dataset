# TanX-07/mandi-lot-extractor-qwen3-4b-lora

## Resumen

Mandi Lot Extractor es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Base, publicado por el usuario TanX-07, que convierte mensajes breves de agricultores o comisionistas indios en un único objeto JSON con los datos de un lote de producto agrícola: commodity, variedad, cantidad, unidad, peso por saco, peso total, grado, precio pedido en rupias por quintal, mandi y ambigüedades. Los mensajes de entrada pueden estar en inglés, hindi, marathi, telugu o hinglish, y con frecuencia son code-mixed.

El adaptador se entrenó con 1.594 filas sintéticas de SFT generadas con las herramientas Adaption Invent a Dataset y Translate, y cubre diez cultivos (soja, trigo, maíz, algodón, cebolla, chana, cacahuete, cúrcuma, tur y arroz). Su relevancia práctica está en la extracción estructurada de información en dominios rurales multilingües, donde los mensajes son informales y los modelos base suelen fallar al normalizar unidades y precios.

El adaptador tiene licencia Apache 2.0, se distribuye en formato safetensors mediante PEFT y ocupa 0,5 GB en el repositorio. No es un modelo autónomo: requiere cargar Qwen/Qwen3-4B-Base y aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3-4B-Base; adaptador LoRA con rango 64 y alpha 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés, hindi, marathi, telugu (y hinglish code-mixed) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parámetros. El LoRA se configuró con rango 64, alpha 128, dropout 0,0, y se aplicó a todas las capas de proyección de atención y MLP (q, k, v, o, gate, up, down). El entrenamiento fue supervisado (SFT) durante 4 épocas, con learning rate 5e-5, schedule coseno (warmup 0,05, min LR ratio 0,1), max grad norm 1,0, weight decay 0,01, batch size "max" y `train_on_inputs` desactivado.

Los datos de entrenamiento son 1.594 filas prompt/completion sintéticas: 1.500 ejemplos en inglés/hinglish generados con Adaption Invent a Dataset, filtrados con validadores deterministas hasta 921 filas, traducidos a hindi, marathi y telugu con Adaption Translate y revalidados con las etiquetas originales. La distribución final es 883 originales, 241 telugu, 236 hindi y 234 marathi, sin entradas duplicadas. La cobertura por cultivo es: soja 227, trigo 207, maíz 160, algodón 160, cebolla 155, chana 152, cacahuete 135, cúrcuma 121, tur 120, arroz 117, más 40 filas sin commodity resoluble. 500 filas llevan al menos una bandera de ambigüedad. El proceso lo orquestó Adaption AutoScientist en modo raw, con un win rate interno de 0,9012 (objetivo 0,7), y se detuvo tras 1 iteración de las 3 permitidas.

Las convenciones que sigue el modelo son explícitas: 1 maund = 40 kg fijo; un saco solo tiene peso si el mensaje lo indica; un precio sin unidad ("rate 4200") se interpreta como rupias por quintal, y los precios por kg, maund o tonelada se convierten; los valores ausentes se devuelven como null más una bandera de ambigüedad en lugar de adivinarse; las autocorrecciones usan el valor final.

## Capacidades

- Extracción de información estructurada: convierte texto libre en un objeto JSON con diez campos definidos (commodity, variety, quantity, unit, bag_weight_kg, weight_kg, grade, asking_price_inr_per_quintal, mandi, ambiguities).
- Normalización de unidades y precios: convierte precios por kg, maund o tonelada a rupias por quintal, y aplica la convención 1 maund = 40 kg.
- Detección de ambigüedades: marca valores ausentes o contradictorios con banderas como `bag_weight_missing` o `price_unit_unclear` en lugar de inventar datos.
- Multilingüe y code-mixed: procesa mensajes en inglés, hindi, marathi, telugu y hinglish.
- Dominio agrícola indio: cubre diez cultivos y referencias a mandis (mercados mayoristas).
- Generación de texto conversacional (pipeline text-generation), aunque el uso previsto es la extracción JSON.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Digitalización de mensajes de WhatsApp de agricultores: el modelo convierte mensajes como "kanda 50 bori hai, 18 rupay kilo" en registros JSON estructurados para listados de venta, registros de llegada a mandi o emparejamiento con compradores.
- Registro de llegadas en mercados mayoristas: a partir de notas de voz transcritas o mensajes de comisionistas, se generan filas estructuradas con commodity, peso y precio pedido para alimentar sistemas de gestión de mandi.
- Human-in-the-loop en atención al agricultor: las banderas de `ambiguities` indican al operador humano qué campos debe confirmar antes de cerrar una transacción, reduciendo el riesgo de errores financieros.
- Normalización de precios entre unidades: el modelo convierte precios expresados por kg, maund o tonelada a rupias por quintal, lo que facilita comparar ofertas entre mercados.
- Procesamiento multilingüe en el sector rural: al cubrir hindi, marathi, telugu y hinglish, permite desplegar un único extractor en varios estados de India sin modelos separados por idioma.
- Preprocesamiento para análisis de mercado: los JSON extraídos pueden agregarse para estudiar volúmenes y precios pedidos por cultivo y mandi en paneles de datos.
- Filtrado de mensajes fuera de alcance: las 40 filas de entrenamiento sin commodity resoluble enseñan al modelo a devolver null cuando el mensaje no describe un lote agrícola válido.

## Benchmarks y rendimiento

Evaluación sobre 192 mensajes de prueba escritos a mano (73 hinglish, 39 marathi, 32 hindi, 28 telugu, 20 inglés), sin solapamiento exacto con el entrenamiento. "Core fields all correct" significa que commodity, weight_kg, grade y precio pedido son correctos (números con tolerancia del 0,5%).

| Modelo | JSON válido | Core fields all correct | Commodity | weight_kg | Precio/quintal | Banderas de ambigüedad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Base con prompt de esquema y reglas | 99,5% | 37,5% | 58,3% | 74,5% | 80,7% | 26,0% |
| + este adaptador, solo mensaje crudo | 97,9% | 41,7% | 60,9% | 84,4% | 73,4% | 72,9% |
| + este adaptador, con prompt de reglas | 91,7% | 50,5% | 69,3% | 82,3% | 73,4% | 68,8% |

Con el mismo prompt, el adaptador mejora los campos núcleo del 37,5% al 50,5% (+13,0 puntos, +35% relativo) y las banderas de ambigüedad del 26,0% al 68,8%.

Core fields all correct por idioma:

| Idioma | n | Baseline | + adaptador, prompt de reglas |
|---|---|---|---|
| Hindi | 32 | 53,1% | 78,1% |
| Hinglish | 73 | 31,5% | 47,9% |
| Marathi | 39 | 33,3% | 46,2% |
| Telugu | 28 | 7,1% | 21,4% |
| Inglés | 20 | 85,0% | 65,0% |

Regresiones reportadas por el autor: el precio por quintal baja del 80,7% al 73,4% (posiblemente por etiquetas sintéticas de precio por maund, no confirmado); la validez JSON baja al 91,7% con el prompt de reglas (97,9% sin él); el inglés baja del 85% al 65% con n = 20; el telugu sigue siendo débil. Un experimento posterior con 384 tokens nuevos y un post-validador determinista dio puntuaciones casi idénticas, lo que indica que los errores restantes son de lectura de cantidades, unidades y precios, no de truncamiento ni aritmética.

Configuración de evaluación: Kaggle Tesla T4, decodificación greedy, batch 8, máximo 256 tokens nuevos, aproximadamente 3,7 s por mensaje a batch 8.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,5 GB, pero la inferencia requiere cargar el modelo base Qwen3-4B-Base; en fp16 son aproximadamente 8 GB, y en cuantizaciones de 4 bits alrededor de 2,5-3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor evaluó en una Tesla T4. Para el modelo base de 4B, GPUs como RTX 4090, A100 o H100 son suficientes con holgura; en consumer GPU, una RTX 3060 de 12 GB o superior permite cargar el modelo base en fp16.
- Cabe en consumer GPU: sí, en GPUs con al menos 8-12 GB de VRAM para el modelo base en fp16, o menos con cuantización.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con la librería `peft` sobre el modelo base. El autor no documenta despliegues con vLLM, llama.cpp, Ollama o TGI; la fusión del adaptador con el base permitiría usar esos motores, pero no está confirmado en la información disponible.
- Latencia y throughput: aproximadamente 3,7 s por mensaje con batch 8 en Tesla T4, decodificación greedy y máximo 256 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mandi Lot Extractor (Qwen3-4B-Base + LoRA) | 4B (base) + adaptador LoRA | No disponible | Extracción JSON agrícola multilingüe (en, hi, mr, te) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-4B-Base con prompt | 4B | No disponible | Modelo base generalista, sin ajuste para extracción | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct | 4B | No disponible | Modelo generalista con instrucciones | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables específicos de extracción agrícola multilingüe en la información proporcionada. La comparación directa disponible es contra el propio Qwen3-4B-Base con prompt, donde el adaptador mejora los campos núcleo del 37,5% al 50,5%.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos y no se han contrastado con mensajes reales de agricultores; el rendimiento en producción puede diferir.
- Riesgo de alucinación: aunque el modelo está entrenado para devolver null más bandera de ambigüedad, los errores de lectura de cantidades, unidades y precios persisten (precio por quintal al 73,4%, telugu al 21,4% en campos núcleo).
- Regresión en inglés: cae del 85% al 65% con el adaptador (n = 20, cada mensaje vale 5 puntos).
- Regresión en precio por quintal: baja del 80,7% al 73,4%, posiblemente por etiquetas sintéticas de precio por maund.
- Validez JSON reducida al 91,7% con el prompt de reglas; sin él sube al 97,9%.
- Telugu sigue siendo débil (21,4% en campos núcleo).
- Fuera de alcance: asesoramiento o descubrimiento de precios, decisiones comerciales o de crédito, cultivos fuera de los diez cubiertos, audio crudo (el modelo lee texto; no cubre errores de reconocimiento de voz) y cualquier uso donde una extracción errónea cause daño financiero sin revisión humana.
- La convención 1 maund = 40 kg es fija, aunque los valores regionales varían.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Base también debe cumplir su propia licencia.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base y aplicar el LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/TanX-07/mandi-lot-extractor-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Notebook de evaluación: https://www.kaggle.com/code/tanmaykayande07/mandi-lot-extractor-baseline-vs-fine-tuned-eval
