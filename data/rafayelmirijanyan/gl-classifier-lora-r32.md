# rafayelmirijanyan/gl-classifier-lora-r32

## Resumen

`gl-classifier-lora-r32` es un adaptador LoRA (QLoRA) desarrollado por rafayelmirijanyan que se monta sobre el modelo base `unsloth/Llama-3.2-1B-Instruct` para resolver una tarea concreta de clasificacion: asignar una descripcion de transaccion bancaria a una de 20 cuentas contables (por ejemplo, `UBER *EATS` → Meals and Entertainment, o `GUSTO TAX PAYMENT` → Payroll Taxes). No es un modelo de proposito general, sino un ajuste fino orientado a la categorizacion contable automatica dentro del dominio financiero estadounidense.

El modelo base es un transformer decoder-only de la familia Llama 3.2 con 1.000 millones de parametros, publicado por Meta y redistribuido por Unsloth en su variante Instruct. El adaptador anade matrices de bajo rango sobre todas las proyecciones de atencion y MLP, con rango 32 y alpha 32, entrenadas mediante QLoRA con la libreria Unsloth sobre aproximadamente 6.000 descripciones bancarias sinteticas.

Su relevancia practica esta en que demuestra que un ajuste fino ligero (13 minutos en una T4 gratuita de Colab) supera de forma clara tanto al modelo base en zero-shot y few-shot como a una linea base clasica de TF-IDF con regresion logistica en la tarea de clasificacion contable, alcanzando un 57,6 % de accuracy y un 53,7 % de macro-F1 en un conjunto de prueba con comercios no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Llama 3.2 1B Instruct |
| Parametros totales | Adaptador LoRA sobre modelo base de 1.000 millones de parametros (tamano del adaptador no disponible; repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion del base); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponible (entrenado sobre cadenas bancarias sinteticas de estilo estadounidense) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT); fusionable a los pesos del modelo base |
| Rango LoRA / alpha | 32 / 32 |
| Modulos objetivo | Todas las proyecciones de atencion y MLP |
| Libreria | PEFT, Unsloth |
| Pipeline declarado | text-generation |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA mediante Unsloth sobre el modelo base Llama 3.2 1B Instruct, con rango 32, alpha 32 y matrices de bajo rango aplicadas a todas las proyecciones de atencion y MLP. La tasa de aprendizaje es 2e-4, con 2 epocas y calculo de la perdida unicamente sobre la respuesta (loss on the answer only), lo que concentra el ajuste en la generacion de la etiqueta contable y no en el prompt. El entrenamiento completo tarda aproximadamente 13 minutos en una GPU T4 gratuita de Colab.

Los datos de entrenamiento consisten en unas 6.000 descripciones bancarias sinteticas de estilo estadounidense, etiquetadas contra un unico plan contable fijo de 20 cuentas. El prompt de inferencia debe replicar exactamente el formato de entrenamiento: un mensaje de sistema que enumera las 20 cuentas y la descripcion bancaria cruda como mensaje de usuario. El autor proporciona la funcion `build_messages` en `glc/prompts.py` del repositorio para garantizar esa consistencia. Para servir el modelo, el autor recomienda fusionar el adaptador con `merge_and_unload()`, ya que en vLLM resulto 3 veces mas rapido que cargar el adaptador por separado y produce las mismas respuestas.

## Capacidades

- Clasificacion de descripciones de transacciones bancarias en una de 20 cuentas contables predefinidas.
- Generacion de texto conversacional heredada del modelo base Llama 3.2 1B Instruct.
- Mapeo de comercios y cadenas de texto bancario a categorias contables (por ejemplo, comidas, impuestos de nomina, gastos de vehiculo).
- Inferencia de baja latencia tras la fusion del adaptador (51 ms de p50 en una T4 con vLLM).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no documentadas; el entrenamiento se limita a cadenas en ingles de estilo estadounidense.

## Casos de uso

