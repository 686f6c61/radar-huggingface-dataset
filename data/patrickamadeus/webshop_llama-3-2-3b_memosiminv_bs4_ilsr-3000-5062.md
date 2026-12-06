# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3000.5062 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de proposito general nuevo, sino de un checkpoint intermedio de un experimento de investigacion sobre el entorno WebShop (un benchmark de compra interactiva en el que un agente debe navegar por una tienda web simulada para satisfacer peticiones de usuario). El nombre del repositorio codifica los detalles del experimento: brazo "MemoSimInv", batch size 4, esquema ILSR y paso 3.000 de un total de 5.062.

El modelo conserva la arquitectura y el tokenizador de Llama 3.2 3B Instruct, es decir, un transformer decoder-only denso de aproximadamente 3.210 millones de parametros, con licencia Llama 3.2. El ajuste se realizo sobre la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, y el autor indica que el estado del optimizador permanece en la maquina de entrenamiento, por lo que en el repositorio solo se publican los pesos.

Su relevancia es limitada fuera del contexto de investigacion: no es un modelo para produccion ni para uso general, sino un artefacto reproducible de un estudio empirico sobre agentes en entornos web. Resulta util para quien quiera replicar o analizar el experimento, no como sustituto de Llama 3.2 3B Instruct en tareas genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Llama 3.2 3B Instruct es de 128.000 tokens) |
| Tipos de cuantizacion | no disponible en el repositorio (al ser pesos safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | no disponible en la model card; hereda los del modelo base (multilingue, con enfasis en ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El fine-tune no modifica la topologia del modelo base; solo actualiza los pesos mediante entrenamiento supervisado sobre el entorno WebShop.

El entrenamiento forma parte de un experimento mas amplio identificado como run NR_RUN=srrwsmemoqinv, brazo MemoSimInv, sobre la rama repro/srreal del repositorio imagined-experience. Se utilizo un batch size de 4 y un esquema de 5.062 pasos, de los cuales este checkpoint corresponde al paso 3.000. El autor no detalla en la model card el numero de tokens vistos, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; indica unicamente que el directorio resume/ contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad pero no se expone en la ficha.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: navegacion por una tienda simulada, busqueda de productos y seleccion de articulos para satisfacer una peticion.
- Seguimiento de instrucciones multi-turno dentro de un episodio de interaccion.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente tras el fine-tune).
- Capacidades multilingues heredadas del modelo base, aunque el ajuste se centra en el dominio WebShop en ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Replicacion de experimentos de agentes web: sirve como checkpoint de referencia para reproducir los resultados del estudio imagined-experience en el paso 3.000 y comparar con otros brazos del mismo run.
- Analisis de aprendizaje intermedio: al ser un checkpoint a mitad de entrenamiento, permite estudiar la evolucion de las capacidades del agente entre el paso 3.000 y el 5.062.
- Investigacion en entornos simulados de compra: util para evaluar politicas de navegacion y seleccion de productos en WebShop sin depender de APIs externas.
- Generacion de lineas base para comparativas: sirve como punto de comparacion frente a Llama 3.2 3B Instruct sin ajustar en tareas de agente web.
- Docencia y formacion: ejemplo practico de fine-tuning de un modelo de 3B sobre un benchmark de agentes para cursos de aprendizaje por refuerzo o instruccion.
- Pruebas de infraestructura de despliegue: al ser un modelo de 3B en safetensors, permite validar pipelines de inferencia (vLLM, TGI, llama.cpp) con un checkpoint real de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion en WebShop ni en tareas estandar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contextos largos; RTX 4090, RTX 4080 o RTX 3090 para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3000.5062 | 3,21 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para este checkpoint. Frente a Llama 3.2 3B Instruct, la unica diferencia documentada es el ajuste sobre WebShop; frente a Qwen2.5-3B y Phi-3.5-mini, la licencia Llama 3.2 es mas restrictiva que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.062): no representa el modelo final del entrenamiento y su rendimiento puede ser inferior al del checkpoint completo.
- El ajuste esta especializado en el entorno WebShop; su comportamiento en tareas genericas puede degradarse respecto al modelo base.
- No se documentan sesgos especificos, pero hereda los del modelo base Llama 3.2, entrenado principalmente con datos en ingles.
- Riesgo de alucinacion en la generacion de acciones o productos inexistentes dentro del entorno simulado.
- No hay informacion sobre el dataset de entrenamiento ni sobre posibles filtrados de datos; la reproducibilidad depende del directorio resume/ del autor.
- La licencia llama3.2 impone restricciones para uso comercial y obliga a cumplir la politica de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se han publicado evaluaciones independientes ni resultados de benchmarks que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3000.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
