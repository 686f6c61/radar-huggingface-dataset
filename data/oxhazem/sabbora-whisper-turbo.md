# OxHazem/sabbora-whisper-turbo

## Resumen

sabbora-whisper-turbo es un adaptador LoRA para el modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, desarrollado por el usuario OxHazem dentro del proyecto Sabbora. Su proposito es transcribir habla con alternancia de codigo (code-switching) entre arabe egipcio y palabras en ingles, un fenomeno muy comun en conversaciones reales en Egipto donde los terminos tecnicos o de negocios se pronuncian en ingles dentro de una frase en arabe. El adaptador se entrena para escribir esas palabras inglesas en alfabeto latino, evitando la transliteracion al arabe.

El repositorio contiene unicamente el adaptador (27,9 millones de parametros entrenados, 111 MB), no los pesos completos del modelo base. Al cargar, el adaptador se fusiona sobre `openai/whisper-large-v3-turbo` mediante `merge_and_unload()`. La relevancia actual radica en que el modelo base sin ajuste obtiene un WER del 55,2% en el conjunto de test de ArzEn, mientras que este adaptador lo reduce al 18,8% y eleva la recuperacion de palabras inglesas del 19,0% al 89,7%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) con adaptador LoRA |
| Parametros totales | No disponible (adaptador: 27,9 M parametros entrenados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper large-v3-turbo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (egipcio) e ingles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 111 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, alpha=64, dropout 0.05) aplicado sobre las proyecciones q/k/v/out_proj y las capas fc1 y fc2 del modelo base `openai/whisper-large-v3-turbo`. El entrenamiento se realizo con tasa de aprendizaje 2e-4, 32 clips por paso, SpecAugment y 850 pasos sobre una GPU Kaggle T4. El mejor checkpoint se selecciono por WER en 300 clips de desarrollo de ArzEn, alcanzando un 17,9% en el paso 700.

Los datos de entrenamiento consisten en el conjunto de entrenamiento ArzEn mas los clips del Hub de `MohamedRashad/arabic-english-code-switching` que no pertenecen a ArzEn, totalizando 10.197 clips y 12,3 horas de audio, los mismos datos usados en `OxHazem/sabbora-whisper-small`. La mitad de los ejemplos de entrenamiento incluian un prompt con terminos en ingles (los propios de la frase mas distractores), de modo que el modelo puede aprovechar terminos de diapositivas pasados como `prompt_ids` para mejorar la transcripcion. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) para arabe egipcio con alternancia de codigo a ingles.
- Transcripcion de palabras inglesas en alfabeto latino dentro de frases en arabe.
- Uso de prompts con terminos en ingles (`prompt_ids`) para sesgar la decodificacion hacia vocabulario especifico (por ejemplo, terminos de una presentacion).
- Decodificacion con `language="ar"` y `task="transcribe"`.
- No se documentan capacidades de traduccion, vision, audio adicional, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y clases en Egipto: el modelo maneja frases donde se mezclan terminos tecnicos en ingles con arabe egipcio, escribiendo los terminos ingleses en latin, lo que facilita su lectura y busqueda posterior.
- Subtitulado de contenido audiovisual egipcio: series, podcasts o videos de YouTube con habla coloquial y prestamos del ingles, donde los modelos genericos fallan al transliterar o alucinar palabras.
- Actas de presentaciones tecnicas: pasando como `prompt_ids` la lista de terminos de las diapositivas, el modelo mejora la transcripcion de vocabulario especializado en ingles.
- Atencion al cliente en centros de llamadas: transcripcion de conversaciones telefonicas donde el cliente alterna arabe egipcio e ingles para nombres de productos o marcas.
- Generacion de datos etiquetados para entrenar otros modelos ASR: el adaptador sirve para producir transcripciones de referencia en corpus de code-switching.
- Investigacion en code-switching arabe-ingles: reproduccion de los resultados del paper o comparacion con otros adaptadores del mismo proyecto (por ejemplo, `sabbora-whisper-small`).

## Benchmarks y rendimiento

Resultados reportados por el autor con beam 5 y sin prompt:

| Modelo | WER dev ArzEn | WER test ArzEn | Recall ingles en test |
|---|---|---|---|
| whisper-large-v3-turbo (sin ajuste) | 46,7% | 55,2% | 19,0% |
| sabbora-whisper-small | 23,9% | 25,5% | 85,2% |
| whisper-medium, full fine-tune (no publicado) | 17,4% | 18,9% | 90,5% |
| sabbora-whisper-turbo (este adaptador) | 16,5% | 18,8% | 89,7% |

El conjunto de desarrollo tiene 783 clips; el de test se evaluo una sola vez. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al requerir el modelo base `whisper-large-v3-turbo` (aproximadamente 809 M parametros) mas el adaptador de 111 MB, se estima en torno a 2-3 GB en precision fp16, aunque el autor no lo indica.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4; para inferencia basta una GPU consumer como RTX 3060 o superior.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` (carga y fusion del adaptador segun el ejemplo de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test ArzEn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabbora-whisper-turbo | Adaptador 27,9 M sobre base no disponible | No disponible | 18,8% | No disponible | Hugging Face (`OxHazem/sabbora-whisper-turbo`) |
| sabbora-whisper-small | No disponible | No disponible | 25,5% | No disponible | Hugging Face (`OxHazem/sabbora-whisper-small`) |
| whisper-large-v3-turbo (sin ajuste) | No disponible | No disponible | 55,2% | No disponible | Hugging Face (`openai/whisper-large-v3-turbo`) |
| whisper-medium, full fine-tune | No disponible | No disponible | 18,9% | No publicado | No publicado |

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; es obligatorio descargar y fusionar el modelo base `openai/whisper-large-v3-turbo` para usarlo.
- La licencia no esta indicada en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- El modelo esta especializado en arabe egipcio con code-switching a ingles; su rendimiento fuera de ese dominio o en otros dialectos arabes no esta documentado.
- El WER del 18,8% en test implica un riesgo no despreciable de errores en transcripciones de produccion, especialmente en audio ruidoso o con acentos no vistos.
- El conjunto de evaluacion (ArzEn) puede no representar todos los escenarios reales de code-switching; el autor indica que el test se evaluo una sola vez.
- No se documentan sesgos especificos, pero al entrenarse con datos de audio egipcios puede heredar sesgos de ese corpus.
- No hay informacion sobre cuantizacion, latencia ni despliegue en servidores de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OxHazem/sabbora-whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Adaptador relacionado: https://huggingface.co/OxHazem/sabbora-whisper-small
- Dataset de code-switching: https://huggingface.co/datasets/MohamedRashad/arabic-english-code-switching
- Documentacion del proyecto Sabbora (`docs/model.md`): no se proporciona URL en la informacion disponible.
