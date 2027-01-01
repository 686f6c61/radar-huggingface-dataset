# tbagriyanik/birdil-small-lm

## Resumen

Birdil Small LM es un clasificador de texto de tres clases (afirmacion, negacion e incertidumbre) entrenado por el usuario de Hugging Face tbagriyanik como pieza demostrativa del proyecto Birdil. Se trata de un encoder Transformer de 4 capas y aproximadamente 576 000 parametros que trabaja a nivel de caracter, con un vocabulario de 102 simbolos, y que acepta entradas de hasta 64 caracteres (las entradas mas largas se trocean y se promedian sus predicciones).

El modelo aborda un problema acotado: decidir si un enunciado en turco o en ingles equivale a un "si", un "no" o un "no lo se". Su relevancia es eminentemente practica y educativa, ya que sirve como nucleo de una aplicacion web con interfaz PWA y de una interfaz de terminal, donde las expresiones matematicas, las conversiones de unidades y las preguntas de recuento de palabras se resuelven mediante solvers deterministas antes de invocar al modelo.

No es un modelo de proposito general ni un LLM generativo: es un componente ligeramente entrenado para una tarea de clasificacion binaria/triclase, publicado bajo licencia MIT y con un tamano de repositorio practicamente nulo, lo que facilita su descarga e integracion en entornos de muy bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 4 capas con cabeza lineal de clasificacion |
| Parametros totales | 576 515 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres; las entradas mas largas se trocean en fragmentos y las predicciones se promedian |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; los pesos se distribuyen en `model.pt`) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), acompaneado de `config.json`, `tokenizer.json` y `label_names.json` |
| Tokenizador | A nivel de caracter, vocabulario de 102 simbolos, sin dependencias externas |
| Clases de salida | 3 (`evet`/`yes`, `hayir`/`no`, `bilmiyorum`/`unsure`), con umbral de confianza minima que redirige a `unsure` |
| Pipeline de Hugging Face | `text-classification` |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de 4 capas seguido de una cabeza lineal que proyecta la representacion a las tres clases. El tokenizador es de caracteres, con un vocabulario de 102 entradas, lo que elimina la dependencia de un tokenizador externo y simplifica el despliegue, a costa de limitar la longitud efectiva de entrada a 64 caracteres y de necesitar mas capas o atencion para capturar dependencias largas.

El entrenamiento se realizo con funcion de perdida ponderada por clase, precision mixta, recorte de gradientes (*gradient clipping*) y parada temprana (*early stopping*), de acuerdo con la model card. No se detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se empleo RLHF, DPO o alguna tecnica de refinamiento por preferencias; tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

Conviene destacar que el sistema completo incorpora logica determinista previa al modelo: las expresiones matematicas, las conversiones de unidades y las preguntas de recuento de palabras se resuelven mediante solvers, de modo que el clasificador solo interviene cuando la consulta no se puede resolver de forma exacta.

## Capacidades

- Clasificacion de texto en tres clases: afirmacion (`evet`/`yes`), negacion (`hayir`/`no`) y desconocimiento (`bilmiyorum`/`unsure`).
- Funcionamiento bilingue turco-ingles a nivel de caracter, sin tokenizador adicional.
- Gestion de entradas largas mediante troceado y promedio de predicciones.
- Umbral de confianza minima configurable (definido en `settings.json`) que deriva a `unsure` las predicciones poco fiables.
- Integracion con solvers deterministas de matematicas, conversiones de unidades y recuento de palabras en la aplicacion de demostracion.
- Interfaz web con soporte PWA e interfaz de linea de comandos en el proyecto asociado.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; no es un modelo generativo.

## Casos de uso

- Respuestas si/no en asistentes conversacionales de dominio acotado: el clasificador permite etiquetar rapidamente las respuestas del usuario en turco o en ingles sin invocar un LLM completo, reduciendo coste y latencia en pasos de verificacion.
- Enrutado previo en pipelines de procesamiento de lenguaje natural: por ejemplo, como filtro inicial para separar solicitudes afirmativas, negativas o ambiguas antes de continuar con un componente mas pesado.
- Aplicaciones educativas de refuerzo: un cuestionario donde el sistema determina si la respuesta del alumno es un "si", un "no" o una duda, con un umbral de confianza que evita tomar decisiones sobre casos inciertos.
- Prototipado y demostraciones embebidas: con 576 515 parametros y pesos ligeros, el modelo se despliega en un contenedor pequeno o incluso en el navegador, lo cual resulta adecuado para demos publicas en servicios con recursos limitados.
- Validacion de mecanismos de incertidumbre en investigacion aplicada: al disponer de un umbral de confianza que manda a `unsure`, sirve como banco de pruebas para estudiar calibracion y deteccion de casos fuera de distribucion.
- Extraccion de senales anotativas en conjuntos turcos: clasificacion masiva y offline de respuestas breves a nivel de caracter, sin dependencias de tokenizador, en procesos por lotes sobre CPU.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos sobre conjuntos de retencion que no se solapan con las plantillas de entrenamiento, junto con un conjunto adversario (negaciones, particulas, variantes de mayusculas, espaciado y erratas) y un conjunto de entradas largas. Las metricas aplican un umbral de confianza minima que deriva a `unsure`.

