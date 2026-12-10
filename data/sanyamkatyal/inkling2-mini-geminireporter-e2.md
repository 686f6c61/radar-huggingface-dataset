# sanyamkatyal/inkling2-mini-geminireporter-e2

## Resumen

Inkling-2-Mini: Preference-Controlled Radiology Report Generation es un adaptador LoRA publicado por el usuario sanyamkatyal sobre el modelo base thinkingmachines/Inkling-2-Mini, entrenado para la generacion de informes radiologicos con control de preferencias de estilo por usuario. El adaptador se ha post-entrenado con 14.996 dictados radiologicos sinteticos multimodales, deidentificados y emparejados con directivas de preferencia (`USER PROFILE`) del sistema FlowRad (geminireporter). Se enmarca en la competicion Halo, en la categoria `ft-inkling` (fine-tuning de Inkling).

El objetivo del adaptador es que el modelo base respete la estructura y el estilo configurados por cada usuario (secciones `EXAM`/`FINDINGS`/`IMPRESSION`, impresion numerada o en prosa, layout de hallazgos por subcabeceras o por lineas de organo) sin sacrificar la fidelidad clinica en lateralidad y medidas numericas. El entrenamiento consistio en un LoRA de rango 32 y alpha 64 durante 2 epocas sobre una GPU NVIDIA H200, usando Modal y White Circle Halo.

