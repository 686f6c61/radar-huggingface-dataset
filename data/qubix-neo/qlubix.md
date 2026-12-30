# qubix-neo/qlubix

## Resumen

Qubix 3.5 Vision es un empaquetado de los modelos GGUF del Qwen3.5-0.8B orientado a la percepcion visual dentro de los flujos de escritorio de Qubix. Lo desarrolla el usuario qubix-neo y reutiliza la pareja de ficheros procedente de unsloth/Qwen3.5-0.8B-GGUF: el modelo de lenguaje cuantizado en Q4_K_M (532.517.216 bytes) y el proyector vision F16 correspondiente (204.987.296 bytes), con un total combinado de 737.504.512 bytes, aproximadamente 737,5 MB decimales o 703,4 MiB.

El paquete resuelve un problema de integracion concreto: ofrecer un componente multimodal ligero que un capa de escritorio pueda invocar mediante una API compatible con OpenAI servida por llama.cpp. Los metadatos de identidad GGUF se han reescrito a "Qubix 3.5" (general.name, general.author y general.organization), mientras que general.basename, el tokenizador y todos los tensores se mantienen sin cambios respecto a los ficheros originales.

Con 752.393.024 parametros totales segun los metadatos del Hub y un repositorio de 1,5 GB, el modelo esta pensado para inferencia local en CPU, aunque admite descarga parcial o total en GPU mediante llama-server. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + proyector vision), empaquetado como GGUF para llama.cpp |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Configurable en llama-server; los ejemplos de la model card usan --ctx-size 8192 |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (qubix3.5-q4_k_m.gguf y mmproj-F16.gguf) |

## Arquitectura y entrenamiento

Qubix 3.5 Vision no es un entrenamiento nuevo: es un proyecto de empaquetado sobre Qwen/Qwen3.5-0.8B. La arquitectura subyacente corresponde a Qwen3.5 en su variante de 0,8B con capacidad vision-language, distribuida como dos artefactos GGUF: el modelo de lenguaje cuantizado y el proyector multimodal de precision F16 que se carga junto a el para el pipeline image-text-to-text.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre etapas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada por el autor es el propio proceso de empaquetado y verificacion: se confirma que los nombres de tensores, formas, tipos, bytes, tokenizador y resto de metadatos originales permanecen intactos, y que solo se modifican los campos de identidad general.name, general.author y general.organization. El autor advierte explicitamente de que este es un proyecto de Qubix y no el modelo original de Qwen.

## Capacidades

- Generacion de texto conversacional, en modo de chat compatible con OpenAI.
- Comprension de imagenes: el ejemplo verificado de la model card muestra respuestas correctas ante una imagen con una forma cuadrada roja y un circulo azul.
- Entrada multimodal con el item de contenido image_url de la API compatible con OpenAI, aceptando URL de imagen o data URI.
- Modo de razonamiento configurable: Qwen3.5 puede colocar razonamiento interno en reasoning_content, desactivable por peticion con enable_thinking=false en chat_template_kwargs (etiquetas think internas del formato de chat).
- Control de presupuesto de tokens de imagen: el lanzador fija por defecto un minimo de 1024 y un maximo de 2116 tokens de imagen.
- Ejecucion local en CPU, con descarga opcional de capas a GPU.
- Compatibilidad de endpoints: etiqueta endpoints_compatible en el Hub.
- Video: no se declara soporte; la ruta de entrada de video o frames no ha sido probada extremo a extremo.

## Casos de uso

