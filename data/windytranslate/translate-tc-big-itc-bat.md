# WindyTranslate/translate-tc-big-itc-bat

## Resumen

WindyTranslate/translate-tc-big-itc-bat es un modelo de traduccion automatica neural basado en la arquitectura Marian, publicado por WindyTranslate (Windstorm Labs) como parte de su catalogo abierto de modelos. Se trata de un fine-tune completo del modelo Helsinki-NLP/opus-mt-tc-big-itc-bat, entrenado sobre datos del corpus paralelo OPUS-100, para la direccion de traduccion `itc` a `bat`.

El modelo cuenta con 238.010.101 parametros y un tamano de repositorio de 1,9 GB, con pesos en formato safetensors y compatibles con la libreria transformers a traves de AutoModelForSeq2SeqLM. Su relevancia actual reside en que ofrece una variante ajustada de un modelo de traduccion establecido bajo licencia CC-BY-4.0, con trazabilidad documentada de los cambios respecto al original.

Es importante senalar que el modelo no ha sido evaluado con benchmarks de calidad y que su utilidad practica depende de verificar el rendimiento en la direccion concreta `itc` a `bat`, ya que el ajuste solo modifico 36 de 254 tensores con un delta maximo de 5,169e-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 238.010.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; el autor indica que no incluye builds CTranslate2 INT8) |
| Idiomas soportados | no disponible (direccion `itc` a `bat`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neural, con 238 millones de parametros totales. Hereda la estructura del modelo base Helsinki-NLP/opus-mt-tc-big-itc-bat, que forma parte de la familia OPUS-MT de Helsinki-NLP.

El entrenamiento consistio en un fine-tune completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100. El autor documenta que se modificaron 36 de los 254 tensores del modelo original, con un delta absoluto maximo de pesos de 5,169e-05, verificado tensor a tensor el 25 de diciembre de 2026. El 25 de diciembre de 2026 se reparo un problema en la tabla de palabras compartida que habia quedado danada al guardar el archivo, lo que provocaba salidas inutilizables; actualmente esa tabla es identica a la del original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica de texto en una unica direccion: `itc` a `bat`.
- Generacion de texto secuencia a secuencia mediante el pipeline `translation` de transformers.
- Carga directa con AutoTokenizer y AutoModelForSeq2SeqLM.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- Capacidades multilingues limitadas a la direccion indicada; no se especifican los idiomas concretos cubiertos.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede procesar lotes de texto mediante `tok([...], return_tensors="pt", padding=True)` y `model.generate`, integrándose en pipelines de localizacion para traducir manuales o guias entre los idiomas cubiertos por la direccion `itc` a `bat`.
- Localizacion de interfaces de usuario: dado su formato safetensors y compatibilidad con transformers, puede desplegarse en servicios de traduccion por lotes para cadenas cortas de interfaz.
- Procesamiento de contenido editorial: util para traducir articulos, notas de prensa o entradas de blog en un flujo batch donde se priorice el coste frente a la latencia.
- Traduccion de soporte al cliente: puede emplearse para traducir tickets o mensajes de usuarios en la direccion soportada, siempre que se valide la calidad con una muestra representativa antes de produccion.
- Generacion de subtitulos o transcripciones: el modelo puede traducir segmentos de texto derivados de transcripciones en la direccion `itc` a `bat`.
- Investigacion en traduccion automatica: sirve como punto de partida para experimentos de fine-tuning adicional o para comparar el efecto de ajustes minimos (36 de 254 tensores modificados) sobre un modelo base de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido puntuado y que la verificacion de pesos es una afirmacion sobre la procedencia, no sobre la calidad de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 238 millones de parametros en precision completa (fp32) se situaria en torno a 1 GB de pesos, y en fp16 alrededor de 0,5 GB, aunque estos calculos son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por tamano, el modelo es ligero y podria ejecutarse en GPUs de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,9 GB del repositorio, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM; el autor indica que no incluye builds de CTranslate2 INT8 en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-tc-big-itc-bat | 238.010.101 | no disponible | sin benchmarks publicados | cc-by-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-itc-bat | no disponible | no disponible | no disponible | cc-by-4.0 | Hugging Face |
| Otros modelos OPUS-MT de Helsinki-NLP | variable | no disponible | no disponible | variable | Hugging Face |

El modelo base Helsinki-NLP/opus-mt-tc-big-itc-bat es la referencia directa, del que este modelo deriva mediante fine-tune. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Direccion unica: solo traduce `itc` a `bat`; no cubre la direccion inversa ni otros pares.
- Sin evaluacion de calidad: no se ha ejecutado ningun benchmark, por lo que no hay garantia de rendimiento en produccion.
- Calidad no monotona: el autor advierte que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado.
- Historial de reparacion: hasta el 25 de diciembre de 2026 la tabla de palabras compartida estaba danada y el modelo producia salidas inutilizables; quien tenga copias anteriores debe volver a descargarlo.
- Idiomas no especificados: la informacion disponible no detalla que idiomas concretos cubre `itc` y `bat`.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria; el autor incluye la nota de atribucion exigida por la licencia.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo de traduccion sin evaluacion no puede descartarse en segmentos fuera de dominio.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-tc-big-itc-bat
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-bat
- Pagina del catalogo del autor: https://windytranslate.com/models/translate-tc-big-itc-bat
- Aplicacion web del autor: https://windytraveler.com
- Paper o repositorio adicional: no disponible
