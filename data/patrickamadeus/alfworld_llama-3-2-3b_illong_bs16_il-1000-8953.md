# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en el entorno ALFWorld (TextWorld, tareas domesticas descritas en texto). Lo publica el usuario `patrickamadeus` como parte del repositorio `imagined-experience`, en la rama `repro/srreal`, dentro de un experimento de imitation learning de nombre `NR_RUN=srralfillong` y brazo `ILlong`.

El checkpoint corresponde al paso 1.000 de un calendario de 8.953 pasos de optimizacion, entrenado sobre 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), lo que equivale a 0,75 epocas. El modelo tiene 3.606.752.256 parametros y un tamano de repositorio de 7,2 GB en formato safetensors.

Su relevancia es acotada pero concreta: es un artefacto de investigacion reproducible que documenta configuracion, hashes de dataset y commit de git, y reporta un resultado medido de 66,4 de tasa de exito en 128 episodios del split `seen` de ALFWorld. No es un modelo de proposito general, sino una instantanea intermedia de un estudio sobre aprendizaje por imitacion en agentes textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima durante el entrenamiento SFT) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se han publicado variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El modelo se obtiene mediante un ajuste fino completo (no LoRA) con LlamaFactory SFT, tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento usa 21.335 filas expertas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con un tamano de lote efectivo de 16 filas por paso. El paso 1.000 sobre 21.335 filas corresponde a 0,75 epocas de un calendario total de 8.953 pasos, de modo que el checkpoint publicado es una instantanea intermedia y no el modelo final de la ejecucion. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal.

El nombre del modelo sigue una convencion propia documentada en `HF_UPLOAD.md`: `<benchmark>_<modelo>_<ARM>_bs<lote>_<LABEL>.<paso>.<pasos programados>`, con un bloque por etapa de entrenamiento. Un paso equivale a una actualizacion del optimizador sobre `batch` filas.

## Capacidades

- Generacion de texto autoregresiva en el estilo de Llama 3.2 3B Instruct, tras el ajuste fino sobre trayectorias de ALFWorld.
- Ejecucion de tareas de agente textuales en el dominio ALFWorld (habitaciones, objetos y acciones descritas en lenguaje natural).
- Razonamiento de multiples pasos dentro de una trayectoria de agente, con un presupuesto de 50 pasos por episodio en la evaluacion reportada.
- Decodificacion con temperatura 0,4 en la evaluacion publicada, lo que sugiere uso con muestreo controlado para exploracion de acciones.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; hereda lo que ofrezca el modelo base, pero no se documenta ni se evalua.
- Capacidades multilingues: no disponibles; el ajuste fino se realiza sobre datos en ingles del benchmark ALFWorld.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion reproducible en aprendizaje por imitacion para agentes: el checkpoint permite reproducir la curva de aprendizaje en el paso 1.000 de 8.953, comparando la tasa de exito frente a checkpoints posteriores de la misma ejecucion. Es adecuado porque el repo incluye configuracion, hashes de dataset y commit de git.
- Evaluacion de agentes en ALFWorld: sirve como linea base intermedia para medir el efecto del numero de pasos de SFT sobre la tasa de exito en el split `seen`, con 128 episodios y semillas 1000+.
- Estudio de sobreajuste y estabilidad: al ser una instantanea temprana (0,75 epocas), permite analizar si el modelo ya ha adquirido las habilidades basicas de navegacion y manipulacion de objetos antes de completar la primera epoca.
- Generacion de trayectorias sinteticas para destilacion: el modelo puede producir secuencias de acciones en el dominio ALFWorld que, filtradas por exito, alimenten un dataset de entrenamiento posterior.
- Analisis de sensibilidad a la temperatura: la evaluacion a temperatura 0,4 permite estudiar como varia la tasa de exito con temperaturas mas altas o mas bajas, util para calibrar la exploracion en agentes.
- Comparacion de brazos experimentales: el nombre del modelo identifica el brazo `ILlong`, de modo que puede contrastarse con otros brazos del mismo estudio (`IL`, `ILshort`, etc.) manteniendo constante el modelo base y el presupuesto de datos.
- Docencia y replicacion de pipelines SFT con LlamaFactory: la configuracion completa (lr 1e-5, coseno con 3 % de warmup, bf16, paged AdamW 8-bit, longitud 4.096, semilla 0) es un ejemplo concreto y verificable de ajuste fino completo de un modelo de 3B.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (`seen`, 128 episodios, semillas 1000+) | Tasa de exito | 66,4 | 50 pasos, temperatura 0,4, pesos en la actualizacion 1.000 de 8.953 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contexto corto y entre 12 y 16 GB para contexto cercano a 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se han publicado variantes cuantizadas oficiales.
- GPU recomendadas para bf16 sin cuantizar: A100 40/80 GB, H100, L40S, A10G (24 GB) y RTX 4090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 (24 GB) y, con cuantizacion, en tarjetas de 8 a 12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (estos ultimos requieren convertir los safetensors a GGUF, ya que el repo no incluye variantes GGUF). El modelo base es compatible con las herramientas estandar de la familia Llama 3.2.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953` | 3,6B | 4.096 (entrenamiento) | 66,4 de exito (128 episodios, `seen`) | llama3.2 | Hugging Face, 21 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base sin ajustar) | 3,2B | 128K en el modelo original | no disponible en la informacion proporcionada | llama3.2 | Hugging Face, ampliamente disponible |
| `osunlp/early-experience` (dataset de referencia) | no aplica (dataset) | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros ajustes finos de Llama 3.2 3B sobre ALFWorld.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 8.953, es decir, a 0,75 epocas de entrenamiento. No es el modelo final de la ejecucion y su rendimiento probablemente sea inferior al del checkpoint de cierre del calendario.
- Dominio muy restringido: el ajuste fino se realiza exclusivamente sobre trayectorias de ALFWorld en ingles; fuera de ese dominio el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como cualquier modelo de 3B ajustado con SFT, puede generar acciones o descripciones de objetos inexistentes en el entorno; en tareas de agente esto se traduce en acciones invalidas y episodios fallidos.
- Sesgos: no se documentan analisis de sesgo en la model card; los sesgos heredados del modelo base Llama 3.2 no se han evaluado tras el ajuste fino.
- Idiomas: no se declara soporte multilingue en la model card; el dataset de entrenamiento esta en ingles.
- Restricciones de licencia: la licencia `llama3.2` impone las condiciones de la Llama 3.2 Community License, incluida la politica de uso aceptable y los requisitos de atribucion ("Built with Llama"). Es necesario revisar los terminos antes de cualquier uso comercial.
- Reproducibilidad parcial: el estado del optimizador no se publica en el Hub (queda en la maquina de entrenamiento); solo se incluyen pesos y, en `resume/`, la configuracion, hashes de dataset y commit de git.
- Sin variantes cuantizadas oficiales: el repositorio solo contiene safetensors de 7,2 GB; cualquier despliegue en llama.cpp u Ollama requiere conversion y cuantizacion por parte del usuario.
- Uso en produccion: no se han publicado evaluaciones de robustez, latencia ni seguridad; no se recomienda su uso directo en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; ficheros `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de referencia: https://huggingface.co/datasets/osunlp/early-experience (fichero `alfworld/expert_sft.jsonl`)
