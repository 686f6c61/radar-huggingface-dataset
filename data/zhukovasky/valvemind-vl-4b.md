# zhukovasky/valvemind-vl-4b

## Resumen

ValveMind-VL-4B es un modelo de vision-lenguaje especializado en la extraccion de datos estructurados a partir de planos de ingenieria de valvulas de compuerta. Lo desarrolla el usuario zhukovasky y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo parte de Qwen/Qwen3-VL-4B-Instruct, al que se le ha aplicado un ajuste fino mediante LoRA (r=32, alpha=64) y posteriormente se han fusionado los pesos del adaptador en el modelo base. El repositorio incluye tambien el adaptador LoRA independiente en el directorio `adapter/`.

El problema que resuelve es concreto: leer la imagen de un plano tecnico de valvula (cajetin de rotulo, tabla de materiales/BOM, cotas y notas) y devolver un unico objeto JSON conforme al esquema `DrawingGT`, con metadatos del plano, parametros de la valvula (DN, PN, materiales, conexiones, dimensiones cara a cara y altura), filas de BOM, dimensiones con tolerancias y notas tecnicas. Esta pensado como asistente interno de ingenieria de valvulas, no como modelo de proposito general.

Su relevancia radica en la especializacion: con solo 1000 imagenes sinteticas de entrenamiento y 126 pasos, el autor obtiene un modelo que sigue un prompt fijo y produce JSON limpio sin Markdown ni texto adicional. La ventana de contexto de entrenamiento es de 8192 tokens y el modelo se apoya en la arquitectura Qwen3-VL (transformer multimodal con vision encoder). El tamano del repositorio es de 9,2 GB, aunque el recuento de parametros no esta verificado. El modelo solo declara soporte para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (vision encoder + LLM), ajuste LoRA fusionado |
| Parametros totales | no disponible (etiqueta "4B" en el nombre; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); incluye adaptador LoRA en `adapter/` |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Metodo de ajuste | LoRA r=32, alpha=64, modulos q/k/v/o/gate/up/down proj |
| Epocas / pasos | 2 epocas / 126 pasos |
| Loss final de entrenamiento | 0,02895855 |
| Datos de entrenamiento | 1000 imagenes sinteticas de planos de valvula + 100 de validacion |
| Tamano del repositorio | 9,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Instruct: un transformer multimodal que combina un codificador de vision con un modelo de lenguaje para tareas de image-text-to-text. Sobre esa base se aplico un ajuste fino con PEFT LoRA de rango 32 y alpha 64, dirigido a los modulos de atencion (q, k, v, o) y a las proyecciones del MLP (gate, up, down). Tras el entrenamiento, los pesos del adaptador se fusionaron en el modelo base para producir el repositorio publicado, conservando el adaptador original en el subdirectorio `adapter/`.

El entrenamiento se realizo durante 2 epocas (126 pasos) sobre 1000 imagenes sinteticas de planos de valvula de compuerta generadas con semilla fija (20261210), emparejadas con su ground truth JSON, y 100 filas de validacion. La longitud maxima de secuencia fue de 8192 tokens. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares imagen-JSON. La innovacion principal no esta en la arquitectura sino en la especializacion: el modelo fue entrenado con un prompt literal en chino que debe reproducirse de forma exacta, y se le instruye para devolver un unico objeto JSON, usar `null` en campos no visibles y restringir los valores de ciertos campos a enumeraciones cerradas (por ejemplo, `type` solo admite gate/ball/globe/check/butterfly/plug, y `end_connection` solo RF/RTJ/BW/SW/NPT/WAFER).

## Capacidades

- Extraccion de metadatos de plano: numero de plano, titulo, proyecto, revision, fecha, escala y hoja.
- Extraccion de parametros de valvula: tipo, DN o rango de DN, PN o clase de presion, materiales de cuerpo, trim, asiento y junta, tipo de conexion, operador, dimension cara a cara y altura.
- Lectura de tabla de materiales (BOM): item, numero de pieza, descripcion, material, cantidad y observaciones, en el orden en que aparecen en el plano.
- Extraccion de dimensiones con tolerancia: nombre, valor nominal en mm y tolerancia como cadena.
- Extraccion de notas tecnicas en texto libre.
- Salida en JSON estricto, sin Markdown ni explicaciones, segun el esquema `DrawingGT`.
- Manejo de campos ausentes mediante `null` en lugar de inventar valores.
- Capacidad de vision para leer rotulos, tablas y llamadas de cota en imagenes de planos (ejemplo sintetico de 2400x1600).
- Soporte de chino e ingles en la salida y en las etiquetas del plano.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso mas alla de la extraccion directa.