- Categorizacion automatica de transacciones en herramientas de contabilidad: el adaptador recibe la descripcion cruda de la tarjeta o extracto y devuelve la cuenta contable correspondiente, reduciendo la revision manual en flujos de conciliacion.
- Preetiquetado en pipelines de gastos de empresa: se usa como primera pasada sobre transacciones nuevas para proponer una cuenta, que un humano o una regla posterior valida o corrige.
- Prototipado rapido de clasificadores financieros: al entrenarse en 13 minutos en una T4, sirve como base para experimentar con planes contables propios o dominios de gasto distintos antes de invertir en un modelo mayor.
- Servicio de alto throughput en hardware modesto: tras fusionar y servir con vLLM, el autor reporta 105 peticiones por segundo en una T4, adecuado para lotes de conciliacion nocturna.
- Enriquecimiento de datos para analitica de gastos: clasificar grandes volumenes de transacciones para agregar el gasto por categoria contable sin intervencion manual.
- Linea base interna frente a reglas heurísticas: supera a TF-IDF con regresion logistica (0,576 frente a 0,387 de accuracy) en comercios no vistos, por lo que puede sustituir clasificadores basados en palabras clave en entornos con vocabulario de comercios variable.
- Evaluacion de tecnicas QLoRA/Unsloth: como ejemplo reproducible de ajuste fino ligero con datos sinteticos y evaluacion honesta, util para equipos que valoran la viabilidad de adaptadores pequenos en tareas de clasificacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de prueba con comercios nunca vistos en entrenamiento (aproximadamente 18 comercios, muestra pequena segun el propio autor):

| Enfoque | Accuracy | Macro-F1 |
|---|---|---|
| Llama 3.2 1B, zero-shot | 0,051 | 0,047 |
| Llama 3.2 1B, 5-shot | 0,199 | 0,164 |
| TF-IDF + regresion logistica | 0,387 | 0,403 |
| Este adaptador | 0,576 | 0,537 |

Rendimiento de servicio reportado: fusionado en los pesos base y servido con vLLM en una GPU T4, 51 ms de latencia p50 y 105 peticiones por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor no la especifica; con un modelo base de 1.000 millones de parametros en fp16 se situa en torno a 2-3 GB, y el adaptador anade una fraccion minima (repo de 0,1 GB).
- GPU recomendadas: el autor valida el servicio en una NVIDIA T4; cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente para el modelo fusionado en fp16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no publica pruebas especificas.
- Opciones de despliegue: vLLM (recomendado por el autor tras fusionar con `merge_and_unload()`), transformers con PEFT, y en principio llama.cpp u Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: 51 ms p50 y 105 peticiones/s en T4 con vLLM tras la fusion; la carga del adaptador por separado resulto 3 veces mas lenta en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gl-classifier-lora-r32 | 1B (base) + adaptador | No disponible | 0,576 | llama3.2 | Hugging Face, 22 descargas |
| Llama 3.2 1B Instruct zero-shot | 1B | No disponible | 0,051 | llama3.2 | Hugging Face (unsloth) |
| Llama 3.2 1B Instruct 5-shot | 1B | No disponible | 0,199 | llama3.2 | Hugging Face (unsloth) |
| TF-IDF + regresion logistica | No aplica | No aplica | 0,387 | No aplica | Implementacion propia |

No se dispone de comparacion con otros adaptadores de clasificacion contable en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente con cadenas bancarias sinteticas de estilo estadounidense; no ha visto extractos reales.
- Funciona con un unico plan contable fijo de 20 cuentas; no generaliza a otros planes sin reentrenamiento.
- No conoce reglas especificas de empresa: por ejemplo, clasifica alquileres de coche como Vehicle Expenses cuando la politica interna indica Travel.
- El conjunto de prueba es muy pequeno (alrededor de 18 comercios), por lo que las cifras exactas deben tomarse con cautela, tal como advierte el autor.
- El prompt debe coincidir exactamente con el de entrenamiento (mensaje de sistema con las 20 cuentas y descripcion cruda como usuario); desviarse de ese formato degrada la salida.
- Riesgo de alucinacion inherente al modelo base: puede generar texto fuera de la lista de cuentas o respuestas no validas si la entrada se aleja de la distribucion de entrenamiento.
- Licencia llama3.2: el uso comercial queda sujeto a los terminos de la licencia de Llama 3.2 de Meta, que deben revisarse antes de desplegar en produccion.
- No se documentan capacidades multilingues ni soporte de tool calling; no debe asumirse su funcionamiento fuera del ingles y de la tarea de clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafayelmirijanyan/gl-classifier-lora-r32
- Repositorio con codigo, datos, lineas base y evaluacion completa: https://github.com/rafayelmirijanyan1997/gl-classifier-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
