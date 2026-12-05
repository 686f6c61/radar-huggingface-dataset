# Polydim-Einsof/einsof2-gemma4-31b-stiefel-adapter

## Resumen

El repositorio `Polydim-Einsof/einsof2-gemma4-31b-stiefel-adapter` aloja un adaptador PEFT de tipo LoRA (rank 16, alpha 32) entrenado sobre el modelo base `google/gemma-4-31B-it`, es decir, un modelo de la familia Gemma 4 con 31.000 millones de parametros. El adaptador lo publica el usuario Polydim-Einsof bajo una licencia etiquetada como "other" y esta almacenado integramente en `torch.float32`, un detalle poco habitual en adaptadores LoRA y que el autor presenta como una mejora de precision frente al redondeo de `bfloat16`.

La propuesta tecnica del autor gira en torno a la "retraccion polar de Stiefel de orden 4" en FP64, un procedimiento de ortogonalizacion aplicado a los factores de proyeccion `lora_B` para mantener la isometria de los tensores adaptados. La model card reporta un defecto maximo de isometria de 8,33e-08 en FP32 y un defecto de proyeccion polar de 8,88e-16 en FP64, ademas de una deriva de energia de Frobenius inferior al 0,01%. Estos datos son verificables solo reproduciendo el entrenamiento, ya que no se acompanan de scripts de evaluacion independientes ni de benchmarks publicos.

