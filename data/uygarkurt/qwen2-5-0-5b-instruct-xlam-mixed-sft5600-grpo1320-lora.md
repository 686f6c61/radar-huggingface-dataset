# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo1320-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo1320-lora es un adaptador LoRA publicado por Uygar Kurt sobre el modelo instructivo Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo base muy pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes, un comportamiento critico en agentes que operan sobre APIs reales.

El entrenamiento combina dos fases: un ajuste supervisado (SFT) de 5.600 actualizaciones seguido de 1.320 actualizaciones de Group Relative Policy Optimization (GRPO) partiendo del adaptador SFT. Ambas fases usan el dataset mixto uygarkurt/xlam-tool-calling-mixed. El resultado es un adaptador que mejora la precision de llamadas a funciones frente al checkpoint SFT inicial, con un coste de entrenamiento total de 1,6 horas segun el autor.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible especializar tool calling en una GPU de consumo con un presupuesto de entrenamiento minimo; por otro, ilustra los compromisos de un modelo de 0,5B, con MMLU en torno al 39 % y MATH-500 por debajo del 20 %, lo que lo situa como una pieza de infraestructura para enrutado y function calling, no como un modelo de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta contexto nativo de 32.768 tokens, pero el adaptador no lo documenta) |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA se puede combinar con el base en fp16, bf16 o cuantizaciones GGUF/AWQ del base, pero no se documenta |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El autor no detalla la configuracion del LoRA (rango, alpha, modulos objetivo) ni la composicion exacta del dataset uygarkurt/xlam-tool-calling-mixed mas alla de su nombre y de que combina ejemplos de tool calling con casos de irrelevancia. El pipeline de entrenamiento esta implementado en el repositorio Post-Training Lab del propio autor.

La innovacion principal es el uso de GRPO sobre un adaptador SFT para optimizar directamente dos objetivos complementarios: la exactitud de la llamada a funcion (nombre y argumentos) y la abstencion cuando ninguna herramienta ofrecida es adecuada. Segun la tabla de evaluacion, el paso de SFT a SFT+GRPO mejora BFCL Single-turn FC de 53,04 % a 56,48 %, xLAM ETC de 77,61 % a 78,22 % y la tasa de irrelevancia de 49,46 % a 51,87 %, mientras que MMLU, MATH-500 e IFEval se mantienen practicamente planos o bajan ligeramente (MATH-500 de 18,00 % a 17,40 %). El entrenamiento total fue de 1,6 horas en una GPU de consumo, segun el paper citado.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones con nombre y argumentos en formato parseable.
- Abstencion ante herramientas irrelevantes: el adaptador esta entrenado explicitamente para no forzar una llamada cuando ninguna funcion ofrecida encaja.
- Razonamiento multi-paso limitado: hereda la capacidad del base, pero los benchmarks muestran un techo bajo en matematicas y conocimiento general.
- Capacidades multilingues reducidas: la model card declara solo ingles; el base Qwen2.5 soporta mas idiomas, pero el adaptador no se ha evaluado en ellos.
- No se documenta soporte de vision, audio, modo thinking explicito ni decodificacion especulativa.

## Casos de uso

