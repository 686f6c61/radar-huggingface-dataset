# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4000.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 4.000 de un calendario de 5.248 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsiwm, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del modelo sugiere que el entrenamiento esta orientado a la tarea WebShop, un entorno de compra simulada en el que un agente debe navegar por un catalogo y ejecutar acciones para adquirir productos. El sufijo IWM podria corresponder a un mecanismo de "imagined world model" (modelo del mundo imaginado), coherente con el nombre del repositorio (imagined-experience), aunque esta interpretacion no se confirma en la model card.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con una model card minima que solo documenta el origen del checkpoint. No incluye informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni capacidades especificas. Es relevante unicamente como material de reproduccion para quien siga la linea de trabajo del autor, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint publicado no modifica la arquitectura; solo contiene pesos ajustados. El repositorio ocupa 7,2 GB, lo que es consistente con pesos en precision bf16/fp16 (aproximadamente 2 bytes por parametro) mas posibles ficheros auxiliares.

El entrenamiento consistio en un ajuste fino supervisado (o un esquema de aprendizaje por refuerzo/imaginacion, dado el nombre del repositorio) sobre la tarea WebShop, con batch size 4 (bs4 en el nombre) y un calendario total de 5.248 pasos. El checkpoint publicado corresponde al paso 4.000, es decir, aproximadamente el 76 % del entrenamiento planificado. La model card indica que solo se publican los pesos: el estado del optimizador permanece en la maquina de entrenamiento, y el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones conversacionales (el modelo base esta ajustado con instrucciones).
- Razonamiento multi-paso orientado a agentes, presumiblemente entrenado para la tarea WebShop (navegacion por catalogo, seleccion de productos, ejecucion de acciones).
- Soporte de tool calling y function calling: no confirmado para este fine-tune; el modelo base Llama-3.2-3B-Instruct lo soporta oficialmente, pero el ajuste puede haber alterado este comportamiento.
- Capacidades multilingues: no disponibles; el modelo base cubre ocho idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), pero no se documenta su preservacion tras el fine-tune.
- Modo thinking, vision o audio: no disponible; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o comparar la evolucion del entrenamiento en el paso 4.000 frente a otros checkpoints del mismo calendario, usando la configuracion del directorio `resume/`.
- Evaluacion de agentes en WebShop: el modelo puede emplearse como politica de agente en el entorno WebShop para medir tasas de exito en tareas de compra simulada, comparando con el modelo base sin ajustar.
- Estudio de "world models" en agentes: si el sufijo IWM corresponde a un modelo del mundo imaginado, el checkpoint sirve para analizar como el ajuste afecta a la planificacion interna del agente en entornos de recompensa escasa.
- Linea base para ablation studies: al ser un checkpoint intermedio con hiperparametros documentados (bs4, 5.248 pasos), es util como referencia en estudios que varian el numero de pasos o el tamano de batch.
- Analisis de degradacion de capacidades generales: permite medir cuanto del rendimiento original de Llama-3.2-3B-Instruct se conserva tras 4.000 pasos de ajuste especifico de tarea, un problema clasico de olvido catastrofico.
- Docencia y formacion: util como ejemplo practico de publicacion de checkpoints intermedios con trazabilidad de configuracion, hashes y commit de git para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos, 6-8 GB en total.
- VRAM estimada en cuantizacion de 4 bits (si se generan pesos GGUF): alrededor de 2 GB de pesos, 4-6 GB en total.
- GPU recomendadas: A100 40/80 GB, H100, L40S para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090, RTX 4080 para inferencia en precision completa o 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers (con accelerate), vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF. No se han publicado pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, checkpoint de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (128.000 con RoPE scaling) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones | 128.000 tokens | MIT | Hugging Face |

La comparacion con alternativas es limitada porque este checkpoint no publica metricas de rendimiento. Frente al modelo base, la diferencia principal es el ajuste especifico para WebShop; frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la licencia Llama 3.2 es mas restrictiva para uso comercial a gran escala que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.248, por lo que no representan el resultado final del entrenamiento.
- Sin evaluacion publicada: no hay benchmarks, curvas de aprendizaje ni metricas de la tarea WebShop que permitan validar su calidad.
- Model card minima: no se documentan datos de entrenamiento, composicion del dataset, hiperparametros ni tecnicas de alineacion.
- Riesgo de olvido catastrofico: un ajuste de 4.000 pasos sobre una tarea especifica puede degradar las capacidades generales e instruccionales del modelo base.
- Sesgos: no documentados; hereda los sesgos de Llama-3.2-3B-Instruct y los del dataset de WebShop.
- Alucinacion: no evaluada; el ajuste en un entorno de agente puede incrementar la generacion de acciones invalidas fuera del dominio de entrenamiento.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, atribucion y politicas de uso aceptable; conviene revisarlas antes de cualquier despliegue.
- Cero adopcion: sin descargas ni likes, no hay evidencia de validacion por parte de la comunidad.
- Uso previsto: investigacion y reproduccion; no es un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
