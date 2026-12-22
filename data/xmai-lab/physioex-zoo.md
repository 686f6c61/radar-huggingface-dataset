# xmai-lab/physioex-zoo

## Resumen

physioex-zoo es una coleccion de pesos preentrenados para clasificacion de fases del sueno (sleep staging) a partir de polisomnografia. Lo desarrolla xmai-lab y se distribuye bajo licencia MIT en Hugging Face, con un tamano de repositorio de 2,8 GB. Cada miembro de la coleccion combina un codificador de epoca (epoch encoder) con un codificador de secuencia (sequence encoder), y consume los canales EEG, EOG y EMG del cache v2 del framework physioex.

El modelo resuelve una tarea concreta de senal fisiologica: asignar una fase de sueno a cada epoca de 30 segundos a partir de senales multicanal. Su relevancia practica reside en que ofrece una rejilla de variantes (distintas combinaciones de codificador de epoca y de secuencia) entrenadas sobre dos cohortes publicas de referencia, MASS y SHHS, con divisiones train/validation/test publicadas para permitir reproducibilidad.

La coleccion se carga mediante la libreria physioex (`load_from_pretrained`) y esta pensada exclusivamente para investigacion: el propio autor advierte de que no es un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rejilla de modelos con codificador de epoca + codificador de secuencia (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `best.pt`) |
| Idiomas soportados | no disponible (modelo sobre senal fisiologica, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), con `SHA256SUMS.json` para verificacion |

## Arquitectura y entrenamiento

Cada miembro de la rejilla combina dos componentes: un epoch encoder que procesa la senal de una epoca y un sequence encoder que modela la dependencia temporal entre epocas consecutivas. La nomenclatura de los directorios (`<epoch>-<seq>-s42`, por ejemplo `mamba-mamba`) indica que se exploran combinaciones de arquitecturas para ambos roles, incluyendo variantes tipo Mamba. El modelo lee los canales EEG, EOG y EMG del cache v2 de physioex.

El entrenamiento se organiza en tres etapas por miembro: ramas monomodelo por canal (`EEG`, `EOG`, `EMG`), una etapa de fusion `S2_F` con las ramas congeladas y una etapa final `S3_F` con fine-tuning conjunto. Hay dos familias de pesos: `mass/` (entrenada sobre MASS SS01-05, fold 0) y `shhs/` (entrenada sobre SHHS visit 1). No se dispone de datos sobre numero de tokens, composicion exacta del dataset ni uso de tecnicas de alineamiento como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de fases del sueno por epoca a partir de senales EEG, EOG y EMG.
- Procesamiento multicanal con ramas independientes por canal y etapa de fusion posterior.
- Modelado de contexto temporal mediante codificador de secuencia.
- Evaluacion agregada por cohorte: accuracy, Cohen's kappa, macro-F1, F1 por clase y matriz de confusion.
- Reproducibilidad de particiones mediante ficheros de splits con identificadores de registro de los datasets publicos.
- No dispone de generacion de texto, tool calling, capacidades multimodales ni soporte de agentes.

## Casos de uso

- Investigacion en clasificacion automatica del sueno: usar los pesos como linea base reproducible sobre MASS o SHHS para comparar nuevas arquitecturas de epoch o sequence encoder.
- Validacion de pipelines de preprocesado: al fijar la receta del cache v2 de physioex, el modelo permite aislar el efecto de cambios en el preprocesado de senal sobre las metricas finales.
- Estudio de arquitecturas de codificador de secuencia: la rejilla de variantes permite comparar sistematicamente combinaciones de epoch encoder y sequence encoder bajo el mismo protocolo de entrenamiento.
- Analisis de fusion multimodal de canales: las etapas `S2_F` y `S3_F` permiten estudiar el impacto de la fusion de ramas EEG, EOG y EMG con y sin fine-tuning conjunto.
- Evaluacion de generalizacion entre cohortes: los ficheros `eval/{indomain,eval_only,population}` permiten medir el rendimiento en dominios distintos al de entrenamiento.
- Docencia y formacion en procesado de senal biomedica: el modelo sirve como ejemplo completo de pipeline de entrenamiento, evaluacion y publicacion de pesos con verificacion de integridad (SHA256).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros JSON con metricas agregadas por cohorte (accuracy, Cohen's kappa, macro-F1, F1 por clase y matriz de confusion), pero sus valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio es de 2,8 GB, pero incluye multiples variantes y ficheros de evaluacion, por lo que no equivale al peso de un unico modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `physioex` (`load_from_pretrained`), con pesos en formato PyTorch `best.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion de fases del sueno ni datos de rendimiento de terceros.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor indica explicitamente que los modelos son solo para investigacion y no deben usarse para decisiones clinicas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo puede producir clasificaciones erroneas de fase del sueno; no se documentan tasas de error en la informacion disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo opera sobre senal fisiologica, no sobre texto.
- Restricciones de licencia: licencia MIT, pero el uso de los pesos exige citar los datasets de entrenamiento (MASS y SHHS) en cualquier publicacion, y reconocer las subvenciones de NSRR segun sus requisitos.
- Los pesos se entrenaron sobre MASS y SHHS y contienen datos de ninguno de los dos, pero cada miembro comprueba la receta del cache sobre la que fue entrenado, lo que puede limitar su uso con otras versiones del cache.
- El repositorio no incluye grabaciones, predicciones por noche ni metadatos de sujetos; solo metricas agregadas y splits.
- La fecha de creacion y actualizacion del repositorio es 2026-12-21 y no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xmai-lab/physioex-zoo
- Repositorio del modelo: https://github.com/xmai-lab/physioex-model-zoo
- Documentacion y rejilla de modelos: https://xmai-lab.github.io/physioex-model-zoo
- Framework physioex: https://github.com/guidogagl/physioex
- Referencia MASS: O'Reilly C., Gosselin N., Carrier J., Nielsen T. (2014). Montreal Archive of Sleep Studies: an open-access resource for instrument benchmarking and exploratory research. J Sleep Res 23(6):628-35.
- Referencia SHHS: Quan S.F. et al. (1997). The Sleep Heart Health Study: design, rationale, and methods. Sleep 20(12):1077-85.
- Referencia NSRR: Zhang G.Q. et al. (2018). The National Sleep Research Resource: towards a sleep data commons. JAMIA 25(10):1351-8.