| Conjunto | N | Accuracy | Macro-F1 |
|---|---|---|---|
| realisticos (TR/EN) | 67 | 0,776 | 0,778 |
| adversario | 41 | 0,707 | 0,711 |
| entradas largas | no disponible | prediccion por troceado | no disponible |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima, del orden de unos pocos MB; con 576 515 parametros, los pesos en precision de 32 bits ocupan aproximadamente 2,3 MB, y menos de 1 MB si se almacenan en 16 bits.
- GPU recomendadas: no requiere GPU; funciona en CPU de forma eficiente. Cualquier GPU consumer (desde una RTX 2060 en adelante) sobrada para inferencia, aunque no es necesaria.
- Cabe en cualquier GPU consumer, en equipos de escritorio y en entornos sin GPU, y por su tamano tambien es viable en navegador mediante exportacion a ONNX o WebAssembly (no documentada).
- Opciones de despliegue: el proyecto usa PyTorch y expone los puntos de entrada `run_web.py` y `run_cli.py`, cargando los ficheros desde `runs/small_lm/`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un encoder de este tamano y tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| Birdil Small LM | 576 515 | 64 caracteres | Clasificacion si/no/unsure | MIT | TR, EN | Hugging Face, pesos en `model.pt` |
| Clasificadores multilingual basados en BERT/DistilBERT | del orden de decenas de millones a 100M+ | tokens (no caracteres) | Clasificacion de texto general | segun modelo | Cientos de idiomas | Amplia |
| Modelos generativos pequenos (en el rango de 1B) | del orden de 1000M | miles de tokens | Generacion y clasificacion por prompt | segun modelo | Multilingue | Amplia |

La comparativa cuantitativa detallada con alternativas concretas no disponible en la informacion proporcionada. En terminos cualitativos, Birdil Small LM es tres ordenes de magnitud menor que un encoder de uso general, con un alcance deliberadamente reducido (tres etiquetas, entrada de 64 caracteres) a cambio de un despliegue trivial.

## Limitaciones y advertencias

- El propio autor indica que se trata de un modelo de demostracion; para produccion recomienda un modelo multilinguaje preentrenado de mayor tamano y entrenado con un conjunto de datos mas amplio y diverso.
- Accuracy de 0,776 en el conjunto realista (N=67) y de 0,707 en el adversario (N=41): las muestras son pequenas, con intervalos de confianza amplios, y el rendimiento en negaciones, particulas y erratas cae de forma apreciable.
- Riesgo de alucinacion de etiquetas: al ser un clasificador, puede asignar con alta confianza la clase `unclear` invertida (es decir, `evet` o `hayir`) a enunciados ambiguos; la mitigacion documentada es el umbral de confianza hacia `unsure`, pero no se han publicado curvas de calibracion ni tasas de falsos positivos.
- Ventana de 64 caracteres: las entradas mas largas se trocean y se promedian, lo que puede diluir el significado en textos con negaciones o matices al final de la frase.
- Cobertura linguistica limitada a turco e ingles; no hay evaluacion para otras lenguas ni para variantes dialectales.
- No dispone de capacidad generativa: no puede justificar sus decisiones, resumir ni responder de forma abierta.
- Sesgos conocidos: no se documentan en la model card, pero el entrenamiento por plantillas puede inducir dependencia de patrones superficiales (palabras clave de si/no) y penalizar formulaciones no vistas.
- Uso comercial: la licencia MIT permite uso comercial, pero el autor desaconseja expresamente emplear este modelo en produccion tal cual.
- Formato de pesos no estandar (`model.pt` en lugar de safetensors) y ausencia de cuantizaciones oficiales; no hay despliegue documentado mediante servidores de inferencia estandar.
- No se documentan datos de entrenamiento ni longitud total en tokens, lo que impide auditar la procedencia y posibles sesgos del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tbagriyanik/birdil-small-lm
- Demo en vivo: https://birdil.onrender.com
- Repositorio del proyecto: no disponible (la model card remite al repositorio del proyecto sin enlazarlo)
- Paper: no disponible
- Repositorio de codigo en GitHub: no disponible
- Otros enlaces: no disponible
