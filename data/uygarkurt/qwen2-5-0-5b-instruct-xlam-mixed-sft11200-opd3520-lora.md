# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd3520-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd3520-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo de lenguaje de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas son irrelevantes. Forma parte de un estudio mas amplio titulado "Post-Training on the Clock" sobre especializacion de modelos pequenos en una GPU de consumo.

El entrenamiento combina dos fases: primero 11.200 actualizaciones de supervised fine-tuning (SFT) sobre el dataset uygarkurt/xlam-tool-calling-mixed, y despues 3.520 actualizaciones de on-policy distillation (OPD) usando como profesor congelado Qwen2.5-3B-Instruct. El estudiante aprende de las probabilidades por token del profesor sobre sus propias respuestas generadas, una tecnica que busca acercar el comportamiento del modelo pequeno al de uno mayor sin aumentar su tamano.

El resultado es un adaptador ligero (pesos PEFT en safetensors) que mejora la precision en function calling respecto al adaptador SFT de partida, aunque a costa de un deterioro notable en la deteccion de irrelevancia. Es relevante como ejemplo reproducible de post-entrenamiento de bajo coste para agentes y pipelines de tool calling en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador LoRA anade matrices de bajo rango entrenables a las capas del modelo base, de modo que en inferencia se carga conjuntamente con Qwen2.5-0.5B-Instruct; segun la model card, no es necesario cargar por separado el adaptador SFT previo.

El entrenamiento se realizo en dos etapas con el dataset mixto de tool calling uygarkurt/xlam-tool-calling-mixed. La primera etapa aplico 11.200 actualizaciones de SFT (1,8 horas). La segunda continuo ese adaptador con 3.520 actualizaciones de on-policy distillation (1,3 horas), usando Qwen2.5-3B-Instruct como profesor congelado: el estudiante genera respuestas y aprende de las distribuciones de probabilidad del profesor sobre esos tokens. El tiempo total de bucle de entrenamiento fue de 3,1 horas, excluyendo carga de modelos, preparacion de datos y evaluacion externa. La innovacion principal es el uso de OPD sobre un modelo de 0,5B para mejorar el formato y la precision de las llamadas a herramientas sin aumentar el coste de inferencia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado segun las herramientas ofrecidas.
- Precision en nombres de funcion: alta exactitud en la identificacion de la funcion correcta (xLAM FNA del 88,18%).
- Abstención ante herramientas irrelevantes: el modelo fue entrenado explicitamente para no invocar herramientas cuando ninguna es adecuada, aunque el rendimiento final en este eje es bajo (11,32% en el subconjunto de irrelevancia).
- Razonamiento basico y matematicas: capacidades limitadas por el tamano del modelo base.
- Soporte multilingue: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Clasificacion de intenciones con function calling: el modelo puede mapear una consulta de usuario a una de las funciones disponibles en un catalogo cerrado, aprovechando su 88,18% de exactitud en nombre de funcion para enrutar peticiones en un backend de agentes.
- Prototipado rapido de agentes en local: al ser un adaptador de 0,5B, se puede cargar en una GPU de consumo para iterar sobre prompts y esquemas de herramientas antes de pasar a un modelo mayor.
- Enrutamiento de consultas en pipelines de atencion al cliente: dado un conjunto de acciones (consultar pedido, cancelar suscripcion, escalar a humano), el modelo selecciona la herramienta adecuada con bajo coste computacional.
- Extraccion estructurada de parametros: generar argumentos de llamada a partir de texto libre en ingles para integrarlos en APIs internas.
- Filtrado previo en sistemas multiagente: usar el modelo como primera capa barata que decide si una consulta requiere una herramienta o puede responderse directamente, aunque la baja tasa de irrelevancia exige validacion adicional.
- Investigacion en post-entrenamiento: servir como caso reproducible de SFT + OPD sobre un modelo pequeno para estudiar el equilibrio entre precision de llamadas y abstención.
- Evaluacion de tecnicas de destilacion on-policy: comparar el comportamiento del estudiante frente al profesor Qwen2.5-3B-Instruct en tareas de tool calling.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; el primer adaptador es el SFT de partida y el segundo el SFT + OPD final):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT (11.200 updates) | 38,36% | 16,20% | 27,36% | 81,46% | 96,98% | 54,28% | 83,33% | 72,91% |
| SFT + OPD (3.520 updates) | 38,74% | 17,60% | 28,47% | 70,70% | 88,18% | 59,59% | 100,00% | 11,32% |

Notas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta y xLAM FNA es exactitud de nombre de funcion, medidos sobre el split de test del dataset mixto (2.546 ejemplos evaluados, 743 omitidos por el limite de 640 tokens de prompt). BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para FP16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100. El modelo cabe holgadamente en GPU de consumo.
- Despliegue: al ser un adaptador PEFT, se carga con transformers + peft sobre Qwen2.5-0.5B-Instruct. Para servir en produccion se puede fusionar el adaptador con el modelo base y exportar a GGUF para llama.cpp u Ollama, o usar vLLM y TGI tras la fusion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B + LoRA | no disponible | Si, especializado | no disponible | Hugging Face (47 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Parcial, generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | no disponible | Generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptador SFT previo (uygarkurt) | 0,5B + LoRA | no disponible | Si, especializado | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se aportan datos de benchmarks de los modelos base ni del profesor para contrastar directamente.

## Limitaciones y advertencias

- El rendimiento en el subconjunto de irrelevancia cae del 72,91% (SFT) al 11,32% (SFT + OPD): el modelo tiende a invocar herramientas aunque no sean adecuadas, lo que lo hace poco fiable como filtro autonomo de abstención.
- La exactitud exacta de llamada (xLAM ETC) baja del 81,46% al 70,70% tras OPD, y la exactitud de nombre de funcion del 96,98% al 88,18%.
- Capacidades generales limitadas: MMLU del 38,74%, MATH-500 del 17,60% e IFEval del 28,47%, coherentes con un modelo de 0,5B.
- Solo soporta ingles declarado; el uso en castellano no esta validado.
- La licencia no esta indicada en la informacion disponible, por lo que el uso comercial requiere verificacion previa con el autor.
- Riesgo de alucinacion en argumentos de llamada y en respuestas conversacionales, propio de un modelo de este tamano.
- La evaluacion xLAM se realizo con scripts propios del autor y sobre un split del dataset de entrenamiento mixto; los resultados no son directamente comparables con benchmarks publicos estandar.
- El limite de 640 tokens de prompt en la evaluacion dejo fuera 743 ejemplos, lo que puede sesgar los resultados hacia consultas cortas.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen2.5-0.5B-Instruct y la libreria peft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd3520-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
