# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1500.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1500.5308 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de un entrenamiento mas largo: concretamente los pesos correspondientes al paso 1.500 de un calendario de 5.308 pasos, dentro de una ejecucion identificada como srralfq38_s1 (rama SRreal, brazo real del proyecto). El nombre del repositorio sugiere que el ajuste se ha realizado sobre el entorno ALFWorld, un benchmark de tareas de agentes embodied basadas en texto, si bien la model card no lo confirma explicitamente.

El modelo hereda la arquitectura y las capacidades de Llama 3.2 3B Instruct, un transformer decoder-only de aproximadamente 3.600 millones de parametros con una ventana de contexto de 128.000 tokens. El ajuste parece orientado a reforzar comportamientos de agente (toma de decisiones secuencial, seguimiento de instrucciones en entornos simulados), aunque no se documentan los datos exactos ni los hiperparametros mas alla de la referencia al repositorio de GitHub del autor.

Su relevancia es limitada en terminos de adopcion (cero descargas y cero likes en el momento de la consulta) y debe considerarse un artefacto de investigacion reproducible mas que un modelo listo para produccion. El repositorio incluye una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado desde Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y tokenizador BPE de 128.256 entradas. El checkpoint publicado conserva esa estructura sin modificaciones; el ajuste fino no altera la topologia del modelo.

El entrenamiento se describe de forma muy escueta en la model card. Se trata de un ajuste fino supervisado (o de preferencias, segun la abreviatura ILSR del nombre) ejecutado sobre la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, con identificador de ejecucion `srralfq38_s1` y brazo `SRreal`. El checkpoint corresponde al paso 1.500 de un total de 5.308, con batch size 16 segun el nombre del repositorio. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, pero esa informacion no se reproduce en la model card.

El prefijo "alfworld" del nombre apunta a que el ajuste se realizo sobre trayectorias del benchmark ALFWorld (tareas de agente en un entorno domestico simulado, con acciones textuales). No obstante, esta interpretacion no queda confirmada por la documentacion disponible.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso y toma de decisiones secuenciales, presumiblemente reforzados por el ajuste sobre tareas de agente.
- Soporte de tool calling y function calling, heredado del modelo base.
- Capacidades multilingues del modelo base (8 idiomas oficiales en Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque el ajuste fino podria haber degradado el rendimiento en idiomas distintos del ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Investigacion en agentes textuales: el checkpoint puede utilizarse para reproducir o comparar curvas de aprendizaje en tareas tipo ALFWorld, ya que se publica un punto intermedio del entrenamiento con la configuracion exacta en `resume/`.
- Experimentos de ajuste fino incremental: sirve como punto de partida para continuar el entrenamiento desde el paso 1.500, aunque el estado del optimizador no se incluye en el repositorio.
- Evaluacion de degradacion por sobreajuste: al ser un checkpoint intermedio, permite estudiar como evoluciona el rendimiento del modelo base a medida que avanza el ajuste.
- Prototipado de asistentes con tool calling en entornos simulados: el modelo base soporta function calling, lo que permite integrarlo en bucles de agente con llamadas a herramientas.
- Generacion de texto asistida en ingles: para tareas de redaccion o resumen de baja exigencia, el modelo puede emplearse con cuantizacion en GPUs de consumo.
- Docencia y demostraciones: util para ilustrar el ciclo de vida de un fine-tuning y la publicacion de checkpoints intermedios en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (el repositorio ocupa 7,2 GB).
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits: en torno a 2,5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

El checkpoint aqui descrito no aporta mejoras documentadas frente al modelo base; su interes es exclusivamente experimental y de reproducibilidad.

## Limitaciones y advertencias

- Model card extremadamente escueta: no se documentan datos de entrenamiento, evaluacion ni comportamiento esperado.
- Al ser un checkpoint intermedio (paso 1.500 de 5.308), es probable que el modelo no haya convergido y presente un rendimiento inferior al del modelo base en tareas generales.
- Riesgo de sobreajuste al dominio de entrenamiento (presumiblemente ALFWorld), con posible degradacion en tareas genericas de conversacion.
- No se incluye el estado del optimizador, por lo que reanudar el entrenamiento exactamente desde este punto no es posible solo con este repositorio.
- Sesgos y riesgos de alucinacion heredados del modelo base Llama 3.2, no evaluados para este checkpoint.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (limite de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama", politicas de uso aceptable).
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion previa exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1500.5308
- Repositorio de codigo del autor: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
