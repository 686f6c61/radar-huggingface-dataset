# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd880-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd880-lora` es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El objetivo del adaptador es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y, de forma destacable, en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario.

El entrenamiento combina dos fases: primero 2.800 actualizaciones de supervised fine-tuning (SFT) sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`, y despues 880 actualizaciones de on-policy distillation (OPD) usando como profesor congelado Qwen2.5-3B-Instruct. El estudiante aprende a partir de las probabilidades por token que el profesor asigna a sus propias respuestas generadas. Todo el proceso se completo en aproximadamente 0,7 horas de tiempo de entrenamiento en una unica GPU de consumo, segun el articulo asociado "Post-Training on the Clock".

La relevancia de esta ficha radica en que documenta un caso de post-entrenamiento eficiente y reproducible sobre hardware asequible, con evaluacion explicita del trade-off entre precision de llamadas a herramientas y capacidad de abstencion. Es un adaptador de investigacion, no un modelo listo para produccion, y su tamano (0,5B) lo situa en la categoria de modelos ultraligeros para despliegue en el borde o en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero la model card no lo confirma para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador LoRA anade matrices de bajo rango sobre las capas del modelo base, de modo que solo se entrenan esos parametros adicionales mientras el resto del modelo permanece congelado. El repositorio contiene unicamente los pesos del adaptador; es necesario cargarlo sobre el modelo base original de Qwen, sin necesidad de cargar por separado el adaptador SFT previo.

El entrenamiento se realizo en dos etapas sobre el dataset `uygarkurt/xlam-tool-calling-mixed`. La primera consistio en 2.800 actualizaciones de SFT (0,4 horas). La segunda aplico on-policy distillation durante 880 actualizaciones (0,3 horas), usando Qwen2.5-3B-Instruct como profesor congelado: el estudiante genera sus propias respuestas y aprende de las distribuciones de probabilidad del profesor sobre esos tokens. Esta tecnica de destilacion on-policy permite transferir conocimiento de un modelo mayor sin necesidad de datos etiquetados adicionales. El entrenamiento total fue de 0,7 horas, segun la model card, en lo que el autor describe como una GPU de consumo.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, evaluado mediante los conjuntos xLAM ETC (exact tool-call accuracy) y xLAM FNA (function-name accuracy).
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando las herramientas ofrecidas no son pertinentes (subconjuntos Relevance e Irrelevance de BFCL).
- Razonamiento basico y matematicas: evaluado con MMLU y MATH-500, con resultados limitados propios de un modelo de 0,5B.
- Seguimiento de instrucciones: evaluado con IFEval en precision estricta a nivel de prompt.
- Capacidades multilingues: la model card declara unicamente ingles; no se documentan capacidades en otros idiomas.
- No se documentan capacidades de vision, audio, modo thinking ni soporte de agentes multi-paso mas alla del tool calling de un solo turno.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede decidir si una consulta requiere invocar una funcion disponible o abstenerse, lo que resulta adecuado para pipelines de enrutamiento en los que el coste de una llamada erronea es alto y el modelo debe ejecutarse en recursos minimos.
- Clasificacion de intenciones con funcion asociada: dado un catalogo de funciones y una consulta en ingles, el modelo devuelve la llamada estructurada correspondiente; su tamano permite desplegarlo en CPU o GPU de gama baja con latencia reducida.
- Filtrado de consultas fuera de dominio: gracias a la mejora en el subconjunto de relevancia (100% en Relevance), puede usarse como primera capa para descartar peticiones que no encajan con las herramientas expuestas antes de invocar un modelo mayor.
- Prototipado rapido de agentes tool-augmented: util para validar disenos de esquemas de funciones y prompts de sistema en fase de desarrollo sin incurrir en costes de inferencia de modelos grandes.
- Educacion e investigacion en post-entrenamiento: sirve como caso reproducible de SFT + on-policy distillation sobre una GPU de consumo, documentado en el articulo del autor, para estudiar el trade-off entre precision de llamadas y abstencion.
- Despliegue en el borde o entornos embebidos: al partir de un modelo de 0,5B, puede ejecutarse en dispositivos con memoria limitada para tareas de extraccion de parametros de llamada a funciones en ingles.
- Evaluacion comparativa de adaptadores: como checkpoint intermedio de una serie (SFT frente a SFT+OPD), permite medir el efecto de la destilacion on-policy en tareas de function calling.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el adaptador SFT inicial y la segunda el adaptador SFT + OPD de este repositorio):

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT inicial | SFT 2.800 | 39,80% | 18,40% | 29,57% | 75,88% | 95,76% | 51,76% | 83,33% | 58,83% | 0,4 |
| SFT + OPD (este adaptador) | OPD 880 | 39,93% | 17,80% | 30,13% | 73,13% | 91,56% | 56,19% | 100,00% | 23,35% | 0,7 |

Notas de la model card: xLAM ETC es la precision exacta de llamada a herramienta y xLAM FNA la precision del nombre de funcion; ambas se calculan sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision FP16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits, en torno a 0,3-0,5 GB. El adaptador LoRA anade una sobrecarga pequena no cuantificada en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; tambien es viable en CPU. Para entrenamiento, el autor indica que uso una GPU de consumo (modelo concreto no disponible).
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con peft para cargar el adaptador; vLLM y TGI para servir el modelo fusionado; llama.cpp u Ollama requieren convertir y fusionar previamente el adaptador al formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Si, con abstencion entrenada | no disponible | Hugging Face (43 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | hasta 32.768 tokens (segun Qwen) | Parcial, sin especializacion | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | hasta 32.768 tokens (segun Qwen) | Si | Apache 2.0 (segun Qwen) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible | Si, sin etapa OPD | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de benchmarks de los modelos base en esta ficha para contrastar directamente.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado unicamente en ingles; su uso en castellano u otros idiomas no esta validado y probablemente degrade la calidad de las llamadas a funciones.
- El trade-off de la etapa OPD es notable: la relevancia sube al 100% pero la irrelevancia cae del 58,83% al 23,35%, es decir, el modelo tiende a invocar herramientas incluso cuando no procede. En produccion debe calibrarse este comportamiento segun el coste de los falsos positivos.
- La precision exacta de llamada a herramienta (xLAM ETC) baja del 75,88% al 73,13% y la precision del nombre de funcion (FNA) del 95,76% al 91,56% tras la destilacion; no debe asumirse una mejora uniforme.
- Los resultados de MATH-500 (17,80%) e IFEval (30,13%) son bajos y reflejan las limitaciones de un modelo de 0,5B; no es adecuado para razonamiento matematico ni para instrucciones complejas.
- Riesgo de alucinacion en la generacion de texto libre y en la construccion de argumentos de llamada; conviene validar los esquemas de funciones antes de ejecutarlas.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- El repositorio tiene 0,0 GB y 43 descargas, con 0 likes: es un artefacto de investigacion con escasa validacion externa.
- La evaluacion xLAM omite 743 ejemplos por el limite de 640 tokens de prompt, lo que puede sesgar los resultados hacia consultas cortas.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd880-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Articulo citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
