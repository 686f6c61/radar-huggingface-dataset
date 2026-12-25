# zzzmahesh/Qwen3-0.6B-WSP-Python-Repair-v4

## Resumen

Qwen3-0.6B-WSP-Python-Repair-v4 es un checkpoint experimental del modelo Qwen3-0.6B (751.632.384 parametros) publicado por el usuario zzzmahesh en Hugging Face. Se trata de un modelo editado mediante tecnicas de weight-space programming (edicion directa de pesos), no de un fine-tuning clasico, orientado a mejorar la seleccion de ficheros y la reparacion de codigo Python en flujos con multiples modulos.

El modelo resuelve un problema muy concreto: cuando se le pide arreglar una funcion defectuosa en un proyecto Python, debe emitir una llamada nativa a `read_file` con la ruta correcta antes de generar el parche. Los resultados publicados por el autor son modestos: 3 de 24 proyectos Python nuevos completados correctamente, frente a 0 de 24 del modelo base y 2 de 24 de la version v4.2, con p = 1,0 en el test de signos pareado, por lo que la ventaja no es concluyente. Su relevancia es principalmente como ejemplo reproducible de edicion de pesos en un modelo pequeno y como referencia metodologica para investigacion sobre localizacion de errores en codigo.

El modelo parte de Qwen/Qwen3-0.6B, una arquitectura transformer densa con 0.6B de parametros, y se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 6,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 751.632.384 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (no se especifica en la model card; la del modelo base es 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; al ser safetensors, es compatible con cuantizacion posterior a GGUF/INT8/INT4 via herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-0.6B. La modificacion no se realizo mediante entrenamiento supervisado clasico, sino mediante weight-space programming (WSP), una tecnica de edicion de pesos que calcula una actualizacion de los parametros a partir del checkpoint base (commit c1899de del repositorio original de Qwen). La model card no detalla el numero de tokens utilizados, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion figura como no disponible.

La innovacion destacable es el metodo de evaluacion y edicion: el autor compara el modelo base, la version v4.2 y la v5 (cuyo README describe los mismos resultados que esta ficha) sobre tareas controladas de reparacion de codigo. Destaca el diseno de los experimentos: proyectos sinteticos de dos modulos con 80 comprobaciones ocultas por modulo, un controlador que gestiona la lectura de ficheros y un canal de razonamiento acotado a 24 tokens por reintento. El checkpoint se centra en la eleccion de fichero (emitir `read_file` con la ruta correcta) como paso previo a la generacion del parche.

## Capacidades

- Generacion de texto y codigo en Python y Java (esta ultima con 15/35 en el subconjunto directo de HumanEvalPack frente a 16/35 del modelo base).
- Soporte nativo de llamadas a herramienta tipo `read_file` para seleccionar ficheros dentro de un paquete Python simulado.
- Reparacion incremental de funciones defectuosas con presupuestas de generacion acotadas (28 tokens por parche y hasta 24 tokens de razonamiento en el canal think).
- Razonamiento multi-paso limitado: el controlador externo gestiona los reintentos y la ejecucion de tests visibles.
- Capacidades multilingues: no disponibles (la model card no las documenta; se heredan las de Qwen3-0.6B, no verificadas).
- Modo de razonamiento: etiquetas think con un presupuesto muy reducido en los experimentos descritos.

## Casos de uso

- Reparacion automatizada de funciones Python en proyectos pequenos: el modelo puede recibir una lista de ficheros y emitir una llamada `read_file` a la ruta correcta antes de proponer un parche, reduciendo el numero de errores de localizacion (20/24 ficheros abiertos correctamente frente a 8/24 del modelo base).
- Experimentacion en edicion de pesos: util como referencia reproducible para investigadores que quieran comparar tecnicas de weight-space programming frente a fine-tuning sobre un modelo de 0.6B.
- Banco de pruebas de pipelines de agentes de codigo: permite evaluar como un modelo pequeno se comporta con herramientas externas de lectura de ficheros y presupuestos de generacion muy limitados.
- Seleccion de ficheros en scripts de refactorizacion: con una lista de imports barajada, el modelo elige la ruta a leer con 20/24 aciertos en el conjunto de proyectos sinteticos.
- Reparacion controlada en entornos con VRAM reducida: al ser un modelo de 0.6B con 751M de parametros, puede ejecutarse en GPU de consumo para probar cascadas de agentes antes de escalar a modelos mayores.
- Investigacion sobre localizacion de bugs: el conjunto de pruebas de dos modulos con comprobaciones ocultas sirve como benchmark interno para medir si una edicion de pesos mejora la localizacion de errores.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones propias sobre conjuntos sinteticos y un subconjunto de HumanEvalPack, con comparaciones frente al modelo base (Stock) y la version v4.2.

| Resultado | Stock | v4.2 | v5 | Gana v5 / pierde vs v4.2 | p pareado |
|---|---:|---:|---:|---:|---:|
| Dos modulos y driver, primario | 0/24 | 2/24 | 3/24 | 2 / 1 | 1,0000 |
| Primer fichero abierto | 8/24 | 18/24 | 20/24 | 3 / 1 | 0,6250 |
| Primer modulo reparado | 5/24 | 9/24 | 11/24 | 3 / 1 | 0,6250 |
| Ambos caminos en peticiones aisladas | 0/24 | 11/24 | 17/24 | 7 / 1 | 0,0703 |
| Proyectos tras recuperacion extra | 0/24 | 5/24 | 5/24 | 1 / 1 | 1,0000 |
| Python publico con lectura simulada | 15/59 | 15/59 | 24/59 | 13 / 4 | 0,0490 |
| Fichero Python abierto | 34/59 | 46/59 | 50/59 | 7 / 3 | 0,3438 |
| Python directo | 27/59 | 18/59 | 27/59 | 11 / 2 | 0,0225 |
| Java directo | 16/35 | 8/35 | 15/35 | 7 / 0 | 0,0156 |
| Bucle de reparacion Python anterior | 20/48 | 28/48 | 20/48 | 1 / 9 | 0,0215 |
| Nombres de fichero originales | 5/12 | 10/12 | 10/12 | 0 / 0 | 1,0000 |
| Nombres de fichero modificados | 8/12 | 0/12 | 9/12 | 9 / 0 | 0,0039 |

Nota: las p son tests de signos pareados bilaterales sin correccion por comparaciones multiples. El autor reconoce que la comparacion primaria contra Stock da p = 0,25 y contra v4.2 p = 1,0, por lo que la mejora end-to-end no es significativa; la mejora en seleccion de fichero si es clara (dominios de fichero abierto y nombres modificados).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 1,5 GB solo de pesos (751M parametros), mas overhead de activaciones y KV cache (no disponible el dato exacto en la model card).
- VRAM estimada en cuantizacion INT8: aproximadamente 0,8-1 GB; en INT4/GGUF Q4: aproximadamente 0,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 2 GB de VRAM o mas, incluidas RTX 3060, RTX 4060, RTX 4090 con enorme holgura, y aceleracion por CPU (compatible con llama.cpp si se convierte a GGUF).
- Cabe en GPU de consumo en bf16, fp16, INT8 e INT4 sin problemas.
- Opciones de despliegue: transformers, TGI (el repo esta marcado como endpoints_compatible y text-generation-inference), vLLM (no probado por el autor pero arquitectura compatible), llama.cpp y Ollama tras conversion.
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones de latencia ni throughput; el presupuesto de 28 tokens por parche sugiere generaciones cortas de milisegundos a decimas de segundo en GPU de consumo, pero es una estimacion no documentada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zzzmahesh/Qwen3-0.6B-WSP-Python-Repair-v4 (este) | 751.632.384 | No disponible | 3/24 dos modulos; 24/59 Python con lectura simulada | Apache 2.0 | Hugging Face, 153 descargas |
| Qwen/Qwen3-0.6B (modelo base) | 0,6B | 32.768 tokens | 0/24 dos modulos; 27/59 Python directo | Apache 2.0 | Hugging Face |
| zzzmahesh/Qwen3-0.6B-WSP-Python-Repair-v4.2 | 0,6B (edicion WSP) | No disponible | 2/24 dos modulos; 15/59 Python con lectura simulada; 28/48 bucle de reparacion | Apache 2.0 | Hugging Face (commit fb8aab) |
| Qwen/Qwen3-0.6B-WSP (otras variantes del autor) | 0,6B | No disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo no supera de forma consistente a su propio predecesor v4.2 en todas las metricas: gana en seleccion de fichero y en el bucle de dos modulos, pero pierde en el bucle de reparacion anterior (20/48 frente a 28/48). El autor recomienda conservar v4.2 para flujos de reparacion de fichero unico.

## Limitaciones y advertencias

- Rendimiento autonomo limitado: solo 3 de 24 proyectos Python de dos modulos se completan; el autor califica explicitamente el resultado como insuficiente para codificacion autonoma fiable.
- Sesgo y alucinacion: no disponibles; la model card no documenta analisis de sesgos, y al ser una edicion de pesos sobre Qwen3-0.6B se heredan las limitaciones y posibles alucinaciones del modelo base.
- Evaluacion sesgada por reutilizacion: los conjuntos de evaluacion reutilizan preguntas publicas y proyectos ya inspeccionados tras observar fallos, lo que infla las probabilidades mostradas; el autor lo advierte.
- Limitacion de idiomas: no documentada; se desconoce si el modelo conserva el multilingue de Qwen3-0.6B tras la edicion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en produccion sin validacion propia.
- El presupuesto de generacion de los experimentos (28 tokens por parche, 24 de razonamiento) es extremadamente bajo y no se ha probado el comportamiento fuera de ese regimen.
- El nombre del repositorio indica "v4", pero la model card describe la version v5; la inconsistencia puede confundir la trazabilidad entre commits.
- No se han probado escenarios con repositorios reales ni con mas de dos modulos.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/Qwen3-0.6B-WSP-Python-Repair-v4
- Commit de la version v4.2 mencionada: https://huggingface.co/zzzmahesh/Qwen3-0.6B-WSP-Python-Repair-v4/tree/fb8aabbcfb185c9362c7c51ad99b241139832898
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset HumanEvalPack: https://huggingface.co/datasets/bigcode/humanevalpack/tree/9a41762f73a8cb23bb5811b73d5aab164efcf378