- Asistencia visual en escritorio: Qubix captura la pantalla, la pasa al modelo mediante image_url y obtiene una descripcion textual del estado de la interfaz; el modelo no mueve el cursor ni ejecuta comandos, solo interpreta visualmente, y la capa de escritorio actua y verifica el resultado.
- Localizacion de controles y elementos de UI a partir de una captura, como primer paso de un bucle de agente que luego decide clics mediante una capa independente del modelo.
- Accesibilidad: describir el contenido de una captura de pantalla en texto para usuarios con discapacidad visual, aprovechando la ejecucion local en CPU sin salida de datos a la nube.
- Clasificacion y etiquetado ligero de imagenes en lotes pequenos, por ejemplo extraer si una imagen contiene determinados elementos, con inferencia en CPU y sin requisitos de GPU.
- Prototipado de flujos multimodales: disponer de un endpoint compatible con OpenAI en localhost:8080 para desarrollar aplicaciones image-text-to-text sin depender de proveedores externos.
- Verificacion automatizada de resultados tras una accion: tras ejecutar una operacion en el escritorio, capturar la pantalla y preguntar al modelo si el estado visual es el esperado.
- Entornos con restricciones de recursos o de red: el paquete completo ocupa unos 737,5 MB y corre en CPU, lo que permite desplegarlo en maquinas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico resultado documentado es cualitativo: en Windows x64 con llama.cpp b13368 (version 1.2.0-dev, commit 7b923e60a), el modelo Q4_K_M y el proyector F16 cargaron correctamente, la generacion de texto se completo en CPU y la prueba de humo con una imagen con un cuadrado rojo y un circulo azul produjo la respuesta correcta "The image contains two shapes: a red square and a blue circle."

## Requisitos de hardware

- Tamanos en disco: 532.517.216 bytes para el GGUF de lenguaje y 204.987.296 bytes para el proyector F16; total de 737.504.512 bytes.
- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion; con 758 MB de pesos en Q4_K_M y F16, la huella de pesos es inferior a 1 GB, a la que hay que sumar la cache KV y los tokens de imagen (1024 a 2116 tokens por imagen por defecto).
- Ejecucion en CPU: verificada, es el modo por defecto del lanzador run.py.
- GPU: el lanzador admite --gpu-layers 99 para volcar todas las capas a GPU; no se documentan GPU concretas recomendadas ni minimas.
- Despliegue: llama.cpp (probado con b13368) mediante llama-server con API compatible con OpenAI en http://127.0.0.1:8080; tambien esta etiquetado como transformers y endpoints_compatible en el Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qubix 3.5 Vision (qubix-neo/qlubix) | 752.393.024 totales | Configurable (ejemplo 8192) | GGUF Q4_K_M + proyector F16 | Apache-2.0 | Empaquetado sobre Qwen3.5-0.8B con metadatos renombrados |
| Qwen/Qwen3.5-0.8B | Tamano 0.8B (mismo modelo base) | no disponible | Safetensors y GGUF (via unsloth) | Apache-2.0 | Modelo original, autoridad para terminos y funcionamiento |
| unsloth/Qwen3.5-0.8B-GGUF | Tamano 0.8B | no disponible | GGUF | Apache-2.0 | Origen exacto de los ficheros aqui empaquetados |

El rendimiento no se puede comparar numericamente porque no hay benchmarks publicados. Frente a los dos modelos anteriores, Qubix 3.5 Vision aporta el lanzador run.py, valores por defecto para tokens de imagen y metadatos de identidad propios, pero no modifica pesos ni tokenizador.

## Limitaciones y advertencias

- El modelo no controla el escritorio: no mueve el cursor, no pulsa controles ni ejecuta comandos. Qubix debe capturar pantalla, pasar la imagen, actuar por su cuenta y verificar el resultado.
- El soporte de video no se declara; la ruta de entrada de video o frames necesita una prueba extremo a extremo independiente.
- La integracion con el escritorio de Qubix no ha sido probada todavia, segun la propia tabla de estado del autor.
- Riesgo de alucinacion inherente a un modelo de 0,8B cuantizado en 4 bits; no hay evaluaciones cuantitativas publicadas.
- Idiomas soportados no disponibles en la informacion del modelo.
- Sesgos conocidos no documentados.
- El razonamiento interno de Qwen3.5 puede ir a reasoning_content en lugar de content; para respuestas directas hay que enviar enable_thinking=false en cada peticion, o de lo contrario el cliente puede recibir contenido vacio en content.
- Este es un proyecto de empaquetado de Qubix, no el modelo original: para terminos autoritativos y detalles de entrenamiento hay que consultar la model card de Qwen/Qwen3.5-0.8B y de unsloth/Qwen3.5-0.8B-GGUF.
- Licencia Apache-2.0 heredada; conviene revisar igualmente las condiciones del modelo base.
- El repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/qubix-neo/qlubix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Origen de los GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
