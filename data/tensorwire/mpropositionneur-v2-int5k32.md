# tensorwire/MPropositionneur-V2-int5k32

## Resumen

MPropositionneur-V2-int5k32 es una version cuantizada a 5 bits del modelo Zual/MPropositionneur-V2, publicada por Tensorwire el 29 de diciembre de 2026. El modelo original es un fine-tune de Qwen/Qwen3-0.6B, de arquitectura transformer densa, con 28 capas, disenado para una unica tarea de extraccion: cortar un texto en afirmaciones cortas (atomizacion). No es un modelo de chat generalista.

La relevancia de esta variante radica en su patron de cuantizacion: los pesos lineales y la cabeza de salida se almacenan en formato int5k32 (5 bits por peso mas escalas y minimos por bloque, unos 5,5 bits por peso), mientras que embeddings y normalizaciones permanecen en FP16. El conjunto ocupa 0,98 GB en el repositorio. Esta estructura es analoga a la de Q5_K de llama.cpp, pero con un orden de bytes propio y un empaquetado de un archivo safetensors por capa.

Un aviso importante: estos pesos solo se cargan con el motor Tensorwire. Los archivos `.safetensors` son legibles por cualquier lector safetensors, pero transformers y vLLM no pueden cargar este layout como modelo; para esos frameworks debe usarse el repositorio original Zual/MPropositionneur-V2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Qwen/Qwen3-0.6B), 28 capas |
| Parametros totales | no disponible (el recuento de parametros de la tarjeta no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 en capas lineales y cabeza de salida (5,5 bits por peso); embeddings y normas en FP16; ademas se recortaron de BF16 a FP16 los tensores que ya eran FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propio de Tensorwire: 28 archivos de capa (`L00000.safetensors` a `L00027.safetensors`) mas `skeleton.safetensors`; indice en `model.safetensors.index.json` y formato/forma en `chain-freeze.json` |

Detalles del repositorio: 197 tensores en int5k32 (0,41 GB) y 114 tensores en F16 (0,31 GB); tamano total del conjunto 0,98 GB; tamano del repo 1,0 GB; verificacion con `MANIFEST.md5`.

## Arquitectura y entrenamiento

El modelo original Zual/MPropositionneur-V2 es un fine-tune de Qwen/Qwen3-0.6B, un transformer denso de 28 capas. Esta version solo modifica la representacion numerica y el empaquetado de archivos respecto al original:

- Formato int5k32: cada fila de una matriz de pesos se divide en grupos de 256 pesos, y cada grupo en 8 bloques de 32. Cada peso es un entero de 5 bits. Cada bloque dispone de una escala de 6 bits y un minimo de 6 bits, y cada grupo tiene dos factores FP16 para ellos, lo que da 5,5 bits por peso. La estructura de bloques coincide con Q5_K de llama.cpp, pero el orden de bytes es propio de Tensorwire.
- Capas lineales y cabeza de salida usan int5k32; embeddings y normalizaciones se mantienen en FP16. El original comparte una unica matriz entre embedding y cabeza de salida; aqui se separan en dos tensores, con el embedding en FP16 y la cabeza cuantizada.
- Los tensores FP16 provienen de valores BF16 recortados a FP16, por lo que los valores muy pequenos pierden bits en ese paso.
- No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Extraccion y atomizacion de texto: divide un texto en afirmaciones cortas. Es la unica tarea declarada del modelo.
- Entrada especifica: el mensaje de usuario debe empezar con `Atomize: ` seguido del texto; la plantilla de chat no anade ese prefijo.
- Generacion de texto en pipeline `text-generation`, con modo conversacional declarado en los tags.
- No es un modelo de chat generalista segun la propia model card.
- Tool calling, razonamiento agente y capacidades multilingues: no disponible / no declarado.
- Vision y audio: no disponible / no aplicable.
- Motor requerido: unicamente el motor Tensorwire.

## Casos de uso

- Pipeline de descomposicion factual para recuperacion: dado un documento largo, el modelo lo segmenta en afirmaciones atomicas que despues se indexan o se verifican individualmente contra una base de hechos, porque la salida en sentencias cortas facilita la evaluacion por unidades.
- Preprocesado de datasets para entrenamiento de verificadores: generar pares (texto, afirmacion atomica) a partir de corpus de noticias o informes legales, con el formato de salida controlado por el prefijo `Atomize: `.
- Deteccion de afirmaciones en herramientas de fact-checking: integrar el modelo en un paso intermedio que convierte un parrafo en lista de unidades verificables antes de pasar cada una a un buscador o modelo de NLI.
- Auditoria de documentos dentro de un.framework propio de inferencia: al requerir el motor Tensorwire, encaja en despliegues que ya cargan pesos en su layout, con un coste de disco de 0,98 GB por instancia.
- Generacion de corpus sintetico de proposiciones: crear datos etiquetados a escala para tareas downstream de verificacion y extraccion de relaciones, con el preaviso de que los resultados pueden diferir de los del modelo original.
- Pruebas comparativas de cuantizacion: servir como referencia para medir la perdida de calidad entre el original BF16 y una cuantizacion de 5,5 bits en una tarea acotada y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las puntuaciones del modelo original corresponden a los pesos originales ejecutados en el software del creador, no a esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos ocupa 0,98 GB; la memoria adicional depende de la longitud de contexto y del motor, dato no disponible.
- Motor obligatorio: Tensorwire; no es cargable en transformers ni en vLLM, y tampoco es un GGUF para llama.cpp.
- GPU recomendadas: no disponibles en la documentacion; por tamano de pesos, cabe holgadamente en GPU de consumo, pero no se especifican modelos concretos.
- Latencia y throughput: no disponibles.
- Alternativa para despliegue estandar: usar Zual/MPropositionneur-V2 en el formato original si se necesita transformers, vLLM, TGI, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Carga en |
|---|---|---|---|---|---|
| tensorwire/MPropositionneur-V2-int5k32 | no disponible (repo 0,98-1,0 GB) | no disponible | safetensors con layout Tensorwire (int5k32 + FP16) | Apache-2.0 | solo motor Tensorwire |
| Zual/MPropositionneur-V2 | no disponible | no disponible | original del creador | Apache-2.0 | software del creador y frameworks estandar |
| Qwen/Qwen3-0.6B (modelo base) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | safetensors | Apache-2.0 | transformers y frameworks estandar, pero es un modelo generalista, no especializado en atomizacion |

## Limitaciones y advertencias

- Incompatibilidad de despliegue: transformers y vLLM no pueden cargar este layout como modelo; solo sirve con el motor Tensorwire.
- Los pesos de 5 bits son cercanos a los originales pero no iguales; las respuestas pueden diferir de las del modelo original.
- El recorte de BF16 a FP16 hace que los valores muy pequenos pierdan bits.
- Es un modelo de tarea unica (segmentacion en afirmaciones cortas), no un asistente general.
- El prefijo `Atomize: ` debe anadirse manualmente en el mensaje de usuario; la plantilla de chat no lo incluye.
- No hay datos de contexto, idiomas soportados ni sesgos; deben consultarse en la model card original.
- Riesgo de alucinacion en la segmentacion y en la reformulacion de afirmaciones: no evaluado en esta version.
- La licencia Apache-2.0 se hereda del modelo base Qwen/Qwen3-0.6B; el repositorio no contiene archivo de licencia y la model card preserva la linea de copyright de Alibaba Cloud.
- Segun el autor de la cuantizacion, Zual no ha revisado estos cambios.
- Verificar la integridad con `md5sum -c MANIFEST.md5`.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/tensorwire/MPropositionneur-V2-int5k32
- Modelo original: https://huggingface.co/Zual/MPropositionneur-V2
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia referenciada: https://huggingface.co/Zual/MPropositionneur-V2/blob/f4fd04f8168925aeeef040a1ef605c2aee9419b7/README.md
