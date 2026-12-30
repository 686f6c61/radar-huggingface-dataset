# vllm-sr/d3.1-nano-FP8

## Resumen

d3.1-nano-FP8 es la version cuantizada en FP8 de d3.1-nano, el modelo fundacional multimodal de 2,21B de parametros (incluido un codificador de vision de 0,33B) presentado por Decision 3.0 y distribuido por el proyecto vLLM Semantic Router. No es un modelo generativo al uso: es un modelo de decision orientado a clasificacion zero-shot que recibe un estado (texto o JSON, opcionalmente acompanado de imagenes y videos) y un conjunto de preguntas (tipo eleccion entre opciones, si/no o puntuacion en una escala), y devuelve una probabilidad para cada respuesta en una sola llamada.

La pieza clave es que resuelve el "system one" de un enrutador semantico: dada una peticion de usuario, decide a que equipo, herramienta o ruta debe ir, o si cumple ciertos criterios, con una pasada hacia delante por pregunta. Esto lo hace relevante ahora: en arquitecturas Mixture-of-Modality es donde se decide que modelo grande atiende cada peticion, y un clasificador pequeno, multimodal y de baja latencia reduce el coste del enrutamiento.

Esta variante FP8 aplica cuantizacion W8A8 de compressed-tensors a 114 proyecciones del decodificador, manteniendo intactos el codificador de vision, los embeddings, la readout y las proyecciones de entrada de Gated DeltaNet. El resultado son 3,36 GB de pesos frente a 4,43 GB del modelo base, con una puntuacion casi identica en el benchmark publico (62,88 frente a 62,96 en el Jev Decision Index 0.3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer hibrido (decodificador con proyecciones y capas de atencion lineal Gated DeltaNet) con codificador de vision |
| Parametros totales | 2.213.241.664 (2,21B), de los cuales 0,33B corresponden al codificador de vision |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (compressed-tensors, `float-quantized`, FP8_DYNAMIC): pesos E4M3 con una escala BF16 por canal de salida, activaciones cuantizadas a FP8 por token en tiempo de ejecucion; 114 proyecciones cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (avisos de terceros en NOTICE) |
| Formato de pesos | safetensors (repo de 3,4 GB; pesos en disco 3,36 GB) |

## Arquitectura y entrenamiento

d3.1-nano es un modelo de decision de 2,21B parametros, con un codificador de vision de 0,33B, construido sobre un decodificador con capas de atencion lineal Gated DeltaNet y proyecciones densas. La particularidad del checkpoint FP8 es que no cuantiza todo el modelo: solo 114 proyecciones del decodificador pasan a FP8 W8A8, mientras que las proyecciones de entrada de Gated DeltaNet, el codificador de vision, los embeddings y la readout conservan los pesos publicados. No se emplean datos de calibracion: las escalas de peso se derivan del propio peso y las de activacion se calculan por peticion en tiempo de ejecucion.

El modelo base se entrenó en un punto concreto de su serie (revision `2235850e`, denominada "Decision Index run") y el checkpoint FP8 parte de esos pesos. La informacion disponible no detalla numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO. El autor indica que, con kernels exactos, FP8 tarda lo mismo que d3.1-nano a este tamano; la ganancia de latencia documentada proviene de kernels fusionados del runtime de vLLM Semantic Router.

## Capacidades

- Clasificacion zero-shot en tres tipos de decision: `choice` (elegir una de varias opciones), `noul` (si/no) y `score` (puntuacion sobre una escala con criterios).
- Respuesta con probabilidad calibrada por cada opcion, no solo la etiqueta ganadora.
- Multiples preguntas en una sola llamada, cada una con su propia pasada hacia delante sobre el mismo estado.
- Entrada multimodal de texto o JSON; varias imagenes por peticion (PNG, JPEG, WebP) vía rutas, URLs, imagenes PIL o base64; y varios videos (MP4, WebM, MOV, MKV) a 2 fotogramas por segundo, vía rutas, URLs, base64 o arrays de fotogramas.
- Todas las preguntas de una peticion ven las mismas imagenes y videos adjuntos.
- No es un modelo de generacion libre ni de razonamiento multi-paso conversacional: su contrato de salida es una distribucion de probabilidad sobre conjuntos de etiquetas.
- No se documenta soporte de tool calling, function calling ni agentes.

## Casos de uso

- Enrutamiento de peticiones en una plataforma Mixture-of-Modality: con un estado en texto o JSON y una pregunta `choice` sobre los equipos disponibles, el modelo devuelve la probabilidad de asignar la peticion a cada ruta. Es adequate para orquestacion de alto volumen porque cada decision se resuelve con una pasada y sin generacion autoregresiva.
- Triage de soporte al cliente con evidencia visual: el modelo puede clasificar una incidencia por categoria (`choice`) y, sobre la captura o el recibo adjunto, responder preguntas si/no del tipo "¿el recibo lista el articulo?". Las imagenes llegan a todas las preguntas de la peticion.
- Validacion de documentos en back office: dado un justificante o factura en imagen y una bateria de preguntas `noul` y `score`, se obtiene un vector de probabilidades por campo para disparar aprobaciones o revisiones manuales.
- Moderacion y control de calidad sobre video: con videos leidos a 2 fps y preguntas si/no sobre contenido, sirve para prefiltrar candidatos antes de pasar a un modelo generativo grande. El Perception Test del autor (65,21%) da una referencia de exactitud visual-temporal.
- Enrutador de consultas a herramientas en un asistente: ante un mensaje de usuario, clasificar en una lista de herramientas con `choice` y obtener ademas una puntuacion de urgencia o riesgo en la misma llamada.
- Pipeline de segmentacion de audiencia sobre textos JSON: por ejemplo, puntuar una reseña en una escala de satisfaccion y etiquetar si menciona un fallo concreto, con dos preguntas por peticion y probabilidades por opcion.
- Gate de calidad en CI de prompts: detectar con probabilidad si una respuesta pasa criterios definidos con `noul`, integrándolo como paso determinista antes de desplegar plantillas.

## Benchmarks y rendimiento

| Benchmark | d3.1-nano-FP8 | d3.1-nano (base) | Notas |
|---|---|---|---|
| Jev Decision Index 0.3 (suite publica) | 62,88 | 62,96 | 140.178 peticiones publicas, ninguna no soportada |
| Concordancia con la respuesta top del base | 99,02% | — | sobre 283.159 preguntas; todas las areas a menos de 0,4 puntos |
| Jev Decision Index, tablero de vision 0.3 | 59,96 | 60,07 | concordancia del 96,82% sobre 12.210 preguntas |
| Perception Test (validacion) | 65,21% | 65,18% | 19.140 preguntas, misma maquina; concordancia del 97,64% |
| Latencia por peticion (64 preguntas, H200) | 35,3 ms (mediana) | 60,3 ms | vLLM Semantic Router runtime con forward reejecutado como grafo |
| Memoria GPU tras carga | 3,50 GB | 4,57 GB | mismo runtime y misma GPU |

## Requisitos de hardware

- Unidades de matriz FP8 obligatorias: AMD Instinct MI300/MI350 o NVIDIA con compute capability 8.9 o superior (Ada Lovelace, Hopper y posteriores). No funciona en GPUs sin soporte FP8.
- Memoria: 3,50 GB de VRAM tras la carga medidos por el autor, frente a 4,57 GB del modelo base; el repo ocupa 3,4 GB en disco.
- Mediciones de latencia y memoria realizadas en una NVIDIA H200 y una AMD Instinct MI300X; imagenes y video evaluados en la MI300X.
- Cabe sin problemas en GPUs de consumo con FP8, como la RTX 4090 (24 GB), aunque el autor no publica pruebas en ese entorno.
- Bibliotecas: transformers 5.17.0, compressed-tensors 0.17 o superior, torch, torchvision, triton, pillow, opencv-python-headless, safetensors y accelerate; flash-linear-attention es opcional para los kernels de las capas de atencion lineal.
- Entorno de despliegue de referencia: runtime del modelo en vLLM Semantic Router, con forward reejecutado como grafo para obtener la ganancia de latencia (0,59x frente al base).
- Latencia de referencia: 35,3 ms por peticion con 64 preguntas en H200 (mediana), frente a 60,3 ms del base. Con kernels exactos y sin fusion, el rendimiento iguala al del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3.1-nano-FP8 (este) | 2,21B | no disponible | Jev DI 0.3: 62,88; vision: 59,96; Perception Test: 65,21% | Apache-2.0 | Hugging Face (148 descargas, 1 like) |
| d3.1-nano | 2,21B | no disponible | Jev DI 0.3: 62,96; vision: 60,07; Perception Test: 65,18% | Apache-2.0 | Hugging Face; pesos de 4,43 GB |
| d3.1-nano-INT4 | 2,21B | no disponible | no disponible | Apache-2.0 | Hugging Face; pesos de 2,48 GB |

No hay datos publicados de benchmarks para otros modelos de clasificacion zero-shot similares en la informacion proporcionada; la comparativa se limita a las tres variantes del propio d3.1-nano.

## Limitaciones y advertencias

- No es un modelo de generacion de texto: solo emite probabilidades sobre opciones, si/no o escalas. No sirve para chats abiertos ni para tareas generativas.
- Requiere hardware con soporte FP8; en GPUs antiguas o CPU el checkpoint puede no ser utilizable.
- El modelo base se describe como de tipo "system one": no documenta razonamiento multi-paso ni cadenas de pensamiento; su precision depende de la calidad de los criterios en las preguntas.
- El tipo de pregunta aparece en la model card como `noul` (si/no); conviene verificar la cadena exacta en la version de `d3q` instalada.
- Enrutado a traves de `trust_remote_code` / codigo propio (`d3q.load.load_d3`): el checkpoint incluye codigo personalizado que debe auditarse antes de usarlo en produccion.
- Los resultados de velocidad dependen de kernels fusionados del runtime de vLLM Semantic Router; no se reproducen con kernels exactos.
- No hay informacion disponible sobre sesgos, idiomas soportados ni comportamiento fuera del dominio del Jev Decision Index.
- Licencia Apache-2.0 permite uso comercial, pero el repo incluye avisos de terceros en NOTICE que deben revisarse y respetarse.
- El ritmo de versiones (modelo base, FP8, INT4, cambios de revision) implica fijar commit concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/d3.1-nano-FP8
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Variante INT4: https://huggingface.co/vllm-sr/d3.1-nano-INT4
- vLLM Semantic Router: https://vllm-sr.ai/
- Documentacion de compressed-tensors: no disponible mas alla del nombre de paquete (`compressed-tensors>=0.17`)
- Paper oficial: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
