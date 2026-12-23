# WindyTranslate/translate-zne-fr

## Resumen

`WindyTranslate/translate-zne-fr` es un modelo de traduccion automatica neuronal para la direccion `zne` (zande) a `fr` (frances), publicado por Windstorm Labs dentro de su catalogo abierto de modelos. Se trata de un ajuste fino (fine-tune) de `Helsinki-NLP/opus-mt-zne-fr` mediante LoRA fusionado en los pesos base, no de un entrenamiento desde cero: Windstorm Labs no entreno el modelo original.

El modelo emplea la arquitectura Marian (transformer encoder-decoder para traduccion) con 71.644.530 parametros y un unico checkpoint en formato `safetensors` de aproximadamente 0,3 GB, cargable directamente con `transformers` mediante `AutoModelForSeq2SeqLM`. Su relevancia es acotada: cubre un par de idiomas de bajos recursos (zande-frances) con licencia Apache 2.0, pero no dispone de evaluacion de calidad publicada.

La modificacion respecto al modelo base es minima: 36 de los 254 tensores fueron alterados, con un delta absoluto maximo de peso de 7.513e-05, verificado tensor a tensor el 2026-07-26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 71.644.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor indica que existen builds CTranslate2 INT8 fuera de este repo |
| Idiomas soportados | zande (`zne`) como origen, frances (`fr`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unico build incluido) |

## Arquitectura y entrenamiento

Arquitectura Marian, la familia de modelos de traduccion neuronal de Helsinki-NLP: transformer encoder-decoder con atencion completa, orientada a text2text-generation en una unica direccion de traduccion. El modelo hereda el entrenamiento original de `Helsinki-NLP/opus-mt-zne-fr` sobre corpus paralelos de OPUS.

Sobre esa base, Windstorm Labs aplico un ajuste fino con LoRA entrenado con datos de corpus paralelo y fusionado posteriormente en los pesos base mediante un metodo denominado `windy-hallmark`. El alcance del cambio es muy reducido (36 de 254 tensores, delta maximo 7.513e-05), lo que sugiere una adaptacion ligera mas que un reentrenamiento sustancial. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset paralelo, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de traduccion).

## Capacidades

- Traduccion de texto de zande a frances en una unica direccion.
- Generacion de texto seq2seq por lotes (soporta `padding=True` en tokenizador y decodificacion con `batch_decode`).
- Integracion directa con la libreria `transformers` (`AutoTokenizer`, `AutoModelForSeq2SeqLM`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).
- Capacidad multilingue limitada estrictamente al par `zne`-`fr`.

## Casos de uso

- Traduccion de documentos humanitarios o administrativos en zonas donde el zande es lengua vehicular: el modelo permite convertir textos en zande a frances para su procesamiento posterior por equipos francoparlantes.
- Localizacion de contenidos web o aplicaciones para comunidades zande: integrado en un pipeline de traduccion por lotes con `transformers`, permite generar versiones en frances de contenidos fuente.
- Traduccion de comunicaciones de campo (informes medicos, avisos comunitarios): al ser un modelo pequeno (71,6 M de parametros, 0,3 GB), puede desplegarse en entornos con recursos limitados, incluso en servidores modestos o en local.
- Preprocesamiento en pipelines de NLP multilingue: usar la salida en frances como paso intermedio hacia otros idiomas mediante un segundo modelo de traduccion frances-otro idioma.
- Traduccion asistida en entornos sin conectividad: el tamano reducido del checkpoint permite ejecucion offline en portatiles, util en despliegues de ONG o trabajo de campo.
- Prototipado e investigacion sobre pares de bajos recursos: sirve como punto de partida para experimentos de ajuste fino adicional o comparacion de tecnicas LoRA en traduccion de idiomas minoritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica explicitamente que el modelo "no ha sido puntuado todavia" y que la verificacion de pesos solo acredita procedencia, no calidad de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3-0,5 GB, dado el tamano de 71,6 M de parametros.
- VRAM estimada en fp16/bf16: aproximadamente 0,15-0,3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPUs integradas o CPU).
- Ejecucion en CPU viable: el modelo es lo bastante pequeno para inferencia en CPU con latencias de milisegundos por frase, aunque no se han publicado cifras concretas de latencia ni throughput.
- Opciones de despliegue: `transformers` (soporte nativo documentado), y el autor menciona builds CTranslate2 INT8 disponibles fuera de este repositorio. No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| WindyTranslate/translate-zne-fr | 71,6 M | no disponible | zne -> fr | Apache 2.0 | Fine-tune LoRA de opus-mt-zne-fr; sin evaluacion publicada |
| Helsinki-NLP/opus-mt-zne-fr | no disponible (modelo base) | no disponible | zne -> fr | Apache 2.0 | Modelo original de OPUS-MT; referencia upstream |
| Otros modelos OPUS-MT por par | ~70-80 M tipicamente | no disponible | pares especificos | Apache 2.0 / CC-BY | Familia Marian de Helsinki-NLP para traduccion de bajos recursos |

La comparativa mas directa es con su propio modelo base `Helsinki-NLP/opus-mt-zne-fr`, del que deriva con modificaciones minimas en los pesos. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Direccion unica: solo traduce de `zne` a `fr`; no soporta la direccion inversa ni otros pares.
- Sin evaluacion de calidad: no hay benchmarks publicados, por lo que no se puede garantizar la calidad de traduccion frente al modelo base.
- Modificacion minima de pesos: el delta maximo de 7.513e-05 sobre 36 de 254 tensores indica un ajuste muy ligero, con impacto probablemente limitado en la calidad.
- Riesgo de alucinacion y errores de traduccion inherente a modelos Marian pequenos entrenados con corpus paralelos limitados.
- El autor advierte que la calidad no es monotona con el tamano del modelo ni con la cantidad de ajuste fino aplicado.
- Licencia Apache 2.0: permite uso comercial con atribucion; el autor incluye aviso de atribucion a Helsinki-NLP/opus-mt-zne-fr.
- No se documentan sesgos especificos, pero los modelos de traduccion de bajos recursos suelen reflejar sesgos de los corpus OPUS subyacentes.
- Longitud de contexto no documentada: conviene limitar las entradas a frases o parrafos cortos, como es habitual en Marian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zne-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zne-fr
- Ficha del catalogo Windstorm Labs: https://windytranslate.com/models/translate-zne-fr
- Aplicacion web Windy Traveler: https://windytraveler.com
