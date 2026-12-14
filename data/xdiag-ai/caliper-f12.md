# xdiag-ai/caliper-f12

## Resumen

Caliper F12 es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por xdiag-ai dentro del proyecto nanotest (Xdiag). Su proposito es leer pantallas de ecografia obstetrica y extraer de forma automatica las medidas de biometria fetal (DBP, DOF, CA, femur), los valores de Doppler (umbilical, ACM, uterinas, ducto venoso), la frecuencia cardiaca fetal y el liquido amniotico, devolviendo los resultados en texto corto con unidades en mm, cm/s o bpm.

El adaptador es un ajuste fino de bajo rango (LoRA rank 32) entrenado sobre imagenes de pantallas de ecografia del acervo legado de Xdiag, con los valores de referencia extraidos del informe medico correspondiente. Una innovacion destacable es el mecanismo anti-atajo: durante el entrenamiento de la tarea de medicion, la caja con el numero que muestra el ecografo se cubre, de modo que el modelo debe aprender a medir a partir de las cruces de calibracion y la regla visibles en pantalla, no a leer el numero ya calculado.

Esta version F12 es una version anterior a la que el equipo usa en produccion (F12b). Segun la model card, F12 mejora la lectura de Doppler, frecuencia cardiaca y liquido casi sin error, pero empeora la medicion de la circunferencia abdominal (CA) respecto a la epoca 2. Se publica como adaptador unico, sin pesos del modelo base, y no incluye ninguna imagen ni dato de paciente. Es un modelo de investigacion, no una herramienta clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (solo se publica el adaptador LoRA; el modelo base es Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | portugues (pt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base Qwen/Qwen3.5-4B |
| Rank LoRA | 32 |
| Tasa de aprendizaje | 5e-5 |
| Tamano del repositorio | 0,3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer multimodal (etiquetado como vision en el modelo) con licencia Apache 2.0. El ajuste es un LoRA de rank 32 con tasa de aprendizaje 5e-5, una sola pasada sobre los datos y continuacion de la epoca 2 del proyecto. El entrenamiento se realizo en 11,2 horas sobre una RTX 3080 Ti limitada a 180 W.

Los datos de entrenamiento de esta version F12 consisten en 6.226 pantallas de ecografia obstetrica expandidas a 14.247 ejemplos: 10.247 ejemplos de Doppler, frecuencia cardiaca y liquido amniotico, y 4.000 de biometria para evitar el olvido catastrofico de la tarea previa. Los valores de referencia se extrajeron de los informes medicos asociados. El conjunto se dividio por paciente, con un 10 por ciento reservado para test mediante sorteo fijo. La innovacion tecnica principal es el enmascaramiento de la caja de resultado numerico durante el entrenamiento de medicion, forzando al modelo a medir a partir de las cruces de calibracion, la regla y la etiqueta corta visibles en la pantalla. No se menciona uso de RLHF ni DPO.

## Capacidades

- Lectura de pantallas de ecografia obstetrica como entrada (imagen) junto con una pregunta de tarea.
- Extraccion de biometria fetal: DBP (diametro biparietal), DOF (diametro occipitofrontal), CA (circunferencia abdominal) y femur.
- Lectura de Doppler: arteria umbilical, arteria cerebral media (ACM), arterias uterinas y ducto venoso.
- Lectura de frecuencia cardiaca fetal (FC) en bpm.
- Estimacion de liquido amniotico (ILA).
- Medicion de estructuras a partir de las cruces y la regla cuando el numero del ecografo esta cubierto.
- Salida en texto corto con unidades explicitas (mm, cm/s, bpm) por estructura.
- Capacidad multilingue limitada al portugues.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en agente.

## Casos de uso

- Triaje y preinforme en ecografia obstetrica: el modelo lee la pantalla del ecografo y genera un borrador estructurado con las medidas de biometria y Doppler, que el medico revisa antes de firmar el informe. Adecuado por su capacidad de extraer multiples estructuras en una sola pasada.
- Digitalizacion de acervos historicos: conversion de pantallas de ecografias del acervo legado en registros de medidas estructuradas, aprovechando que el modelo fue entrenado precisamente sobre ese tipo de imagenes.
- Control de calidad de mediciones: comparacion de las medidas leidas por el modelo con las del informe para detectar discrepancias o errores de transcripcion en grandes volumenes de estudios.
- Formacion y docencia: uso del modelo para senalar que estructuras y medidas aparecen en una pantalla concreta, como apoyo a residentes en la identificacion de planos y calibraciones.
- Investigacion retrospectiva: extraccion masiva de biometria y Doppler de estudios archivados para construir cohortes de investigacion, con la salvedad de que los errores de medicion deben caracterizarse por estructura.
- Asistencia en entornos con alta carga: generacion de preinformes para reducir el tiempo de transcripcion manual, siempre con validacion medica obligatoria y sin sustituir el examen.

## Benchmarks y rendimiento

Resultados reportados en la model card para esta version F12 y versiones anteriores del proyecto:

| Version | Fecha | Lectura | Medicion (error medio) | IG en test de 414 |
|---|---|---|---|---|
| Epoca 1 | 2026-12-07 | 100% hasta 2 mm | DBP 2,24 mm; CA 8,02 mm; femur 2,21 mm | no disponible |
| Epoca 2 | 2026-12-08 | no disponible | CA 5,72 mm; DOF 2,35 mm | 84% |
| F12 | 2026-12-09 | Doppler, FC y liquido casi sin error | CA empeorada (6,97 mm) | no disponible |

La model card indica que la version F12b, no publicada en este repositorio, obtiene DBP 1,67 mm, DOF 2,04 mm, femur 1,44 mm y CA 6,21 mm, con un 94% de acierto de edad gestacional (IG) en el test de 414 estudios, a un punto del techo del 95%. Tambien senala que el ILA tiene un error medio de 0,76 cm. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8-9 GB en FP16 y en torno a 3-4 GB en cuantizacion de 4 bits, aunque estas cifras no se confirman en la informacion disponible.
- GPU de entrenamiento documentada: RTX 3080 Ti a 180 W, 11,2 horas para una pasada sobre 14.247 ejemplos.
- GPU recomendadas para inferencia: RTX 3090, RTX 4090, A100 o H100 para mayor throughput; el modelo base de 4B cabe en GPU de consumo con cuantizacion.
- Despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con la libreria peft (Transformers) o fusionar el adaptador. Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores medicos sobre modelos de 4B para lectura de ecografia obstetrica). Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Caliper F12 | LoRA sobre Qwen3.5-4B | no disponible | apache-2.0 | Hugging Face (adaptador) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La medicion de la circunferencia abdominal (CA) empeora respecto a la epoca 2, con un error medio de 6,97 mm.
- El liquido amniotico (ILA) no alcanza precision de informe clinico, con 0,76 cm de error medio.
- Falta la validacion de la lectura del medico caso a caso; el modelo no ha sido evaluado contra interpretacion clinica individual.
- Es un modelo de investigacion: no sustituye el examen ni el informe del medico.
- Solo soporta portugues; no se documenta rendimiento en otros idiomas.
- No se publican datos de sesgo, calibracion ni robustez ante pantallas de baja calidad o aparatos no representados en el acervo de entrenamiento.
- Riesgo de alucinacion en la lectura de valores numericos y en la estimacion de medidas a partir de cruces cuando la imagen es ambigua.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado; el adaptador no incluye imagenes ni datos de pacientes.
- Es una version anterior a F12b; para uso real el equipo recomienda la version en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdiag-ai/caliper-f12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto nanotest (Xdiag): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
