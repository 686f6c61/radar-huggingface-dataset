# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre indica que se trata de un checkpoint intermedio de un entrenamiento orientado a WebShop, un entorno de benchmark para agentes que deben navegar una tienda online simulada y completar tareas de compra. El sufijo "MemoSim" apunta a una variante de memoria o similitud de experiencias, y "ILSR" probablemente a un esquema de aprendizaje por imitacion con refuerzo (imitation learning / self-reward), aunque el autor no lo detalla en la model card.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros (3.212.749.824 exactos segun los pesos en safetensors), un transformer decoder-only con atencion por grupos (GQA) y ventana de contexto de 128.000 tokens en su version original. El checkpoint publicado corresponde al paso 2.500 de un total de 5.053, por lo que es un estado intermedio y no el resultado final del entrenamiento. El repositorio pesa 12,9 GB, coherente con pesos en precision completa o bfloat16.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card tecnica mas alla de una nota sobre el paso de entrenamiento y sin resultados de evaluacion publicados. Resulta util como referencia para quienes reproducen experimentos de agentes en WebShop con Llama 3.2, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basado en meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Licencia comunitaria de Llama 3.2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion por grupos (GQA) y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con datos multilingues y ajustado con RLHF para instrucciones, pero no se dispone de detalles sobre la composicion del dataset original en la informacion proporcionada.

El ajuste fino lo realizo patrickamadeus sobre el repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, con identificador de ejecucion NR_RUN=srrwsmemoq y brazo MemoSim. El checkpoint corresponde al paso 2.500 de un total de 5.053, con tamano de batch 4 (bs4) y una estrategia denominada ILSR en el nombre del modelo. El repositorio incluye un directorio resume/ con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git, pero el autor no publica en la model card el numero de tokens vistos, la composicion del dataset ni si hubo RLHF o DPO adicionales. Los pesos se distribuyen sin estado del optimizador, que permanece en la maquina de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato conversacional, ya que el punto de partida es la variante Instruct.
- Razonamiento multi-paso y uso de herramientas, presumiblemente reforzado por el entrenamiento en el entorno WebShop (navegacion de una tienda online simulada, busqueda de productos, seleccion de opciones y compra).
- Capacidad de operar como agente en entornos con acciones discretas y observaciones textuales, segun el proposito declarado del proyecto imagined-experience.
- Soporte multilingue: no disponible en la informacion proporcionada; el modelo base Llama 3.2 declara oficialmente ocho idiomas, pero no se confirma que el fine-tune los conserve.
- Modo thinking, vision o audio: no disponible; no se documentan capacidades multimodales.

## Casos de uso

- Reproduccion de experimentos de agentes en WebShop: el checkpoint permite retomar el entrenamiento en el paso 2.500 o evaluar el comportamiento intermedio del agente en tareas de compra simulada, util para estudiar la curva de aprendizaje frente al checkpoint final.
- Investigacion en aprendizaje por imitacion y refuerzo: el nombre ILSR y la estructura del repositorio sugieren un pipeline de entrenamiento de agentes; el modelo sirve como punto de comparacion entre brazos experimentales (MemoSim frente a otras variantes).
- Evaluacion de estrategias de memoria en agentes: el sufijo MemoSim apunta a un mecanismo de memoria o similitud de experiencias; el modelo permite medir como afecta ese diseno al exito en tareas de navegacion de varios pasos.
- Generacion de trayectorias sinteticas para entrenamiento: un agente ajustado en WebShop puede producir secuencias de acciones y observaciones que alimenten posteriores etapas de imitacion o filtrado de datos.
- Prototipado de asistentes de compra conversacionales: con 3.200 millones de parametros cabe en GPUs de consumo, lo que permite montar demos locales de un asistente que busca productos, compara opciones y simula una compra.
- Base para fine-tunes posteriores en dominios de e-commerce: al partir de Llama 3.2 3B Instruct con licencia comunitaria, se puede reajustar con datos propios de catalogo y atencion al cliente sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WebShop (tasa de exito, recompensa media, pasos por episodio) ni evaluaciones estandar como MMLU, HumanEval o GSM8K, ni comparaciones con el checkpoint final del mismo entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en bfloat16 o fp16 (3.212.749.824 parametros x 2 bytes), unos 3,5 GB en cuantizacion de 8 bits y alrededor de 2 GB en 4 bits, mas el espacio para la cache KV segun la longitud de contexto.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S o RTX 6000 Ada para despliegues con contexto largo y concurrencia; RTX 4090, RTX 4080 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al publicarse solo en safetensors, para llama.cpp u Ollama habria que convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de un fine-tune para WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base original con RLHF de Meta |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (hasta 131.072 con RoPE) | Apache 2.0 | Hugging Face | Alternativa densa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.800 millones | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con contexto largo y licencia MIT |

La comparacion de rendimiento con estos modelos no es posible porque el checkpoint no publica metricas. Frente al modelo base, la diferencia esperable esta en el dominio de agentes WebShop, no en capacidades generales.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.500 de 5.053, por lo que no representa el resultado final del entrenamiento y su rendimiento puede ser inferior al del checkpoint completo.
- Ausencia de evaluacion: no hay benchmarks ni metricas de WebShop publicadas, lo que impide verificar la calidad del ajuste.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de Llama 3.2, no documentados en esta ficha.
- Riesgo de alucinacion: como todo modelo generativo de 3.000 millones de parametros, puede inventar productos, precios o pasos de navegacion, especialmente en entornos simulados fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no se confirma la ventana de contexto efectiva tras el fine-tune ni los idiomas soportados; el entrenamiento en WebShop es probablemente en ingles.
- Restricciones de licencia: la licencia comunitaria de Llama 3.2 exige aceptar los terminos de Meta, incluye clausulas de uso aceptable y obligaciones de atribucion ("Built with Llama"); el uso comercial esta permitido con condiciones, pero conviene revisar el texto completo.
- Caveat para produccion: con cero descargas y sin model card tecnica, el modelo no ha sido validado por la comunidad; no se recomienda su uso en produccion sin una evaluacion propia.
- El estado del optimizador no se distribuye, lo que limita la reanudacion exacta del entrenamiento a partir de este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia del benchmark): https://github.com/princeton-nlp/WebShop