Es relevante ahora por dos motivos: primero, porque demuestra que un adaptador de bajo rango puede llevar a un modelo generalista a una adherencia de estilo casi perfecta (1.0000 en estructura e impresion) manteniendo la preservacion de lateralidad; segundo, porque publica la receta, el dataset y una evaluacion multi-semilla (3 semillas, 30 casos retenidos), lo que facilita la reproducibilidad en un dominio, el radiologico, donde la trazabilidad del post-entrenamiento es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (solo se publica el adaptador; el repo pesa 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible (dominio clinico en ingles segun los ejemplos del dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA / alpha | r=32, alpha=64 |
| Epocas de entrenamiento | 2 |
| Hardware de entrenamiento | 1x NVIDIA H200 (Modal + White Circle Halo) |
| Dataset de entrenamiento | sanyamkatyal/geminireporter-smart-generate-15k (15.246 informes; 14.996 usados) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer decoder-only del que no se detallan en la informacion disponible ni el numero de parametros ni la longitud de contexto. El post-entrenamiento se realizo durante 2 epocas sobre 14.996 dictados radiologicos sinteticos, deidentificados y multimodales, emparejados con directivas de preferencia por usuario (`USER PROFILE`) generadas por el sistema FlowRad (geminireporter). El dataset asociado contiene 15.246 informes.

La innovacion tecnica del trabajo no esta en la arquitectura sino en el objetivo de entrenamiento: el adaptador aprende a condicionar el formato del informe (estructura de secciones, estilo de impresion, layout de hallazgos) a una directiva de preferencia explicita, ademas de preservar restricciones clinicas duras como la lateralidad (derecha/izquierda) y las medidas numericas. La evaluacion se hizo con 3 semillas (42, 43, 44) sobre 30 casos retenidos, lo que permite medir la varianza del post-entrenamiento. No se especifica en la informacion disponible si hubo RLHF, DPO u otra fase de alineamiento adicional; el autor lo describe como SFT (supervised fine-tuning).

## Capacidades

- Generacion de informes radiologicos estructurados con secciones `EXAM`, `FINDINGS` e `IMPRESSION`.
- Control de estilo de impresion: numerada, con vinetas o en prosa, segun la directiva del usuario.
- Control de layout de hallazgos: por subcabeceras, hibrido o por lineas de organo.
- Cumplimiento de verbos declarativos (evita verbos prohibidos en el estilo configurado).
- Preservacion de lateralidad (derecha/izquierda) en los hallazgos.
- Preservacion de numeros y medidas (valores, unidades, dimensiones).
- Procesamiento de dictados multimodales (multi-modality radiology dictations) segun la model card.
- Capacidad de seguir directivas de perfil de usuario (`USER PROFILE`) en la generacion.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision nativa ni modo de razonamiento explicito; estas capacidades dependerian del modelo base, del que no se aportan detalles.

## Casos de uso

- Generacion de borradores de informes radiologicos por modalidad: el adaptador convierte un dictado en un informe estructurado con secciones `EXAM`/`FINDINGS`/`IMPRESSION`, listo para revision y firma por un radiologo. Es adecuado porque el adaptador alcanza 1.0000 en adherencia estructural en la evaluacion multi-semilla.
- Estandarizacion de estilo por servicio o por usuario: en un hospital con varios radiologos que prefieren formatos distintos (impresion numerada frente a prosa, hallazgos por subcabeceras frente a lineas de organo), el adaptador aplica la directiva `USER PROFILE` de cada profesional sin reentrenar el modelo.
- Pre-rellenado de plantillas en sistemas RIS/PACS: el modelo genera el contenido respetando el layout configurado, lo que reduce el trabajo de reformateo manual antes de la firma.
- Control de calidad de lateralidad y medidas: dado que el adaptador mantiene 1.0000 en preservacion de lateralidad y 0.8984 en preservacion de numeros, puede usarse como generador de primera pasada con verificacion posterior de valores criticos.
- Investigacion en post-entrenamiento medico: la receta (LoRA r=32, alpha=64, 2 epocas, dataset publicado) sirve como linea base reproducible para experimentos de control de estilo en dominios clinicos.
- Generacion de datos sinteticos de entrenamiento: el dataset de 15.246 informes y el adaptador permiten crear variantes estilisticas de informes para aumentar corpus de investigacion sin PHI real.
- Evaluacion comparativa de adherencia a preferencias: util para medir, con las mismas 3 semillas y 30 casos retenidos, como distintos adaptadores o modelos base responden a directivas de formato.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (media de 3 semillas: 42, 43, 44; 30 casos retenidos):

| Metrica | Base Inkling-2-Mini | Epoca 1 SFT | Epoca 2 SFT (este checkpoint) |
|---|---:|---:|---:|
| Puntuacion global (media 3 semillas) | 0.9191 | 0.9400 | 0.9600 |
| Estructura (`EXAM`/`FINDINGS`/`IMPRESSION`) | 0.9407 | 0.9849 | 1.0000 |
| Estilo de impresion (numerada/vinetas/prosa) | 0.8778 | 0.9548 | 1.0000 |
| Layout de hallazgos (subcabeceras/hibrido/lineas de organo) | 0.6667 | 0.7977 | 0.8000 |
| Cumplimiento de verbos prohibidos (declarativo) | 0.9695 | 1.0000 | 0.9972 |
| Preservacion de lateralidad | 0.9593 | 1.0000 | 1.0000 |
| Preservacion de numeros y medidas | 0.8743 | 0.8680 | 0.8984 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas del dominio y del objetivo de control de preferencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos parametros no se detallan; el adaptador en si ocupa 0,2 GB en safetensors.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA H200. Para inferencia no se especifican GPU; al ser un adaptador PEFT, la VRAM vendra determinada por el modelo base y la cuantizacion elegida.
- Cabe en GPU de consumo: no disponible, al no conocerse el tamano del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la libreria `peft` sobre el modelo base; no se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El adaptador es especifico del modelo base thinkingmachines/Inkling-2-Mini y del dataset geminireporter-smart-generate-15k, y no se aportan resultados frente a otros adaptadores o modelos de generacion de informes radiologicos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-geminireporter-e2 | no disponible (adaptador LoRA) | no disponible | 0.9600 global (evaluacion propia, 3 semillas) | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No esta aprobado como dispositivo medico independiente; todos los informes clinicos requieren revision y firma por un radiologo cualificado, segun indica el propio autor.
- Entrenado exclusivamente con dictados sinteticos deidentificados; no se ha validado con datos reales de pacientes ni con PHI.
- El layout de hallazgos es la metrica mas debil (0.8000 en la epoca 2), por debajo de la estructura (1.0000) y la impresion (1.0000); puede requerir revision en ese aspecto.
- La preservacion de numeros y medidas es la segunda metrica mas baja (0.8984) y de hecho empeoro en la epoca 1 (0.8680) respecto al modelo base (0.8743); conviene verificar valores numericos en produccion.
- El cumplimiento de verbos prohibidos baja ligeramente de la epoca 1 (1.0000) a la epoca 2 (0.9972), lo que sugiere un pequeno sobreajuste o compromiso entre metricas.
- La evaluacion se limita a 30 casos retenidos y 3 semillas; el tamano muestral es reducido y no se reportan intervalos de confianza.
- No se detallan sesgos conocidos, limitaciones de contexto ni idiomas soportados en la informacion disponible; el dominio parece limitado al ingles clinico.
- Licencia apache-2.0 para el adaptador, pero el uso comercial queda condicionado por la licencia y los terminos del modelo base thinkingmachines/Inkling-2-Mini, que no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar hallazgos, medidas o lateralidades no presentes en el dictado; la verificacion humana es obligatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanyamkatyal/inkling2-mini-geminireporter-e2
- Writeup y ejemplos lado a lado: https://huggingface.co/spaces/sanyamkatyal/inkling2-mini-geminireporter-writeup
- Dataset: https://huggingface.co/datasets/sanyamkatyal/geminireporter-smart-generate-15k
- Codigo y receta: https://github.com/drskatyal/halo/tree/work
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
