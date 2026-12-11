# Poindexter-Labs/Copernicus-57B

## Resumen

Copernicus (57B) es un modelo de decisión desarrollado por Poindexter Labs que, en lugar de generar texto libre, devuelve decisiones estructuradas sobre opciones proporcionadas por la aplicación. Combina dos componentes —uno basado en Gemma y otro en Qwen— que suman aproximadamente 57 mil millones de parámetros, y su diseño de inferencia en dos partes está inspirado en REAX 1.3. Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y se sirve mediante el Copernicus Engine, que expone un endpoint compatible con `/v1/systemone`.

El modelo resuelve un problema concreto: aplicaciones que necesitan una decisión explícita (elegir una opción, evaluar una proposición sí/no o puntuar un ítem según una rúbrica) con distribuciones de probabilidad asociadas, en lugar de una respuesta en lenguaje natural que luego hay que parsear. Soporta tres tipos de respuesta: `choice`, `noul` y `score`. Según la model card, alcanzó 71,8 puntos en el Jev Decision Index (12 de noviembre de 2026), empatado en segunda posición global, y 75,3 en la clasificación solo pública, donde quedó primero.

Es relevante para enrutamiento de agentes, selección de herramientas, clasificación y verificación, ámbitos donde la salida estructurada y calibrada importa más que la fluidez del texto. Su punto débil práctico es el coste de despliegue: requiere unos 110 GB de disco y una GPU de 96 GB según la configuración de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de dos componentes (uno basado en Gemma, otro en Qwen), inferencia en dos partes inspirada en REAX 1.3 |
| Parametros totales | Aproximadamente 57 mil millones entre los dos componentes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 de grano fino (kernel `finegrained-fp8`); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorios `part-g/` y `part-q/`) |

## Arquitectura y entrenamiento

La model card describe Copernicus como la combinación de dos modelos de decisión, uno de base Gemma y otro de base Qwen, con un diseño de inferencia en dos partes inspirado en REAX 1.3. El repositorio se organiza en dos directorios de pesos (`part-g/` y `part-q/`) que el runtime necesita simultáneamente. La interfaz principal no es la generación de texto sino las peticiones de decisión estructuradas contra el endpoint `/v1/systemone`, con tipos de respuesta `choice`, `noul` y `score`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de atención o decodificación más allá del esquema de inferencia en dos partes y el uso de kernels FP8 de grano fino para el despliegue.

## Capacidades

- Decisión de tipo `choice`: selecciona una clave de un conjunto explícito de opciones y devuelve probabilidades por opción.
- Decisión de tipo `noul`: evalúa una proposición de sí/no y devuelve la probabilidad de `true`.
- Decisión de tipo `score`: puntúa un ítem contra una rúbrica ordenada y devuelve la puntuación esperada y las probabilidades por nivel.
- Entrada de texto y contexto estructurado serializable en JSON.
- Salida con distribuciones de probabilidad, apta para umbrales y calibración en producción.
- Soporte para enrutamiento de agentes y selección de herramientas según la model card.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: con una decisión `choice` sobre equipos (facturación, identidad, etc.) y el estado de la conversación como contexto, el modelo devuelve la clave del equipo y su probabilidad, lo que permite derivar a revisión humana cuando la confianza es baja.
- Selección de herramientas en un agente: dado el estado de la tarea y un catálogo de herramientas descritas en JSON, una decisión `choice` elige la herramienta adecuada y expone la distribución de probabilidad para detectar ambigüedad.
- Verificación de respuestas: una decisión `noul` evalúa si una afirmación generada por otro modelo está respaldada por el contexto, actuando como filtro antes de mostrar la respuesta al usuario.
- Clasificación con rúbrica: una decisión `score` puntúa la calidad de un texto, la relevancia de un resultado de búsqueda o la gravedad de una incidencia según niveles ordenados, devolviendo la puntuación esperada.
- Moderación y triaje de contenido: evaluar proposiciones binarias sobre el contenido (por ejemplo, si infringe una política concreta) y usar la probabilidad de `true` como señal para revisión.
- Prototipado de sistemas de decisión: el endpoint `/v1/systemone` permite integrar el modelo en pipelines existentes sin adaptar la lógica de parseo de texto libre, útil para experimentar con enrutamiento y verificación antes de invertir en infraestructura propia.

## Benchmarks y rendimiento

| Benchmark | Copernicus-57B | Copernicus-31B | Posición |
|---|---|---|---|
| Jev Decision Index (global, 12-11-2026) | 71,8 | 72,1 | Empatados en 2.ª posición |
| Jev Decision Index (solo público) | 75,3 | no disponible | 1.ª posición |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de lenguaje.

## Requisitos de hardware

- Disco: aproximadamente 110 GB para los archivos del modelo, más espacio para paquetes y temporales.
- VRAM: la configuración de referencia usa una GPU NVIDIA de 96 GB; no se documenta una estimación menor con cuantización.
- GPU recomendadas: GPU de 96 GB (por ejemplo, A100 80 GB no alcanza según la referencia; se requiere una unidad de 96 GB como H100/H200 o similar). No se indica compatibilidad con GPU de consumo.
- Entorno de referencia: Linux, Python 3.11, driver NVIDIA compatible con CUDA 13 y PyTorch 2.11.0 (build cu130).
- Despliegue: Copernicus Engine (`copernicus_serve.py`) con el repositorio `reax-subnet`; endpoint HTTP en `/v1/systemone` y comprobación de salud en `/healthz`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la carga del modelo y la cuantización pueden tardar varios minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Copernicus-57B | ~57B (dos componentes) | no disponible | Decisión estructurada (`choice`, `noul`, `score`) | Apache 2.0 | Hugging Face, engine propio |
| Copernicus-31B | ~31B (según nombre) | no disponible | Decisión estructurada | Apache 2.0 | Hugging Face |
| REAX 1.3 | no disponible | no disponible | Decisión estructurada; inspiración del diseño | no disponible | Hugging Face (`decisionmodels/REAX-1.3`) |

No se dispone de datos suficientes para comparar con modelos de decisión o clasificación de propósito general en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Solo admite inglés; no se declaran otros idiomas.
- No es un modelo generativo de texto: su uso está limitado a los tipos de decisión `choice`, `noul` y `score`.
- No se documentan sesgos conocidos ni evaluaciones de robustez o calibración fuera del Jev Decision Index.
- Riesgo de alucinación no evaluado en la información disponible; al devolver probabilidades, conviene fijar umbrales y derivar a revisión humana los casos de baja confianza.
- El despliegue exige hardware de gama alta (GPU de 96 GB) y unos 110 GB de disco, lo que limita su uso en entornos con recursos ajustados.
- La licencia Apache 2.0 permite uso comercial, pero la model card recomienda evaluar la idoneidad para cada caso de uso concreto.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.
- El modelo depende de versiones muy específicas de PyTorch, transformers, accelerate y safetensors, y de dos repositorios externos con commits fijados; la reproducibilidad exige respetar esas versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Poindexter-Labs/Copernicus-57B
- Modelo Copernicus-31B: https://huggingface.co/Poindexter-Labs/Copernicus-31B
- Web de Poindexter Labs: https://www.poindexterlabs.ai/
- Copernicus Engine (rama copernicus-57b): https://github.com/poindexter-stk/copernicus-engine/tree/copernicus-57b
- Repositorio reax-subnet: https://github.com/reaxlabs/reax-subnet
- REAX 1.3: https://huggingface.co/decisionmodels/REAX-1.3
- Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
