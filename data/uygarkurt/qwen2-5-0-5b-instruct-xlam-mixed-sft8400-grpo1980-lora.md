# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo1980-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo1980-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo de lenguaje de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. Se distribuye como pesos PEFT separados del modelo base, no como un modelo completo.

El entrenamiento combina dos fases: un ajuste supervisado (SFT) de 8.400 actualizaciones sobre el dataset uygarkurt/xlam-tool-calling-mixed, seguido de 1.980 actualizaciones de Group Relative Policy Optimization (GRPO) que parten del adaptador SFT. El resultado es un adaptador que mejora de forma notable las metricas de function calling de xLAM y BFCL respecto al punto de partida SFT, a costa de un descenso en la tasa de rechazo correcto de herramientas irrelevantes.

Es relevante para desarrolladores que necesiten un modelo muy pequeno, desplegable en hardware modesto, capaz de emitir llamadas a funciones en formato estructurado y de decidir cuando no debe invocar ninguna herramienta. El autor lo documenta en el articulo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", orientado a demostrar que el post-entrenamiento especializado es viable en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-0.5B-Instruct; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador LoRA modifica un subconjunto de capas del modelo base; la model card no detalla el rango, el alpha ni las capas objetivo. La carga se realiza con la libreria PEFT sobre el modelo base original, sin necesidad de cargar por separado el adaptador SFT previo.

El entrenamiento consta de dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed. Primero, 8.400 actualizaciones de SFT (1,3 horas de bucle de entrenamiento). Despues, 1.980 actualizaciones de GRPO (1,0 hora) que refinan la politica para tool calling estructurado y abstencion. El tiempo total de bucle es de 2,3 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa. El objetivo declarado del GRPO es mejorar la precision de las llamadas a herramientas y ensenar al modelo a no invocar funciones cuando las ofrecidas son irrelevantes. La evaluacion se realizo con scripts propios del repositorio Post-Training Lab.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato xLAM, con alta precision de nombre de funcion (96,63% en xLAM FNA).
- Abstencion ante herramientas irrelevantes: el adaptador aprende a rechazar la invocacion cuando ninguna herramienta ofrecida encaja con la consulta.
- Razonamiento multi-turno basico y function calling de un solo turno (BFCL single-turn).
- Capacidades residuales del base: matematicas y comprension general limitadas por el tamano (MMLU 38,12%, MATH-500 18,60%).
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el adaptador se centra en llamadas de un solo turno.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador decide que funcion invocar y con que argumentos a partir de la consulta del usuario, con 79,27% de exactitud en tool calls xLAM, adecuado para prototipos y entornos con recursos limitados.
- Agentes de atencion al cliente con catalogo cerrado de acciones: al entrenarse en abstencion, puede rechazar consultas fuera de dominio en lugar de forzar una llamada incorrecta, reduciendo errores en produccion.
- Pipelines de automatizacion de bajo coste: al caber en GPU de consumo y requerir pocos recursos, se puede desplegar en edge o en contenedores pequenos para clasificar intenciones y disparar funciones.
- Investigacion sobre post-entrenamiento: sirve como referencia reproducible de un pipeline SFT + GRPO sobre un modelo de 0,5B en una sola GPU de consumo, documentado en el articulo del autor.
- Evaluacion de formatos de function calling: util para comparar la precision de esquemas xLAM y BFCL en modelos pequenos antes de escalar a modelos mayores.
- Filtrado previo en sistemas RAG o de agentes: como primera capa que decide si la consulta requiere una herramienta o puede responderse directamente, descargando a modelos mayores.
- Educacion y demos: ejemplo didactico de adaptacion LoRA con GRPO para ensenar tecnicas de post-entrenamiento en hardware asequible.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el adaptador SFT inicial; la segunda, el adaptador SFT + GRPO de este repositorio.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 8.400 | 37,91% | 18,00% | 29,21% | 71,49% | 86,88% | 46,24% | 55,56% | 88,59% |
| SFT + GRPO 1.980 | 38,12% | 18,60% | 29,02% | 79,27% | 96,63% | 56,66% | 83,33% | 68,27% |

Notas de la model card: xLAM ETC es exactitud exacta de tool call; xLAM FNA es exactitud de nombre de funcion. Las puntuaciones xLAM usan el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador y overhead de runtime, cabe holgadamente en GPUs de 4-8 GB. En cuantizacion de 4 bits el consumo baja a unos 0,5 GB, aunque la cuantizacion del adaptador no esta documentada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia en llama.cpp/Ollama (aunque el adaptador PEFT requiere conversion a GGUF).
- Opciones de despliegue: transformers + PEFT (ruta nativa del adaptador), vLLM con soporte LoRA, TGI, llama.cpp/Ollama tras fusionar y convertir el adaptador. El entrenamiento se realizo en una unica GPU de consumo segun el articulo del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tiempo de entrenamiento (2,3 horas en bucle) sugiere un coste de computo muy bajo, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Especializado (xLAM ETC 79,27%) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la informacion | Generico, sin especializacion | Qwen license (segun base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion | Generico | Qwen license | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El modelo base es de 0,5B: MMLU 38,12% y MATH-500 18,60% indican capacidades de razonamiento y matematicas muy limitadas; no es adecuado para tareas que requieran conocimiento factual amplio.
- El GRPO mejora la exactitud de tool calls pero degrada la abstencion ante herramientas irrelevantes: Irrelevance baja de 88,59% a 68,27%, es decir, el modelo tiende mas a invocar herramientas cuando no deberia.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado y probablemente sea pobre.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia del adaptador no exime de cumplir la licencia del modelo base Qwen.
- Riesgo de alucinacion en argumentos de funciones y en texto generado, agravado por el tamano reducido del modelo.
- Es un adaptador, no un modelo completo: requiere cargar Qwen2.5-0.5B-Instruct y la libreria PEFT; el despliegue en motores que no soporten LoRA exige fusionar los pesos.
- Los benchmarks son agregados propios del autor con scripts personalizados y subconjuntos seleccionados, no resultados oficiales de los suites; la comparabilidad con otras publicaciones es limitada.
- Longitud de contexto no confirmada en la informacion proporcionada; conviene verificar la del modelo base antes de usarlo con prompts largos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo1980-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Articulo: https://doi.org/10.21203/rs.3.rs-11540864/v1
