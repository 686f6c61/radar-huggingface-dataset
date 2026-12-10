# yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-WebShop

## Resumen

OSCP-Qwen2.5-7B-Instruct-WebShop es un ajuste fino por refuerzo del modelo Qwen/Qwen2.5-7B-Instruct, desarrollado por Yaoyin Zhang y colaboradores (StepFun, Fudan University y University of Hong Kong) y publicado en el articulo arXiv:2612.13675. El modelo es una politica de agente entrenada especificamente para el benchmark WebShop, un entorno simulado de compra online donde el agente debe navegar por un catalogo, seleccionar productos y completar compras a partir de instrucciones en lenguaje natural.

La innovacion principal es el metodo OSCP (Ordered State-Change Prediction), que se combina con GRPO (Group Relative Policy Optimization) durante 160 iteraciones de entrenamiento por refuerzo. OSCP reutiliza las trayectorias exitosas recogidas durante el RL para extraer cambios de estado relevantes de la tarea (producto activo, opciones seleccionadas y compromiso de compra) y entrena al modelo para predecir esos cambios ordenados mediante una perdida auxiliar de entropia cruzada sobre tokens objetivo, sin necesidad de un modelo del mundo separado en inferencia.

El checkpoint liberado corresponde a la semilla de entrenamiento con mejor rendimiento (seed=1, paso 160) y alcanza un 78,2% de tasa de exito en 500 objetivos fijos de WebShop, con una puntuacion media de 87,54 sobre 100. Es un modelo de 7.615.616.512 parametros con licencia Apache 2.0, orientado exclusivamente a investigacion en agentes LLM y entornos simulados de comercio electronico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con GRPO + OSCP |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings heredado de Qwen2.5-7B-Instruct); evaluacion WebShop con max_prompt_length=4096 y max_response_length=512 |
| Tipos de cuantizacion | No especificados en la model card; el autor verifica carga en bfloat16 (~15 GB de VRAM) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 B de parametros. Sobre esa base se aplica un entrenamiento por refuerzo con GRPO combinado con la perdida auxiliar OSCP. Durante el RL se recogen trayectorias exitosas del entorno WebShop y se extraen de la sesion del entorno los cambios de estado ordenados relevantes para la tarea: producto activo, opciones seleccionadas y compromiso de compra. El modelo compartido se entrena para predecir esos cambios hasta completar la tarea, con una perdida auxiliar de entropia cruzada sobre tokens objetivo de coeficiente lambda = 0,01 y un presupuesto de M = 128 muestras por actualizacion.

El entrenamiento se ejecuta durante 160 actualizaciones en 8 GPUs, con la configuracion `oscp.targets=oscp_trace`, `oscp.coef=0.01` y `oscp.max_samples_per_update=128`. En inferencia, la politica genera acciones directamente a partir de las observaciones del entorno, sin consultas auxiliares de prediccion de estado ni modelo del mundo separado. La evaluacion formal del articulo usa vLLM con `do_sample=True, temperature=0.4, top_p=1.0, top_k=-1` (top-k desactivado), longitud maxima de respuesta de 512 tokens por turno, `max_steps=15` y `history_length=2`. El `generation_config.json` incluido conserva los valores por defecto de Qwen2.5-7B-Instruct (temperature=0.7, top_p=0.8, top_k=20), por lo que no reproduce las cifras reportadas sin ajustar la configuracion.

## Capacidades

- Generacion de texto y razonamiento orientado a la toma de decisiones secuencial en entornos simulados.
- Ejecucion de acciones de agente en WebShop: busqueda de productos, navegacion por resultados, seleccion de opciones y compra.
- Comprension de instrucciones de compra en lenguaje natural y traduccion a acciones sobre el entorno.
- Seguimiento de estado de la tarea a lo largo de episodios de hasta 15 pasos.
- Aprendizaje por refuerzo con senal de recompensa del entorno (GRPO) y prediccion auxiliar de cambios de estado (OSCP).
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es text-only.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking explicito: no documentado.

## Casos de uso

