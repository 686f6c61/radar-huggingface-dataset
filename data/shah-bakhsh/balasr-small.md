# shah-bakhsh/BalASR-Small

## Resumen

BalASR-Small es un adaptador LoRA de reconocimiento automatico del habla (ASR) para balochi, construido sobre el modelo base openai/whisper-small. Lo desarrolla el usuario shah-bakhsh y se publica como version experimental v0.1.1 bajo licencia Apache 2.0. El modelo aborda la transcripcion de audio en balochi con salida en escritura arabe, un idioma para el que Whisper no dispone de token de lengua especifico y que queda fuera de la cobertura habitual de los sistemas ASR multilingues.

Tecnicamente se trata de un adaptador PEFT de rango 16 sobre las proyecciones q/v de Whisper-small, entrenado con 11.397 grabaciones (12,4154 horas medidas) y 2.000 actualizaciones del optimizador. El checkpoint seleccionado (step_0001200) se eligio por perdida de validacion sobre un subconjunto determinista de 64 grabaciones, sin usar las puntuaciones de test para la seleccion.

Su relevancia actual es doble: por un lado, demuestra que un adaptador ligero puede reducir sustancialmente el error de Whisper-small en un idioma de bajos recursos (CER del 48,54 % al 25,05 %); por otro, expone con transparencia sus limites (WER del 61,65 % en test, cobertura dialectal desequilibrada y ausencia de validacion nativa), lo que lo hace util como referencia de investigacion mas que como sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small con adaptador LoRA rango 16 en proyecciones q/v |
| Parametros totales | no disponible (adaptador LoRA sobre Whisper-small; el modelo base tiene ~244 M de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bal (balochi); salida evaluada en escritura arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, formato PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA de rango 16) aplicado sobre las proyecciones de query y value de Whisper-small, un transformer encoder-decoder especializado en ASR. No se reentrena el modelo base: se congela y se anaden las matrices de bajo rango, lo que reduce el coste de entrenamiento y el tamano del artefacto publicado (el repositorio ocupa 0,0 GB segun Hugging Face, ya que los pesos base se descargan por separado). Whisper no dispone de token de lengua balochi, por lo que el entrenamiento emplea condicionamiento del decodificador en urdu como aproximacion.

Los datos provienen del archivo de voz de Balochi Academy NLP / Thaheer Production, con metadatos del proveedor que declaran CC BY 4.0. Tras la preparacion se retuvieron 13.459 grabaciones decodificables y deduplicadas (15,2804 horas), de las que 11.397 se destinaron a entrenamiento, 1.349 a validacion y 479 a test. El entrenamiento consistio en 2.000 actualizaciones del optimizador con parada temprana predefinida por validacion. El entrenamiento es mayoritariamente del sur, la validacion es una etiqueta agregada del este y el test es predominantemente sur/oeste con solo cuatro ejemplos del este, lo que limita las afirmaciones sobre el conjunto de dialectos. No se documenta RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en balochi con salida en escritura arabe (unica salida evaluada).
- Reconocimiento automatico del habla sobre clips de hasta 30 segundos y 25 MiB, decodificados a 16 kHz mono.
- Capacidad de comparacion en investigacion: mejora medible frente al Whisper-small sin adaptar en el conjunto de test congelado.
- Generacion de transcripciones preliminares para correccion humana.
- No soporta traduccion, conversacion, deteccion de lengua verificada, diarizacion ni transcripcion validada en escritura latina.
- No se documenta soporte de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Investigacion comparativa de ASR en lenguas de bajos recursos: sirve como referencia reproducible (tag v0.1.1 y commit exacto) para medir el efecto de adaptadores LoRA sobre Whisper-small en balochi.
- Generacion de borradores de transcripcion con revision humana: util para digitalizar grabaciones del archivo de Balochi Academy con un CER del 25,05 %, aceptable como punto de partida para un corrector humano.
- Documentacion linguistica y preservacion: transcripcion asistida de corpus orales en balochi para su posterior anotacion, dado que el modelo produce escritura arabe directamente.
- Prototipado de pipelines ASR en entornos con pocos recursos: el adaptador es ligero y se puede cargar sobre Whisper-small en CPU con PEFT, lo que permite experimentar sin GPU dedicada.
- Evaluacion de dialectos: el desglose por dialecto y escritura incluido en evaluation.json permite estudiar el rendimiento diferencial entre variedades del balochi.
- Base para futuros adaptadores: el esquema de entrenamiento (LoRA q/v, condicionamiento en urdu, parada temprana) es reutilizable para otras lenguas sin token en Whisper.

## Benchmarks y rendimiento

Resultados medidos sobre las 479 grabaciones de test congeladas (menor error es mejor):

| Modelo | CER | WER |
|---|---:|---:|
| BalASR-Small | 25,05 % | 61,65 % |
| Whisper-small sin adaptar | 48,54 % | 95,83 % |

La puntuacion estricta preserva letras, puntuacion, mayusculas y marcas de union; el CER incluye espacios. Se mantienen dos predicciones truncadas en la evaluacion. El desglose completo de ediciones, dialectos, escritura y tiempos esta en evaluation.json.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre Whisper-small (~244 M de parametros), la inferencia cabe holgadamente en GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con suficiente memoria para Whisper-small es suficiente en la practica.
- Cabe en GPU de consumo: si, al ser un adaptador sobre un modelo de ~244 M de parametros; el autor valido la inferencia en CPU.
- Opciones de despliegue: carga mediante PEFT + Transformers; el repositorio incluye inference.py y requirements.txt para ejecucion standalone. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que la inferencia en CPU puede ser lenta y que la latencia y la memoria dependen de la maquina. La prueba se realizo con Torch 2.14.1+cu126, Transformers 5.20.2, PEFT 0.21.2 y cuatro hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER en balochi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BalASR-Small | LoRA sobre Whisper-small (~244 M base) | audio de 30 s | 25,05 % CER / 61,65 % WER | Apache 2.0 | Hugging Face |
| Whisper-small (sin adaptar) | ~244 M | audio de 30 s | 48,54 % CER / 95,83 % WER | MIT (modelo base) | Hugging Face / OpenAI |
| Otros ASR para balochi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos ASR especificos para balochi con los que comparar de forma directa.

## Limitaciones y advertencias

- El propio autor califica el modelo como experimental y advierte de errores sustanciales de transcripcion: revisar siempre las transcripciones generadas.
- WER del 61,65 % en test: no apto para produccion sin correccion humana.
- Solo se ha evaluado la salida en escritura arabe; la transcripcion en escritura latina no esta validada.
- Cobertura dialectal desequilibrada: entrenamiento mayoritariamente del sur, validacion del este y test predominantemente sur/oeste con solo cuatro ejemplos del este; las conclusiones sobre el conjunto de dialectos son limitadas.
- Condicionamiento del decodificador en urdu por ausencia de token balochi en Whisper, lo que puede introducir sesgos.
- No ofrece traduccion, conversacion, deteccion de lengua verificada ni diarizacion.
- No existe certificacion de benchmark revisada por hablantes nativos.
- Las protecciones de grupo de hablantes y de transcripcion/audio no establecen una separacion verificada de personas naturales; el propietario certifico el consentimiento para entrenamiento y publicacion, pero los documentos firmados e identidades no se inspeccionaron de forma independiente.
- Licencia Apache 2.0, que permite uso comercial, pero las limitaciones tecnicas desaconsejan su uso en produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shah-bakhsh/BalASR-Small
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos del autor.
