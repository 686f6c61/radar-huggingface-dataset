# thurstonpowers/xll-regulations-qwen3.5-9b

## Resumen

XLL Regulations Qwen3.5-9B es un ajuste fino completo (full fine-tune, no un adaptador LoRA) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario thurstonpowers. Su tarea es muy específica: convertir una sección de regulación federal o estatal de EE. UU. (indexada y con estructura visible) en una secuencia ordenada de eventos estructurales alineados con el texto original, mediante un formato propio denominado XLL (eventos `open`/`close` con offsets en puntos de código Unicode).

El modelo resuelve un problema de extracción de estructura legal: a partir de texto normativo con numeración, apartados y jerarquía, predice el árbol visible (etiquetas y atributos) en lugar de generar XML USLM completo o interpretar jurídicamente el contenido. La versión 2.0.0 cambia el formato de entrada y salida respecto a la v1.0.0, e incluye un protocolo de prompt, un script de inferencia y un conjunto de evaluación emparejado de 100 secciones (50 federales y 50 estatales) con resultados publicados de F1 de nodos de 0,963.

Es relevante porque demuestra un caso de uso vertical de un modelo de ~9.400 millones de parámetros con contexto de 32.768 tokens, licencia Apache 2.0 y un pipeline de evaluación reproducible, aunque con advertencias claras sobre los términos de las fuentes de datos (por ejemplo, la cláusula CC BY-NC-SA 4.0 de Maryland).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (se reservan 8.192 para la finalización en el ejemplo) |
| Tipos de cuantizacion | No disponible (el autor evalua en BF16; no se publican GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (el modelo no prevalece sobre los terminos especificos de las fuentes de datos) |
| Formato de pesos | Safetensors (libreria `transformers`; tamano del repo 36,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y se somete a un ajuste fino completo, no a un adaptador. La arquitectura subyacente es la de Qwen3.5, un transformer con capacidad declarada de `image-text-to-text` en los metadatos del Hub, aunque la tarea entrenada es de generacion de texto estructurado. El contexto de trabajo es de 32.768 tokens, con 8.192 reservados para la finalizacion en el ejemplo de inferencia.

El entrenamiento utilizo 20.000 secciones (20.693 peticiones) durante dos epocas, con 10.348 actualizaciones del optimizador y cero actualizaciones omitidas. Se empleo Adafactor, un batch efectivo de 4, una tasa de aprendizaje maxima de 5e-6 y semilla 102301. Solo se supervisaron las finalizaciones del asistente, con ponderacion por seccion. El checkpoint final en FP32 se exporto a BF16 y se verifico tensor a tensor tras la exportacion y recarga, con hashes registrados en `EXPORT.json`. El dataset de entrenamiento (`thurstonpowers/xll-regulations-dataset` v2.0.0) incluye las peticiones exactas, datos de validacion separados, referencias de benchmark y atribucion de fuentes.

La innovacion tecnica principal es el formato de salida: eventos `[offset,"open",tag,attributes]` y `[offset,"close",tag]`, con offsets zero-based en puntos de codigo Unicode del texto propietario y offsets de cierre exclusivos. Para entradas multi-ventana se suma el inicio de cada ventana a sus offsets y se usa una unica pila; los eventos en los cortes pertenecen a la ventana siguiente, salvo al final del documento. El modelo no genera un bloque de razonamiento (etiquetas think): la finalizacion comienza inmediatamente despues de `<|im_start|>assistant` y un salto de linea, y se detiene en el token 248044 o 248046.

## Capacidades

- Generacion de texto estructurado en formato XLL: prediccion de eventos `open`/`close` con offsets y atributos alineados al texto original.
- Extraccion de estructura legal visible: numeracion, apartados, jerarquia y etiquetas de secciones regulatorias federales y estatales de EE. UU.
- Procesamiento de secciones indexadas con contexto y limites de ventana explicitos en el turno del usuario.
- Soporte de entradas multi-ventana con fusion de offsets mediante pila unica, segun el protocolo descrito.
- Capacidad conversacional declarada en los metadatos (`conversational`), aunque el uso previsto es de una unica peticion por seccion.
- Capacidad `image-text-to-text` declarada en los metadatos del modelo base; no se documenta su uso en la tarea de regulaciones.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues limitadas al ingles (`en`).

## Casos de uso

- Extraccion de arbol estructural de reglamentos federales: dado un texto de seccion indexado, el modelo emite los eventos `open`/`close` con offsets que permiten reconstruir la jerarquia visible para su posterior conversion a USLM u otro esquema, sin necesidad de escribir reglas ad hoc por agencia.
- Procesamiento de normativa estatal en pipelines de publicacion: el modelo fue evaluado con referencias de nueve estados (MD, MN, NM, OH, PA, SD, VA, WA, WI), por lo que encaja en flujos de normalizacion de documentos regulatorios estatales antes de su publicacion o archivado.
- Alineacion de texto con estructura para busqueda y citacion: los offsets en puntos de codigo Unicode permiten mapear cada nodo a su fragmento exacto del documento, util en sistemas de recuperacion legal que necesitan citar apartados concretos.
- Validacion de integridad estructural en ingestion documental: el script de inferencia comprueba el anidamiento de eventos y rechaza planes incompletos, anidamientos invalidos y cortes por limite de generacion, lo que sirve como control de calidad en pipelines de ingestion.
- Conversion por ventanas de secciones largas: con el protocolo multi-ventana (suma del inicio de ventana a los offsets y pila unica), el modelo puede aplicarse a documentos que exceden el contexto de 32.768 tokens sin truncar silenciosamente.
- Generacion de referencias plateadas para anotacion: el dataset publicado incluye referencias derivadas de editoras y atribucion de fuentes, lo que permite usar el modelo como preanotador en tareas de etiquetado estructural supervisado por humanos.
- Integracion en entornos de investigacion juridica computacional: al ser un fine-tune completo con licencia Apache 2.0 y pesos safetensors, puede desplegarse en infraestructura propia para experimentos reproducibles con Transformers 5.15.1 y PyTorch 2.13.0.

## Benchmarks y rendimiento

Evaluacion emparejada de seccion completa (inferencia greedy en BF16, batches de hasta 16, timeout de 1.200 segundos):

| Secciones | Validas | Exactas | F1 de nodos | F1 padre-hijo |
|---|---:|---:|---:|---:|
| Federales | 49/50 | 49/50 | 0,955 | 0,953 |
| Estatales | 49/50 | 48/50 | 0,968 | 0,967 |
| Todas | 98/100 | 97/100 | 0,963 | 0,962 |

Notas de la evaluacion: "exacta" significa que todo el arbol de referencia visible coincide, incluidos offsets y atributos. El F1 agrega nodos o aristas emparejados entre secciones; los fallos aportan caracteristicas de referencia y ninguna prediccion. El modelo federal anterior (v1) acerto 49/100 de forma exacta en las mismas secciones con su propio protocolo de entrada. Las 100 referencias plateadas derivadas de editoras cubren regulaciones federales y nueve estados y se cribaron contra secciones de ajuste fino, grupos, texto normalizado y fragmentos compartidos de 64 tokens; esto no establece independencia respecto al preentrenamiento del modelo base. El conjunto emparejado se uso para desarrollo del modelo. Fallos registrados: una seccion federal invalida, un timeout en Maryland y una estructura de Virginia con etiquetas de referencia adicionales. El benchmark no establece precision en secciones largas arbitrarias, texto OCR ni otros estados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.409.813.744 parametros en BF16, el peso del modelo ocupa aproximadamente 18,8 GB, mas memoria para activaciones y KV cache. El autor indica que se requiere una GPU CUDA con capacidad BF16.
- GPU recomendadas: no se especifican modelos concretos; el autor solo exige CUDA con soporte BF16. Por tamano de pesos, encajan GPU de 24 GB o mas (por ejemplo, RTX 4090) para BF16 ajustado, y A100/H100 para lotes mayores.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16 con margen limitado; no confirmado por el autor.
- Opciones de despliegue: Transformers 5.15.1 con PyTorch 2.13.0 y el script `inference.py` proporcionado; no se documentan vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput estimados: no disponibles; la evaluacion uso batches de hasta 16 y un timeout de 1.200 segundos por peticion.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion disponible es interna: el modelo v1.0.0 (interfaz de arbol federal anterior) acerto 49/100 de forma exacta en las mismas secciones, frente a 97/100 de la v2.0.0.

| Modelo | Parametros | Contexto | Exactas (100 secciones) | Licencia |
|---|---|---|---|---|
| xll-regulations-qwen3.5-9b v2.0.0 | 9.409.813.744 | 32.768 tokens | 97/100 | Apache 2.0 |
| xll-regulations-qwen3.5-9b v1.0.0 | No disponible | No disponible | 49/100 (solo federales) | Apache 2.0 |

## Limitaciones y advertencias

- El modelo predice estructura visible, no XML USLM autonomo, interpretacion legal ni metadatos del documento.
- El benchmark no establece precision en secciones largas arbitrarias, texto OCR ni estados distintos de los nueve evaluados.
- Las referencias plateadas no son independientes del preentrenamiento del modelo base y el conjunto emparejado se uso para desarrollo del modelo.
- La licencia Apache 2.0 del modelo no prevalece sobre los terminos especificos de las fuentes de datos, incluida la atribucion y las restricciones CC BY-NC-SA 4.0 de Maryland.
- Riesgo de alucinacion estructural: el modelo puede emitir planes incompletos, anidamientos invalidos o alcanzar el limite de generacion; el script de inferencia recomienda rechazar estos casos y no truncar silenciosamente.
- Solo soporta ingles; no se documentan capacidades multilingues.
- La version 2.0.0 cambia el formato de entrada y salida respecto a la v1.0.0; el prompt de sistema de `PROMPT_TRAINED.txt` y el JSON compacto de `example.json` forman parte del contrato y deben respetarse.
- Requiere preservar el espacio en blanco original del texto de entrada.
- No se documentan cuantizaciones ni despliegue fuera de Transformers; el uso en produccion con otros runtimes no esta validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b
- Version anterior v1.0.0: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b/tree/v1.0.0
- Dataset de entrenamiento v2.0.0: https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset/tree/v2.0.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
