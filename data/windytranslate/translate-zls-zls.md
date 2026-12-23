# WindyTranslate/translate-zls-zls

## Resumen

`WindyTranslate/translate-zls-zls` es un modelo de traduccion automatica neuronal publicado por Windstorm Labs (bajo la marca WindyTranslate) dentro de su catalogo abierto de modelos. Se trata de un fine-tune de `Helsinki-NLP/opus-mt-zls-zls`, un modelo Marian de arquitectura encoder-decoder para text2text-generation, al que se ha aplicado un ajuste LoRA sobre datos de corpus paralelo y cuyos pesos se han fusionado en los pesos base.

El modelo ocupa unos 61,3 millones de parametros (0,2 GB en el repositorio) y se distribuye en formato safetensors, directamente cargable con la libreria `transformers` mediante `AutoModelForSeq2SeqLM`. Su pipeline es `translation`, con una unica direccion de traduccion declarada: `zls` a `zls`, donde `zls` es el codigo de idioma asignado al par. La licencia es Apache 2.0, heredada del modelo original.

Su relevancia es limitada pero concreta: sirve como ejemplo de fine-tune ligero y verificable (36 de 254 tensores modificados, delta maximo absoluto de 7,558e-05) sobre un modelo de traduccion pequeno y desplegable en hardware muy modesto. El propio autor advierte de que el modelo no ha sido evaluado con ningun benchmark de calidad, por lo que su utilidad practica debe validarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 61.272.183 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor menciona builds alternativos en CTranslate2 INT8 fuera del repo |
| Idiomas soportados | `zls` (unico codigo declarado, direccion `zls` a `zls`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build unico de transformers) |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder clasico para traduccion automatica, heredado sin cambios estructurales de `Helsinki-NLP/opus-mt-zls-zls`. El modelo base pertenece a la familia OPUS-MT de Helsinki-NLP, entrenada sobre corpus paralelos de OPUS.

El ajuste realizado por Windstorm Labs consiste en un fine-tune con LoRA entrenado sobre datos de corpus paralelo y fusionado posteriormente en los pesos base, mediante un metodo denominado `windy-hallmark`. La modificacion afecta a 36 de los 254 tensores del modelo, con un delta maximo absoluto de peso de 7,558e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica de texto en una unica direccion declarada: `zls` a `zls`.
- Generacion de texto condicionada mediante el pipeline `text2text-generation` de `transformers`.
- Procesamiento por lotes (batch) con padding mediante el tokenizador incluido.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara capacidad multilingue mas alla del codigo `zls`.
- No se declaran capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Traduccion por lotes en pipelines de datos: el modelo puede cargarse con `AutoModelForSeq2SeqLM` y procesar lotes de frases con `padding=True`, integrándose en scripts de preprocesado o enriquecimiento de corpus donde se requiera una direccion de traduccion fija.
- Servicio de traduccion ligero en CPU: con 61,3 millones de parametros y 0,2 GB de pesos, es viable desplegarlo en contenedores sin GPU para volumenes moderados de peticiones.
- Prototipado de fine-tunes de traduccion: sirve como referencia reproducible de un ajuste LoRA fusionado y verificado tensor a tensor, util para equipos que quieran replicar el flujo `windy-hallmark` sobre otros pares de idiomas de la familia OPUS-MT.
- Traduccion integrada en aplicaciones de escritorio o moviles: el tamano reducido permite empaquetar el modelo en entornos con memoria limitada, siempre que la calidad se valide previamente.
- Evaluacion comparativa de modelos de traduccion: al derivar de un OPUS-MT conocido, puede usarse como punto de partida en experimentos que midan el efecto de un fine-tune ligero frente al modelo original.
- Traduccion dentro de flujos de `transformers` existentes: al ser compatible con `endpoints_compatible` y la libreria `transformers`, se integra sin cambios en infraestructuras que ya sirvan modelos seq2seq.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado ("Not yet scored") y que la verificacion de pesos es una declaracion de procedencia, no de calidad de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 61,3 millones de parametros en FP32 el modelo ocupa aproximadamente 0,25 GB de pesos, y en FP16 alrededor de 0,12 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es sobrada, y el modelo cabe tambien en GPUs de gama de entrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: `transformers` (metodo oficial documentado en la model card); el autor menciona builds en CTranslate2 INT8 fuera de este repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zls-zls | 61,3 M | no disponible | sin evaluar | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zls-zls (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT de la familia Marian | rango de decenas de millones | no disponible | no disponible | Apache 2.0 en la mayoria | Hugging Face |

La comparativa se limita al modelo base y a la familia OPUS-MT, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Una unica direccion de traduccion declarada: `zls` a `zls`.
- Modelo sin evaluar: no existe ningun benchmark de calidad de traduccion, por lo que no hay evidencia publicada de su rendimiento real.
- La calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado, segun advierte el propio autor.
- Los pesos han sido modificados respecto al original; la verificacion tensor a tensor acredita la procedencia, no la mejora de calidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de lo indicado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el autor incluye un aviso de atribucion a Helsinki-NLP/opus-mt-zls-zls.
- Para produccion, es imprescindible validar la calidad con un conjunto de evaluacion propio antes de desplegarlo, dado que no hay puntuaciones publicadas.
- Los builds alternativos (CTranslate2 INT8) no estan incluidos en el repositorio, por lo que la cuantizacion requerira conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zls-zls
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zls-zls
- Ficha del modelo en Windstorm Labs: https://windytranslate.com/models/translate-zls-zls
- Aplicacion web Windy Traveler: https://windytraveler.com
