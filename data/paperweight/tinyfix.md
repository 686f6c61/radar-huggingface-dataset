# paperweight/tinyfix

## Resumen

tinyfix es un modelo ONNX de corrección ortográfica contextual desarrollado por paperweight, pensado para integrarse en el editor offlinepage.app y ejecutarse íntegramente en el navegador mediante ONNX Runtime Web. Resuelve un problema que los correctores clásicos no abordan: palabras que están bien escritas pero no son la palabra correcta en ese contexto (por ejemplo, "form" en lugar de "from", o "their" en lugar de "there"). Con 1,9 millones de parámetros y un tamaño de 2,1 MB, prioriza la ligereza y la privacidad sobre la cobertura.

El modelo recibe la palabra escrita, una lista de candidatos cercanos y el contexto de hasta 16 palabras anteriores y 4 posteriores, y puntúa cada candidato para decidir si conviene sustituir. Solo aplica el cambio cuando la diferencia de puntuación supera un margen, lo que mantiene las sustituciones erróneas en torno a 1 de cada 2.000 palabras en texto correcto. Su relevancia actual radica en demostrar que tareas de corrección contextual útil caben en menos de 3 MB y se pueden ejecutar sin enviar datos a ningún servidor.

Es un modelo exclusivamente en inglés, con licencia MIT y distribuido en formato ONNX. No es un modelo generativo ni un LLM: es un scorer especializado de sustitución léxica, y su uso previsto es como segunda etapa de un pipeline de autocorrección, no como corrector autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de puntuación de candidatos léxicos; no se detalla la topología interna) |
| Parametros totales | 1,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16 palabras anteriores y hasta 4 posteriores por comprobación |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (tamaño del modelo: 2,1 MB; repositorio: 0,1 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna (número de capas, tipo de atención o dimensiones ocultas). Lo que sí se describe es la tarea de entrenamiento: se toma una frase de texto ordinario, se selecciona una palabra y, en la mitad de los casos, se sustituye por una palabra real cercana; el modelo debe puntuar más alto la palabra original. La otra mitad de los casos no introduce ninguna alteración, lo que entrena al modelo para no tocar palabras correctas. La entrada combina el contexto izquierdo y derecho del hueco con una lista corta de candidatos.

Los datos de entrenamiento provienen de unos 120 millones de palabras de texto plano sin etiquetar, de los cuales 70 millones proceden de FineWeb-Edu; la model card cita además SmolTalk y OASST1 como datasets asociados. No se menciona uso de RLHF ni DPO. La innovación principal no está en la arquitectura sino en el diseño del sistema: la corrección de erratas se delega a un diccionario de 80.000 palabras con búsqueda por distancia de edición ponderada por probabilidad de tecleo, y tinyfix solo se encarga de las palabras reales en posición incorrecta. La decisión de sustitución exige un margen sobre la palabra escrita, mayor cuanto menos probable sea el error.

## Capacidades

- Puntuación contextual de candidatos léxicos para elegir la palabra correcta entre palabras reales cercanas.
- Detección de confusiones homófonas y casi homófonas en inglés: their/there/they're, to/too, its/it's, your/you're, form/from.
- Corrección de deslices de teclado que producen una palabra válida.
- Abstención deliberada cuando ambas opciones son plausibles en contexto.
- Ejecución en navegador con ONNX Runtime Web, sin envío de datos a servidores.
- Latencia muy baja: aproximadamente 3 ms por comprobación en Chrome.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No genera texto: solo emite puntuaciones de sustitución.
- Vocabulario limitado a unas 20.000 palabras conocidas.

## Casos de uso

- Corrección en editores web sin backend: integrar tinyfix con ONNX Runtime Web en un editor de texto para corregir confusiones léxicas en el navegador, sin coste de servidor ni exposición de datos del usuario.
- Extensiones de navegador para formularios: validar y corregir el texto de correos, tickets o mensajes antes de enviarlos, con la garantía de que el contenido no sale del dispositivo.
- Aplicaciones de escritorio con requisito de privacidad: entornos sanitarios, legales o corporativos donde no se permite enviar texto a APIs externas; el modelo de 2,1 MB se empaqueta con la aplicación.
- Preprocesado de texto para pipelines de NLP: normalizar confusiones léxicas antes de indexar o analizar correos y chats, reduciendo ruido en búsquedas y clasificadores.
- Herramientas educativas de escritura: señalar errores del tipo their/there en redacciones de estudiantes, con la ventaja de que el modelo se abstiene cuando el contexto es ambiguo.
- Asistencia a la escritura en inglés para no nativos: corregir confusiones frecuentes en documentación técnica o mensajes profesionales, aceptando que la corrección llega con dos palabras de retraso.
- Prototipado de sistemas de autocorrección de bajo coste: usar tinyfix como segunda etapa junto a un corrector basado en diccionario, replicando el diseño de offlinepage.app.

## Benchmarks y rendimiento

Los datos publicados proceden de pruebas con el mismo código de offlinepage.app sobre texto no visto ni ajustado. La métrica "palabras erróneas corregidas" es la media de cinco conjuntos; "aciertos" es la proporción de sustituciones aplicadas que eran correctas.

| Conjunto de prueba | Palabras erróneas corregidas | Correcciones acertadas |
|---|---|---|
| Mezclas clásicas en correo, chat y enciclopedia | 69% | 99% |
| Frases escritas a mano | 58% | 100% |
| Deslices de teclado que forman palabra real | 29% | 87% |
| Errores reales de escritura infantil | 28% | 91% |
| Erratas reales de commits de GitHub | 18% | 96% |
| Media de los cinco conjuntos | 40% | no disponible |

En unas 110.000 palabras de texto correcto (correo, chat, enciclopedia, noticias, documentación y ficción) el modelo cambió erróneamente aproximadamente 1 palabra de cada 2.000. La primera versión del modelo corregía un 24% de media, frente al 40% actual. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no aborda esas tareas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo ocupa 2,1 MB y puede ejecutarse en CPU.
- GPU recomendadas: ninguna necesaria; funciona en CPU y en el navegador mediante ONNX Runtime Web (WebAssembly/WebGPU).
- Cabe en cualquier GPU de consumo y en dispositivos de gama baja, incluidos móviles.
- Opciones de despliegue: ONNX Runtime Web en el navegador, ONNX Runtime nativo en escritorio y servidor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: aproximadamente 3 ms por comprobación en Chrome; el throughput no se ha publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, la categoría de referencia son los correctores contextuales basados en modelos de lenguaje (por ejemplo, modelos tipo GECToR o correctores neuronales de mayor tamaño) y los correctores basados en diccionario y reglas. Frente a los primeros, tinyfix es varios órdenes de magnitud menor y ejecutable en navegador, a costa de una cobertura mucho menor (40% de media) y de un vocabulario limitado a 20.000 palabras. Frente a los segundos, añade la capacidad de resolver palabras reales en posición incorrecta, que un diccionario no puede detectar.

| Criterio | tinyfix | Corrector basado en diccionario | Corrector neuronal de mayor tamaño |
|---|---|---|---|
| Parámetros | 1,9 M | no aplica | no disponible |
| Contexto | 16 palabras previas y 4 posteriores | no aplica | no disponible |
| Corrección de palabras reales mal usadas | sí | no | sí |
| Ejecución en navegador | sí | sí | normalmente no |
| Licencia | MIT | variable | variable |
| Rendimiento comparativo | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Se le escapan más palabras erróneas de las que corrige: falla en aproximadamente cuatro de cada cinco erratas reales de commits de GitHub.
- Se abstiene cuando ambas palabras tienen sentido en contexto; por ejemplo, deja pasar "writing this form a plane".
- Rendimiento irregular con palabras de dos letras: corrige "I am to tired" pero no todos los casos de "to" por "too".
- Vocabulario limitado a 20.000 palabras; no detecta sustituciones con palabras más raras, como "ware" por "were".
- Necesita las palabras posteriores, por lo que la corrección aparece con dos palabras de retraso o al final de la frase.
- Solo inglés; no hay soporte multilingüe.
- No es un modelo generativo: no puede usarse para redactar, resumir ni responder preguntas.
- Riesgo de falso positivo bajo pero no nulo: aproximadamente 1 palabra cambiada por error de cada 2.000 en texto correcto.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el modelo se distribuye sin garantías y la model card no documenta evaluaciones de sesgo.
- Los conjuntos de prueba con mezclas clásicas y frases escritas a mano favorecen al modelo; los resultados de erratas reales son la referencia más realista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paperweight/tinyfix
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/paperweight/tinyfix
- Aplicación offlinepage.app: https://offlinepage.app
- Repositorio de offline-page: https://github.com/cfahlgren1/offline-page
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
