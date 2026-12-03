# RWKV-Agent-Lab/RWKV7-Decision-2.9B-GGUF

## Resumen

RWKV7-Decision-2.9B-GGUF es la distribucion en formato GGUF del modelo RWKV7-Decision-2.9B, desarrollado por RWKV-Agent-Lab. No es un modelo generativo al uso: es un modelo de decision ("system-one") que, dado un estado (texto libre o JSON) y una serie de preguntas tipadas (verdadero/falso, eleccion entre opciones, puntuacion), devuelve una probabilidad calibrada para cada opcion. La respuesta no se genera token a token, sino que se lee directamente de los logits de codigos de opcion de un unico token en una posicion fija de un renderizado predefinido.

El modelo base emplea la arquitectura RWKV-7, un modelo recurrente con atencion lineal de complejidad lineal en la longitud de contexto, con 2.948.229.120 parametros totales. Esta publicacion concreta incluye cuatro cuantizaciones (F16, Q8_0, Q6_K y Q5_K_M) pensadas para llama.cpp, junto con el runtime en Python y C++ necesario para transformar los ficheros en decisiones tipadas. La relevancia practica esta en su enfoque: sustituye la generacion de texto por clasificacion calibrada de bajo coste, lo que permite tomar decisiones deterministas y auditables sobre estados largos sin depender de la creatividad del modelo.

