# siddsukh/artha-1.1b-v2.2

## Resumen

Artha-1.1b-v2.2 es un fine-tune LoRA de TinyLlama-1.1B-Chat-v1.0 desarrollado por el usuario siddsukh. Su proposito no es la generacion de texto general, sino la traduccion de instrucciones en ingles a Artha, una notacion compacta de estilo matematico disenada para comprimir prompts. El modelo convierte frases como "Boil this report down to 3 bullet points and stick to the facts" en expresiones como `sum[report](#3, fmt:bullets) +facts`, reduciendo el numero de tokens de la instruccion.

La relevancia del proyecto reside en su enfoque especializado: en lugar de competir en capacidades generales, ataca un problema concreto como es el coste en tokens de las instrucciones enviadas a modelos de lenguaje. El modelo incorpora un tokenizer extendido con 139 tokens propios de la notacion Artha, ademas de tres tokens especiales, lo que permite representar acciones, etiquetas y operadores como unidades atomicas.

Con 1.1 mil millones de parametros y una licencia MIT, el modelo esta pensado para entornos donde el ahorro de tokens en la instruccion sea relevante y se controle el tokenizer del modelo consumidor. La model card reporta un ahorro de tokens de entre el 29% y el 41% en sus pruebas, aunque advierte que dicho ahorro solo aplica a modelos que utilicen este tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama-1.1B-Chat-v1.0) con adaptador LoRA |
| Parametros totales | 1.1B (modelo base) mas adaptador LoRA (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de TinyLlama-1.1B-Chat-v1.0) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base segun herramientas estandar) |
| Idiomas soportados | no disponible (entrada en ingles; salida en notacion Artha) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.1B parametros, sobre el que se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0.05 sobre las proyecciones q/k/v/o. Ademas del adaptador, se entrenan `embed_tokens` y `lm_head`, y el tokenizer se amplia con 3 tokens especiales y 139 tokens de Artha (acciones, etiquetas, prefijos de etiqueta, restricciones, salidas y operadores), con espaciado no legacy. Los nuevos embeddings se inicializan a partir de la media de sus subpiezas originales.

El entrenamiento consistio en una epoca sobre 48.000 pares sinteticos descontaminados, con funcion de perdida calculada unicamente sobre la salida en Artha, learning rate de 2e-4 y schedule coseno. Los datos son sinteticos, generados mediante plantillas con multiples formulaciones. La descontaminacion se realizo contra ambos conjuntos de prueba: se excluyeron prompts de test, temas usados solo en test y cualquier par con un solapamiento de palabras del 60% o superior con un prompt de prueba.

## Capacidades

- Traduccion de instrucciones en ingles a la notacion compacta Artha.
- Cobertura de 37 acciones del spec de Artha: resumir, explicar, generar, email, comparar, traducir, corregir, revisar, testear, documentar, refactorizar, comprobacion de seguridad, extraer, clasificar, ordenar, analizar, planificar, optimizar, acortar, reescribir, convertir, pros/contras, estimar, puntuar, validar, entre otras.
- Soporte de peticiones multi-paso mediante el operador `>>`.
- Soporte de condicionales, por ejemplo `val[code] ? fix[code] : doc[code]`.
- Manejo de ingles informal: erratas, minusculas, "pls", "vs", "tldr".
- Representacion de valores como reglas: las etiquetas comunes son tokens unicos (`lang:fr`, `code:py`); cualquier otro idioma o lenguaje de programacion se escribe como prefijo mas valor (`lang:` `sv`, `code:` `scala`), lo que permite generalizar a valores no vistos.
- No dispone de tool calling, function calling, capacidades de agente general, vision ni audio.

## Casos de uso

