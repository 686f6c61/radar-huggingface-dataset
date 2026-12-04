# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3000.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3000.5474 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea de agente WebShop, un entorno de compra simulada donde el modelo debe navegar un catalogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. El modelo se entrena con la metodologia Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558) y los datos del dataset osunlp/early-experience, combinando filas de demostracion experta con filas de auto-reflexion.

Se trata de un checkpoint intermedio: los pesos corresponden a la actualizacion 3.000 de un calendario de 5.474 actualizaciones, es decir, aproximadamente 0,55 epocas sobre 21.894 filas de entrenamiento. El autor reporta una tasa de exito del 22,7% en un conjunto de prueba de 256 episodios generados con la validacion de verl-agent sobre un catalogo de 1.000 productos.

Por su naturaleza, no es un modelo de proposito general sino un artefacto de investigacion para evaluar recetas de aprendizaje por experiencia temprana en agentes. Su relevancia es acotada: sirve como referencia reproducible de un pipeline de SFT completo sobre Llama 3.2 3B con DeepSpeed ZeRO-2 en 4 GPU A100 de 40 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros con atencion causal estandar y RoPE. El ajuste fino es completo (todos los parametros, sin LoRA), en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB en paralelo de datos con DeepSpeed ZeRO-2. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, calendario coseno con 3% de warmup y semilla 0. El tamano de lote es de 4 filas por actualizacion (una por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

Los datos provienen del dataset osunlp/early-experience, carpeta webshop/: 15.678 filas de demostracion experta provenientes de las demostraciones humanas publicadas y 6.216 filas de auto-reflexion del propio release, sumando 21.894 filas de entrenamiento. La perdida se calcula sobre cada turno del asistente en filas multi-turno. El checkpoint publicado corresponde a la actualizacion 3.000 de 5.474 programadas, con checkpoints intermedios cada 500 actualizaciones. La evaluacion se realiza sobre 256 episodios generados con la validacion de verl-agent (semillas 1000+), catalogo de 1.000 productos, objetivos sinteticos, maximo 15 pasos, temperatura 0,4 y top-p 1,0.

## Capacidades

- Navegacion de entornos WebShop: busqueda de productos, seleccion de opciones y finalizacion de compras dentro del simulador.
- Razonamiento multi-paso orientado a objetivos de compra en lenguaje natural.
- Generacion de texto conversacional heredada del modelo base Llama 3.2 3B Instruct.
- Soporte de tool calling: no verificado en la informacion proporcionada para este checkpoint.
- Capacidades multilingues: no documentadas; el ajuste se realiza sobre un dataset en ingles.
- Modo de reflexion: el entrenamiento incorpora filas de auto-reflexion, por lo que el modelo ha visto trayectorias con analisis posterior a la accion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por experiencia temprana: el checkpoint sirve como punto de comparacion reproducible para recetas de ILSR (imitation learning with self-reflection) sobre Llama 3.2 3B, con hiperparametros y datos documentados.
- Evaluacion de agentes en WebShop: permite medir tasas de exito en el entorno estandar de osunlp con la configuracion de verl-agent, facilitando comparaciones entre variantes de datos y schedules.
- Baseline para ajustes finos de agentes: al ser un fine-tune completo sobre un modelo Instruct, se puede usar como inicializacion para experimentos posteriores con mas datos o RL.
- Analisis de auto-reflexion: las filas de reflexion mezcladas con expertas permiten estudiar como afecta la inclusion de trazas reflexivas al comportamiento del agente en tareas de compra.
- Reproduccion de pipelines de entrenamiento: la model card detalla framework (LlamaFactory), hardware, optimizador y semillas, lo que facilita replicar el setup en clústeres con 4 GPU A100.
- Estudio de checkpoints intermedios: al publicarse en la actualizacion 3.000 de 5.474, es util para analizar la evolucion del rendimiento a lo largo del entrenamiento y el efecto de parar antes de completar el schedule.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito WebShop | 22,7% | Checkpoint en actualizacion 3.000; 256 episodios, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantizacion no documentada por el autor, estimaciones a partir del tamano).
- GPU recomendadas: A100 40 GB (usada en entrenamiento), H100, L40S o RTX 4090 para inferencia.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 o superiores con cuantizacion; en bf16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2 3B, aunque la cuantizacion a GGUF requeriria conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3000.5474 | 3,6 B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de osunlp/early-experience | no disponible | no disponible | Agente WebShop | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de tasas de exito.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden a la actualizacion 3.000 de 5.474, por lo que el modelo no ha completado el schedule de entrenamiento y su rendimiento no representa el maximo de la receta.
- Evaluacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo conjunto de prueba, lo que infla la puntuacion reportada.
- Dominio estrecho: el ajuste esta especializado en WebShop y puede degradar capacidades generales del modelo base fuera de ese entorno.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones o productos inexistentes en el catalogo; en WebShop esto se traduce en episodios fallidos.
- Sesgos: no documentados por el autor; el dataset de demostraciones humanas puede introducir sesgos de seleccion de productos.
- Idioma: el entrenamiento se realiza sobre datos en ingles; el rendimiento en castellano no esta verificado.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones de escala (usuarios mensuales) y obligaciones de atribucion.
- Sin garantias de produccion: es un artefacto de investigacion con 29 descargas y sin pipeline declarado; no se recomienda su uso directo en sistemas de atencion al cliente o compras reales sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3000.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de la metodologia: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Entorno WebShop: no disponible en la informacion proporcionada
- Repositorio verl-agent: no disponible en la informacion proporcionada
