# Younicorn/opus-mt-fr-en-CT2

## Resumen

`opus-mt-fr-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-fr-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de frances a ingles y esta pensado para despliegue en produccion con CTranslate2, un motor de inferencia optimizado para CPU y GPU que reduce el consumo de memoria y aumenta el throughput frente a implementaciones estandar de Transformers.

El repositorio publica dos variantes de pesos: una en `float16` (154 MB) y otra cuantizada en `int8_float16` (80 MB). Ambas se cargan con distintos tipos de computo en tiempo de ejecucion (float16, bfloat16, int8, float32, int16, etc.), lo que permite adaptar el modelo al hardware disponible sin cambiar de artefacto. La calidad medida en WMT fr-en (chrF) es practicamente identica entre ambas variantes (60,09 frente a 59,99), lo que hace de la version int8 la opcion mas eficiente en terminos de descarga y memoria.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de cuantizacion y empaquetado para modelos Marian de traduccion, con mediciones concretas de velocidad y memoria en una GPU consumer (RTX 4070 Ti de 12 GB). El modelo esta bajo licencia Apache 2.0 y su tamano reducido lo hace apto para despliegues con recursos limitados o entornos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-fr-en` es un transformer encoder-decoder de la familia Marian, entrenado por el grupo de Helsinki sobre corpus paralelos del proyecto OPUS. La conversion a CTranslate2 no modifica la arquitectura ni los pesos en cuanto a capacidad, sino que reorganiza los tensores y aplica cuantizacion para su ejecucion eficiente en el motor CTranslate2.

El repositorio incluye dos carpetas de pesos: `float16/` (154 MB) y `int8_float16/` (80 MB, aproximadamente la mitad de descarga). La carpeta `float16/` puede cargarse con tipos de computo float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo para CPUs Intel); la carpeta `int8_float16/` admite los tipos int8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Traduccion automatica de frances a ingles (direccion unica fr -> en).
- Generacion de texto secuencial (text2text-generation) orientada a tareas de traduccion.
- Ejecucion en CPU y GPU mediante CTranslate2, con seleccion del tipo de computo en tiempo de carga.
- Cuantizacion int8 integrada para reducir huella de memoria y tamano en disco.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica francesa a ingles en pipelines de CI/CD: el modelo puede integrarse como paso de preprocesado o postprocesado mediante la API de CTranslate2, con latencia baja (decenas de miles de frases por minuto en GPU) y sin dependencias de frameworks pesados.
- Localizacion de contenido web en lotes: al ser un modelo pequeno (80-154 MB) y con cuantizacion int8, puede desplegarse en contenedores ligeros o funciones serverless para traducir catalogos, fichas de producto o articulos de blog de frances a ingles.
- Traduccion en tiempo real en aplicaciones de mensajeria o chat: el throughput medido (85-93 frases por segundo en una RTX 4070 Ti) permite traducir mensajes de usuarios con latencias de milisegundos, adecuado para integraciones interactivas.
- Procesamiento de corpus de investigacion: util para traducir grandes volumenes de texto frances (noticias, articulos academicos, foros) a ingles antes de aplicar tecnicas de analisis, indexacion o entrenamiento de modelos posteriores.
- Traduccion en entornos con recursos limitados (edge o CPU): la variante int8_float16 y la posibilidad de cargar con tipo int16 en CPUs Intel permiten ejecutar el modelo en servidores sin GPU o en dispositivos con poca memoria.
- Servicio de traduccion interno para soporte multilingue: empresas con documentacion o tickets en frances pueden desplegar el modelo en un microservicio propio (por ejemplo, con CTranslate2 server o integrado en FastAPI) para traducir al ingles antes de pasarlo a sistemas de analisis o atencion al cliente.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, evaluando traduccion WMT fr-en con metrica chrF:

| Variante | Tamano | Calidad (chrF, WMT fr-en) | Velocidad (GPU) | Memoria en proceso |
|---|---|---|---|---|
| `float16/` | 154 MB | 60,09 | 93,1 frases/s | 569 MB |
| `int8_float16/` | 80 MB | 59,99 | 85,6 frases/s | 729 MB |

No se han publicado resultados de benchmarks adicionales (BLEU, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 569 MB en proceso para la variante `float16/` y 729 MB para `int8_float16/` con carga ligera (segun mediciones del autor en RTX 4070 Ti). Un batch mayor incrementa el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 1-2 GB de VRAM libre es suficiente; el autor valida en RTX 4070 Ti (12 GB). Tambien puede ejecutarse en GPUs de gama baja o integradas si el driver CUDA esta disponible.
- Cabe en GPU consumer sin problema: si, practicamente en cualquier GPU NVIDIA moderna (GTX 10xx en adelante) e incluso en iGPU con soporte CUDA.
- Opciones de despliegue: CTranslate2 (libreria nativa), ctranslate2 server, integracion en Python con `ctranslate2.Translator`, y en CPU con tipos int8 o int16 (Intel). No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 93,1 frases/s (float16) y 85,6 frases/s (int8_float16) en GPU RTX 4070 Ti con carga ligera. No se publican cifras de latencia ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad fr-en | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-fr-en-CT2` | no disponible (Marian base) | no disponible | chrF 60,09 (float16) / 59,99 (int8) | Apache 2.0 | CTranslate2 |
| `Helsinki-NLP/opus-mt-fr-en` (modelo base) | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | PyTorch / safetensors |
| Otros modelos Marian fr-en de OPUS | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como NLLB, M2M-100 o modelos comerciales de traduccion. La comparativa directa mas relevante es con el modelo base `Helsinki-NLP/opus-mt-fr-en`, del que este repositorio es una conversion optimizada para CTranslate2.

## Limitaciones y advertencias

- El modelo solo traduce en una direccion (frances a ingles); no soporta traduccion inversa ni otros pares de idiomas.
- No se dispone de informacion sobre sesgos conocidos, pero al tratarse de un modelo entrenado sobre corpus OPUS, puede heredar sesgos presentes en los datos de entrenamiento (dominios, registros, variantes regionales del frances).
- Riesgo de alucinacion en traduccion: como todo modelo generativo, puede producir traducciones plausibles pero incorrectas en frases ambiguas, terminologia especializada o texto muy corto.
- No hay informacion sobre longitud maxima de contexto; el modelo base Marian suele tener limites de secuencia cortos (tipicamente 512 tokens), pero no se confirma en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias. Es necesario conservar el aviso de licencia y el archivo NOTICE si existe.
- Caveat para produccion: las mediciones de memoria y velocidad corresponden a una carga ligera en una GPU concreta; con batches grandes o en CPU el rendimiento puede degradarse notablemente. No se documenta comportamiento en entornos sin CUDA.
- El repositorio tiene un numero muy bajo de descargas (61) y ningun "like", lo que sugiere que no ha sido ampliamente validado por la comunidad; conviene realizar pruebas propias antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Repositorio CTranslate2 (referencia del motor de inferencia): https://github.com/OpenNMT/CTranslate2
