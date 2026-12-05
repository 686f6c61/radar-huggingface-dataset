# sazid63/gemma-4-e4b-archspec-vision-lora

## Resumen

Gemma-4-E4B ArchSpec Vision LoRA es un adaptador LoRA experimental publicado por el usuario sazid63 sobre el modelo base multimodal `google/gemma-4-e4b-it`. Su objetivo declarado es convertir planos de vivienda (imagenes o briefs en texto) en especificaciones JSON de apartamentos en 3D bajo un esquema propio denominado archspec-1. El adaptador ataca las tres rutas de modalidad del modelo base: el modelo de lenguaje, el proyector multimodal y la torre de vision de estilo SigLIP, con 372 modulos objetivo y 78,9 millones de parametros entrenables.

La relevancia de este repositorio es fundamentalmente documental y de infraestructura, no de rendimiento. El propio autor advierte de forma explicita que los pesos provienen de un smoke test de 8 pasos y 3,3 minutos de entrenamiento, y que no deben usarse para inferencia: la evaluacion posterior dio un 0% de archspec-1 validos en todas las muestras, tanto de texto como de imagen. El repositorio existe para preservar la estructura del adaptador multimodal y su configuracion de cara a un entrenamiento completo futuro.

Se trata, por tanto, de un artefacto de trabajo en curso (wip) con licencia Gemma, orientado exclusivamente al ingles y sin descargas ni valoraciones en el momento de redactar esta ficha. Cualquier evaluacion de sus capacidades reales queda pendiente de la ejecucion completa que el autor describe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma-4 (modelo de lenguaje + proyector + torre de vision SigLIP) |
| Parametros totales | 78,9 M entrenables en el adaptador (parametros del modelo base: no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens en entrenamiento; contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base soporta las cuantizaciones habituales de Gemma, no confirmadas aqui) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; incluye processor_config.json, tokenizer.json, tokenizer_config.json y chat_template.jinja |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=32, alpha=64, dropout=0,05, bias=none y tarea CAUSAL_LM, aplicado sobre tres rutas del modelo base: 258 modulos lineales de atencion y MLP del modelo de lenguaje, 1 lineal del proyector multimodal y 113 modulos lineales de atencion y MLP de la torre de vision. En total, 372 modulos y 78,9 M de parametros entrenables. El modelo base, `google/gemma-4-e4b-it`, incorpora torre de vision y proyector verificados por el autor.

El entrenamiento efectivamente realizado es un smoke test de 8 pasos (3,3 minutos) que solo demuestra que el cableado de datos y configuracion funciona de extremo a extremo; la perdida no se registro (loss_start y loss_end nulos). La configuracion planificada para la ejecucion completa contempla pares de imagen de plano a JSON archspec-1 (45% del dataset, con fotos reales de CubiCasa5K y renders sinteticos en estilos blueprint, CAD y mono, letterboxed a 384x384), pares de brief en lenguaje natural a archspec-1 y pares de reparacion de JSON invalido a valido. Las fuentes de datos son Swiss Dwellings, Planify/RPlan, CubiCasa5K y ResPlan, con particion por apartamento para evitar filtraciones. Se planifica AdamW con weight decay 0,01, learning rate 1,5e-4, batch efectivo 12, 2 epocas, imagenes de 384 px y secuencia de 1664 tokens.

## Capacidades

- El adaptador no tiene capacidades funcionales demostradas: la evaluacion del smoke run dio 0% de archspec-1 validos y 0% de salidas parseables en las 8 muestras.
- El modelo base sin adaptar tampoco resuelve la tarea: la linea base dio un 50% de salidas parseables y un 0% de archspec-1 validos (n=2).
- Objetivo declarado: conversion de imagen de plano de vivienda a especificacion JSON archspec-1 de apartamento en 3D.
- Objetivo declarado: conversion de brief en lenguaje natural a especificacion archspec-1.
- Objetivo declarado: reparacion de JSON archspec-1 invalido a una especificacion valida.
- Capacidades del modelo base (vision, texto, tool calling, agentes, multilingue): no disponibles en la informacion proporcionada para esta variante.
- No se documenta soporte de function calling, agentes, modo thinking ni audio en el adaptador.

## Casos de uso