- Investigacion en aprendizaje por refuerzo de agentes LLM: el checkpoint sirve como referencia reproducible del metodo OSCP sobre WebShop, con scripts de entrenamiento y evaluacion liberados en GitHub para comparar variantes de RL.
- Evaluacion de metodos de RL para agentes: permite medir tasas de exito y puntuacion media en los 500 objetivos fijos de WebShop y comparar con la linea base GRPO sin OSCP.
- Desarrollo de agentes de compra simulados: el modelo puede integrarse en entornos WebShop personalizados para probar estrategias de navegacion y seleccion de productos antes de trasladarlas a sistemas reales.
- Generacion de datos sinteticos de trayectorias: las trayectorias generadas por la politica pueden usarse para estudiar el comportamiento de agentes entrenados con RL y analizar los cambios de estado que preceden a compras exitosas.
- Benchmarking de infraestructura de inferencia: al ser un modelo de 7,6 B con contexto de 32.768 tokens, es util para medir throughput y latencia de vLLM o TGI en tareas de agente con respuestas de hasta 512 tokens.
- Docencia y formacion en agentes LLM: el par de checkpoints (WebShop y ALFWorld) y el codigo asociado permiten montar practicas sobre RL, GRPO y prediccion de estado en entornos simulados.
- Analisis de generalizacion: util para estudiar hasta que punto una politica especializada en WebShop transfiere a otros dominios de navegacion web, dado el alcance limitado declarado por el autor.

## Benchmarks y rendimiento

| Metrica (test_goals_0_499) | Checkpoint liberado (seed=1, paso 160) | Media de 3 semillas del articulo (GRPO + OSCP) | Protocolo |
|---|---|---|---|
| Tasa de exito | 78,2% (391/500) | 73,9% (std 3,8 pp) | 500 objetivos fijos (use_small=True, human_goals=False), max 15 pasos/episodio |
| Puntuacion media (0-100) | 87,54 | 85,1 (std 2,3) | Recompensa del entorno WebShop reescalada a [0, 100] sobre los 500 objetivos |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 15 GB, segun verificacion del autor con torch>=2.8, transformers==4.57.3 y accelerate.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para bfloat16; A100, H100 o L40S para entrenamiento y evaluacion a escala con vLLM.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas (por ejemplo RTX 4080, RTX 4090, RTX 5090) en bfloat16; en cuantizaciones de 8 o 4 bits cabria en GPUs con menos VRAM, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (verificado), vLLM (usado en la evaluacion formal del articulo), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del backend y de la longitud de respuesta (hasta 512 tokens por turno en evaluacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSCP-Qwen2.5-7B-Instruct-WebShop | 7,6 B | 32.768 tokens | Agente WebShop (GRPO + OSCP) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 tokens | Asistente general | Apache 2.0 | Hugging Face |
| OSCP-Qwen2.5-7B-Instruct-ALFWorld (companion) | 7,6 B | 32.768 tokens | Agente ALFWorld (GRPO + OSCP) | Apache 2.0 | Hugging Face |
| Politica GRPO sin OSCP sobre WebShop | 7,6 B | 32.768 tokens | Agente WebShop | No disponible | Referencia en el articulo |

La comparativa se limita a variantes del mismo modelo base y al checkpoint companero del mismo articulo; no se dispone de datos de otros modelos de agente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es una politica de agente text-only especializada en el benchmark simulado WebShop (`use_small=True, human_goals=False`); no debe esperarse que generalice directamente a sitios web reales ni a navegacion web multimodal.
- El alcance declarado por el autor excluye usos fuera del entorno WebShop; el rendimiento en dominios distintos no esta validado.
- El modelo solo soporta ingles, lo que limita su uso en entornos en castellano u otros idiomas.
- El `generation_config.json` incluido conserva los valores por defecto de Qwen2.5-7B-Instruct y no reproduce las cifras del articulo; es necesario usar la configuracion de decodificacion documentada (temperature=0.4, top_p=1.0, top_k=-1).
- La tasa de exito del 78,2% corresponde a una unica semilla (seed=1) seleccionada por su rendimiento; la media de tres semillas es del 73,9% con desviacion de 3,8 pp, por lo que existe variabilidad entre ejecuciones.
- Riesgo de alucinacion: no cuantificado en la model card; al ser una politica entrenada con RL sobre un entorno concreto, las respuestas fuera de distribucion del entorno pueden ser incoherentes.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como artefacto de investigacion y su idoneidad para produccion no esta avalada por el autor.
- El repo tiene un tamano de 15,2 GB y solo 178 descargas y 1 like en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-WebShop
- Checkpoint companero ALFWorld: https://huggingface.co/yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-ALFWorld
- Paper (arXiv:2612.13675): https://arxiv.org/abs/2612.13675
- Pagina del proyecto: https://zyy182.github.io/OSCP/
- Codigo en GitHub: https://github.com/zyy182/OSCP
- Script de entrenamiento: https://github.com/zyy182/OSCP/blob/main/examples/oscp/run_webshop_oscp.sh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