## Casos de uso

- Digitalizacion de archivo tecnico: procesar lotes de planos de valvula escaneados o exportados como imagen y generar un JSON estructurado por plano para alimentar una base de datos de ingenieria, aprovechando que el modelo devuelve un unico objeto sin texto adicional.
- Poblacion automatica de ERP/PLM: extraer numero de plano, revision, DN, PN y materiales para crear o actualizar fichas de producto y listas de materiales en sistemas de gestion, reduciendo la introduccion manual.
- Verificacion de BOM: comparar las filas extraidas de la tabla de materiales del plano con la BOM teorica del sistema y marcar discrepancias en cantidades, materiales o numeros de pieza.
- Control de consistencia de cotas: extraer dimensiones y tolerancias del plano y contrastarlas con las especificaciones de diseno o con planos de revision anterior para detectar cambios no documentados.
- Asistente interno de ingenieria: integrar el modelo en una herramienta de consulta donde el ingeniero sube un plano y obtiene de inmediato los parametros clave de la valvula y las notas tecnicas, con revision humana obligatoria.
- Extraccion de notas y estandares: recuperar las notas tecnicas y los estandares de diseno y ensayo (por ejemplo, API 600, GB/T 12234, GB/T 13927) citados en el plano para incluirlos en la documentacion de calidad.
- Preprocesado para pipelines de vision documental: usar el JSON de salida como entrada estructurada para etapas posteriores de validacion, comparacion o generacion de informes, dado que el formato es predecible y validable contra un esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la loss final de entrenamiento (0,02895855) sobre el conjunto de entrenamiento, sin metricas de evaluacion sobre el conjunto de validacion ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El ejemplo de uso carga el modelo en bfloat16 con `device_map="auto"`, lo que requiere una GPU con memoria suficiente para los pesos completos (el repositorio ocupa 9,2 GB, aunque incluye el adaptador y posibles artefactos adicionales).
- GPU recomendadas: no especificadas por el autor. Por el tamano del repositorio, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090, A100 40 GB, H100) seria el entorno natural para bfloat16; no confirmado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bfloat16 segun el tamano del repositorio, pero no esta verificado por el autor.
- Opciones de despliegue: transformers con `AutoProcessor` y `AutoModelForImageTextToText`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Recomendacion de decodificacion: greedy (`temperature=0`) segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ValveMind-VL-4B | no verificado (nombre 4B) | 8192 | Extraccion JSON de planos de valvula | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | no disponible | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| Alternativas de extraccion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con su modelo base, Qwen3-VL-4B-Instruct, del que hereda arquitectura y capacidades generales de vision-lenguaje. ValveMind anade la especializacion en planos de valvula y el formato JSON estricto, a costa de perder generalidad y depender de un prompt fijo. No se dispone de datos de benchmarks para comparar rendimiento entre ambos.

## Limitaciones y advertencias

- El modelo fue entrenado exclusivamente con imagenes sinteticas; los valores extraidos deben verificarse contra el plano real antes de cualquier uso.
- No debe emplearse para decisiones criticas de seguridad sin revision humana, tal como advierte el autor.
- El prompt debe usarse de forma literal; cambiarlo degrada la salida.
- La salida esta restringida a valvulas de compuerta en el entrenamiento, aunque el esquema admite otros tipos (ball, globe, check, butterfly, plug) sin garantia de calidad.
- Solo declara soporte para chino e ingles; el resto de idiomas no esta cubierto.
- Riesgo de alucinacion en campos no visibles si el modelo no respeta la instruccion de usar `null`; el autor insiste en no inventar valores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propias condiciones que deben revisarse.
- El recuento de parametros no esta verificado y no debe inferirse de los 9,2 GB del repositorio.
- No se documentan benchmarks ni evaluacion sobre datos reales de proveedores o clientes.
- El modelo esta pensado para decodificacion greedy; otros ajustes de muestreo pueden romper el formato JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhukovasky/valvemind-vl-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