- Prototipado de pipelines image-to-CAD: el repositorio sirve para validar el cableado de datos, el procesador de imagen y la configuracion PEFT antes de lanzar un entrenamiento completo, no para generar especificaciones reales.
- Investigacion sobre adaptadores multimodales con LoRA: permite estudiar como se distribuyen los modulos objetivo entre modelo de lenguaje, proyector y torre de vision en un Gemma-4 multimodal.
- Reproduccion de experimentos: el autor documenta la configuracion planificada (learning rate, epocas, mezcla de datos, tamano de imagen) de forma que un tercero puede replicar el setup en su propio kernel.
- Base para fine-tuning de esquemas JSON estructurados: el par de reparacion de JSON invalido a valido es un patron reutilizable en tareas de validacion de salidas estructuradas.
- Referencia para ingenieria de datos de planos: la mezcla de Swiss Dwellings, Planify/RPlan, CubiCasa5K y ResPlan con particion por apartamento es un ejemplo concreto de construccion de dataset sin filtracion.
- Evaluacion de limites de memoria en inferencia multimodal: el OOM documentado en una T4 de 14,6 GB con contexto de 16k tokens e imagen aporta datos utiles para dimensionar despliegues.
- Ninguno de estos casos debe apoyarse en los pesos actuales para producir resultados; el valor es metodologico y de infraestructura.

## Benchmarks y rendimiento

| Evaluacion | Muestras | Salidas parseables | archspec-1 validos |
|---|---|---|---|
| Modelo base (linea base) | 2 | 50% | 0% |
| Adaptador smoke run (8 pasos) | 8 | 0% | 0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La evaluacion de generacion sufrio OOM de CUDA en 7 de las muestras sobre una T4 de 14,6 GB.

## Requisitos de hardware

- El adaptador pesa 0,3 GB en el repositorio; el modelo base debe cargarse aparte y su huella de VRAM no esta documentada en la informacion disponible.
- El entrenamiento del smoke run se ejecuto en una GPU T4 de 14,6 GB, que sufrio OOM en la fase de evaluacion con imagen y contexto de 16k tokens.
- El autor propone como mitigaciones reducir el batch de evaluacion, limitar las muestras de imagen concurrentes, acortar max_len en evaluacion o usar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- GPU recomendadas: no disponible. Por el OOM observado en T4, se requiere previsiblemente mas de 14,6 GB para inferencia multimodal con contexto largo, pero no hay datos confirmados.
- Encaje en GPU de consumo: no confirmado; una T4 de 14,6 GB no basto en la configuracion de evaluacion descrita.
- Opciones de despliegue: no disponible. Al ser un adaptador PEFT sobre safetensors, requeriria cargarse con la libreria peft junto al modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Estado |
|---|---|---|---|---|---|
| sazid63/gemma-4-e4b-archspec-vision-lora | 78,9 M entrenables (adaptador) | 1664 tokens en entrenamiento | 0% archspec-1 validos (smoke run) | gemma | Experimental, no usable |
| sazid63/gemma-4-e4b-archspec-lora | no disponible | no disponible | 5/5 generaciones texto a archspec-1 validas (950 pasos QLoRA) | gemma | Entrenado, solo texto |
| google/gemma-4-e4b-it | no disponible | no disponible | 0% archspec-1 validos en linea base | gemma | Modelo base multimodal |

El hermano entrenado solo en texto, `sazid63/gemma-4-e4b-archspec-lora`, es la alternativa directa para la tarea archspec-1 cuando la entrada es texto. No se dispone de datos de otros adaptadores comparables de image-to-CAD en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos actuales no deben usarse para inferencia: proceden de un smoke test de 8 pasos y producen un 0% de salidas validas.
- La perdida de entrenamiento no se registro, por lo que no hay evidencia cuantitativa de aprendizaje.
- El modelo base por si solo no resuelve la tarea (0% de archspec-1 validos en la linea base).
- La evaluacion sufrio OOM de CUDA en 7 de 8 muestras, lo que limita la fiabilidad de cualquier metrica obtenida.
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que conviene revisar antes de cualquier despliegue.
- Riesgo de alucinacion en la generacion de JSON estructurado: el modelo base ya falla al producir el esquema, y el adaptador no lo corrige.
- El esquema archspec-1 es propio del autor y no se documenta su especificacion formal en la informacion disponible.
- No hay datos de sesgos, robustez ni comportamiento fuera de distribucion.
- El repositorio esta marcado como experimental y wip por el propio autor; no debe tratarse como un artefacto estable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sazid63/gemma-4-e4b-archspec-vision-lora
- Hermano entrenado solo en texto: https://huggingface.co/sazid63/gemma-4-e4b-archspec-lora
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card; no se proporciona URL directa)
- Kernel de Kaggle del smoke run: `cad-gemma4-archspec-vision-lora` (referenciado por nombre, sin URL en la informacion disponible)
- Papers, blogs y demos adicionales: no disponibles
