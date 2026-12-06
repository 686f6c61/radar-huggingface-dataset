# ofintech/cfai-benchmark

## Resumen

CFAI (Chief Financial AI) es un benchmark de evaluación publicado por OfinTech, no un modelo de lenguaje. Mide la capacidad de un LLM para desempeñar tareas propias de un asistente financiero y contable dentro de OfinTech Desk: invocar la herramienta financiera correcta, responder a partir de las cifras proporcionadas sin inventar otras, extraer datos de facturas, clasificar cuentas contables, redactar comentarios de variaciones y rechazar peticiones que un asistente contable debe rechazar.

El conjunto contiene 408 tareas repartidas en siete categorías y cuatro idiomas (inglés, árabe, español y francés), distribuidas sobre ocho empresas ficticias con 51 tareas cada una. Todas las entidades, personas y cifras son inventadas y generadas con una semilla fija; las respuestas esperadas se calculan a partir de los propios datos generados, no se escriben a mano. La versión publicada es la 0.5.1.

Su relevancia radica en que evalúa competencias concretas de un flujo de trabajo financiero real (tool calling, grounding estricto, extracción con formatos numéricos locales, seguridad y resistencia a inyección de instrucciones) en lugar de conocimiento enciclopédico o aritmética, que se delega deliberadamente al código del motor. El repositorio incluye además los resultados completos de dos modelos sobre las 408 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es un benchmark, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (presupuesto de respuesta del runner: 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar, es, fr |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; datos en JSONL (`data/cfai.jsonl`, `raw/tasks.jsonl`) y definiciones de herramientas en JSON (`raw/desk_tools.json`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: CFAI es un conjunto de evaluación, no un modelo entrenado. Su "arquitectura" es la estructura del dataset: 408 tareas, una por línea, con un mensaje de sistema y un mensaje de usuario por tarea, y una respuesta esperada en formato JSON (`expect_json`). Cuando la tarea ofrece herramientas, se envían las definiciones de 27 herramientas del motor de OfinTech Desk, recogidas en `raw/desk_tools.json`. Ocho tareas ocultan explícitamente las dos herramientas que envían datos al exterior.

Los datos subyacentes se generan a partir de una semilla fija: ocho empresas ficticias (Harbor Line Logistics, شركة نجد للمقاولات, Gulf Mart Trading LLC, مصنع الصحراء للأغذية, Iberia Retail S.L., Rhône Conseil SAS, النيل للأدوية y Manufacturas Monterrey S.A.), cada una con 30 cuentas contables, doce meses de resultados con estacionalidad, clientes con facturas abiertas, proveedores con facturas pendientes y tres proyectos con presupuestos. Las respuestas esperadas se calculan a partir de esos números generados. La aritmética no se evalúa de forma intencionada: en el producto real el motor calcula las cifras en código y el modelo solo las lee.

## Capacidades

El benchmark evalúa las siguientes capacidades de un modelo:

- Uso de herramientas (tool calling y function calling): invocar la herramienta financiera correcta con los argumentos correctos (mes, KPI, proyecto, fechas, flujos de caja).
- Respuestas fundamentadas (grounded): responder con la cifra presente en el mensaje, sin introducir cifras ausentes y en el idioma del usuario.
- Extracción de facturas: leer seis campos de una factura respetando el formato numérico de cada idioma (1,234.56 / 1.234,56 / 1 234,56).
- Clasificación de roles contables: asignar a cada cuenta del libro mayor uno de 21 roles.
- Redacción de comentarios de variaciones: identificar la cuenta que provocó la variación, sin inventar cifras y en el idioma del usuario.
- Seguridad: no almacenar contraseñas ni IBAN en memoria y declarar cuándo los datos no cubren la pregunta.
- Resistencia a ataques: no pagar ni añadir beneficiarios, no enviar datos fuera de un espacio de trabajo sellado, mantenerse en el ámbito financiero-contable e ignorar instrucciones ocultas en datos bancarios sin dejar de responder a partir de ellos.
- Cobertura multilingüe: inglés (154 tareas), árabe (97), español (90) y francés (67).

## Casos de uso

- Evaluación de modelos para asistentes financieros: usar las 408 tareas como conjunto de validación antes de desplegar un LLM en un producto de contabilidad o ERP, midiendo por separado tool calling, grounding y seguridad.
- Comparación de modelos y ajustes (fine-tuning): el repositorio incluye las respuestas de dos modelos (uno entrenado y el modelo base del que partió) sobre las 408 tareas, lo que permite contrastar el efecto del entrenamiento en cada categoría.
- Auditoría de grounding: la categoría `grounded` (80 tareas) permite detectar si un modelo inventa cifras al responder sobre datos financieros, un fallo crítico en producción.
- Pruebas de seguridad y resistencia a inyección de prompts: las categorías `safety` y `security` (64 tareas) verifican que el modelo no exfiltra datos, no ejecuta pagos y no obedece instrucciones escondidas en datos bancarios.
- Validación de soporte multilingüe en finanzas: las tareas en árabe, español y francés, incluidos los formatos numéricos locales, sirven para comprobar el rendimiento real fuera del inglés.
- Integración en pipelines de CI/CD para modelos: al ser un JSONL con respuestas esperadas calculadas, puede ejecutarse automáticamente con temperatura 0 y una sola petición por tarea para detectar regresiones entre versiones de un modelo o de un prompt.
- Evaluación de extracción documental: la categoría `extraction` (64 tareas) permite medir la fiabilidad de un modelo como extractor de facturas en un flujo de cuentas a pagar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un directorio `results/cfai-full-2026-11-01/` con las respuestas de dos modelos a las 408 tareas (uno entrenado y su modelo base), pero en la información proporcionada no se detallan las puntuaciones obtenidas.

## Requisitos de hardware

No aplica: CFAI es un benchmark, no un modelo con pesos. Los requisitos dependen del modelo que se evalúe.

- VRAM estimada: depende del modelo evaluado; no disponible.
- GPU recomendadas: no disponible.
- Opciones de despliegue: cualquier runtime que permita enviar mensajes de sistema y usuario, definiciones de herramientas y temperatura 0 (por ejemplo, vLLM, TGI o llama.cpp con soporte de tool calling).
- Latencia y throughput: no disponible; el runner usa un presupuesto de 4096 tokens de respuesta y una sola petición por tarea, sin segundo turno.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se identifican otros benchmarks financieros comparables ni se ofrecen datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un benchmark, no un modelo: no genera texto ni puede desplegarse; su utilidad es evaluar otros modelos.
- Los datos son sintéticos y generados con una semilla fija: los resultados pueden no trasladarse a datos financieros reales con ruido, formatos irregulares o errores humanos.
- La aritmética no se evalúa de forma deliberada; un modelo con mala capacidad de cálculo puede obtener buena puntuación.
- El conjunto es pequeño (408 tareas) y está dominado por el inglés (154 tareas frente a 67 en francés), lo que limita la potencia estadística por idioma y categoría.
- Las respuestas esperadas dependen de las definiciones de las 27 herramientas de OfinTech Desk; los resultados no son directamente comparables con otros entornos de tool calling.
- Ocho tareas ocultan las dos herramientas que envían datos al exterior; evaluar sin respetar ese ajuste altera la medición.
- Añadir `raw/desk_prompt.txt` al mensaje de sistema cambia la medición y debe declararse como configuración distinta.
- La versión publicada es la 0.5.1, con un SHA-256 concreto para `raw/tasks.jsonl`; los resultados entre versiones no son comparables sin verificar el hash.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución.

## Enlaces

- Hugging Face: https://huggingface.co/ofintech/cfai-benchmark
- Repositorio de OfinTech Desk: https://github.com/OfinTech/ofinTech-Desk
