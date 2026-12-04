# neulab/muse-glimmer-30b-tbs-sft-rft1

## Resumen

Muse-Glimmer-30B-TBS-SFT-RFT1 es un checkpoint de ajuste fino supervisado (SFT) del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el laboratorio neulab. El modelo parte de un transformer denso de aproximadamente 29.780 millones de parametros y se ha entrenado mediante rejection-sampling fine-tuning (RFT) sobre trayectorias propias del modelo base resueltas con exito en tareas de agente con OpenHands. El objetivo es reforzar el comportamiento agentico del modelo en entornos de ejecucion reales, manteniendo intacta la arquitectura y el tokenizador originales.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de ajuste fino a parametros completos sobre hardware AMD (8xMI350X), lo que resulta poco habitual en el ecosistema y aporta informacion sobre viabilidad de entrenamiento en aceleradores no NVIDIA. Por otro, el autor declara explicitamente que no se reclaman resultados de benchmarks, de modo que cualquier evaluacion debe realizarse de forma independiente.

El checkpoint se distribuye en safetensors en bf16, con nombres de tensor, formas y dtypes identicos a los del modelo base, y con configuracion, tokenizador y plantilla de chat copiados del original. El repositorio ocupa 59,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base Muse-Glimmer-30B; detalles internos no disponibles) |
| Parametros totales | 29.776.626.688 (~29,78 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos bf16 estandar en safetensors, son convertibles a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | No disponibles |
| Licencia | other (licencia no estandar; requiere revision del texto completo antes de uso comercial) |
| Formato de pesos | safetensors (bf16) |
| Modelo base | meta-models/Muse-Glimmer-30B (revision a4e59da52a7bc87ae7251dd5545c0dd437c44b68) |
| Metodo de ajuste | SFT a parametros completos con rejection sampling (RFT) |
| Hardware de entrenamiento | AMD 8xMI350X (job 585235, run R1-full) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Muse-Glimmer-30B sin modificaciones estructurales: el proceso de conversion desde Megatron torch-DCP (TP4) a safetensors de Hugging Face mantiene nombres de tensor, formas y dtype bf16 identicos, y copia configuracion, tokenizador y plantilla de chat del original. Por tanto, cualquier innovacion arquitectonica presente en el base (atencion, normalizacion, posicional) se hereda sin cambios; la model card no detalla la arquitectura interna mas alla de la designacion del modelo.

El entrenamiento es un ajuste fino supervisado a parametros completos sobre la variante R1 (`rft1-clean`), basada en rejection sampling. Los datos son trayectorias del propio modelo base resueltas con exito en OpenHands sobre 41 tareas de entrenamiento del conjunto rft-pilot-01: se seleccionan solo aquellas con recompensa 1 otorgada por el grader de la tarea y finalizacion limpia, excluyendo las colecciones `deposit_method` y `lifesci_rl` por graders demasiado permisivos. El resultado son 78 ejemplos (datums) con 1,15 millones de tokens supervisados, incluyendo supervision completa de los turnos del modelo y del canal de razonamiento (etiquetas think). La receta es de 1 epoca / 20 actualizaciones, batch 4, learning rate constante de 1e-6 y grad clip de 1.0. El repositorio incluye un `export-manifest.json` con sha256 por fichero y el cambio relativo de pesos por tensor respecto al base, lo que permite auditar la magnitud del ajuste.

## Capacidades

- Generacion de texto y razonamiento: el modelo mantiene el canal de razonamiento del base, supervisado explicitamente durante el SFT.
- Comportamiento agentico: entrenado sobre trayectorias de OpenHands, un entorno de agentes de codigo con ejecucion de comandos y edicion de ficheros.
- Razonamiento multi-paso: las trayectorias de entrenamiento incluyen secuencias completas de acciones y observaciones hasta la resolucion de la tarea.
- Tool calling / function calling: no confirmado de forma explicita en la model card, aunque el entrenamiento con OpenHands implica uso de herramientas en formato de agente.
- Codigo: las tareas de OpenHands son predominantemente de ingenieria de software, por lo que se espera competencia en edicion y depuracion de codigo.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- Modo thinking: si, con supervision del canal de razonamiento (etiquetas think).

## Casos de uso

- Agentes de ingenieria de software: el modelo puede integrarse en un bucle tipo OpenHands para resolver issues de repositorios, ejecutando comandos, leyendo ficheros y aplicando parches, ya que fue ajustado precisamente sobre ese tipo de trayectorias.
- Automatizacion de tareas de reparacion de codigo: dado un test fallido, el modelo puede razonar sobre el error, localizar el fichero afectado y proponer una correccion, apoyandose en el canal de razonamiento supervisado.
- Investigacion en RFT y ajuste fino: sirve como referencia reproducible para estudiar el efecto de rejection sampling sobre trayectorias propias, con manifiesto de cambios de pesos incluido.
- Evaluacion de entrenamiento en AMD: util como caso practico de pipeline Megatron a safetensors ejecutado en 8xMI350X, relevante para equipos que evaluan alternativas a NVIDIA.
- Base para ajustes posteriores: al conservar configuracion, tokenizador y plantilla de chat del base, puede reutilizarse como punto de partida para SFT o DPO adicionales sin adaptar el pipeline.
- Generacion de trayectorias sinteticas: puede producir secuencias de acciones y observaciones para alimentar otros procesos de entrenamiento o para analisis de comportamiento agentico.
- Despliegue en pipelines de evaluacion interna: con 29,78 mil millones de parametros en bf16, es desplegable en una sola GPU de 80 GB para pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se reclaman resultados de benchmark; el unico dato de rendimiento es el proceso de seleccion por recompensa durante la generacion de datos (trayectorias con recompensa 1 y finalizacion limpia en 41 tareas del piloto).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 60 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPU de 80 GB (A100 80GB, H100 80GB, MI300X/MI350X) para inferencia comoda.
- Cuantizacion a 8 bits: alrededor de 30 GB de pesos, viable en una RTX 4090 de 24 GB solo con cuantizacion a 4 bits y contexto reducido.
- Cuantizacion a 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 16-18 GB de pesos, cabe en RTX 4090, RTX 3090 y GPUs consumer de 24 GB, con margen limitado para contexto largo.
- Consumer GPU: si, unicamente con cuantizacion agresiva (4 bits) y ventanas de contexto moderadas; no cabe en bf16 en ninguna GPU consumer.
- Opciones de despliegue: vLLM y TGI para servicio en bf16 en GPUs de 80 GB; llama.cpp y Ollama tras conversion a GGUF para entornos con menos VRAM; el pipeline de conversion a GGUF no viene incluido en el repositorio.
- Latencia y throughput: no disponibles; al ser un modelo denso de ~30B, el throughput en vLLM sobre A100 80GB sera sustancialmente menor que el de modelos MoE de parametros activos reducidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-sft-rft1 | ~29,78B denso | No disponible | SFT/RFT agentico sobre base Muse-Glimmer-30B | other | Hugging Face |
| meta-models/Muse-Glimmer-30B (base) | ~29,78B denso | No disponible | Modelo base sin ajuste agentico | No disponible | Hugging Face |
| Alternativas de ~30B denso de proposito general | ~30B | Variable | Generalista | Variable | Multiples |

No se dispone de datos de rendimiento del modelo ni de su base en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: el autor no reclama ningun resultado; no debe asumirse mejora sobre el base sin evaluacion propia.
- Dataset de entrenamiento muy pequeno: 78 ejemplos y 1,15 millones de tokens supervisados implican un riesgo alto de sobreajuste a las 41 tareas del piloto y de degradacion en dominios no cubiertos.
- Sesgos: no documentados; al heredar el base y entrenarse sobre trayectorias de codigo, puede reproducir sesgos presentes en ese dominio.
- Alucinacion: sin evaluacion publicada, el riesgo de alucinacion en generacion libre no esta caracterizado.
- Idiomas y contexto: no disponibles; no se debe asumir soporte multilingue ni una ventana de contexto concreta sin consultar la configuracion del base.
- Licencia `other`: requiere lectura del texto completo de la licencia del modelo base antes de cualquier uso comercial; no se garantiza permiso implicito.
- Trazabilidad: el manifiesto `export-manifest.json` permite auditar cambios de pesos, pero no sustituye a una evaluacion funcional.
- Produccion: no recomendado como modelo principal sin validacion previa en el dominio objetivo, dado el caracter experimental del checkpoint (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-sft-rft1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- OpenHands (entorno de agentes usado en el entrenamiento): https://github.com/All-Hands-AI/OpenHands
- Manifiesto de exportacion: disponible en el repositorio del modelo (`export-manifest.json`)
