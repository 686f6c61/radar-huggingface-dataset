# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.3500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.3500.5297 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo (paso 3.500 de una programacion de 5.297 pasos) orientado, por el nombre del repositorio, a tareas del entorno WebShop, un benchmark de agentes que deben navegar por una tienda online simulada para comprar productos a partir de instrucciones en lenguaje natural.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parametros, y se distribuye unicamente en formato safetensors. El autor indica que solo se publican los pesos, mientras que el estado del optimizador permanece en la maquina de entrenamiento; el directorio `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git utilizado.

Su relevancia es limitada y muy especifica: no es un modelo de proposito general listo para produccion, sino un artefacto de investigacion reproducible asociado a un proyecto de "imagined experience" (rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience). Resulta util para quienes quieran reproducir o auditar ese experimento concreto, no como sustituto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (se heredan los del modelo base, sin confirmacion del autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3, sin modificaciones estructurales indicadas por el autor. El fine-tune parte de los pesos Instruct oficiales de Meta y se entrena con un regimen identificado en el nombre del modelo como `bs4-s2` (batch size 4, segunda semilla o segundo brazo del barrido) y brazo `SRmemo`, dentro de la ejecucion `srrwsmemo_s2`.

El detalle de entrenamiento es escaso: se sabe que el checkpoint corresponde al paso 3.500 de una programacion total de 5.297 pasos, que el proyecto de origen es `imagined-experience` (rama `repro/srreal`) y que el directorio `resume/` del repositorio almacena la configuracion exacta, los hashes del dataset y el commit de git. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencias. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a tareas de agente, presumiblemente entrenado para el entorno WebShop (navegacion por catalogo, seleccion de producto, finalizacion de compra).
- Soporte de tool calling y function calling heredado del modelo Instruct original, aunque no verificado tras el ajuste fino.
- Capacidades multilingues heredadas del modelo base (8 idiomas oficiales en Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), sin confirmacion especifica del autor.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de agentes en WebShop: el checkpoint permite reanudar o auditar el entrenamiento descrito en el repositorio `imagined-experience`, cargando los pesos y la configuracion de `resume/` para comparar curvas de aprendizaje.
- Investigacion sobre "imagined experience": util para estudiar tecnicas de entrenamiento que simulan experiencia previa en entornos de agente, comparando este brazo `SRmemo` con otras variantes del mismo barrido.
- Evaluacion de fine-tuning sobre Llama 3.2 3B: sirve como caso de estudio de como un ajuste breve (3.500 pasos, batch 4) afecta al comportamiento del modelo base en tareas de decision secuencial.
- Generacion de trayectorias sinteticas para agentes de compra: el modelo puede producir secuencias de acciones (buscar, filtrar, seleccionar) que alimenten pipelines de datos de entrenamiento para agentes mas grandes.
- Prototipado de asistentes de compra en entornos simulados: adecuado para pruebas de concepto en las que se necesita un modelo pequeno (3,6B) que quepa en una sola GPU y ejecute bucles de agente con latencia baja.
- Docencia y talleres: por su tamano y su licencia Llama 3.2, es un candidato practico para ensenar fine-tuning y evaluacion de agentes sin requerir infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 9-11 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (aunque el autor no publica cuantizaciones, pueden generarse a partir de los safetensors).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) con cuantizacion; en tarjetas de 8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama y transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,6B | no disponible | Llama 3.2 | Hugging Face (0 descargas, checkpoint de investigacion) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Llama 3.2 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face, uso comercial sin restricciones de marca |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face, uso comercial permisivo |

La comparacion de rendimiento con estas alternativas no esta disponible: no se han publicado benchmarks del checkpoint ajustado, por lo que no puede afirmarse que supere o iguale a los modelos de referencia en ninguna tarea.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.297, por lo que no es el modelo final del entrenamiento y su calidad puede ser inferior a la del checkpoint completo.
- Proposito muy especifico: el ajuste esta orientado al entorno WebShop; su rendimiento fuera de ese dominio no esta documentado y probablemente degrade respecto al modelo base.
- Riesgo de alucinacion: como todo modelo de 3B, puede inventar productos, precios o acciones no validas en el entorno, especialmente en tareas de agente con estado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad posteriores al fine-tune; se heredan los del modelo base y los del dataset de entrenamiento, no descrito.
- Licencia: Llama 3.2 Community License impone restricciones de uso (incluida la clausula de marca "Built with Llama" y limites para usuarios con mas de 700 millones de usuarios mensuales); no es una licencia de codigo abierto plena.
- Sin cuantizaciones oficiales ni pipeline declarado: el autor no publica versiones GGUF ni un `pipeline_tag`, lo que anade trabajo de conversion para despliegue.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validacion externa.
- Idiomas y contexto no confirmados por el autor: cualquier afirmacion sobre cobertura linguistica o longitud de contexto efectiva tras el ajuste es una extrapolacion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.3500.5297
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia del benchmark): https://webshop-pnlp.github.io/
