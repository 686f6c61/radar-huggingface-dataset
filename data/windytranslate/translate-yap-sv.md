# WindyTranslate/translate-yap-sv

## Resumen

`translate-yap-sv` es un modelo de traduccion automatica neuronal del par yapese-sueco (`yap` a `sv`), publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-yap-sv`. Se trata de un fine-tune del modelo `Helsinki-NLP/opus-mt-yap-sv` de la familia OPUS-MT, basado en la arquitectura Marian (transformer encoder-decoder para text2text-generation), con 67.286.595 parametros y un repositorio de 0,3 GB en formato safetensors.

El modelo no es un entrenamiento desde cero: el autor aplico un LoRA fine-tune sobre datos de corpus paralelo y lo fusiono en los pesos base mediante un metodo denominado `windy-hallmark`. Segun la model card, se modificaron 36 de los 254 tensores, con un delta absoluto maximo de peso de 7,547e-05, verificado tensor a tensor frente al original el 26 de julio de 2026.

Su relevancia es acotada pero clara: cubre una direccion de traduccion de muy bajos recursos (yapese, lengua micronesia con pocos hablantes) hacia sueco, y lo hace con licencia Apache 2.0, lo que facilita su reutilizacion. No obstante, el propio autor advierte de que el modelo aun no ha sido evaluado con ningun benchmark de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 67.286.595 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; la model card menciona builds CTranslate2 INT8 de otros pares que no estan incluidos aqui |
| Idiomas soportados | yapese (`yap`) como origen y sueco (`sv`) como destino; unica direccion |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (build unico de transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica y empaquetado en la libreria `transformers` como `AutoModelForSeq2SeqLM`. Los pesos provienen de `Helsinki-NLP/opus-mt-yap-sv`, un modelo de la coleccion OPUS-MT entrenado sobre corpus paralelos multilingues.

Sobre esa base, Windstorm Labs aplico un LoRA fine-tune entrenado con datos de corpus paralelo y lo fusiono en los pesos originales mediante el metodo `windy-hallmark`. El alcance del ajuste es muy limitado: 36 de 254 tensores modificados y un delta absoluto maximo de 7,547e-05. La verificacion se realizo tensor a tensor contra el original, dado que una comparacion por hash de fichero no seria concluyente entre contenedores safetensors y `.bin`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Traduccion automatica de texto en una unica direccion: yapese a sueco.
- Generacion de texto secuencia a secuencia mediante `AutoModelForSeq2SeqLM` y `model.generate()`.
- Procesamiento por lotes (`padding=True`) con el tokenizador asociado.
- Integracion directa con el ecosistema `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues adicionales fuera del par `yap`-`sv`.

## Casos de uso

- Traduccion de documentacion historica y etnografica del yapese al sueco: el modelo permite procesar textos de archivo en lotes gracias a la API de `generate()` con padding, aunque sin garantias de calidad al no existir evaluacion publicada.
- Localizacion de contenidos para comunidades de habla yapese con audiencia en Suecia: util como primera pasada automatica que despues revisa un traductor humano, dado el bajo coste de despliegue de un modelo de 67 millones de parametros.
- Preservacion linguistica y digitalizacion: integrado en pipelines de limpieza y normalizacion de corpus, puede generar traducciones de referencia para construir conjuntos de datos paralelos adicionales que alimenten futuros fine-tunes.
- Investigacion en traduccion de bajos recursos: sirve como linea base reproducible para comparar tecnicas de fine-tune (LoRA fusionado frente a entrenamiento completo) en un par linguistico con escasisimos recursos.
- Prototipado de aplicaciones de traduccion en navegador o en servidor ligero: con 0,3 GB de repositorio y safetensors, se puede cargar en CPU o en GPU de gama baja para demos y pruebas de concepto.
- Evaluacion comparativa de provenance y trazabilidad de modelos: el repositorio documenta verificacion tensor a tensor frente al upstream, lo que lo convierte en un ejemplo practico de auditoria de pesos derivados en un catalogo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo "not yet scored": no se ha ejecutado ninguna evaluacion de calidad, y la verificacion de pesos solo acredita procedencia, no rendimiento de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,27 GB solo de pesos, mas overhead de activaciones; en la practica cabe holgadamente en menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,14 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 1 GB de VRAM, e incluso en inferencia solo CPU.
- Opciones de despliegue: `transformers` (soporte nativo, unico build incluido en el repositorio); la model card menciona builds CTranslate2 INT8 para otros pares, pero no estan incluidos aqui. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yap-sv | 67.286.595 | no disponible | no evaluado | apache-2.0 | safetensors en Hugging Face |
| Helsinki-NLP/opus-mt-yap-sv | no disponible en la informacion | no disponible | no disponible | apache-2.0 | modelo base upstream en Hugging Face |
| Otros modelos OPUS-MT del par yap | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su modelo base `Helsinki-NLP/opus-mt-yap-sv`, del que deriva mediante LoRA fusionado con 36 tensores modificados y un delta maximo de 7,547e-05. No hay datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Una sola direccion de traduccion: `yap` a `sv`; no soporta la direccion inversa.
- Modelo sin evaluar: no existe ningun benchmark de calidad publicado, por lo que no hay evidencia cuantitativa de su rendimiento real.
- El ajuste aplicado es minimo (36 de 254 tensores, delta maximo 7,547e-05), por lo que las diferencias de calidad frente al modelo base pueden ser marginales o inexistentes.
- La model card advierte de que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado.
- Riesgo de alucinacion y sesgos: no documentados, pero inherentes a un modelo Marian entrenado sobre corpus paralelos de bajos recursos.
- Longitud de contexto no especificada; los modelos OPUS-MT suelen tener ventanas cortas, lo que limita documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribucion a `Helsinki-NLP/opus-mt-yap-sv` que la model card incluye.
- El repositorio solo contiene el build de `transformers` en safetensors; no incluye builds CTranslate2 INT8 ni otras optimizaciones mencionadas para otros pares.
- El modelo tiene 10 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-yap-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yap-sv
- Catalogo de modelos y puntuaciones: https://windytranslate.com/models/translate-yap-sv
- Aplicacion web del autor: https://windytraveler.com
