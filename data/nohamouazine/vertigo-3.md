# nohamouazine/vertigo-3

## Resumen

Vertigo 3 es un modelo de lenguaje en frances de pequeno tamano (97 millones de parametros) desarrollado por ParadoxalAI, orientado a ejecucion en dispositivo (on-device) sin GPU. Se distribuye con su propio motor de inferencia escrito en TypeScript, lo que permite ejecutarlo directamente con Node.js 22.6 o superior sin dependencias externas ni aceleracion por hardware. El modelo resuelve el problema de disponer de un asistente conversacional en frances que funcione en local con un consumo de memoria de aproximadamente 100 MB.

La arquitectura es un transformer denso de 12 capas con una longitud de contexto de 1024 tokens y un vocabulario de 16 000 tokens. Se preentreno sobre Wikipedia en frances y texto web frances, y posteriormente se ajusto para conversacion y para invocar una herramienta de lectura de Wikipedia. Cuando el modelo no dispone de la respuesta, emite una etiqueta de herramienta (`[outil:cherche|…]`) que el motor interpreta para recuperar la introduccion del articulo correspondiente de la Wikipedia francesa y devolver la respuesta con la fuente citada.

Su relevancia actual radica en el nicho de los modelos pequenos ejecutables en entornos sin GPU, con licencia Apache 2.0 tanto para codigo como para pesos, y con un formato de pesos propio (manifiesto mas fragmentos int8) que no es compatible con `transformers`. El modelo se entreno en un solo PC con una GPU de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 12 capas |
| Parametros totales | 97 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | int8 con una escala por fila |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 (codigo y pesos) |
| Formato de pesos | formato propio (manifiesto + fragmentos int8), no es un checkpoint de `transformers` |

## Arquitectura y entrenamiento

Vertigo 3 es un transformer denso de 12 capas y 97 millones de parametros, con un vocabulario de 16 000 tokens y una ventana de contexto de 1024 tokens. El preentrenamiento se realizo sobre Wikipedia en frances y texto web frances. Posteriormente, el modelo se ajusto para tareas de conversacion y para el uso de su herramienta de busqueda en Wikipedia. El entrenamiento completo se llevo a cabo en un unico PC con una GPU de 8 GB, con codigo y datos propios del autor.

La innovacion principal no reside en la arquitectura, sino en el binomio modelo-motor: los pesos se exportan en un formato propio (manifiesto mas fragmentos int8 con una escala por fila) que lee el motor TypeScript incluido en el repositorio. Este motor implementa el tokenizador, la inferencia, la generacion y la herramienta de Wikipedia. El modelo no es compatible con `transformers` ni con los formatos GGUF o safetensors habituales.

## Capacidades

- Generacion de texto en frances.
- Conversacion multi-turno dentro de la ventana de 1024 tokens.
- Invocacion de herramienta integrada: cuando no conoce la respuesta, emite `[outil:cherche|…]` y el motor recupera la introduccion del articulo correspondiente de la Wikipedia francesa.
- Respuestas con cita de fuente cuando se usa la herramienta de Wikipedia.
- Ejecucion en dispositivo sin GPU, con Node.js 22.6 o superior.
- Uso desde linea de comandos mediante `npx vertigo-fr`.
- Demo en navegador disponible en Hugging Face Spaces.
- Capacidades multilingues limitadas al frances.
- No se documentan capacidades de codigo, matematicas avanzadas, vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Asistente local de preguntas factuales: el modelo responde consultas sobre cultura general en frances y, cuando no dispone del dato, delega en la herramienta de Wikipedia para obtener la introduccion del articulo y citar la fuente. Es adecuado por su bajo consumo de memoria (unos 100 MB) y su ejecucion sin GPU.
- Integracion en herramientas de linea de comandos: mediante `npx vertigo-fr "pregunta"` se puede incorporar un asistente de consulta rapida en scripts y terminales sin instalar dependencias adicionales.
- Prototipado de agentes con recuperacion: el patron de etiqueta de herramienta (`[outil:cherche|…]`) sirve como ejemplo didactico de como un modelo pequeno puede delegar en una fuente externa y devolver respuestas con procedencia.
- Educacion y experimentacion: al incluir codigo de entrenamiento, motor y vectores de prueba, resulta util para estudiar el ciclo completo de un modelo pequeno, desde el preentrenamiento hasta el despliegue en TypeScript.
- Aplicaciones de escritorio o Electron: el motor en TypeScript se integra de forma natural en aplicaciones Node.js sin necesidad de servicios externos ni aceleracion por hardware.
- Entornos con restricciones de privacidad: al ejecutarse en local y no requerir conexion salvo para la consulta a Wikipedia, permite procesar consultas sin enviar datos a servicios de terceros.
- Demo interactiva en navegador: el Space de Hugging Face permite probar el modelo sin instalacion, util para evaluacion rapida antes de adoptarlo.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de 150 preguntas en frances, divididas en seis categorias y corregidas mediante reglas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Evaluacion propia (150 preguntas en frances) | 56,4 / 100 | Correccion por reglas, seis categorias |
| Throughput | ~60 ms/token | Medido en un MacBook |
| Memoria en inferencia | ~100 MB de RAM | Ejecucion en CPU |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con aproximadamente 100 MB de RAM.
- GPU recomendadas: no aplica para inferencia. El entrenamiento se realizo con una GPU de 8 GB.
- GPU de consumo: no es necesario; el modelo cabe en cualquier equipo que ejecute Node.js 22.6 o superior.
- Opciones de despliegue: motor propio en TypeScript incluido en el repositorio, paquete npm `vertigo-fr` y demo en Hugging Face Spaces. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 60 ms por token en un MacBook.
- Almacenamiento: pesos de 98 MB en el repositorio (tamano total del repo, 0,1 GB).

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a las caracteristicas documentadas del propio modelo.

| Modelo | Parametros | Contexto | Licencia | Ejecucion sin GPU | Formato |
|---|---|---|---|---|---|
| Vertigo 3 | 97 M | 1024 | Apache 2.0 | Si (Node.js) | Propio (int8) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta frances; no se documenta soporte de otros idiomas.
- La ventana de contexto es de 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion en preguntas factuales; la herramienta de Wikipedia mitiga parcialmente este riesgo, pero solo cuando el modelo decide invocarla.
- El formato de pesos es propio y no compatible con `transformers`, GGUF ni safetensors, lo que limita su integracion en ecosistemas estandar.
- No hay soporte documentado para servidores de inferencia habituales (vLLM, TGI, llama.cpp, Ollama).
- El modelo tiene 97 millones de parametros, por lo que su capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor tamano.
- La evaluacion publicada es propia, con 150 preguntas y correccion por reglas; no hay resultados en benchmarks estandar que permitan una comparacion independiente.
- El repositorio registra 0 descargas en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (Wikipedia y texto web) para cumplir con las condiciones de atribucion correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nohamouazine/vertigo-3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nohamouazine/vertigo-3-demo
- Codigo fuente y benchmarks: https://github.com/nohamouazine/vertigo
- Web de ParadoxalAI: https://paradoxalai.com
- Pagina de benchmarks del autor: https://paradoxalai.com/banc
- Contacto: contact@weareparis.eu
