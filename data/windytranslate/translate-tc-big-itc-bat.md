# WindyTranslate/translate-tc-big-itc-bat

## Resumen

`translate-tc-big-itc-bat` es un modelo de traduccion automatica neuronal publicado por Windstorm Labs (bajo el identificador WindyTranslate en Hugging Face), derivado mediante un ajuste fino completo del modelo multilingue `Helsinki-NLP/opus-mt-tc-big-itc-bat`. Se trata de un modelo encoder-decoder de arquitectura Marian, con 238 millones de parametros, especializado en traducir desde el grupo de lenguas indicado como `itc` hacia el grupo indicado como `bat`, en una unica direccion.

Su relevancia es acotada: no aporta una arquitectura nueva, sino una adaptacion de pesos sobre la variante `tc-big` de OPUS-MT, entrenada con la familia de corpus paralelos OPUS-100. El autor documenta de forma transparente que 37 de los 254 tensores fueron modificados respecto al original, con un delta absoluto maximo de 3,048e-01, verificado tensor a tensor el 26 de julio de 2026.

La ficha debe leerse con cautela: el propio autor advierte de que el modelo no ha sido evaluado con ninguna metrica de calidad y de que la verificacion realizada es de procedencia, no de rendimiento. El repositorio ocupa 1,9 GB en formato safetensors y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 238.010.101 (~238 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; el autor indica que las builds CTranslate2 INT8 existen fuera de este repo |
| Idiomas soportados | una unica direccion de traduccion: `itc` a `bat` (los codigos de idioma no se detallan en la informacion disponible) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (unica build de transformers incluida) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo transformer encoder-decoder con 238 M de parametros, heredado de `Helsinki-NLP/opus-mt-tc-big-itc-bat`. El pipeline declarado en el Hub es `translation` y se carga con `AutoModelForSeq2SeqLM`. No hay atencion lineal, decodificacion especulativa ni mecanismos hibricos documentados: es un transformer seq2seq clasico orientado a traduccion.

El ajuste realizado por Windstorm Labs se describe como `deep-finetune` sobre datos del corpus paralelo OPUS-100. Se modificaron 37 de los 254 tensores, con un delta de peso absoluto maximo de 3,048e-01, y la comparacion se hizo a nivel de tensor y no de fichero, ya que safetensors y `.bin` de PyTorch producen hashes distintos aunque los tensores sean identicos. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si hubo etapas de RLHF o DPO; en el caso de una traduccion seq2seq estos ultimos no son habituales, pero el dato no aparece en la model card.

## Capacidades

- Traduccion automatica en una unica direccion: de `itc` a `bat`.
- Generacion seq2seq con API estandar de transformers (`AutoTokenizer` + `AutoModelForSeq2SeqLM`).
- Soporte de inferencia por lotes (`padding=True` en el tokenizador, `batch_decode` en la salida).
- Compatibilidad declarada con endpoints de inferencia del Hub (`endpoints_compatible`).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision ni de audio.
- El multilingueismo esta limitado a los idiomas cubiertos por la direccion `itc` a `bat`; no se enumeran los codigos concretos.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines por lotes: el modelo se puede integrar en un script con `transformers` para traducir ficheros completos troceados en segmentos, aprovechando el batching del tokenizador y del `generate`.
- Localizacion de contenido web en una direccion fija: al ser un modelo de 238 M de parametros, cabe en infraestructura modesta y permite servir traducciones de `itc` a `bat` en un microservicio propio sin depender de APIs externas.
- Preprocesado de corpus para investigacion: util como paso intermedio en la construccion de datasets paralelos o para normalizar contenido antes de entrenar otros modelos.
- Traduccion dentro de un flujo de atencion al cliente con idioma de origen fijo: si el trafico entrante siempre llega en `itc`, el modelo puede actuar como capa de traduccion previa a un sistema de clasificacion o de respuesta.
- Prototipado rapido con la API de transformers: el ejemplo de la model card permite tener una inferencia funcional en pocas lineas, adecuado para validar una hipotesis antes de comprometer recursos.
- Evaluacion comparativa de ajustes finos: al estar documentado el delta de pesos y el numero de tensores modificados, sirve como referencia reproducible para estudiar el efecto de un `deep-finetune` sobre un modelo OPUS-MT sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido puntuado con ninguna metrica de calidad y que la verificacion de pesos es una declaracion de procedencia, no de rendimiento. Tampoco se han publicado resultados del modelo base `Helsinki-NLP/opus-mt-tc-big-itc-bat` en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): del orden de 1 GB para los pesos de 238 M de parametros, mas el overhead de activaciones y del tokenizador.
- En fp16/bf16: aproximadamente 0,5 GB de pesos, por lo que cabe comodamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para cargas por lotes de tamano moderado y en cualquier RTX consumer (por ejemplo, RTX 3060 o superiores) para mayor throughput.
- Despliegue: `transformers` es la via documentada en el repositorio. El autor indica que otras builds, incluida CTranslate2 INT8, existen fuera de este repositorio. Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-tc-big-itc-bat | 238 M | no disponible | no disponible | CC-BY-4.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-tc-big-itc-bat | no disponible en esta ficha | no disponible | no disponible | CC-BY-4.0 | Hugging Face (modelo base) |
| Otros modelos OPUS-MT de la familia `tc-big` | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con su propio modelo base: misma arquitectura Marian y misma licencia, con la diferencia de que el ajuste fino de Windstorm Labs modifica 37 de 254 tensores y no aporta, por ahora, evidencia de mejora en calidad. Para el resto de alternativas de la categoria no hay datos suficientes en la informacion disponible.

## Limitaciones y advertencias

- Una sola direccion de traduccion: `itc` a `bat`; no se puede usar en sentido inverso ni entre otros pares.
- Ausencia total de evaluacion de calidad: no existen metricas BLEU, chrF ni evaluaciones humanas publicadas sobre este ajuste.
- La verificacion realizada es de procedencia (los pesos difieren del original), no de rendimiento; el autor advierte de que la calidad no es monotona con el tamano del modelo ni con la cantidad de ajuste fino aplicada.
- No se enumeran los idiomas concretos cubiertos por los codigos `itc` y `bat`, lo que complica validar su adecuacion a un par linguistico especifico.
- Sesgos: no documentados en la informacion disponible, pero cualquier modelo entrenado sobre OPUS-100 hereda los sesgos de los corpus paralelos que lo componen.
- Riesgo de alucinacion: propio de los modelos seq2seq de traduccion, que pueden omitir, duplicar o inventar segmentos en entradas largas o ruidosas.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribucion al modelo base Helsinki-NLP y al ajuste de Windstorm Labs; conviene revisar los terminos de atribucion indicados en la model card antes de distribuirlo en produccion.
- El repositorio solo contiene la build de `transformers` en safetensors; no incluye las variantes cuantizadas mencionadas, que habria que obtener por otra via.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-tc-big-itc-bat
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-bat
- Ficha del catalogo del autor: https://windytranslate.com/models/translate-tc-big-itc-bat
- Aplicacion web del autor: https://windytraveler.com
