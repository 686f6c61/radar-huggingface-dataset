# parksy1202/Olmo-3-7B-Instruct-distill-DAPO

## Resumen

Olmo-3-7B-Instruct-distill-DAPO es un conjunto de checkpoints experimentales publicados por el usuario parksy1202, derivados mediante destilación y entrenamiento con DAPO a partir del modelo base allenai/Olmo-3-7B-Instruct de AI2. El objetivo declarado por el autor es la evaluacion de resolucion de problemas matematicos, para lo cual se debe proporcionar el problema y especificar el formato esperado de la respuesta. Se trata, por tanto, de pesos de investigacion orientados a una tarea concreta y no de un modelo generalista listo para produccion.

El repositorio tiene un tamano total de 262,7 GB porque almacena multiples checkpoints completos organizados en carpetas (por ejemplo, `m02/G-s2026/epoch-08`), cada uno de aproximadamente 14,60 GB. El entrenamiento combina destilacion con DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization), una variante de optimizacion por politica para aprendizaje por refuerzo.

Es relevante ahora porque aparece como un ejemplo de reproducibilidad parcial en IA abierta: se publican los checkpoints completos de cada epoca experimental, lo que permite inspeccionar la evolucion del entrenamiento, aunque la documentacion sobre datos, hiperparametros y evaluacion es minima y el propio autor advierte de que las salidas pueden ser incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de allenai/Olmo-3-7B-Instruct); detalles de capas y atencion no disponibles |
| Parametros totales | 7B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints completos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha; la model card remite a la licencia upstream (LICENSE) y a ATTRIBUTION.md |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base allenai/Olmo-3-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. Sobre esa base, el autor aplica un proceso de destilacion combinado con DAPO, un algoritmo de optimizacion de politica con recorte desacoplado y muestreo dinamico pensado para tareas verificables como matematicas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales.

Los artefactos publicados son checkpoints completos por epoca (el ejemplo de la model card apunta a `m02/G-s2026/epoch-08`), lo que sugiere un seguimiento experimental por etapas y epocas. La destilacion se indica en las etiquetas del repositorio, pero no se especifica el modelo profesor ni la funcion de perdida empleada. Tampoco se detalla si el ajuste modifica el tokenizador o la configuracion de atencion respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Olmo-3-7B-Instruct.
- Resolucion de problemas matematicos, que es el caso de uso explicitamente declarado: se debe indicar el problema y el formato de respuesta esperado.
- Ajuste por refuerzo con DAPO orientado a tareas con respuesta verificable.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Evaluacion de investigacion en razonamiento matematico: el modelo esta pensado para recibir un problema y un formato de respuesta y devolver una solucion; es adecuado como checkpoint experimental para comparar epocas o variantes de entrenamiento DAPO.
- Analisis de dinamica de entrenamiento: al publicarse checkpoints completos por epoca, se pueden comparar pesos y salidas entre etapas para estudiar la convergencia del proceso de refuerzo.
- Reproduccion de experimentos de destilacion y RL: sirve como referencia para equipos que quieran replicar un pipeline DAPO sobre un modelo base abierto de 7B.
- Conjuntos de evaluacion interna de matematicas: puede integrarse en un harness propio que formule problemas con formato de respuesta fijo y compare contra la respuesta esperada.
- Estudio de regresiones respecto al modelo base: al derivar de allenai/Olmo-3-7B-Instruct, permite medir que capacidades generales se conservan o se degradan tras el ajuste.
- Prototipado docente o de laboratorio: util para ilustrar en un curso o taller como se publican checkpoints intermedios y como se selecciona uno concreto con `snapshot_download` y `allow_patterns`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los datos de benchmark y los harness de evaluacion no se incluyen en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16) de un checkpoint de 7B: aproximadamente 14 a 16 GB solo para pesos, mas memoria para KV cache y activaciones. El propio autor indica que cada carpeta de checkpoint ocupa unos 14,60 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en BF16 sin cuantizar; en consumer, RTX 4090 (24 GB) permite cargar los pesos en BF16 con margen limitado para contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas para BF16; en tarjetas de 16 GB requeriria cuantizacion, que no se distribuye en el repositorio y habria que generar localmente (por ejemplo, convirtiendo a GGUF).
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI para servido, llama.cpp/Ollama si se convierte a GGUF. El repositorio esta marcado como endpoints_compatible.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 262,7 GB; conviene descargar una sola carpeta de checkpoint con `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-distill-DAPO (este) | 7B | no disponible | Destilacion + DAPO para matematicas | no disponible (remite a upstream) | Hugging Face, checkpoints por epoca |
| allenai/Olmo-3-7B-Instruct | 7B | no disponible en la informacion | Instruct generalista de AI2 | no disponible en la informacion | Hugging Face (modelo base declarado) |
| Alternativas de 7B instruct generalistas | 7B | no disponible | Instruct generalista | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros y enfoque de entrenamiento.

## Limitaciones y advertencias

- El autor advierte de que son checkpoints de investigacion especificos de tarea y que las salidas pueden ser incorrectas.
- El formato del prompt y el entorno de evaluacion afectan a los resultados; no se incluye harness de evaluacion.
- Riesgo de alucinacion en soluciones matematicas: sin verificador externo, las respuestas deben validarse.
- Sesgos conocidos: no disponibles; al derivar de un modelo base, hereda los sesgos de este, no documentados aqui.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: no disponible en la ficha; es imprescindible revisar LICENSE y ATTRIBUTION.md del repositorio antes de cualquier uso comercial, ya que las condiciones del modelo base pueden aplicar en cascada.
- El repositorio pesa 262,7 GB por acumular multiples checkpoints; descargar el repo completo es innecesario y costoso.
- No hay garantia de que el ajuste DAPO no degrade capacidades generales del modelo base fuera del dominio matematico.
- No se documentan hiperparametros, datos de entrenamiento ni modelo profesor, lo que limita la reproducibilidad estricta.

## Enlaces

- Hugging Face: https://huggingface.co/parksy1202/Olmo-3-7B-Instruct-distill-DAPO
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Attribution and modifications: ATTRIBUTION.md (referenciado en la model card del repositorio)
- Upstream license: LICENSE (referenciado en la model card del repositorio)