- Compresion de prompts en pipelines propios: el modelo traduce instrucciones en ingles a Artha antes de enviarlas a un LLM cuyo tokenizer se haya extendido con la notacion, reduciendo el coste en tokens de la instruccion.
- Estandarizacion de instrucciones en sistemas internos: convertir peticiones en lenguaje natural a una representacion formal y consistente que facilite el enrutado o la validacion automatica.
- Preprocesado de ordenes en asistentes de codigo: transformar peticiones como "audita este servicio Go y corrige lo que encuentres" en `sec[code](code:go) >> fix[code]`, util para orquestar acciones en herramientas de desarrollo.
- Generacion de plantillas de tareas: a partir de una frase libre, obtener una expresion Artha que sirva como plantilla reutilizable en un sistema de gestion de tareas o agentes.
- Investigacion sobre compresion de prompts: el modelo y su tokenizer sirven como banco de pruebas para estudiar el ahorro de tokens en instrucciones y la fidelidad de la representacion.
- Normalizacion de peticiones multilingues de destino: extraer y codificar el idioma o el tono de una instruccion (`lang:ko`, `tone:friendly`) para su uso posterior en sistemas de traduccion.
- Filtrado y clasificacion de intenciones: la salida Artha actua como etiqueta estructurada de la accion solicitada, aprovechable en sistemas de enrutado de peticiones.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluados sobre prompts escritos a mano, con ahorro de tokens medido sobre la salida del propio modelo y su tokenizer):

| Prueba | Prompts | Exact match | Artha valido | Accion correcta | Tokens ahorrados |
|---|---|---|---|---|---|
| Test A (escritos a mano) | 73 | 82% | 99% | 99% | 29% |
| Test B (nuevos, posteriores al generador) | 40 | 72,5% | 100% | 100% | 36,5% |
| Valores reservados (nunca en entrenamiento) | 10 | 80% | 100% | 100% | 7,5% |
| Pares generados reservados | 500 | 100% | 100% | 100% | 41% |

Progreso entre versiones en las mismas pruebas:

| Version | Test A exact | Test B exact | Valores reservados exact |
|---|---|---|---|
| v2 | 36% | no disponible | no disponible |
| v2.1 | 82% | 70% | 10% |
| v2.2 | 82% | 72,5% | 80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.1B en bfloat16 ocupa aproximadamente 2,2 GB de pesos; con el adaptador y el tokenizer extendido, el consumo total en inferencia ronda los 3-4 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superiores funcionan sin problema. A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), y potencialmente llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, aunque la model card no documenta este flujo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artha-1.1b-v2.2 | 1.1B (LoRA) | no disponible | Compresion de prompts a notacion Artha | MIT | Hugging Face |
| TinyLlama-1.1B-Chat-v1.0 | 1.1B | 2.048 tokens | Chat general | Apache 2.0 | Hugging Face |
| Modelos de compresion de prompts genericos | no disponible | no disponible | Compresion de prompts | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos (plantillas con multiples formulaciones); las peticiones en lenguaje libre alejadas de esos patrones pueden fallar. En prompts nuevos escritos a mano, aproximadamente 1 de cada 4 no obtiene una coincidencia exacta, aunque casi todos producen la accion correcta y sintaxis valida.
- En ocasiones acorta o reformula el sujeto (por ejemplo, `research paper` pasa a `research`) o elimina un modificador.
- El ahorro de tokens solo aplica a modelos que utilicen este tokenizer. Los LLM alojados (GPT, Claude y similares) tokenizan Artha con sus propios vocabularios, donde tipicamente no resulta mas corta que el ingles.
- El ahorro se refiere unicamente a la instruccion; con un documento adjunto, la proporcion de tokens totales ahorrados es pequena.
- No se han documentado sesgos especificos, pero al derivar de TinyLlama hereda los sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion en la generacion de notacion: puede producir expresiones sintacticamente validas pero semanticamente incorrectas para peticiones ambiguas.
- La licencia MIT permite uso comercial, pero el modelo base TinyLlama tiene su propia licencia Apache 2.0 que debe respetarse.
- No esta pensado para generacion de texto general, razonamiento, codigo ni tareas conversacionales; su uso fuera de la compresion de prompts no esta soportado.

## Enlaces

- Hugging Face: https://huggingface.co/siddsukh/artha-1.1b-v2.2
- GitHub: https://github.com/sidvsukhi/artha
- Version anterior v2: https://huggingface.co/siddsukh/artha-1.1b-v2
- Version anterior v1: https://huggingface.co/siddsukh/artha-1.1b
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
