# WindyTranslate/translate-wls-fr

## Resumen

`translate-wls-fr` es un modelo de traduccion automatica neuronal (NMT) para el par de idiomas wallisiano (`wls`) a frances (`fr`), publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un fine-tune del modelo Marian de Helsinki-NLP `Helsinki-NLP/opus-mt-wls-fr`, sobre el que se ha aplicado un ajuste LoRA entrenado con datos de corpus paralelo y posteriormente fusionado en los pesos base.

El modelo es un seq2seq encoder-decoder de la familia Marian con 65.236.647 parametros, distribuido en formato safetensors y consumible directamente con la libreria `transformers` mediante `AutoModelForSeq2SeqLM`. Su relevancia practica es acotada pero clara: cubre una direccion de traduccion de muy bajos recursos (wallisiano, lengua polinesica hablada en Wallis y Futuna) hacia frances, un par para el que existen muy pocas alternativas abiertas.

Es importante senalar que el propio autor declara que el modelo **no ha sido evaluado** con ningun benchmark de calidad: la verificacion realizada es de procedencia (comprobar tensor a tensor que los pesos difieren del original), no de rendimiento. El modelo tiene un uso muy limitado en el Hub (7 descargas, 0 likes) y una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 65.236.647 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en este repositorio (el autor menciona builds CTranslate2 INT8 fuera del repo) |
| Idiomas soportados | wallisiano (`wls`) como origen, frances (`fr`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Helsinki-NLP/opus-mt-wls-fr |
| Metodo de ajuste | LoRA fusionado (`windy-hallmark`) |
| Tensores modificados | 36 de 254 |
| Delta maximo absoluto de pesos | 6,645e-05 |

## Arquitectura y entrenamiento

La arquitectura es la de Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, con atencion y vocabulario compartido entre origen y destino. El modelo original `Helsinki-NLP/opus-mt-wls-fr` forma parte de la coleccion OPUS-MT de Helsinki-NLP, entrenada sobre corpus paralelos de OPUS.

Sobre esa base, Windstorm Labs aplico un fine-tune con LoRA entrenado con datos de corpus paralelo y lo fusiono en los pesos. El autor documenta que se modificaron 36 de los 254 tensores del modelo, con un delta maximo absoluto de 6,645e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. Este delta es extremadamente pequeno, lo que sugiere un ajuste muy conservador que probablemente no altera de forma sustancial el comportamiento del modelo base. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del corpus paralelo utilizado ni si hubo tecnicas de optimizacion adicionales (RLHF, DPO, decodificacion especulativa, etc.).

## Capacidades

- Traduccion automatica unidireccional de wallisiano (`wls`) a frances (`fr`).
- Generacion de texto seq2seq mediante `model.generate()` con soporte de batching y padding.
- Integracion directa con el pipeline `translation` de `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multimodales (vision, audio) ni multilingues mas alla del par `wls`-`fr`.

## Casos de uso

- Traduccion de documentacion administrativa local: el modelo puede traducir textos oficiales, formularios o comunicados escritos en wallisiano al frances, que es la lengua administrativa en Wallis y Futuna, facilitando la gestion publica bilingue.
- Digitalizacion y preservacion de patrimonio cultural: traduccion de relatos orales transcritos, canciones tradicionales o textos historicos en wallisiano para su catalogacion en frances en archivos y bibliotecas.
- Traduccion de contenido web y medios locales: adaptacion de noticias, articulos o publicaciones en wallisiano a frances para su difusion en medios regionales o plataformas digitales.
- Apoyo a la ensenanza bilingue: generacion de material didactico o glosarios de apoyo para escuelas de la region que ensenan en wallisiano y frances.
- Integracion en aplicaciones de traduccion de bajo consumo: al tener 65 millones de parametros, el modelo puede desplegarse en CPU o en GPU de gama baja para servicios de traduccion en linea o aplicaciones moviles con requisitos modestos.
- Preprocesado en pipelines de datos multilingues: traduccion de corpus en wallisiano a frances para alimentar sistemas de analisis de texto, mineria de datos o entrenamiento de otros modelos que no soportan directamente el wallisiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo "no ha sido evaluado todavia" y que no se ha ejecutado ningun benchmark de calidad; la verificacion realizada solo confirma que los pesos difieren del original, lo cual es una afirmacion de procedencia y no de rendimiento en traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 260 MB solo para pesos (65,2 M de parametros x 4 bytes), mas overhead de activaciones y tokenizador; en la practica, menos de 1 GB.
- VRAM estimada en FP16/BF16: aproximadamente 130 MB para pesos; menos de 1 GB con overhead.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G, A100 o H100, aunque el modelo es tan pequeno que el cuello de botella sera la latencia de red y el batching, no la capacidad de computo.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM`, pipeline `translation`, servidores de inferencia compatibles con endpoints de Hugging Face, y conversion a CTranslate2 (el autor menciona builds INT8 fuera de este repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-wls-fr | 65,2 M | no disponible | sin evaluar | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-wls-fr | no disponible en la informacion | no disponible | no disponible en la informacion | Apache 2.0 (segun la model card) | Hugging Face |
| Otros modelos OPUS-MT para lenguas polinesicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa claramente comparable es el modelo base `Helsinki-NLP/opus-mt-wls-fr`, del que este modelo deriva. No se dispone de datos de benchmarks para ninguno de los dos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Direccion unica: solo traduce de wallisiano a frances; no soporta la direccion inversa (`fr` a `wls`).
- Sin evaluacion de calidad: no se ha ejecutado ningun benchmark, por lo que no hay evidencia empirica de que el fine-tune mejore (ni empeore) al modelo base.
- Delta de pesos minimo: el cambio maximo absoluto es de 6,645e-05 en 36 de 254 tensores, lo que sugiere un efecto muy limitado sobre el comportamiento del modelo.
- Riesgo de alucinacion y errores de traduccion: al ser un modelo NMT de bajos recursos para una lengua de muy baja representacion, es esperable una calidad limitada en textos fuera de dominio o con vocabulario especializado.
- Sesgos: no se documentan sesgos conocidos, pero los corpus OPUS pueden introducir sesgos de dominio y de estilo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el autor incluye un aviso de atribucion a Helsinki-NLP.
- Caveat de produccion: el modelo no tiene historial de uso (7 descargas) ni validacion externa; para entornos de produccion convendria evaluarlo con un conjunto de test propio antes de desplegarlo.
- Longitud de contexto no documentada: no se especifica la longitud maxima de secuencia soportada, dato relevante para textos largos.
- Otros formatos (CTranslate2 INT8) no estan incluidos en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-wls-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-wls-fr
- Catalogo del autor: https://windytranslate.com/models/translate-wls-fr
- Aplicacion web del autor: https://windytraveler.com