La licencia es Apache-2.0 y los idiomas declarados son ingles y chino. El pipeline declarado en Hugging Face es text-classification. La model card advierte explicitamente de que los front ends habituales de llama.cpp (llama-cli, llama-server, Ollama, LM Studio) pueden cargar los ficheros como modelo de lenguaje RWKV-7, pero no producen las decisiones: para eso hace falta el runtime especifico incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (modelo recurrente con atencion lineal) |
| Parametros totales | 2.948.229.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 30.000 tokens en las pruebas de paridad (estados de 4.097 a 30.000 tokens); contexto maximo no especificado |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M (Q4_K_M construido y medido pero no publicado) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (derivados del modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un RWKV-7, una arquitectura recurrente que sustituye la atencion cuadratica de los transformers por un mecanismo de atencion lineal con estado recurrente. Esto permite procesar estados largos (la model card reporta preguntas con estados de hasta 30.000 tokens) con coste lineal y sin cache KV tradicional: el runtime lee el estado una sola vez, copia el estado recurrente para cada parte de la respuesta y devuelve los logits. El modelo tiene 2.948.229.120 parametros y se distribuye en bfloat16 en su version PyTorch de referencia.

El entrenamiento del modelo base incluye etiquetas suaves (soft labels) para parte de las filas de entrenamiento, destiladas desde TypeSafe Jev 1.14 a traves de su API publica. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset. La innovacion clave no esta en el entrenamiento sino en el uso: la decision se extrae de los logits de codigos de opcion de un unico token, con calibracion de temperatura y evaluacion en ambos ordenes de opciones, lo que convierte al modelo en un clasificador calibrado en lugar de un generador.

En cuanto a la conversion a GGUF, `gguf_prepare.py` reescribe los pesos PyTorch bajo los nombres de tensor que mapea el conversor RWKV-7 de llama.cpp (solo nombres, sin cambiar valores); despues se usan `convert_hf_to_gguf.py --outtype f16` y `llama-quantize` sin parches. Antes del modelo real, la cadena completa se valido sobre un modelo RWKV-7 aleatorio en float32, con una diferencia maxima de probabilidad de 4e-7 frente a PyTorch.

## Capacidades

- Decision tipada: responde preguntas de tipo verdadero/falso (noul), eleccion entre opciones (choice) y puntuacion (score) devolviendo una probabilidad calibrada por opcion.
- Entrada de estado en texto libre o JSON, con soporte de estados largos (probado hasta 30.000 tokens).
- Multiples preguntas sobre un mismo estado en una sola pasada: el estado se lee una vez y se copia el estado recurrente para cada parte de la respuesta.
- Calibracion de temperatura integrada, con evaluacion en ambos ordenes de opciones para mitigar sesgos de posicion.
- Clasificacion de texto (pipeline declarado text-classification).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo esta disenado para decisiones puntuales, no para planificacion.
- Capacidades multilingues: limitadas a ingles y chino.
- Capacidades especiales: modo de decision determinista sin generacion de texto; no hay vision ni audio.

## Casos de uso

- Enrutado de tickets de soporte: dado el texto de una incidencia ("Me han cobrado dos veces el pedido 1832"), el modelo devuelve la probabilidad de que corresponda a facturacion, soporte tecnico o ventas, lo que permite asignar automaticamente la cola correcta con un umbral de confianza configurable.
- Clasificacion de intencion en atencion al cliente: preguntas tipo "¿El cliente pide un reembolso?" se responden con una probabilidad calibrada, integrable en un flujo de triaje previo a un agente humano o a un modelo generativo.
- Moderacion y cumplimiento: evaluar si un estado (mensaje o registro JSON) cumple una politica concreta mediante preguntas de verdadero/falso, aprovechando la calibracion para fijar umbrales de escalado.
- Extraccion de decisiones sobre estados largos: con estados de hasta 30.000 tokens, el modelo puede decidir sobre expedientes, transcripciones o registros extensos sin trocear el contexto, gracias a la atencion lineal de RWKV-7.
- Clasificacion por lotes de bajo coste: al no generar texto y leer solo los logits de un token, el coste por decision es muy inferior al de un modelo generativo, lo que lo hace adecuado para procesar grandes volumenes de registros.
- Evaluacion y anotacion de datasets: usar las probabilidades calibradas como etiquetas suaves para entrenar o validar otros clasificadores, o para priorizar casos ambiguos en una revision humana.
- Despliegue local en GPU de consumo: las cuantizaciones Q5_K_M (2,06 GiB) y Q6_K (2,39 GiB) permiten ejecutar el modelo en una GPU consumer con llama.cpp, util para prototipos y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card de la version GGUF reporta la paridad de cada fichero frente al modelo PyTorch (bfloat16 en CUDA) sobre 1.241 preguntas de filas propias reservadas (nunca de la suite Decision Index), en ambos ordenes de opciones y con temperaturas calibradas, usando llama.cpp en el commit `441df11f` con todas las capas en GPU.

| Fichero | Tamano | Concordancia top-1 con PyTorch | Precision (referencia PyTorch) | dNLL |
|---|---:|---:|---:|---:|
| F16 | 5,53 GiB | 99,11% | 71,88% (71,56%) | -0,0002 |
| Q8_0 | 3,03 GiB | 98,23% | 71,88% (71,56%) | -0,0008 |
| Q6_K | 2,39 GiB | 96,05% | 71,96% (71,56%) | +0,0000 |
| Q5_K_M | 2,06 GiB | 92,10% | 71,23% (71,56%) | +0,0109 |

En las 60 preguntas con estados largos (de 4.097 a 30.000 tokens), la concordancia top-1 fue del 100,0% para F16, Q8_0 y Q6_K, y del 93,3% para Q5_K_M. Q4_K_M se construyo y midio pero no se publico por no superar las puertas de validacion. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GiB con Q5_K_M, 2,4 GiB con Q6_K, 3,1 GiB con Q8_0 y 5,6 GiB con F16, segun el tamano de los ficheros.
- GPU recomendadas: cualquier GPU CUDA con al menos 6 GiB para F16; para Q8_0 basta con unos 4 GiB. El runtime soporta CUDA en Linux y Metal en macOS (`LLAMA_CMAKE_FLAGS="-DGGML_CUDA=ON"`).
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna puede ejecutar las cuantizaciones Q5_K_M y Q6_K; F16 requiere una GPU de gama media-alta.
- Opciones de despliegue: el runtime propio `rwkv7_decision_gguf.py` con el binario `rwkv7-score` compilado sobre llama.cpp en el commit `441df11f`. Otros front ends (llama-cli, llama-server, Ollama, LM Studio) cargan los ficheros como modelo de lenguaje RWKV-7 pero no producen decisiones.
- Latencia y throughput: no disponibles. La model card no reporta tiempos de inferencia; el diseno (lectura unica del estado y copia del estado recurrente por pregunta) sugiere coste bajo por decision, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (modelos de decision calibrada sobre arquitectura recurrente). Como referencia de categoria, se puede comparar con el propio modelo base y con clasificadores generativos, pero sin datos de rendimiento de estos ultimos en la informacion disponible.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RWKV7-Decision-2.9B-GGUF | 2,95 B | hasta 30.000 tokens probados | GGUF | Apache-2.0 | Decisiones calibradas, sin generacion |
| RWKV7-Decision-2.9B (base) | 2,95 B | no disponible | safetensors (bfloat16) | Apache-2.0 | Referencia PyTorch, precision 71,56% |
| RWKV7-G1l 2.9B | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base del que deriva el anterior |

## Limitaciones y advertencias

- Solo texto: no procesa imagenes ni audio, y hereda las limitaciones del modelo PyTorch base.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Las cifras de paridad corresponden exclusivamente a llama.cpp en el commit `441df11f` con todas las capas en GPU CUDA; otros commits y backends no se midieron.
- Las cuantizaciones de bits bajos responden de forma algo distinta al modelo PyTorch en un pequeno porcentaje de preguntas (hasta un 7,9% de discrepancia top-1 en Q5_K_M); cuando la decision esta reñida, se recomienda Q8_0 o F16.
- No es un modelo generativo: usarlo con front ends estandar de llama.cpp no produce decisiones, solo texto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades calibradas pueden ser erroneas en estados fuera de distribucion; la calibracion se valido sobre datos propios, no sobre dominios arbitrarios.
- Sesgos conocidos: no documentados en la informacion disponible; la evaluacion en ambos ordenes de opciones mitiga el sesgo de posicion, pero no se reportan analisis de sesgo por dominio o demografia.
- Licencia Apache-2.0 permite uso comercial, pero las etiquetas suaves de parte del entrenamiento se destilaron de TypeSafe Jev 1.14 via su API publica; el proyecto no esta afiliado a TypeSafe AI ni a Jev. llama.cpp es MIT y no se incluye en el repositorio.
- Q4_K_M no se publica por no superar las puertas de validacion; no debe usarse aunque se encuentre en otras fuentes.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B-GGUF
- Modelo base PyTorch: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B
- Repositorio de entrenamiento y scripts: https://github.com/lawrence3699/rwkv7-decision-training
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/441df11f65ea0b6d0c72965aaf70c8241070ddcb
