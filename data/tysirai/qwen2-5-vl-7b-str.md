# tysirai/Qwen2.5-VL-7B-STR

## Resumen

Qwen2.5-VL-7B-STR es un modelo vision-lenguaje (VLM) de 7.000 millones de parametros ajustado por tysirai a partir de la familia Qwen2.5-VL de Alibaba para la tarea especifica de reconocimiento de texto en escena (scene text recognition, STR), es decir, extraer cadenas de texto legibles de imagenes que contienen rotulos, senalizacion o texto natural en entornos no controlados. Se publica en Hugging Face con el pipeline `image-to-text` y licencia Apache-2.0.

El modelo deriva del paper arXiv:2502.13923, correspondiente a la serie Qwen2.5-VL. Su valor practico esta en que un VLM generico de 7B se especializa en STR con un ajuste fino orientado a decodificacion de cadenas exactas, evaluado en un conjunto amplio de benchmarks clasicos de la literatura de reconocimiento de texto (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L).

El modelo lleva publicado desde diciembre de 2026 y acumula 500 descargas. Su interes ahora es doble: por un lado, ofrece precisiones de palabra de hasta el 95,3 % en IIIT5K y 93,51 % en SVT con un backbone de 7B, y por otro sirve como ejemplo de la tendencia de especializar modelos multimodales genericos mediante ajuste fino en dominios de extraccion de informacion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en transformer (derivada de Qwen2.5-VL), encoder visual + LLM decodificador |
| Parametros totales | 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF no declarada) |
| Idiomas soportados | No disponible (datasets de evaluacion en ingles, pero no se declara el conjunto de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2.5-VL, un vision-language model compuesto por un codificador visual que convierte la imagen en tokens y un transformer decodificador auto-regresivo de 7B parametros que genera la respuesta como secuencia de texto. En el caso de STR, la tarea de salida es la transcripcion literal de la cadena de texto presente en la imagen, tratada como generacion de texto condicionada a la imagen.

No se dispone de informacion detallada sobre el proceso de ajuste fino: la model card declara `training_data: undisclosed`, por lo que se desconoce el numero de tokens de entrenamiento, la composicion del dataset de ajuste, si se empleo SFT, RLHF, DPO u otras tecnicas de alineacion, ni si hubo destilacion o tecnicas de decodificacion especulativa. La libreria declarada es `tysirai` y el modelo se marca como `hosted`, con una version declarada `v2`. El aviso de tags incluye `str/recognition`, `vlm` y `image-to-text`.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de cadenas de texto en imagenes naturales, carteles, rotulos y documentos.
- Generacion de texto a partir de imagen en el sentido general del pipeline `image-to-text` heredado de Qwen2.5-VL.
- Evaluado sobre texto horizontal y curvo, texto artistico y texto multi-orientado (subconjuntos de Union14M-L).
- Capacidades multilingues: no disponibles (no se declara el conjunto de idiomas).
- Tool calling, function calling y soporte de agentes: no disponibles en la informacion proporcionada (aunque Qwen2.5-VL base los soporta, esta ficha no lo confirma para el ajuste STR).
- Modo de razonamiento (`think`): no disponible.
- Vision: si, es la modalidad de entrada principal.
- Audio: no disponible.

## Casos de uso

- Digitalizacion de carteles y rotulos en via publica: el modelo recibe una imagen de un rotulo comercial o una senal y devuelve la cadena de texto transcrita, aprovechando resultados de 95,3 % de precision de palabra en IIIT5K para casos de texto horizontal limpio.
- Extraccion de matricula o identificadores en fotografias de vehiculos: uso del ajuste STR para obtener cadenas cortas exactas a partir de recortes de imagen, adecuado por la metrica 1-NED del 97,77 % en IIIT5K.
- Lectura de texto curvo en imagenes: subconjunto `curve` de Union14M-L alcanza 85,9 % de precision de palabra, lo que hace al modelo util para texto en superficies curvas como botellas, senalizacion circular o logotipos.
- Procesamiento de documentos escaneados con texto artistico o multi-orientado: 73,44 % y 81,23 % de precision de palabra respectivamente en los subconjuntos `artistic` y `multi-oriented` de Union14M-L, util en pipelines de digitalizacion de carteleria y material promocional.
- Automatizacion de captura de texto en fotos de calle (scene text): 91,94 % en SVTP para pares de imagenes con perspectiva y 94,44 % en CUTE80 para texto curvo, escenarios habituales en aplicaciones de accesibilidad y traduccion visual.
- Extraccion de texto en documentos con zoom variable: 87,33 % de precision de palabra en el benchmark TextZoom, que agrupa imagenes de baja y alta resolucion, idoneo para pipelines que combinan OCR de documentos fotografiados a distintas distancias.
- Moderacion o indexacion de texto en imagenes de redes sociales: uso en deteccion y transcripcion de texto incrustado en imagenes para indexacion o revision de contenido, con la cautela de la precision limitada en COCO-Text-V2 (64,48 %).

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo en el model-index de la model card, sobre la fuente "TysirAI str board 2026.6, run 5854c11424b5d736" y con el campo `verified: false`.

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 95,30 | 97,77 |
| SVT | test | 93,51 | 97,92 |
| IC03 | test | 93,33 | 94,94 |
| IC13 | test | 92,97 | 95,47 |
| IC15 | test | 85,70 | 94,18 |
| SVTP | test | 91,94 | 96,40 |
| CUTE80 | test | 94,44 | 97,01 |
| SVHN | test | 43,40 | 45,47 |
| COCO-Text-V2 | valid | 64,48 | 77,48 |
| TextZoom | test | 87,33 | 91,82 |
| Union14M-L `curve` | benchmark_curve | 85,90 | 95,27 |
| Union14M-L `multi-oriented` | benchmark_multi_oriented | 81,23 | 91,69 |
| Union14M-L `artistic` | benchmark_artistic | 73,44 | 90,43 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible. Todos los datos provienen del autor del modelo y no estan verificados por un tercero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia generica para un modelo de 7B en precision bf16, se suelen requerir en torno a 14-16 GB de VRAM solo para pesos, a lo que hay que anadir el coste del encoder visual y el procesado de la imagen; no se dispone de cifras especificas para este ajuste.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Adecuacion a GPU de consumo: no determinada con datos del autor; por el tamano (7B) el modelo es en principio candidato a GPUs de consumo de gama alta, pero no se proporcionan medidas de VRAM especificas para esta variante STR.
- Opciones de despliegue: la model card declara `library_name: tysirai` y el tag `hosted`, sin mencionar vLLM, llama.cpp, Ollama ni TGI; no se aportan instrucciones de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales en la informacion proporcionada. Los modelos base Qwen2.5-VL (Alibaba) comparten arquitectura, pero no se han publicado resultados de STR en esta ficha para ellos, y los modelos clasicos de STR no se incluyen en el model-index. Por tanto, la comparativa cuantitativa figura como no disponible.

| Modelo | Parametros | Contexto | Rendimiento STR (IIIT5K word accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-STR | 7B | No disponible | 95,30 (autor, no verificado) | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B (base) | 7B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Alternativas STR clasicas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: propio de los modelos generativos; en STR puede traducirse en transcripciones plausibles pero incorrectas en imagenes con ruido o texto poco visible.
- Limitaciones de contexto o idioma: no se declara la longitud de contexto ni el conjunto de idiomas soportados; los datasets de evaluacion son en ingles, por lo que el comportamiento en otros idiomas no esta contrastado.
- Restricciones de licencia: Apache-2.0 para codigo y pesos; los datos de entrenamiento se declaran como `undisclosed`, lo que impide auditar la composicion del corpus de ajuste.
- Caveat de verificacion: todos los resultados de benchmark tienen `verified: false` y provienen del propio autor dentro de la fuente "TysirAI str board 2026.6"; conviene tratarlos como resultados no auditados.
- Rendimiento bajo en escenarios duros: precision de palabra de 43,40 % en SVHN y 64,48 % en COCO-Text-V2, muy por debajo de IIIT5K o SVT, lo que desaconseja su uso directo en dominios con numeros de casa o texto en escenas muy complejas sin un paso adicional de validacion o postprocesado.
- Tamano del repositorio declarado como 0.0 GB y libreria `tysirai` poco documentada: los detalles de empaquetado, dependencias y compatibilidad con frameworks habituales no estan disponibles.
- Al ser un modelo de investigacion con 500 descargas y 0 likes, no cuenta con evidencia de produccion ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-STR
- Paper de referencia (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Resultados del leaderboard STR (fuente de los benchmarks): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluacion: https://huggingface.co/datasets/tysirai/IIIT5K-STR , https://huggingface.co/datasets/tysirai/SVT-STR , https://huggingface.co/datasets/tysirai/IC03-STR , https://huggingface.co/datasets/tysirai/IC13-STR , https://huggingface.co/datasets/tysirai/IC15-STR , https://huggingface.co/datasets/tysirai/SVTP-STR , https://huggingface.co/datasets/tysirai/CUTE80-STR , https://huggingface.co/datasets/tysirai/SVHN-STR , https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR , https://huggingface.co/datasets/tysirai/TextZoom-STR , https://huggingface.co/datasets/tysirai/Union14M-L-STR