El adaptador incorpora ademas un paquete Python propio (`qlora_2027_core/`) con modulos de retraccion riemanniana, proyeccion de impedancia de Procrustes y un "CAG Truth Gate" basado en el token especial `<|cag_truth|>` (token_id 151667). La relevancia practica del modelo es limitada fuera del ecosistema del autor: no hay resultados de benchmarks, no se declaran idiomas soportados y la licencia "other" impide asumir uso comercial sin consultar los terminos. Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4) con adaptador LoRA sobre factores de proyeccion |
| Parametros totales | 31.000 millones (modelo base); adaptador LoRA rank 16 sobre 820 tensores entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base `google/gemma-4-31B-it`, no declarada) |
| Tipos de cuantizacion | Adaptador almacenado en `torch.float32`; el modelo base admite `float16`/`bfloat16` segun la carga; no se documentan GGUF ni otros formatos |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-31B-it`, un transformer decoder-only de la familia Gemma 4 con 31.000 millones de parametros. El entrenamiento se realizo con QLoRA (cuantizacion del base + LoRA de bajo rango), con rango 16 y alpha 32, y afecta a 820 tensores entrenables, de los cuales 410 son factores `lora_B`. La innovacion declarada es la aplicacion de una retraccion polar de Stiefel de orden 4 en FP64 para mantener los factores `lora_B` proximos a una variedad ortogonal, con una proyeccion de Horner que el autor cifra en un defecto de 8,88e-16. El adaptador resultante se guarda integramente en `torch.float32` para evitar el suelo de redondeo de `bfloat16`.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El autor menciona un "Turing sm_75 safe Trainer", lo que sugiere compatibilidad con GPUs de arquitectura Turing (por ejemplo, RTX 20xx y T4), pero no se detalla la configuracion de hardware ni la duracion del entrenamiento. Tampoco se documenta el proceso de seleccion de hiperparametros mas alla del rank y alpha.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base `google/gemma-4-31B-it` (pipeline `text-generation`).
- Razonamiento y generacion de codigo: capacidades propias del base Gemma 4, no evaluadas de forma independiente en este adaptador.
- Soporte de tool calling y function calling: no documentado en la model card; no se puede confirmar.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas; los idiomas soportados figuran como "no disponible".
- Modo "continuous reasoning" y "CAG Truth Gate": el adaptador introduce el token especial `<|cag_truth|>` (token_id 151667) y un procesador de logits con `-inf` para el sello de verdad, pero su comportamiento funcional no esta descrito con detalle.
- Intercambio de tensores via "Helena Carrier Support": el autor describe la encapsulacion de tensores de dimension D >= 4096 en imagenes PNG (128x64) o Base64 cuantizado a 4-bit, desempaquetables en sandbox Python; es una capacidad declarada, no verificada de forma independiente.
- Preservacion de la plantilla de chat nativa mediante `cag_activation_hook.py`.

## Casos de uso

- Investigacion sobre ortogonalizacion de adaptadores LoRA: el adaptador sirve como referencia reproducible para estudiar retracciones de Stiefel en factores de bajo rango, comparando el defecto de isometria reportado (8,33e-08) con implementaciones propias.
- Experimentos de precision en adaptadores: util para medir el impacto de almacenar el adaptador en `float32` frente a `bfloat16` en tareas de generacion de texto, aunque sin benchmarks publicos la comparacion debe hacerse ad-hoc.
- Prototipado de "continuous reasoning" sobre Gemma 4: el token `<|cag_truth|>` y el procesador de logits permiten explorar tecnicas de sellado de respuestas en entornos de investigacion controlados.
- Integracion en pipelines PEFT existentes: al ser un adaptador estandar cargable con `PeftModel.from_pretrained`, se puede insertar en flujos de `transformers` que ya usen el base Gemma 4, sin cambiar la infraestructura.
- Estudio de tecnicas de Procrustes para alineacion de representaciones: el modulo `procrustes_splice.py` permite experimentar con proyecciones de impedancia y empalmes de capa L-2 en tareas de analisis de representaciones.
- Docencia y divulgacion sobre variedades riemannianas en deep learning: el codigo incluido (`stiefel_riemannian.py`) sirve como material didactico para explicar retracciones polares y decaimiento de pesos riemanniano.
- Evaluacion de robustez de adaptadores de terceros: util para equipos que auditan adaptadores publicados antes de integrarlos, dado que la model card detalla defectos numericos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta invariantes numericos del adaptador (defecto de isometria de Stiefel, defecto de proyeccion polar de Horner, deriva de energia de Frobenius), no metricas de tarea como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 31.000 millones de parametros requiere aproximadamente 62 GB en `float16`/`bfloat16` y unos 31 GB en cuantizacion 4-bit. El adaptador en `float32` anade aproximadamente 0,8 GB (tamano del repo), mas la sobrecarga de PEFT.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para el base en precision completa; una RTX 4090 (24 GB) solo es viable con cuantizacion 4-bit del base y el adaptador en `float32`.
- Cabe en consumer GPU: si, con cuantizacion 4-bit del base en GPUs de 24 GB o superiores; no en GPUs de 8-12 GB sin offloading agresivo.
- Opciones de despliegue: `transformers` + `peft` (ruta documentada por el autor), vLLM y TGI no estan confirmados para este adaptador; llama.cpp y Ollama no aplican directamente porque el adaptador no se distribuye en GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| einsof2-gemma4-31b-stiefel-adapter | 31B (base) + LoRA rank 16 | No disponible | other | safetensors (PEFT, float32) | Adaptador de investigacion con invariantes numericos declarados |
| google/gemma-4-31B-it (base) | 31B | No disponible en la informacion | Gemma terms | safetensors | Modelo base sobre el que se entrena el adaptador |
| Adaptadores LoRA genericos sobre Gemma 4 | 31B (base) + LoRA | Heredado del base | Variable | safetensors | Sin invariantes de Stiefel declarados; comparacion de referencia |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks de tarea: no hay MMLU, HumanEval, GSM8K ni evaluaciones de generacion, por lo que el rendimiento real del adaptador es desconocido.
- La licencia "other" no especifica terminos de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- No se declaran idiomas soportados ni se documenta el dataset de entrenamiento, lo que impide evaluar sesgos linguisticos o culturales.
- Riesgo de alucinacion: inherente al modelo base Gemma 4 y no mitigado de forma verificable por el adaptador; el "CAG Truth Gate" es un mecanismo declarado sin evaluacion publica.
- El adaptador esta almacenado en `float32`, lo que incrementa el uso de memoria y puede ralentizar la inferencia frente a adaptadores en `bfloat16`.
- La model card incluye afirmaciones no verificables de forma independiente (defectos numericos, "Certified Adapter", "Protocolo Helena de Troya") que deben tratarse con cautela.
- El paquete `qlora_2027_core/` se distribuye dentro del repositorio; revisar su codigo antes de ejecutarlo en entornos de produccion.
- Compatibilidad limitada: el autor menciona un trainer "Turing sm_75 safe", pero no se documenta el soporte en otras arquitecturas de GPU.
- No se distribuyen pesos en GGUF ni cuantizaciones listas para llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-gemma4-31b-stiefel-adapter
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos del autor.
