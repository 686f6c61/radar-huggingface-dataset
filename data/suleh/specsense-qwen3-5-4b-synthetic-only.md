# suleh/specsense-qwen3.5-4b-synthetic-only

## Resumen

SpecSense 4B (ablación synthetic-only, run A) es un adaptador LoRA de PEFT entrenado por el usuario suleh sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es la extraccion de atributos y la comprension de consultas de comprador en el dominio del comercio electronico, es decir, convertir una consulta de producto escrita en lenguaje natural en una representacion estructurada de los atributos que el usuario esta buscando.

Esta variante concreta es una **ablacion**: se ha entrenado unicamente con 3.900 consultas sinteticas etiquetadas por reglas del dataset `suleh/specsense-buyer-queries`, sin ninguna consulta real de marketplace. El autor la publica como referencia comparativa frente al modelo principal (`suleh/specsense-qwen3.5-4b`), que si incorpora consultas reales de compradores. La diferencia entre ambos es, por tanto, exclusivamente la composicion del conjunto de entrenamiento.

El adaptador ocupa 0,2 GB en el repositorio, se distribuye en formato safetensors con libreria `peft` y hereda la licencia Apache-2.0 del modelo base. Su utilidad practica es acotada: sirve para estudiar el impacto de datos sinteticos frente a datos reales en tareas de extraccion de atributos, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; rango 32, alpha 64 en las proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atencion (q, k, v, o) y de la MLP (gate, up, down) de Qwen/Qwen3.5-4B. El entrenamiento se realizo con Adaption AutoScientist en modo instruction tuning durante 2 iteraciones; la mejor iteracion empleo una tasa de aprendizaje de 1e-4, 4 epocas y un scheduler coseno. El win rate maximo frente al modelo base en su propio conjunto de validacion fue de 0,822.

La innovacion metodologica no reside en la arquitectura, sino en el diseno experimental: este run (A) se entreno exclusivamente con 3.900 consultas sinteticas generadas y etiquetadas mediante reglas, sin consultas reales de compradores. El modelo principal de la familia incorpora consultas reales de marketplace, de modo que la comparacion entre ambos aisla el efecto de los datos sinteticos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de atributos de producto a partir de consultas de comprador en lenguaje natural.
- Comprension de consultas (query understanding) orientada al dominio del comercio electronico.
- Generacion de texto en el dominio especifico de la tarea, heredada del modelo base.
- Carga mediante `AutoModelForImageTextToText` + `PeftModel.from_pretrained`, con el prompt de `specsense/schema.py` y `enable_thinking=False`.
- Razonamiento en modo thinking desactivado por indicacion del autor (etiquetas think deshabilitadas en la inferencia recomendada).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- **Extraccion de atributos en fichas de producto**: el adaptador transforma una consulta como "portatil 14 pulgadas 16 GB RAM ligero" en un conjunto estructurado de atributos (categoria, tamano de pantalla, memoria, caracteristica de peso), util para poblar filtros de busqueda en un catalogo.
- **Normalizacion de consultas de busqueda**: en un motor de busqueda de marketplace, el modelo convierte la consulta libre del usuario en facetas normalizadas que alimentan el indice, mejorando la precision del filtrado.
- **Generacion de filtros dinamicos**: a partir de la consulta, el modelo produce los filtros que la interfaz debe mostrar como seleccionados, reduciendo la friccion en la navegacion por catalogo.
- **Enrutamiento de consultas a categorias**: clasificar la consulta en la categoria de producto correspondiente antes de aplicar reglas de negocio o enrutar a un vertical concreto.
- **Evaluacion de pipelines de datos sinteticos**: como referencia de ablacion, permite medir cuanto se pierde al entrenar solo con datos sinteticos frente a datos reales, informando decisiones sobre la inversion en anotacion humana.
- **Prototipado de asistentes de compra**: integrar el adaptador en un asistente conversacional que, en cada turno, extrae los atributos mencionados por el usuario y los acumula para refinar la busqueda.
- **Investigacion en adaptacion de bajo rango**: sirve como caso de estudio reproducible de LoRA r32 sobre un modelo de 4B para tareas de extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento proporcionado es el win rate maximo frente al modelo base en el conjunto de validacion propio del autor: **0,822**. El autor indica que las puntuaciones de los tres runs sobre los dos conjuntos de test estan en la model card del modelo principal y en el repositorio del proyecto, pero esos valores no se incluyen en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen3.5-4B completo; en cuantizacion de 16 bits serian aproximadamente 8 GB de pesos, y en 4 bits alrededor de 2-3 GB, aunque estos valores son estimaciones generales y no datos publicados por el autor.
- **GPU recomendadas**: no disponible. Por tamano del modelo base, cabria esperar ejecucion en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en aceleradores de datacenter (A100, H100), pero el autor no publica requisitos.
- **Cabe en consumer GPU**: previsiblemente si, dado que el modelo base tiene 4B de parametros, pero no hay confirmacion en la informacion disponible.
- **Opciones de despliegue**: carga via `peft` (`PeftModel.from_pretrained`) sobre `AutoModelForImageTextToText`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suleh/specsense-qwen3.5-4b-synthetic-only (este) | Adaptador LoRA sobre 4B | No disponible | Win rate 0,822 vs base en validacion propia | Apache-2.0 | Hugging Face, 26 descargas |
| suleh/specsense-qwen3.5-4b (modelo principal) | Adaptador LoRA sobre 4B | No disponible | No disponible en esta ficha; incluye consultas reales en entrenamiento | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Referencia base de la comparacion | No disponible en esta ficha | Hugging Face |

La unica comparativa significativa es frente al modelo principal de la misma familia y al modelo base. No se dispone de datos para comparar con adaptadores de extraccion de atributos de otros autores.

## Limitaciones y advertencias

- **Datos de entrenamiento exclusivamente sinteticos**: al no incluir consultas reales de compradores, el adaptador puede no generalizar bien a la distribucion real de consultas de un marketplace; el propio autor recomienda usar el modelo principal salvo que se este comparando.
- **Alcance muy restringido**: es un adaptador de dominio especifico para extraccion de atributos de comercio electronico, no un modelo de proposito general.
- **Dependencia del prompt**: requiere el prompt definido en `specsense/schema.py` y `enable_thinking=False`; usarlo con otro formato de prompt puede degradar el rendimiento.
- **Riesgo de alucinacion**: no se documenta, pero al tratarse de un modelo de 4B entrenado con datos sinteticos etiquetados por reglas, puede inventar atributos no presentes en la consulta.
- **Idiomas**: no disponibles; no hay confirmacion de soporte multilingue.
- **Sesgos**: no documentados. Los datos sinteticos generados por reglas pueden reflejar los sesgos de las reglas de etiquetado.
- **Licencia**: Apache-2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la informacion disponible.
- **Madurez**: 26 descargas y 0 likes; creado y actualizado el mismo dia (17 de diciembre de 2026), sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/suleh/specsense-qwen3.5-4b-synthetic-only
- Modelo principal de la familia: https://huggingface.co/suleh/specsense-qwen3.5-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/suleh/specsense-buyer-queries
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto: mencionado en la model card, sin URL disponible en la informacion proporcionada.
