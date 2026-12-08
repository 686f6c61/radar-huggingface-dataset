# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-opd880-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-opd880-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. Lo desarrolla Uygar Kurt como parte de un experimento de post-entrenamiento documentado en el articulo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU". El objetivo concreto es especializar un modelo de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta.

El entrenamiento combina dos fases: primero 16.800 actualizaciones de supervised fine-tuning (SFT) sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`, y despues 880 actualizaciones de on-policy distillation (OPD) usando Qwen2.5-3B-Instruct como profesor congelado. El estudiante aprende de las probabilidades por token que el profesor asigna a sus propias respuestas generadas, una tecnica que busca corregir la distribucion del modelo pequeno hacia la del grande sin necesidad de anotaciones adicionales.

La relevancia del modelo es doble: por un lado, demuestra que es posible especializar un modelo de 0,5B en una tarea concreta (function calling) con solo 3 horas de entrenamiento en una GPU de consumo; por otro, publica una evaluacion comparativa entre la fase SFT y la fase SFT+OPD que muestra el intercambio entre precision en la llamada y capacidad de abstenerse. No es un modelo de proposito general, sino un adaptador de investigacion para estudiar tecnicas de post-entrenamiento en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para el adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Profesor (OPD) | Qwen/Qwen2.5-3B-Instruct (congelado) |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |
| Actualizaciones SFT | 16.800 |
| Actualizaciones OPD | 880 |
| Tiempo de entrenamiento | 3,0 horas (2,7 SFT + 0,3 OPD) |
| Descargas | 48 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador LoRA modifica las capas del modelo base sin reentrenar los pesos originales, lo que reduce drasticamente el coste de entrenamiento. La model card no detalla el rango del LoRA, las capas objetivo ni el valor de alpha, por lo que estos hiperparametros se consideran no disponibles.

El entrenamiento se realizo en dos etapas sobre el dataset `uygarkurt/xlam-tool-calling-mixed`. La primera etapa consistio en 16.800 actualizaciones de SFT (2,7 horas). La segunda etapa continuo el adaptador SFT con 880 actualizaciones de on-policy distillation (0,3 horas), donde el estudiante genera respuestas y aprende de las probabilidades por token que el profesor Qwen2.5-3B-Instruct asigna a esas respuestas. El objetivo declarado es entrenar tool calling estructurado y abstencion ante herramientas irrelevantes. No se menciona el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento, ni la composicion detallada del dataset. La innovacion tecnica destacable es precisamente el uso de OPD sobre un adaptador ya especializado con SFT, con una evaluacion que mide el efecto de esa segunda fase.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: el modelo genera llamadas a funciones en formato estructurado, evaluado con las metricas xLAM ETC (exact tool-call accuracy) y xLAM FNA (function-name accuracy).
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando las herramientas ofrecidas no son pertinentes, evaluada con las metricas Relevance e Irrelevance.
- Razonamiento basico y matematicas: se evalua con MMLU y MATH-500, con resultados limitados propios de un modelo de 0,5B.
- Seguimiento de instrucciones: evaluado con IFEval en precision estricta a nivel de prompt.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte multilingue en la informacion disponible.
- No se declara soporte de vision, audio, modo thinking ni agentes multi-paso mas alla del tool calling de un solo turno.

## Casos de uso

- Prototipado de asistentes con function calling: el adaptador permite experimentar con llamadas a funciones estructuradas en un modelo de 0,5B que cabe en cualquier GPU de consumo, ideal para validar disenos de esquemas de herramientas antes de escalar a modelos mayores.
- Investigacion sobre post-entrenamiento: sirve como caso de estudio reproducible de SFT seguido de on-policy distillation, con metricas publicadas de ambas fases, para comparar tecnicas de especializacion en modelos pequenos.
- Filtrado de invocaciones irrelevantes: la capacidad de abstencion entrenada permite usar el modelo como primera capa que decide si una consulta requiere llamar a una herramienta o no, antes de pasar a un modelo mayor.
- Enrutamiento de herramientas en pipelines ligeros: dado su tamano, puede desplegarse como clasificador de intencion y selector de funcion en entornos con recursos limitados, dejando la ejecucion real a otro componente.
- Educacion y demos: su bajo coste de inferencia y su naturaleza de adaptador lo hacen adecuado para talleres y demostraciones sobre tool calling y destilacion.
- Evaluacion de tecnicas de destilacion: permite reproducir el experimento de OPD con profesor de 3B y estudiante de 0,5B para medir el intercambio entre precision de llamada y abstenccion.
- No es adecuado para generacion de codigo en produccion, razonamiento matematico avanzado ni conversaciones multilingues, dado su tamano y sus resultados en benchmarks.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el adaptador SFT inicial; la segunda es el adaptador SFT+OPD de este repositorio. Las evaluaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. IFEval usa precision estricta a nivel de prompt.

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Adaptador SFT inicial | SFT 16.800 | 38,44% | 18,40% | 28,10% | 83,11% | 97,80% | 56,02% | 83,33% | 67,47% | 2,7 |
| SFT + OPD (este adaptador) | OPD 880 | 38,78% | 16,20% | 29,02% | 81,66% | 95,99% | 59,25% | 100,00% | 29,41% | 3,0 |

La fase OPD mejora BFCL Single-turn FC (56,02% a 59,25%), IFEval (28,10% a 29,02%), MMLU (38,44% a 38,78%) y Relevance (83,33% a 100,00%), pero degrada xLAM ETC (83,11% a 81,66%), xLAM FNA (97,80% a 95,99%), MATH-500 (18,40% a 16,20%) e Irrelevance (67,47% a 29,41%). El autor advierte que estas cifras son agregados especificos de su estudio y no directamente comparables con otras publicaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA el incremento es marginal. En cuantizacion de 4 bits el modelo base puede ocupar menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para entrenamiento del adaptador, el autor reporta 3 horas en una GPU de consumo (modelo no especificado en la informacion disponible).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia con llama.cpp.
- Opciones de despliegue: transformers con peft para cargar el adaptador; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI pueden servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Si, especializado con SFT+OPD | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens | Parcial, no especializado | Apache 2.0 (segun el modelo base) | Hugging Face |
| uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-lora (SFT previo) | 0,5B | no disponible | Si, solo SFT | no disponible | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens | Si | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa se limita a los modelos citados en la model card, ya que no se dispone de datos de otros adaptadores de tool calling comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere cargar el modelo base Qwen2.5-0.5B-Instruct y no funciona de forma autonoma.
- Solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial. El modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el autor no declara licencia para el adaptador.
- Riesgo de alucinacion elevado en tareas de conocimiento general: MMLU de 38,78% y MATH-500 de 16,20% son propios de un modelo de 0,5B y muy inferiores a modelos mayores.
- La fase OPD mejora la relevancia (100% en Relevance) pero degrada notablemente la abstenccion ante herramientas irrelevantes (Irrelevance cae del 67,47% al 29,41%), lo que supone un riesgo en produccion: el modelo tiende a invocar herramientas aunque no sean pertinentes.
- El limite de 640 tokens de prompt en la evaluacion xLAM deja fuera 743 ejemplos del split de test, por lo que las metricas no cubren prompts largos.
- Los benchmarks son agregados especificos del estudio del autor y no directamente comparables con otras publicaciones.
- No se recomienda para generacion de codigo en produccion, razonamiento matematico ni conversaciones multilingues.
- El numero de descargas (48) y likes (0) indica adopcion muy baja; no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-opd880-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Articulo citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
