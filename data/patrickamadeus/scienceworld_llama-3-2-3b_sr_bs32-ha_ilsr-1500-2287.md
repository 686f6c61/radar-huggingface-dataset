# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1500.2287

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1500.2287. Se trata de un checkpoint intermedio de un entrenamiento planificado a 2.287 pasos, del que solo se publican los pesos correspondientes al paso 1.500. El modelo base es un transformer decoder-only de 3.606.752.256 parametros con licencia Llama 3.2, y el ajuste parece orientado a tareas del entorno ScienceWorld, un banco de pruebas de razonamiento cientifico y ejecucion de acciones en un mundo simulado.

La relevancia de esta publicacion es limitada y muy especifica: no es un modelo de proposito general ni un lanzamiento oficial, sino un artefacto de investigacion que documenta un experimento de entrenamiento concreto (run NR_RUN=srrswAsrr, brazo SR, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El autor indica explicitamente que solo se suben los pesos y que el estado del optimizador permanece en la maquina de entrenamiento, mientras que la carpeta resume/ contiene la configuracion exacta, los hashes del dataset y el commit de git.

Dado que el repositorio no incluye model card descriptiva, pipeline declarado, idiomas ni resultados de evaluacion, la mayor parte de las especificaciones tecnicas de esta ficha se heredan del modelo base o se marcan como no disponibles. El recuento de descargas y likes es cero en el momento de la consulta, lo que confirma su caracter de publicacion de investigacion sin adopcion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct; no detallada en el repo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repo (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens) |
| Tipos de cuantizacion | no disponible en el repo (el modelo base admite cuantizaciones GGUF/INT8/INT4 de la comunidad) |
| Idiomas soportados | no disponible en el repo (el modelo base declara 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento publicado | 1.500 de 2.287 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, optimizado por Meta para instrucciones y conversacion. El repositorio no aporta detalles adicionales sobre la arquitectura ni modifica el tokenizador, por lo que se asume identica al modelo base. El checkpoint publicado corresponde al paso 1.500 de un schedule de 2.287 pasos, con un tamano de batch aparente de 32 (bs32 en el nombre) y un brazo de entrenamiento etiquetado como SR dentro de la ejecucion srrsWAsrr.

El ajuste se enmarca en el proyecto imagined-experience del autor, y el nombre del modelo sugiere entrenamiento sobre ScienceWorld, un entorno de texto para tareas cientificas con acciones y observaciones. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La carpeta resume/ del repositorio contiene la configuracion exacta, hashes del dataset y commit de git, pero esos ficheros no se han incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas en el entorno ScienceWorld: el ajuste parece orientado a la seleccion de acciones y al razonamiento cientifico dentro de ese simulador.
- Soporte de tool calling y function calling: no confirmado en el repo; el modelo base Llama 3.2 3B Instruct lo soporta de forma nativa.
- Razonamiento multi-paso y uso como agente: plausible por herencia del modelo base, pero no verificado en este checkpoint.
- Capacidades multilingues: no documentadas en el repo; el modelo base cubre 8 idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en agentes para ScienceWorld: el checkpoint puede emplearse para reproducir o comparar el brazo SR del experimento imagined-experience en tareas de laboratorio simulado, seleccionando acciones a partir de observaciones textuales.
- Analisis de trayectorias de entrenamiento: al publicarse un paso intermedio (1.500 de 2.287), resulta util para estudiar la evolucion del aprendizaje frente al checkpoint final del mismo run.
- Reproducibilidad de experimentos: combinado con la carpeta resume/ (configuracion, hashes y commit), permite replicar el entorno de entrenamiento en una maquina propia.
- Evaluacion de ajustes de bajo coste sobre Llama 3.2 3B: sirve como caso de estudio de fine-tuning con batch 32 sobre un modelo de 3,6 mil millones de parametros.
- Base para experimentos de razonamiento cientifico: puede utilizarse como punto de partida para nuevos ajustes orientados a tareas de fisica, quimica o biologia simuladas.
- Docencia y formacion: util en cursos sobre agentes basados en LLM y entornos textuales, dado su tamano manejable y su licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion INT8: en torno a 4 GB de pesos; en INT4 (GGUF Q4_K_M): en torno a 2,2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegues de produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 (RTX 3060 Ti/4060 Ti en adelante) y en tarjetas con 4-6 GB usando cuantizacion INT4.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con accelerate; al ser un checkpoint safetensors estandar de Llama, es compatible con las herramientas habituales.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1500.2287 | 3.606.752.256 | no disponible (base: 131.072) | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 131.072 | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 (128K con RoPE scaling) | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 131.072 | MIT | Hugging Face, modelo oficial |

La comparacion directa es limitada: el checkpoint de patrickamadeus es un ajuste de investigacion sin evaluacion publicada, mientras que las alternativas son lanzamientos oficiales con benchmarks y soporte. La ventaja del modelo reside en su especializacion potencial en ScienceWorld y en la trazabilidad del experimento; sus desventajas son la ausencia de documentacion, la falta de evaluacion y el caracter intermedio del checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.500 de 2.287, por lo que no representa el estado final del entrenamiento y puede rendir peor que el checkpoint completo.
- Sin model card descriptiva: no se documentan datos de entrenamiento, idiomas, pipeline ni evaluacion, lo que dificulta su uso en produccion.
- Sesgos: no documentados; hereda los sesgos del modelo base Llama 3.2 3B Instruct, que no se detallan en este repo.
- Riesgo de alucinacion: presente como en cualquier LLM; el ajuste sobre ScienceWorld no elimina este comportamiento fuera de ese dominio.
- Limitaciones de contexto e idioma: no verificadas en este checkpoint; se asume el comportamiento del modelo base, pero sin garantia.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (politica de uso aceptable de Meta, obligacion de atribucion y restricciones para entidades con mas de 700 millones de usuarios mensuales).
- Trazabilidad: el estado del optimizador no esta publicado, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la maquina original.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1500.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld: no disponible en la informacion proporcionada.
