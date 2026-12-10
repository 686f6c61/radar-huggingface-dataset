# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.5297.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.5297.5297 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint derivado del modelo instruct de 3.000 millones de parametros de Meta, orientado a la tarea WebShop (entornos de compra simulada en los que un agente debe navegar por un catalogo y completar pedidos). El nombre del repositorio codifica los detalles del experimento: brazo SRmemo, tamano de batch 4, semilla 1, y el paso 5.297 de un schedule de 5.297 pasos.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2, con 3.606.752.256 parametros reales segun los pesos en safetensors, y hereda la ventana de contexto de 128.000 tokens del modelo base. La relevancia de este checkpoint es acotada: se publica como artefacto de reproducibilidad de un experimento de investigacion sobre memoria y experiencia imaginada en agentes, no como un modelo de proposito general. El repositorio incluye unicamente los pesos y una carpeta `resume/` con la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git del proyecto github.com/patrickamadeus/imagined-experience.

La ficha siguiente documenta lo que se puede verificar a partir de los metadatos y la model card. La informacion sobre datos de entrenamiento, benchmarks y comportamiento esta mayoritariamente ausente, por lo que se indica explicitamente como "no disponible" en cada caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 5.297 de 5.297 (checkpoint final del schedule) |
| Configuracion del run | NR_RUN=srrwsmemo_s1, brazo SRmemo, batch 4, semilla 1, rama repro/srreal |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2-3B-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste fino no modifica la topologia del modelo, solo los pesos. El autor no documenta en la model card ningun cambio estructural, adaptador LoRA ni modulo adicional; se trata de un fine-tuning completo del checkpoint instruct.

El entrenamiento se realizo sobre la tarea WebShop, un entorno de compra simulada en el que un agente recibe una instruccion en lenguaje natural y debe navegar por un catalogo web, seleccionar productos y finalizar la compra. El nombre del run (`SRmemo`, `bs4-s1`, `ILSR.5297.5297`) sugiere un experimento sobre memoria de estado o experiencia imaginada (imagined experience) con batch de 4 y semilla 1, ejecutado durante 5.297 pasos. La carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el modelo base. Tampoco se documenta ninguna innovacion tecnica de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, heredados de Llama 3.2-3B-Instruct.
- Navegacion de entornos web simulados y ejecucion de acciones de compra (tarea WebShop), que es el objetivo especifico del ajuste fino.
- Seguimiento de instrucciones multi-turno, segun el modelo base instruct.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; el modelo base lo soporta, pero no se confirma que el fine-tuning lo preserve.
- Capacidades de agente y razonamiento multi-paso: orientadas a la tarea WebShop; no se documenta un modo de pensamiento explicito.
- Capacidades multilingues: no disponibles; se heredan del modelo base, sin evaluacion en este checkpoint.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes web: el modelo sirve como checkpoint de referencia para reproducir el experimento `imagined-experience` y comparar el comportamiento del brazo SRmemo frente a otras variantes del mismo run.
- Evaluacion de memoria de agente en tareas de compra: permite medir como afecta la memoria de estado a la tasa de exito en WebShop con un modelo de 3.000 millones de parametros.
- Baseline de fine-tuning para entornos simulados: util para investigadores que quieran partir de un checkpoint ya entrenado en WebShop y aplicar sus propias variantes.
- Pruebas de reproducibilidad: la carpeta `resume/` con configuracion, hashes y commit permite replicar el entrenamiento en otra maquina, lo que lo hace adecuado para auditoria de experimentos.
- Prototipado de agentes de compra en entornos controlados: con 3.600 millones de parametros cabe en GPU de consumo y permite iterar rapidamente en laboratorio antes de escalar a modelos mayores.
- Estudio de sesgos y robustez en tareas de decision: al ser un modelo pequeno y de licencia abierta, es un sujeto manejable para analizar como el fine-tuning en una tarea estrecha altera el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WebShop (tasa de exito, recompensa media, pasos por episodio) ni evaluaciones en MMLU, HumanEval, GSM8K u otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas por el autor, pero generables con herramientas estandar).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en fp16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con pesos safetensors de Llama 3.2, aunque la conversion a GGUF requiere un paso previo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.5297.5297 | 3.606.752.256 | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas | Fine-tuning especifico para WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.752.896 | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base instruct de proposito general |
| Qwen2.5-3B-Instruct | 3.085.938.688 | 32.768 | Apache 2.0 | Hugging Face | Alternativa densa de tamano similar, contexto menor |
| Phi-3.5-mini-instruct | 3.821.000.000 | 128.000 | MIT | Hugging Face | Alternativa densa con contexto largo y licencia permisiva |

La comparacion con el modelo base es la mas relevante: este checkpoint anade especializacion en WebShop a costa de posibles regresiones en capacidades generales, algo que no se ha medido. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de evaluaciones publicadas en este checkpoint.

## Limitaciones y advertencias

- El modelo esta ajustado para una tarea muy estrecha (WebShop); su rendimiento fuera de ese entorno no esta documentado y probablemente degrade respecto al modelo base.
- No se han publicado evaluaciones de sesgos, alucinacion ni robustez para este checkpoint.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso o validacion por parte de la comunidad.
- Solo se publican los pesos; el estado del optimizador no esta incluido, por lo que reanudar el entrenamiento exactamente requiere reconstruirlo desde la configuracion de `resume/`.
- No se documentan los idiomas soportados ni el comportamiento multilingue tras el fine-tuning.
- El nombre del repositorio incluye la cadena `ILSR.5297.5297` sin explicacion en la model card; su significado no esta disponible.
- Al ser un checkpoint de investigacion, no hay garantia de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.5297.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
