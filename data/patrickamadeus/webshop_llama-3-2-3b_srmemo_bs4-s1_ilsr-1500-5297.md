# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.1500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.1500.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigacion ligado al repositorio github.com/patrickamadeus/imagined-experience, en el que se entrena al modelo sobre el entorno WebShop (un benchmark de compra de productos en tienda web simulada) con una variante de entrenamiento identificada como "SRmemo" y tamano de batch 4, semilla 1.

El checkpoint corresponde al paso 1.500 de un schedule total de 5.297 pasos, por lo que no es un modelo final sino un estado intermedio de un entrenamiento en curso. El autor solo publica los pesos, no el estado del optimizador, y adjunta en la carpeta `resume/` la configuracion exacta de entrenamiento, hashes del dataset y el commit de git empleado. Su interes es, por tanto, de caracter experimental y reproducible para investigacion en agentes que interactuan con entornos web, no como modelo de proposito general listo para produccion.

Arquitectura y tamano heredan directamente de Llama 3.2 3B Instruct: un transformer denso de aproximadamente 3.606 millones de parametros (segun los safetensors publicados), con licencia Llama 3.2 y pesos en formato safetensors. No se dispone de informacion adicional sobre hiperparametros, dataset exacto ni evaluacion en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer denso con atencion causal estandar y 3.606 millones de parametros. El checkpoint publicado es el resultado de un ajuste fino supervisado (o de un esquema de aprendizaje por refuerzo, segun sugieren las siglas ILSR del nombre) sobre el entorno WebShop, un benchmark de compra de productos en el que el agente debe navegar por una tienda web simulada, buscar articulos y seleccionar el producto correcto.

Segun la model card, el checkpoint corresponde al paso 1.500 de un schedule de 5.297 pasos, dentro de la ejecucion identificada como `srrwsmemo_s1`, con brazo `SRmemo` y rama `repro/srreal` del repositorio imagined-experience. El tamano de batch indicado en el nombre es 4. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que solo se publican los pesos y que el estado del optimizador permanece en la maquina de entrenamiento; la carpeta `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Generacion de texto y razonamiento basico heredados de Llama 3.2 3B Instruct.
- Interaccion con entornos web simulados: el ajuste sobre WebShop sugiere capacidad para seguir instrucciones de navegacion, buscar productos y emitir acciones dentro de una tienda simulada.
- Razonamiento multi-paso orientado a agentes, presumiblemente reforzado por el esquema de entrenamiento ILSR.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingues del modelo base (no verificadas ni declaradas para este checkpoint).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking) en la informacion disponible.

## Casos de uso

- Investigacion en agentes web: el checkpoint sirve para reproducir y comparar el esquema de entrenamiento SRmemo sobre WebShop, ya que incluye configuracion e hashes del dataset en `resume/`.
- Experimentos de aprendizaje por refuerzo o ajuste supervisado: util como estado intermedio (paso 1.500 de 5.297) para estudiar curvas de aprendizaje y estabilidad del entrenamiento.
- Evaluacion de agentes de compra simulada: permite medir la tasa de exito en tareas de seleccion de producto dentro del entorno WebShop.
- Baseline para comparativas de metodos de memoria o refuerzo: al estar etiquetado con brazo y rama concretos, facilita comparaciones controladas frente a otros checkpoints del mismo repositorio.
- Reproducibilidad de experimentos: la inclusion de hashes y commit de git permite replicar el entrenamiento en otras maquinas.
- Estudio de degradacion o catastrophic forgetting: al ser un ajuste sobre un entorno muy especifico, permite analizar como evoluciona el rendimiento general del modelo base tras el fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 sin problemas; RTX 4060 Ti 16 GB o superiores para cuantizaciones.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion y 16 GB o mas en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se respete la licencia Llama 3.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3.606 M | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros y contexto porque no hay benchmarks publicados para este checkpoint. Frente al modelo base, este checkpoint anade el ajuste sobre WebShop pero pierde la garantia de rendimiento general del original; frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de evaluacion publica.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.500 de 5.297, por lo que no representa el resultado final del entrenamiento y su rendimiento puede ser suboptimo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en WebShop ni en tareas generales.
- Riesgo de sobreajuste al entorno WebShop y de degradacion en tareas generales tras el fine-tuning.
- Riesgo de alucinacion heredado del modelo base, potencialmente agravado por el ajuste a un dominio muy concreto.
- Idiomas soportados no declarados; se asume el comportamiento multilingue del modelo base, sin verificacion.
- Licencia Llama 3.2: uso comercial permitido bajo los terminos de la licencia de Meta, con obligaciones de atribucion y restricciones de uso aceptable.
- Sin garantias de soporte ni mantenimiento por parte del autor; 0 descargas y 0 likes en el momento de la consulta.
- El estado del optimizador no se publica, lo que limita la reanudacion exacta del entrenamiento desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.1500.5297
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
