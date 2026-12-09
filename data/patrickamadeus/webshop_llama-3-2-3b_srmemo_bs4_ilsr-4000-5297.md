# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4000.5297 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct desarrollado por el usuario patrickamadeus dentro del repositorio imagined-experience, un proyecto de investigacion sobre agentes que aprenden de experiencia simulada. El modelo esta especializado en la resolucion de tareas del benchmark WebShop, un entorno de compra online donde un agente debe navegar un catalogo, buscar productos y completar pedidos a partir de instrucciones en lenguaje natural.

El checkpoint corresponde al paso 4.000 de un calendario de 5.297 actualizaciones del optimizador (aproximadamente 0,76 epocas sobre 21.185 filas), por lo que se trata de una instantanea intermedia y no de un modelo final convergido. La etapa combina 15.678 filas expertas publicadas por el proyecto Early Experience (osunlp) con 5.507 filas de reflexion generadas por el propio Llama-3.2-3B-Instruct a partir de resultados de simulacion con un modelo del mundo basado en Qwen3.8-27B.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye configuracion, hashes de dataset y commit de git en la carpeta resume/) que demuestra una receta de entrenamiento con memoria y reflexion para agentes web, no un modelo de proposito general. Con 3.212.749.824 parametros y una ventana de entrenamiento de 4.096 tokens, hereda la arquitectura y licencia Llama 3.2 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, ajuste fino completo) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles (el modelo base Llama 3.2 soporta varios idiomas, pero no se detalla en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, calendario coseno con un 3% de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso de optimizador.

La innovacion metodologica esta en la composicion del dataset: la etapa ILSR mezcla 15.678 filas expertas del split Early Experience de WebShop (osunlp/early-experience, fichero webshop/expert_sft.jsonl) con 5.507 filas de reflexion escritas por el propio Llama-3.2-3B-Instruct a partir de resultados de la simulacion MemoSim r2, en la que un modelo del mundo basado en Qwen3.8-27B genera las transiciones del entorno. Las filas de reflexion fueron remuestreadas y filtradas segun la decision D-108 del proyecto. No se menciona uso de RLHF ni DPO; el entrenamiento es SFT supervisado puro con datos aumentados por reflexion.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecucion de tareas de agente web en el entorno WebShop: busqueda de productos, navegacion por el catalogo y seleccion de articulos a partir de instrucciones en lenguaje natural.
- Generacion de trazas de reflexion sobre resultados de episodios previos (capacidad inducida por las filas de reflexion del dataset).
- Seguimiento de instrucciones multi-turno dentro de la ventana de 4.096 tokens.
- Soporte de tool calling y function calling: no confirmado de forma especifica para este ajuste; el modelo base lo soporta, pero la model card no lo detalla.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Investigacion en agentes web: reproduccion de los experimentos del repositorio imagined-experience para estudiar el efecto de la memoria y la reflexion en el exito de tareas de compra online. El checkpoint intermedio permite analizar la curva de aprendizaje en el paso 4.000 de 5.297.
- Evaluacion de recetas de aumento de datos: comparar el rendimiento del ajuste con filas expertas solas frente a la mezcla con filas de reflexion generadas por el propio modelo, usando el mismo seed y configuracion.
- Agente de compras simulado en entornos controlados: el modelo puede navegar catalogos sinteticos de 1.000 productos y emitir acciones de busqueda y seleccion, adecuado para pruebas de pipelines de agentes antes de desplegar en produccion.
- Generacion de datos sinteticos de interaccion: usar el modelo para producir trazas de navegacion y reflexiones que alimenten posteriores etapas de entrenamiento o evaluacion de otros agentes.
- Baseline para comparativas academicas: servir como referencia de un ajuste fino de 3B parametros en WebShop frente a modelos mayores o a variantes con RL.
- Estudio de la degradacion por sobreajuste: al ser una instantanea a 0,76 epocas, permite analizar como evoluciona el rendimiento entre el paso 4.000 y el final del calendario.
- Prototipado de asistentes de compra con contexto corto: util en escenarios donde la instruccion y el estado del entorno caben en 4.096 tokens y no se requiere conocimiento general del mundo.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la evaluacion del autor en WebShop, con 256 episodios generados con el validador de verl-agent (semillas desde 1000, 1.000 productos, objetivos sinteticos), 15 pasos de interaccion y temperatura 0,4.

| Benchmark | Metrica | Resultado (paso 4.000 de 5.297) |
|---|---|---|
| WebShop | Success rate | 34,8 |
| WebShop | Score | 61,8 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y evaluacion por lotes; RTX 4090, RTX 3090 o L40S para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en bf16 (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM y TGI para servido con throughput alto; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repo. El repo solo contiene safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,21 B | 4.096 (entrenamiento) | success 34,8 / score 61,8 | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21 B | 128 K (nativo del base) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes de WebShop sobre Llama-3.2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria (ajustes especificos de WebShop) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.297, por lo que el modelo no ha completado el calendario de entrenamiento y su rendimiento puede no ser el final esperado.
- Especializacion estrecha: el ajuste esta orientado a WebShop; su rendimiento en tareas generales de texto, codigo o matematicas puede haberse degradado respecto al modelo base por el ajuste fino completo.
- Ventana de contexto limitada a 4.096 tokens durante el entrenamiento; secuencias mas largas pueden degradar la calidad aunque el base soporte contextos mayores.
- Riesgo de alucinacion: como todo modelo de 3B ajustado con SFT, puede inventar productos, precios o acciones no validas en el entorno; requiere validacion externa del estado.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad para este ajuste; hereda los sesgos del corpus de Llama 3.2 y de los datos de WebShop.
- Idiomas: la model card no especifica idiomas; el entrenamiento se realizo sobre datos en ingles de WebShop, por lo que el rendimiento en castellano no esta garantizado.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, la clausula de 700 millones de usuarios mensuales y obligaciones de atribucion con el texto "Built with Llama").
- Reproducibilidad parcial: el estado del optimizador no se incluye en el repo; solo estan los pesos y la configuracion en resume/, por lo que no se puede reanudar el entrenamiento exactamente desde este punto.
- Trazabilidad: el modelo tiene 30 descargas y 0 likes, sin pipeline declarado ni evaluacion externa; conviene tratarlo como artefacto de investigacion, no como modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Documentacion de referencia del proyecto: report/DESIGN.md, report/DECISIONS.md (D-107, D-108) y HF_UPLOAD.md en el repositorio anterior.
