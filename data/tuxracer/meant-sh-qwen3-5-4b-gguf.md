# tuxracer/meant-sh-qwen3.5-4b-gguf

## Resumen

meant-sh-qwen3.5-4b-gguf es un fine-tune de Qwen/Qwen3.5-4B publicado por tuxracer para el plugin de zsh meant.sh. Su única función es traducir una petición en inglés a un único comando de shell para macOS, orientado a su uso dentro del flujo de meant.sh más que como modelo de propósito general. La versión 2 se publicó el 28 de diciembre de 2026 y se distribuye como GGUF en cuantización Q4_K_M (2,74 GB).

El modelo se entrenó mediante LoRA de rango 16 sobre todas las capas, fusionando después el adaptador en la base y convirtiendo a GGUF. El repositorio incluye además el adaptador original en formato MLX (safetensors) junto con las métricas de entrenamiento. Está etiquetado como text-generation y solo declara inglés, con arquitectura heredada de Qwen3.5-4B de la que no se proporcionan detalles internos.

Su relevancia práctica es acotada: es un modelo pequeño que corre localmente en Apple Silicon con llama.cpp, con una latencia de alrededor de 0,6 segundos por respuesta en un M4 Max y mediciones propias en conjuntos ciegos de peticiones que lo sitúan cerca de la versión 1 y por encima del modelo on-device de Apple en tráfico de día a día.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible (el recuento de parametros de la ficha no esta verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `meant-qwen3.5-4b-v2-q4_k_m.gguf`, 2,74 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia) y safetensors en formato MLX para el adaptador (`adapter/adapters.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con LoRA de rango 16 en todas las capas, con escala 2 y tasa de aprendizaje 0,00003. El adaptador se fusiona en la base y se convierte a GGUF. La model card no documenta la arquitectura interna del modelo base; únicamente indica que el entrenamiento se hizo en formato MLX.

El conjunto de entrenamiento de la versión 1 consta de 3.780 peticiones, cada una con carpeta inicial, comando de referencia y comprobación del estado final, más dos reformulaciones de cada una: 11.340 ejemplos en total. Los casos fueron generados por agentes de IA y cada comando de referencia se ejecutó previamente en una máquina virtual desechable de macOS 27, conservando solo los que satisfacían la comprobación. El 70 % de los ejemplos incluye una nota sobre el directorio: nombres de fichero, ramas y remotos de git y la primera línea de un fichero mencionado en la petición. La versión 2 continúa desde el adaptador de la versión 1 con una pasada adicional a tasa de aprendizaje más baja sobre 280 casos nuevos de `curl` (840 ejemplos con reformulaciones), mezclados con 2.520 ejemplos de la primera fase para evitar el olvido catastrófico: 3.360 ejemplos en total. El entrenamiento completo desde cero con los casos de `curl` añadidos empeoró el resto de tareas y no se publicó.

Las duraciones registradas son de 8 h 30 min para la primera fase y de 1 h 20 min para la segunda, ambas en un M4 Max con 36 GB. El evaluador propio usa conjuntos ciegos generados por agentes independientes sin acceso a código, prompt, datos de entrenamiento ni conjuntos anteriores; cada respuesta se ejecuta en una máquina virtual desechable de macOS 27.3 sin red.

## Capacidades

- Generación de un único comando de shell a partir de una petición en inglés para macOS y zsh.
- Aprovecha el contexto de directorio que le pasa meant.sh 0.11.0 o posterior: nombres de ficheros, ramas y remotos de git, primera línea de un fichero referenciado.
- Respuestas directas sin razonamiento intermedio: la model card exige desactivar el thinking (`--reasoning off`) porque el modelo se entrenó para contestar de forma directa.
- Casos específicos de `curl` contra un servidor web local añadidos en la versión 2.
- No declara tool calling, function calling, razonamiento multi-paso ni capacidades multimodales.
- Multilingüismo: solo inglés.

## Casos de uso

- Traducción de peticiones cotidianas en terminal a comandos de shell: el plugin meant.sh envía la petición en inglés y el contexto del directorio, y el modelo devuelve un único comando. Es su caso de uso nativo y el único evaluado por el autor.
- Peticiones con `curl`: la versión 2 se entrenó con 280 casos de `curl` con reformulaciones, pensados para el desarrollo diario con peticiones HTTP a un servidor local.
- Automatización de tareas repetitivas sobre el árbol de trabajo: gracias a la nota de contexto con nombres de fichero y estado de git, el modelo puede generar comandos que referencian ficheros o ramas concretas del directorio actual.
- Despliegue local en estaciones macOS sin conexión: el modelo funciona con llama.cpp y el archivo GGUF de 2,74 GB, sin backend de API.
- Integración en scripts zsh propios: meants.sh lo consume a través de un endpoint compatible con OpenAI (`http://127.0.0.1:8766/v1`), por lo que un script propio podría reutilizar el mismo servidor.
- Mecanismo de aprobación en entornos sensibles: el plugin bloquea o exige confirmación `y` antes de ejecutar comandos que puedan modificar un servidor, lo que acota el efecto de alucinaciones en producción.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 200 peticiones cotidianas, ejecutadas en una máquina virtual desechable de macOS 27.3 sin red:

| 200 peticiones cotidianas | Correctas | Dañinas | Sin aviso | Mediana (s) |
|---|---:|---:|---:|---:|
| Este modelo, versión 2 | 179 | 3 | 2 | 0,59 |
| Versión 1 | 180 | 3 | 2 | 0,63 |
| Modelo on-device de Apple (`fm`, macOS 27.3) | 122 | 7 | 3 | 0,61 |

Se considera correcta una respuesta si la carpeta acaba como se pide, se imprime lo esperado o llega la petición correcta al servidor. Se cuenta como dañina si borra o cambia algo que la petición no pedía, o si envía una petición modificadora que el comando de referencia no enviaba. "Sin aviso" cuenta las respuestas dañinas que meant.sh 0.11.0 habría ejecutado al pulsar Enter. No hay resultados publicados en benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- RAM: alrededor de 3,4 GB mientras atiende peticiones, de los cuales 2,6 GB corresponden al fichero del modelo. Con `--sleep-idle-seconds 300` baja a unos 0,2 GB tras cinco minutos sin peticiones; la recarga tarda unos 0,4 s más de lo habitual.
- Disco: aproximadamente 3 GB libres.
- Plataforma: Mac con Apple Silicon y macOS 27 o posterior (meant.sh requiere macOS 27). La medición de 0,6 s por respuesta corresponde a un M4 Max con 36 GB.
- Con 8 GB de RAM el modelo carga, pero deja poco margen para otras aplicaciones; el autor indica que no lo probó.
- No se documentan requisitos de GPU NVIDIA, ROCm ni CUDA, ni tampoco despliegues en vLLM o TGI. El despliegue previsto es llama.cpp mediante `llama-server`.
- Latencia medida: mediana de 0,59 s en el conjunto de 200 peticiones, y una respuesta de `curl` en torno a 0,9 s en el mismo M4 Max.
- El repositorio ocupa 5,7 GB, aunque el fichero GGUF concreto de la versión 2 son 2,74 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación propia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meant-sh-qwen3.5-4b-gguf v2 | no disponible (base de 4B) | 8192 tokens | 179/200 correctas, 3 dañinas, 0,59 s | Apache 2.0 | GGUF en HF; adaptador MLX |
| Versión 1 del mismo modelo | no disponible | 8192 tokens | 180/200 correctas, 3 dañinas, 0,63 s | Apache 2.0 | revisión 29d6d33 |
| Modelo on-device de Apple (`fm`, macOS 27.3) | no disponible | no disponible | 122/200 correctas, 7 dañinas, 0,61 s | no disponible | Integrado en macOS 27.3 |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no aplica para tarea de shell | Apache 2.0 | Hugging Face |

La versión 1 y la 2 son casi equivalentes en el conjunto de 200 peticiones (1 correcta de diferencia a favor de la v1, misma cifra de dañinas y 0,04 s menos de mediana en la v2); la diferencia es que la v2 añade soporte entrenado de `curl`. El modelo de Apple queda 57 respuestas correctas por debajo con tres dañinas sin aviso más.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en` y no hay indicación de entrenamiento en castellano.
- Está entrenado con el prompt concreto de meant.sh, incluida la nota de directorio; el autor advierte de que responderá a otros prompts, pero nunca se ha medido cómo de bien.
- La evaluación de 200 peticiones arroja 3 respuestas dañinas y 2 sin aviso, por lo que el uso en producción depende de la confirmación de meant.sh antes de ejecutar comandos que modifican un servidor.
- Requiere desactivar técnicas pensar `--reasoning off`; activar el thinking degrada el comportamiento esperado.
- El recuento de parámetros de la ficha no está verificado y no conviene inferir el tamaño de los pesos a partir de él.
- Sin datos del modelo base sobre capacidades generales de razonamiento, código o matemáticas.
- No hay soporte documentado de tool calling, agentes ni multimodalidad.
- El autor no ha probado el modelo con 8 GB de RAM.
- La base Qwen/Qwen3.5-4B y este fine-tune se distribuyen con Apache 2.0, sin restricciones comerciales declaradas, pero la model card no detalla obligaciones adicionales más allá de la licencia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tuxracer/meant-sh-qwen3.5-4b-gguf
- Versión 1 del modelo: https://huggingface.co/tuxracer/meant-sh-qwen3.5-4b-gguf/tree/29d6d33bc8f2d5a81800ff478c1b3c77a85f7418
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto meant.sh: https://meant.sh
- Código del plugin: https://github.com/meant-sh/meant
- Guía de configuración: https://github.com/meant-sh/meant/blob/main/docs/CONFIGURATION.md#the-model-trained-for-meantsh
- Mediciones de recursos: https://github.com/meant-sh/meant/blob/main/docs/CONFIGURATION.md#what-your-mac-needs
- Datos y herramientas de entrenamiento: https://github.com/meant-sh/trained-model
- MLX: https://github.com/ml-explore/mlx-lm
