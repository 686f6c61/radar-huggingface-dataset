# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2000.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2000.5273 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 2.000 de un calendario de 5.273 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsmemor3s4, brazo SRmemoR3S4, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop (compra interactiva en entorno web), aunque la model card no documenta explicitamente el objetivo ni el dataset.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original, con 3.212.749.824 parametros segun los pesos en safetensors. El repositorio ocupa 12,9 GB, un tamano coherente con pesos en precision completa o semi-precision (bf16) mas el estado del optimizador o ficheros auxiliares de reanudacion. La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion sin descargas ni interacciones, sin model card detallada y sin resultados de evaluacion publicados, por lo que debe tratarse como material reproducible de un experimento mas que como un modelo listo para produccion.

La informacion disponible es muy escasa: no se documentan idiomas, pipeline, datos de entrenamiento ni metricas. Todo lo que se indica a continuacion sobre arquitectura y capacidades se deriva del modelo base declarado (Llama-3.2-3B-Instruct) y se marca como tal cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 2.000 de 5.273 |
| Tamano del repositorio | 12,9 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, optimizado por Meta para instrucciones y conversacion. El fine-tune no modifica la topologia del modelo; solo ajusta los pesos mediante entrenamiento supervisado adicional sobre una tarea no documentada en la model card.

Los detalles de entrenamiento publicados son minimos: se conoce el identificador de la ejecucion (NR_RUN=srrwsmemor3s4), el brazo experimental (SRmemoR3S4), el tamano de lote (bs4, segun el nombre) y el punto de corte (paso 2.000 de 5.273). El autor indica que el estado del optimizador permanece en la maquina de entrenamiento y que el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o alguna innovacion tecnica adicional. El nombre del modelo apunta a WebShop, un entorno de compra web interactiva usado habitualmente en investigacion de agentes, pero esto es una inferencia y no un dato confirmado por la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional: heredadas del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones y formato de chat: el modelo base esta ajustado para instrucciones; se desconoce si el fine-tune preserva la plantilla de chat original.
- Codigo y matematicas basicas: capacidades propias de un modelo de 3B, limitadas en comparacion con modelos mayores.
- Tool calling / function calling: el modelo base Llama-3.2-3B-Instruct soporta function calling; no se confirma que el fine-tune lo conserve.
- Razonamiento multi-paso y uso como agente: plausible dado el nombre del modelo (WebShop), pero no documentado.
- Capacidades multilingues: no disponibles; el modelo base cubre principalmente ingles con soporte parcial de otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o comparar el entrenamiento en el paso 2.000 dentro del repositorio imagined-experience, usando la configuracion y los hashes del directorio `resume/`.
- Estudio de la evolucion del fine-tuning: al ser un checkpoint intermedio, sirve para analizar como cambian las capacidades del modelo entre el paso 2.000 y el final del calendario de 5.273 pasos.
- Evaluacion de agentes en entornos web simulados: si el entrenamiento esta orientado a WebShop, el modelo puede probarse en tareas de navegacion y compra dentro de ese entorno, comparando su comportamiento con el del modelo base.
- Baseline para ablaciones: util como punto de referencia en experimentos que comparen distintas estrategias de memoria o recompensa (el brazo SRmemoR3S4 sugiere una variante concreta).
- Generacion de texto asistida en ingles: para tareas ligeras de resumen o redaccion donde un modelo de 3B sea suficiente, siempre que se valide que el fine-tune no ha degradado la calidad del base.
- Despliegue en hardware modesto para pruebas: con 3,2B parametros, cabe en GPUs de consumo si se cuantiza, lo que facilita la experimentacion local con el checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en bf16/fp16 (3,2B parametros x 2 bytes); en torno a 2 GB en cuantizacion de 4 bits (no se distribuyen ficheros GGUF, habria que generarlos).
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o evaluacion a precision completa; RTX 4090 (24 GB) o A10G (24 GB) sobran para inferencia en bf16.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 e incluso en tarjetas de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al no incluir plantilla de chat documentada, hay que configurar manualmente el tokenizador del modelo base.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,21B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | MIT | Hugging Face |

El modelo aqui descrito no aporta mejoras documentadas frente a su base; su interes es exclusivamente experimental. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, estos ultimos ofrecen licencias mas permisivas (Apache 2.0 y MIT) y documentacion completa, lo que los hace preferibles para cualquier uso en produccion.

## Limitaciones y advertencias

- Model card practicamente vacia: sin idiomas, dataset, metricas ni instrucciones de uso; no se puede verificar que el fine-tune haya preservado las capacidades del base.
- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 5.273, por lo que el modelo esta a medio entrenar y su comportamiento puede ser inestable.
- Riesgo de alucinacion: inherente a los modelos de 3B; sin evaluacion no se puede descartar que el fine-tune lo agrave.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que se desconoce.
- Licencia llama3.2: permite uso comercial con restricciones (politica de uso aceptable, obligaciones de atribucion y limite de 700 millones de usuarios mensuales para titulares de la licencia), pero el caracter experimental del checkpoint desaconseja su uso en produccion.
- Sin cuantizaciones publicadas ni plantilla de chat documentada: requiere trabajo adicional para desplegarlo con llama.cpp, Ollama o vLLM.
- Cero descargas y cero interacciones: no hay evidencia de la comunidad sobre su calidad o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2000.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento (rama repro/srreal): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
