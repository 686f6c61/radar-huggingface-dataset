# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd880-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd880-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por Uygar Kurt en el marco de su proyecto Post-Training Lab. Su proposito es especializar un modelo pequeno de 0,5 mil millones de parametros en tool calling estructurado y, de forma destacable, en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario.

El entrenamiento combina dos fases: primero un ajuste supervisado (SFT) de 5.600 actualizaciones sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`, y despues una destilacion on-policy (OPD) de 880 actualizaciones en la que un profesor congelado (Qwen2.5-3B-Instruct) guia al estudiante sobre sus propias respuestas generadas. El resultado es un adaptador que mejora la precision en function calling a costa de cierta perdida en otras capacidades generales.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible especializar un modelo de 0,5B en tareas de agentes con un coste de entrenamiento de 1,2 horas en una GPU de consumo; por otro, expone con transparencia el compromiso entre especializacion (mejora en relevancia de herramientas y BFCL) y degradacion de capacidades generales (caida en MATH-500, IFEval y en la deteccion de irrelevancia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un subconjunto no especificado en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens; el limite de prompt usado en evaluacion fue de 640 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo en dos etapas con Post-Training Lab: 5.600 actualizaciones de SFT seguidas de 880 actualizaciones de OPD, ambas sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`. La fase OPD utiliza un profesor congelado (Qwen2.5-3B-Instruct) que proporciona las probabilidades por token sobre las respuestas generadas por el propio estudiante, lo que constituye una forma de destilacion on-policy. El tiempo total de entrenamiento reportado es de 1,2 horas (0,9 h de SFT y 0,3 h de OPD), excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion tecnica principal es el uso de OPD para ensenar abstencion: el estudiante aprende no solo a emitir llamadas de herramienta correctas, sino tambien a rechazar herramientas irrelevantes. Los datos de evaluacion indican que esta estrategia desplaza el comportamiento del modelo hacia la sobre-emision de llamadas (relevance sube al 100%, pero irrelevance cae al 19,97%), un efecto clasico de sesgo hacia la accion inducido por el profesor. No se especifica en la model card el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas de funcion en formato JSON, evaluado con xLAM ETC (exact tool-call accuracy) y xLAM FNA (function-name accuracy).
- Function calling single-turn: evaluado con subconjuntos de BFCL-v3.
- Deteccion de relevancia de herramientas: capacidad de decidir si las herramientas ofrecidas son pertinentes para la consulta.
- Abstención parcial: el modelo muestra cierta capacidad de rechazo cuando las herramientas son irrelevantes, aunque con una tasa de exito limitada (19,97% en el subset de irrelevance).
- Razonamiento basico y matematicas: capacidades heredadas del base, aunque degradadas respecto al adaptador SFT previo (MATH-500 cae de 18,00% a 16,60%).
- Seguimiento de instrucciones: soportado pero con precision limitada (IFEval 30,31%).
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo thinking.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede desplegarse en un asistente conversacional que recibe un catalogo de funciones y debe decidir cual invocar. Su tamano de 0,5B permite ejecutarlo en CPU o GPU de gama baja con latencia baja, adecuado para entornos con recursos limitados.
- Clasificacion de intenciones con function calling: en pipelines de atencion al cliente, el modelo puede mapear la consulta del usuario a una funcion del backend (por ejemplo, `consultar_pedido`, `cancelar_suscripcion`), gracias a su FNA de 93,44% sobre el dataset de evaluacion.
- Filtrado de herramientas irrelevantes en agentes: aunque su tasa de abstencion es baja (19,97%), puede usarse como primera capa de un sistema de dos etapas donde un modelo mayor valide la decision de llamada, aprovechando el coste computacional reducido del 0,5B.
- Prototipado rapido de agentes en investigacion: al ser un adaptador LoRA de 1,2 horas de entrenamiento, sirve como banco de pruebas para estudiar el efecto de OPD sobre el comportamiento de tool calling en modelos pequenos.
- Educacion y demostraciones: util para mostrar en docencia como se especializa un modelo pequeno con SFT + OPD y como se mide el compromiso entre especializacion y capacidades generales.
- Despliegue en edge o dispositivos con poca VRAM: el modelo base de 0,5B en cuantizacion de 4 bits ocupa del orden de 0,3-0,5 GB, lo que permite ejecutarlo en Raspberry Pi, moviles de gama alta o navegadores mediante llama.cpp u ONNX, siempre que se acepte la merma en capacidades generales.
- Evaluacion de abstencion en tool calling: como caso de estudio para medir el sesgo hacia la accion inducido por destilacion on-policy en modelos pequenos.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a dos checkpoints: el adaptador SFT inicial y el adaptador SFT + OPD actual. Todos los valores son porcentajes.

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT starting adapter | SFT 5.600 | 39,42% | 18,00% | 31,24% | 78,99% | 96,86% | 53,04% | 83,33% | 49,46% | 0,9 |
| SFT + OPD (este adaptador) | OPD 880 | 39,70% | 16,60% | 30,31% | 76,08% | 93,44% | 56,83% | 100,00% | 19,97% | 1,2 |

Notas de la model card: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, medidos sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de prompt de 640 tokens. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB; en cuantizacion de 4 bits, del orden de 0,3-0,5 GB. El adaptador LoRA anade un peso despreciable. No se especifica en la model card la VRAM exacta medida.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16 (GTX 1650, RTX 3050, T4). Para entrenamiento del adaptador, la model card indica que se realizo en una GPU de consumo, sin especificar el modelo exacto.
- Compatibilidad con GPU de consumo: si, practicamente cualquier GPU consumer moderna e incluso CPU es suficiente para inferencia.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), vLLM (soporte de LoRA), llama.cpp u Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SFT + OPD) | 0,5B | no disponible (base: 32.768) | Si, especializado; BFCL 56,83%, ETC 76,08% | no disponible | Hugging Face, 44 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Si, generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible (base: 32.768) | Si; BFCL 53,04%, ETC 78,99%, Irrelevance 49,46% | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 | Si, generico | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de benchmarks de otros adaptadores de tool calling de tamano similar para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Degradacion de capacidades generales: respecto al adaptador SFT previo, MATH-500 cae 1,40 puntos, IFEval 0,93 puntos, xLAM ETC 2,91 puntos y xLAM FNA 3,42 puntos.
- Sesgo hacia la accion: la tasa de abstencion ante herramientas irrelevantes cae del 49,46% al 19,97%, lo que indica que el modelo tiende a emitir llamadas aunque no proceda. En produccion, esto puede provocar invocaciones erroneas de funciones.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo base de 0,5B tiene capacidad limitada de conocimiento factual.
- Limitacion idiomatica: el modelo solo declara soporte de ingles; su uso en castellano no esta validado y probablemente degrade el rendimiento.
- Limite de contexto en evaluacion: 743 ejemplos del split de test fueron omitidos por superar el limite de 640 tokens de prompt, lo que sugiere que el modelo no fue evaluado en contextos largos.
- Licencia no disponible: no se especifica licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. La licencia del modelo base (Qwen2.5-0.5B-Instruct) debe verificarse por separado.
- Tamano muy reducido: 0,5B parametros limita el razonamiento multi-paso, las matematicas y el seguimiento de instrucciones complejas (IFEval 30,31%).
- Sin soporte declarado de agentes multi-paso ni de modo thinking.
- Repositorio con 0 likes y 44 descargas: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd880-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper asociado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