- Enrutado de intenciones en agentes: usar el adaptador como primera capa que decide si una consulta requiere una herramienta y cual, antes de invocar un modelo mayor. Su bajo coste y su entrenamiento en abstencion lo hacen adecuado para filtrar falsos positivos.
- Function calling en asistentes de bajo coste: integrado en un backend que expone un catalogo cerrado de APIs (por ejemplo, consultas de estado de pedido o busqueda de productos), el modelo genera la llamada estructurada con un coste de inferencia minimo.
- Clasificacion de relevancia de herramientas: dado un conjunto de funciones disponibles y una consulta, el adaptador puede etiquetar si alguna es relevante, lo que permite construir un selector de herramientas previo a un LLM grande.
- Prototipado rapido en GPU de consumo: al ser un adaptador sobre 0,5B, se puede cargar en una RTX 3060 o incluso en CPU para pruebas de pipeline de agentes sin infraestructura dedicada.
- Generacion de datos sinteticos de tool calling: el modelo puede producir trazas de llamadas para aumentar datasets de entrenamiento de modelos mayores, con la ventaja de que ya ha sido ajustado en el formato xLAM.
- Educacion e investigacion: sirve como caso de estudio reproducible de SFT + GRPO en 1,6 horas, util para cursos o experimentos de post-entrenamiento con presupuesto limitado.
- Guardrail de abstención en produccion: desplegado como verificador barato que detecta cuando un agente esta a punto de llamar a una herramienta irrelevante antes de ejecutar la accion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentajes; la primera fila es el adaptador SFT inicial, la segunda el adaptador SFT+GRPO):

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial | SFT 5.600 | 39,42 % | 18,00 % | 31,24 % | 77,61 % | 97,46 % | 53,04 % | 83,33 % | 49,46 % | 0,9 |
| SFT + GRPO (este adaptador) | GRPO 1.320 | 39,25 % | 17,40 % | 31,98 % | 78,22 % | 97,07 % | 56,48 % | 83,33 % | 51,87 % | 1,6 |

Notas del autor: xLAM ETC es exactitud exacta de llamada a herramienta y xLAM FNA es exactitud del nombre de funcion, evaluados sobre un holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM usan scripts propios del repositorio Post-Training Lab.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en bf16 ocupa aproximadamente 1 GB de pesos; el adaptador anade una cantidad marginal. En fp32, unos 2 GB. En cuantizacion de 4 bits, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas. Tambien cabe en CPU para inferencia de baja concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama fusionando el adaptador con el base y convirtiendo a GGUF; vLLM o TGI si se fusionan los pesos y se sirve el modelo completo. El autor solo documenta el flujo con PEFT y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA SFT/GRPO) | 0,5B | No disponible (base: 32k) | Tool calling y abstencion | No disponible | Hugging Face, 33 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens | Instruct general | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Adaptador SFT inicial del mismo autor | 0,5B | No disponible | Tool calling sin GRPO | No disponible | Hugging Face |
| xLAM-1B / xLAM-7B (Salesforce) | 1B / 7B | No disponible en esta ficha | Tool calling especializado | No disponible en esta ficha | Hugging Face |

La comparacion con xLAM se justifica porque el dataset y las metricas de evaluacion del adaptador provienen del ecosistema xLAM. No se dispone de cifras comparativas directas de xLAM en esta ficha, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Techo de conocimiento y razonamiento bajo: MMLU del 39,25 % y MATH-500 del 17,40 % indican que el modelo no es adecuado para tareas de razonamiento general, matematicas o conocimiento factual.
- IFEval del 31,98 % sugiere un cumplimiento de instrucciones complejas limitado; conviene usar prompts muy estructurados.
- Idioma: la model card declara solo ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Tasa de irrelevancia del 51,87 %: aunque mejora respecto al SFT, sigue siendo baja en terminos absolutos, por lo que la abstencion no es fiable en produccion sin un verificador adicional.
- Riesgo de alucinacion en argumentos de llamadas: el modelo puede inventar parametros o valores no presentes en la consulta; se recomienda validacion esquematica posterior.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; el modelo base Qwen2.5 se distribuye bajo Apache 2.0, pero el adaptador no declara licencia.
- Sesgos: no documentados por el autor; hereda los del base y los del dataset xLAM mixto, que no se describe en detalle.
- Contexto: no se documenta la ventana efectiva tras el ajuste; asumir la del base sin verificar puede provocar degradacion en conversaciones largas.
- Reproducibilidad: el autor no publica hiperparametros del LoRA ni la composicion exacta del dataset mixto, lo que dificulta replicar el resultado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo1320-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
