# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2000.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2000.5248 es un ajuste fino (fine-tune) experimental del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 2.000 de un schedule de 5.248 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsiwm, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del repositorio sugiere un trabajo de investigacion sobre "experiencia imaginada" (imagined experience), probablemente en el contexto de agentes que aprenden en entornos simulados como WebShop.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: 3.606.752.256 parametros en formato safetensors, lo que lo situa en la categoria de modelos pequenos aptos para hardware de consumo. El repositorio ocupa 7,2 GB, coherente con pesos en precision de 16 bits. No se publican detalles sobre el dataset de ajuste, el objetivo de entrenamiento ni metricas de evaluacion; la model card se limita a indicar el paso de entrenamiento y que el estado del optimizador permanece en la maquina de entrenamiento, no en el repositorio.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigacion reproducible (incluye configuracion exacta, hashes del dataset y commit de git en la carpeta resume/), no de un modelo listo para produccion. Resulta util para quien quiera reproducir o inspeccionar el experimento, pero no para despliegues comerciales sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma que este fine-tune lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El fine-tune no modifica la topologia del modelo base; solo actualiza los pesos mediante entrenamiento adicional. El checkpoint publicado corresponde al paso 2.000 de un schedule de 5.248 pasos, con un tamano de batch aparente de 4 (bs4 en el nombre) y una variante de entrenamiento etiquetada como IWM (probablemente "imagined world model" o similar, dado el contexto del repositorio imagined-experience).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card unicamente indica que la carpeta resume/ contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. El nombre incluye referencias a WebShop (entorno de compras simuladas para agentes) y a "IWMreal", lo que sugiere un ajuste orientado a tareas de agente en dicho entorno, pero no se aportan detalles verificables.

## Capacidades

- Generacion de texto y razonamiento basico, heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad de seguir instrucciones conversacionales, ya que parte de una variante Instruct.
- Posible especializacion en tareas de agente dentro de entornos tipo WebShop (navegacion, seleccion de productos, acciones multi-paso), segun sugiere el nombre del repositorio, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base Llama-3.2-3B-Instruct lo soporta, pero no hay evidencia de que se haya preservado tras el ajuste.
- Capacidades multilingues: no disponibles; el modelo base soporta varios idiomas, pero no se especifica para este checkpoint.
- Modo thinking, vision o audio: no disponible; no se mencionan en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint incluye configuracion, hashes y commit en resume/, lo que permite replicar el entrenamiento y comparar el paso 2.000 con otros checkpoints de la misma ejecucion.
- Estudio de la evolucion del entrenamiento: al ser un checkpoint intermedio, sirve para analizar como cambian las capacidades del modelo a lo largo del schedule (por ejemplo, comparando el paso 2.000 con el modelo base y con el checkpoint final).
- Evaluacion de tecnicas de "imagined experience" en agentes: si el experimento se centra en aprendizaje por experiencia simulada, este modelo puede usarse como baseline en entornos WebShop para medir la mejora frente al modelo base.
- Prototipado de agentes de compra simulada: en un entorno controlado, se podria probar el modelo como policy para tareas de navegacion y seleccion de productos, siempre con evaluacion adicional.
- Analisis de estabilidad del fine-tune: comparar las respuestas de este checkpoint con las del Llama-3.2-3B-Instruct original para detectar deriva (drift) o degradacion de capacidades generales.
- Docencia y formacion: util como ejemplo practico de fine-tune de un modelo pequeno con licencia Llama 3.2 y publicacion de artefactos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (aunque no se publican cuantizaciones oficiales, se podrian generar con herramientas estandar).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (RTX 3070/4060 Ti en adelante) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes; al no haber GGUF oficial, la conversion corre a cargo del usuario.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend, pero al ser un modelo de 3B se esperan decenas de tokens por segundo en GPU de consumo y cientos en A100/H100 con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2000.5248 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en codigo |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia MIT y contexto largo |

La comparativa se basa en caracteristicas generales de los modelos citados; no se dispone de datos de rendimiento de este fine-tune para comparar numericamente.

## Limitaciones y advertencias

- No se han publicado evaluaciones: se desconoce si el fine-tune degrada las capacidades del modelo base (razonamiento, codigo, matematicas) o si introduce sesgos nuevos.
- Es un checkpoint intermedio (paso 2.000 de 5.248): no representa el resultado final del entrenamiento y puede estar en una fase de convergencia incompleta.
- Riesgo de alucinacion: inherente a los modelos de 3B, y potencialmente mayor si el ajuste se ha centrado en un dominio estrecho como WebShop.
- Idiomas soportados no documentados: no hay garantia de que el multilingueismo del modelo base se preserve.
- Contexto no confirmado: aunque el modelo base soporta 128.000 tokens, no se especifica si este fine-tune mantiene dicha ventana.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia comunitaria de Llama 3.2, que incluye restricciones de escala (por ejemplo, clausulas para mas de 700 millones de usuarios mensuales) y obligaciones de atribucion.
- Sin cuantizaciones oficiales ni pipeline declarado: el despliegue requiere conversion manual y validacion propia.
- Procedencia experimental: el autor no ofrece garantias de soporte, mantenimiento ni calidad; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento (mencionado en la model card): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
