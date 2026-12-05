# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: corresponde al paso 1.500 de un entrenamiento planificado a 5.053 pasos, dentro de un experimento de investigación denominado MemoSim, sobre la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. Por tanto, no es un modelo destinado a produccion, sino un artefacto de investigacion academica o experimental.

El nombre del repositorio sugiere que el entrenamiento esta orientado a tareas de tipo WebShop (entornos de compra simulada en navegador, tipicamente usados para evaluar agentes), con un tamano de batch de 4 (bs4) y alguna variante de aprendizaje por refuerzo o seleccion iterativa (ILSR). Sin embargo, la model card no documenta la metodologia, el dataset ni los objetivos de forma explicita, y no se han publicado resultados de evaluacion.

El modelo hereda la arquitectura y capacidades base de Llama 3.2 3B Instruct (transformer decoder-only, 3.212.749.824 parametros, contexto de 128.000 tokens segun la especificacion oficial de Llama 3.2), pero el ajuste fino adicional puede haber alterado su comportamiento respecto al modelo original. Su relevancia es limitada fuera del contexto del experimento: cero descargas, cero likes y ausencia de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE, disenado originalmente por Meta para instrucciones generales y con capacidad multilingue declarada. Sobre esta base, el autor ha aplicado un ajuste fino adicional cuyo detalle no se documenta en la model card: solo se indica que el checkpoint corresponde al paso 1.500 de una programacion de 5.053 pasos, con nombre de ejecucion NR_RUN=srrwsmemoq, brazo MemoSim y rama repro/srreal del repositorio imagined-experience.

El repositorio incluye un directorio resume/ con la configuracion exacta de entrenamiento, hashes de los datasets y el commit git utilizado, pero esos datos no se han publicado en la informacion disponible. El estado del optimizador se conserva en la maquina de entrenamiento y no se distribuye. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El nombre del experimento (MemoSim, WebShop) sugiere entrenamiento orientado a agentes en entornos simulados, pero esto no se confirma en la documentacion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Llama 3.2 3B Instruct, aunque el ajuste fino puede haber modificado su distribucion de respuestas.
- Codigo y matematicas: capacidades basicas del modelo base de 3B parametros; no hay evaluacion especifica publicada para este checkpoint.
- Soporte de tool calling / function calling: el modelo base Llama 3.2 3B Instruct soporta llamadas a herramientas mediante plantillas de chat; no se confirma que el ajuste fino preserve esta capacidad.
- Soporte de agentes y razonamiento multi-paso: presumiblemente el objetivo del experimento (por el contexto WebShop), pero no documentado ni verificado.
- Capacidades multilingues: el modelo base declara soporte para varios idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, entre otros); este checkpoint no especifica idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre agentes en entornos simulados: el checkpoint puede utilizarse como referencia intermedia para reproducir el experimento MemoSim en WebShop, comparando el paso 1.500 con otros checkpoints de la misma ejecucion.
- Analisis de estabilidad del entrenamiento: al ser un checkpoint intermedio, permite estudiar la evolucion de las capacidades del modelo a lo largo de la programacion de 5.053 pasos.
- Reproducibilidad academica: junto con el directorio resume/ (configuracion, hashes y commit), sirve para replicar exactamente el estado del entrenamiento en el paso 1.500.
- Experimentos de ajuste fino comparativo: util como punto de partida para estudiar el efecto de distintas variantes (MemoSim frente a otras ramas) sobre el modelo base.
- Evaluacion de degradacion o regresion: permite medir si el ajuste fino orientado a agentes degrada capacidades generales del modelo Instruct original (generacion de texto, codigo, matematicas).
- Docencia y prototipado: para demostrar el ciclo de vida de un fine-tune con checkpoints intermedios y estado del optimizador separado de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) el modelo requiere aproximadamente 12,8 GB solo para pesos; en bf16/fp16, unos 6,4 GB; en cuantizacion de 8 bits, unos 3,2 GB; en 4 bits, unos 1,6 GB (estimaciones teoricas a partir de los 3.212.749.824 parametros, sin overhead de activaciones ni cache KV).
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento o inferencia en precision completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM usando cuantizacion de 8 o 4 bits (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se respete la licencia Llama 3.2.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con evaluaciones publicadas por Meta |
| Qwen2.5-3B-Instruct | 3.090.000.000 (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.800.000.000 (aprox.) | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con contexto largo y licencia permisiva |

La comparacion con Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct se basa en caracteristicas publicas de esos modelos; no se dispone de comparaciones de rendimiento directas con este checkpoint.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, la metodologia y los objetivos, lo que impide evaluar su calidad o sesgos.
- Riesgo elevado de alucinacion y de comportamientos no alineados, ya que el ajuste fino puede haber alterado las salvaguardas del modelo Instruct original.
- Es un checkpoint intermedio (paso 1.500 de 5.053): no representa el estado final del entrenamiento y puede exhibir inestabilidad.
- No se especifican idiomas soportados; el comportamiento multilingue puede diferir del modelo base.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la Llama 3.2 Community License, que incluye restricciones (por ejemplo, la clausula de 700 millones de usuarios mensuales y las politicas de uso aceptable de Meta).
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion exhaustiva previa y sin conocer el estado del optimizador ni la configuracion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
