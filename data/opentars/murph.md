# OpenTARS/Murph

## Resumen

Murph es un clasificador de intenciones de peticiones desarrollado por OpenTARS (MastLLM) como componente interno de la aplicación openTARS. No es un modelo de lenguaje generativo, sino un clasificador softmax de regresión logística sobre piezas de palabra (2 a 5 letras), palabras y pares de palabras, con pesos TF-IDF. Su función es decidir el tipo de tarea de cada petición antes de que se ejecute ningún modelo de lenguaje, permitiendo que la aplicación seleccione el modelo y las herramientas adecuadas.

El modelo se ejecuta en Python puro sobre CPU en aproximadamente 0,2 ms por petición, sin GPU, y el artefacto completo es un único archivo JSON de unos 4 MB. Está entrenado con 3.034 frases de petición en cinco idiomas y clasifica en siete categorías: `visao`, `codigo`, `tecnico`, `acao`, `busca`, `simples` y `geral`. Su relevancia radica en su coste de inferencia prácticamente nulo y en su papel como router previo en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica softmax sobre piezas de palabra (2-5 letras), palabras y pares de palabras con pesos TF-IDF |
| Parametros totales | No disponible (el modelo se almacena como un JSON de ~4 MB; no se publica el numero de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (peticiones cortas; el modelo card indica que las peticiones cortas funcionan mejor) |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante de red neuronal; el modelo es un JSON de coeficientes) |
| Idiomas soportados | 5 idiomas segun el modelo card (etiquetas de la ficha: portugues y ingles) |
| Licencia | MIT |
| Formato de pesos | JSON (`murph.json`, SHA-256 `f1752425196a67c4baa28de5f6564a8dbccb6d41d12f44a0d0459a888c078f45`) |

## Arquitectura y entrenamiento

Murph no utiliza una red neuronal profunda ni un transformer: es un clasificador lineal softmax de regresion logistica sobre características textuales extraídas mediante TF-IDF. Las características incluyen piezas de palabra de 2 a 5 letras, palabras completas y pares de palabras. El cargador y clasificador (`tars_murph.py`) usa exclusivamente la biblioteca estándar de Python, lo que elimina dependencias externas y permite ejecutarlo en CPU con un coste de unos 0,2 ms por petición.

El entrenamiento se realizó sobre 3.034 frases de petición en cinco idiomas, combinando ejemplos de MastLLM con frases generadas por un modelo de mayor tamaño. Las frases similares a las de evaluación se eliminaron del conjunto de entrenamiento. La precisión de validación cruzada almacenada en el archivo es del 88,9%. El modelo almacena además un umbral de confianza y un mínimo de cobertura, de modo que la aplicación puede recurrir a otro método cuando la petición no se parece a nada visto en entrenamiento.

## Capacidades

- Clasificación de peticiones en siete clases: `visao` (mirar la pantalla), `codigo` (escribir o corregir código), `tecnico` (preguntas técnicas o de sistema), `acao` (ejecutar acciones en el ordenador), `busca` (buscar en la web), `simples` (saludos y chat simple) y `geral` (todo lo demás).
- Devuelve una etiqueta de tarea y una puntuación de confianza por petición.
- Umbral de confianza y mínimo de cobertura integrados para permitir fallback cuando la petición es atípica.
- Ejecución en CPU sin GPU y con la biblioteca estándar de Python.
- Multilingüe: entrenado con frases en cinco idiomas (etiquetas de la ficha: portugués e inglés).
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling por sí mismo; su función es enrutar hacia modelos y herramientas.

## Casos de uso

- Enrutamiento previo en pipelines de agentes: Murph clasifica cada petición entrante y la aplicación selecciona el modelo o herramienta adecuados (por ejemplo, enviar `codigo` a un modelo de programación y `busca` a una herramienta de búsqueda web) antes de invocar ningún modelo de lenguaje, con un coste de 0,2 ms por petición.
- Asistentes de escritorio con control del sistema: las peticiones clasificadas como `acao` pueden dirigirse a un ejecutor de acciones (abrir programas, crear carpetas), mientras que `visao` se envía a un módulo de captura y análisis de pantalla.
- Atención al cliente y chat de entrada: las peticiones `simples` (saludos y chat básico) pueden resolverse con respuestas ligeras o plantillas, reservando modelos de mayor tamaño para `tecnico` y `geral`.
- Filtrado de consultas técnicas en herramientas internas: clasificar como `tecnico` las preguntas de sistema permite dirigirlas a documentación o a un modelo especializado, reduciendo el coste de inferencia en el resto de consultas.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con Python estándar y un archivo de 4 MB, puede integrarse en dispositivos sin GPU, contenedores mínimos o funciones serverless.
- Clasificación de peticiones en aplicaciones multilingües: al estar entrenado con frases en cinco idiomas, puede servir como primera capa de enrutamiento en aplicaciones que reciben peticiones en portugués, inglés y otros idiomas del conjunto de entrenamiento.
- Control de calidad y monitorización: el umbral de confianza y el mínimo de cobertura permiten detectar peticiones atípicas y desviarlas a revisión o a un clasificador alternativo.

## Benchmarks y rendimiento

| Metrica | Resultado | Nota |
|---|---|---|
| Precision de validacion cruzada | 88,9% | Almacenada en el archivo del modelo |
| Evaluacion openTARS (18 de octubre de 2026) | 170/175 entre idiomas | Frases de evaluacion vistas durante el desarrollo; solo como comprobacion de cordura |
| Evaluacion openTARS, conjunto de comprobacion | 85/86 | Frases de evaluacion vistas durante el desarrollo; solo como comprobacion de cordura |
| Latencia de inferencia | ~0,2 ms por peticion | CPU, Python estandar |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo: el artefacto es un JSON de ~4 MB y el cargador usa solo la biblioteca estándar de Python.
- Opciones de despliegue: Python estándar mediante `tars_murph.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: ~0,2 ms por petición en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Murph es un clasificador lineal ligero de enrutamiento, no un modelo de lenguaje, por lo que las comparativas habituales de parámetros y contexto no aplican. Como referencia de categoria, los clasificadores de intenciones basados en transformers (por ejemplo, modelos tipo BERT pequeños) ofrecen mayor capacidad pero requieren GPU o al menos inferencia con frameworks de deep learning, frente al enfoque de Python estándar en CPU de Murph; no se dispone de cifras concretas para establecer la comparacion.

## Limitaciones y advertencias

- Solo cubre cinco idiomas y funciona mejor con peticiones cortas.
- Asigna una única clase por peticion: si una peticion mezcla dos tareas, devuelve la mas probable.
- Los nombres de clase estan en portugues porque provienen del codigo de la aplicacion.
- Los resultados de evaluacion publicados (170/175 y 85/86) se midieron sobre frases vistas durante el desarrollo; el propio autor indica que deben tratarse como comprobacion de cordura y no como benchmark.
- No es un modelo de lenguaje: no genera texto ni razona; no debe usarse para tareas generativas.
- La longitud de contexto y el numero de parametros no estan disponibles, lo que limita la evaluacion precisa de su comportamiento en peticiones largas.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- El modelo se almacena como JSON con coeficientes; la integridad debe verificarse con el SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTARS/Murph
- openTARS: https://mastllm.github.io/OpenTARS/
- MastLLM en Hugging Face: https://huggingface.co/Mast-LLM
- MastLLM: https://mastllm.com
