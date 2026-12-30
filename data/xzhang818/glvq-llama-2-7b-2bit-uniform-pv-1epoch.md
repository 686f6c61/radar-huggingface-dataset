# xzhang818/GLVQ-Llama-2-7B-2bit-Uniform-PV-1epoch

## Resumen

GLVQ-Llama-2-7B-2bit-Uniform-PV-1epoch es una version cuantizada a 2 bits de Llama 2 7B, desarrollada por el usuario xzhang818 mediante la tecnica GLVQ (Generalized Lloyd Vector Quantization). El modelo parte de meta-llama/Llama-2-7b-hf y aplica una cuantizacion uniforme de 2 bits por vector, entrenada durante 1 epoca, con el objetivo de reducir drasticamente la huella de memoria de un modelo de 7.000 millones de parametros.

El repositorio pesa 2,2 GB, lo que supone una compresion aproximadamente 6 veces menor que los pesos en BF16 del Llama 2 7B original, manteniendo 1.907.690.304 parametros. Es relevante ahora porque ejemplifica el interes de la comunidad por cuantizaciones extremas (por debajo de 4 bits) combinadas con kernels C++ personalizados, orientadas a despliegues en GPUs de consumo.

El modelo esta pensado exclusivamente para text completion y requiere el codigo de GLVQ para cargar los pesos, ya que no utiliza los formatos GGUF ni safetensors estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLaMA 2, decoder-only), cuantizacion GLVQ uniforme de 2 bits |
| Parametros totales | 1.907.690.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (incluyendo el prompt, segun la model card) |
| Tipos de cuantizacion | Uniforme 2-bit por vector (GLVQ), con etiqueta 8-bit en el Hub |
| Idiomas soportados | no disponible (heredados del Llama 2 base) |
| Licencia | Llama 2 Community License Agreement |
| Formato de pesos | safetensors (cargables mediante kernel.GLVQForCausalLM) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Transformer decoder-only de Llama 2 7B con 32 capas de atencion multi-cabeza con RoPE y FFN con SwiGLU. Sobre esta arquitectura se aplica una cuantizacion GLVQ: una cuantizacion vectorial uniforme de 2 bits por grupo, con centroides aprendidos, orientada a minimizar el error de reconstruccion de los pesos. El proceso de ajuste de centroides se llevo a cabo durante 1 epoca (prefijo "PV-1epoch", probablemente "preparacion de vectores" en 1 epoca).

No se informa del numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u other post-entrenamiento, dado que la cuantizacion se realiza sobre los pesos preentrenados de Llama 2 7B. Tampoco se especifica el tamano de vector ni el numero de centroides por vector. El repo no emplea quiet_quant ni AWQ; la inferencia requiere el kernel C++ del repositorio GLVQ.

## Capacidades

- Generacion de texto y text completion (la model card indica explicitamente que es solo para completion).
- Razonamiento general y respuesta a preguntas en formato de prompt continuado.
- Capacidades heredadas de Llama 2 7B (codigo, matematicas) potencialmente degradadas por la cuantizacion a 2 bits.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y multi-step reasoning: no disponible (modelo base sin fine-tuning instructivo).
- Capacidades multilingues: no disponibles en la ficha; dependen de Llama 2 base.
- Ventana de contexto maxima: 4.096 tokens incluyendo el prompt.

## Casos de uso

- Ejecucion en GPU de consumo: con 1.907.690.304 parametros cuantizados a 2 bits, los pesos ocupan aproximadamente 0,48 GB en el disco logico (el repo completo pesa 2,2 GB incluyendo tokenizer y posibles ficheros auxiliares), lo que permite cargar el modelo en tarjetas con 4-6 GB de VRAM.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar la perdida de calidad al pasar de 4 bits a 2 bits con GLVQ frente a otros metodos (GPTQ, AWQ, quip#).
- Inferencia de bajo consumo energetico en edge: en escenarios con NVIDIA Jetson (SM80+ en orin) el modelo puede ejecutarse con kernels propios, integrable en aplicaciones de generacion de texto continuo.
- Prototipado de aplicaciones de completion: autocompletado en editores o herramientas de generacion de texto con presupuesto de memoria reducido.
- Comparacion de kernels C++ personalizados: el ejemplo de `kernel.GLVQForCausalLM` permite integrar el modelo en pipelines propios sin depender de transformers standard.
- Benchmark de reconstruccion de pesos: util para medir el error de cuantizacion por capa respecto a Llama 2 7B en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB para los pesos cuantizados a 2 bits; con activaciones y KV cache, se puede ejecutar en GPUs con 4-6 GB de VRAM (estimacion basada en el tamano del modelo, no documentada).
- GPU recomendadas: NVIDIA con compute capability SM80 o superior (A100, H100, RTX 3090, RTX 4090), segun indica la model card.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM y SM80+.
- Opciones de despliegue: exclusivamente mediante el repositorio GLVQ (kernels C++ con nvcc). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Entorno: Linux, Python 3.12, CUDA con nvcc, compilador C++, soporte BF16 en la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLVQ-Llama-2-7B-2bit-Uniform-PV-1epoch | 1.907.690.304 | 4.096 tokens | 2 bits (GLVQ) | Llama 2 | HF (0 descargas) |
| Llama-2-7b-hf (base) | 7B | 4.096 tokens | BF16 | Llama 2 | HF oficial |
| Llama-2-7B 4-bit (GPTQ/AWQ) | 7B | 4.096 tokens | 4 bits | Llama 2 | multiples repos comunidad |
| Llama-2-7B 2-bit (QuIP#) | 7B | 4.096 tokens | 2 bits | Llama 2 | repos academicos |

No se dispone de resultados comparativos de benchmarks entre estos modelos para esta ficha.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada significativamente la calidad de generacion frente al modelo en BF16; la magnitud de la perdida no esta documentada.
- El modelo es de completado de texto, no instructivo; no esta optimizado para dialogos ni instrucciones.
- La ventana de contexto maxima es de 4.096 tokens incluyendo el prompt.
- Riesgo elevado de alucinacion y repeticion por degradacion de pesos cuantizados.
- No se documentan sesgos especificos; hereda los sesgos de Llama 2 base.
- Restricciones de licencia: Llama 2 Community License Agreement, con limitaciones de uso comercial (por ejemplo, grupos con mas de 700 millones de usuarios mensuales) y requiere aceptar los terminos de Meta.
- Requiere compilacion del repositorio GLVQ con nvcc y una GPU SM80+; no funciona en CPU ni en GPUs antiguas.
- El repo tiene 0 descargas y 1 like, lo que indica ausencia de validacion de la comunidad.
- No se garantiza compatibilidad con transformers, vLLM u otros motores estandar.

## Enlaces

- Hugging Face: https://huggingface.co/xzhang818/GLVQ-Llama-2-7B-2bit-Uniform-PV-1epoch
- Codigo GLVQ: https://github.com/xzhang9308/GLVQ
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
