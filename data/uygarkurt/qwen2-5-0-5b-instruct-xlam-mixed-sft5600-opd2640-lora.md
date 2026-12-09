# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd2640-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo del entrenamiento es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. El adaptador se entrena en dos fases: primero un ajuste supervisado (SFT) de 5.600 actualizaciones sobre el dataset uygarkurt/xlam-tool-calling-mixed, y despues una destilacion on-policy (OPD) de 2.640 actualizaciones usando como profesor congelado Qwen/Qwen2.5-3B-Instruct.

El modelo resulta relevante como caso de estudio de post-entrenamiento eficiente: todo el proceso se completa en 1,8 horas de tiempo de entrenamiento en una GPU de consumo, segun la model card. La propuesta es conseguir que un modelo de 0,5B parametros genere llamadas a funciones con formato correcto y, ademas, aprenda a no invocar herramientas cuando no procede, un comportamiento critico en agentes y asistentes con acceso a herramientas.

Se distribuye como pesos de adaptador PEFT (formato safetensors), no como modelo completo, y esta pensado para cargarse sobre el modelo base original. La informacion publica sobre licencia, cuantizaciones e idiomas es limitada: la model card solo declara ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/PEFT |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta contexto largo, pero no se detalla aqui; las evaluaciones usan un limite de prompt de 640 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El entrenamiento se realizo con la herramienta Post-Training Lab del autor y consta de dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera etapa es un SFT de 5.600 actualizaciones (0,9 horas) que ensena el formato de llamada a herramientas y la abstencion. La segunda etapa continua ese adaptador con 2.640 actualizaciones de destilacion on-policy (OPD, 0,9 horas), en la que un profesor congelado Qwen2.5-3B-Instruct proporciona las probabilidades de token sobre las respuestas generadas por el propio estudiante. El total de entrenamiento declarado es de 1,8 horas, sin contar carga de modelo, preparacion de datos ni evaluacion externa.

La innovacion principal es el uso de OPD para corregir el comportamiento de relevancia: el adaptador SFT inicial tenia una tasa de abstencion ante herramientas irrelevantes de solo el 49,46% (es decir, invocaba herramientas cuando no debia en la mitad de los casos), mientras que tras OPD la relevancia alcanza el 100% y la irrelevancia baja al 7,58%, a costa de cierta perdida en la precision exacta de llamadas (xLAM ETC pasa de 78,99% a 69,84%). No se documentan innovaciones de atencion, decodificacion especulativa ni cambios arquitectonicos en el adaptador.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato xLAM, con precision de nombre de funcion del 87,75% en el conjunto de evaluacion del autor.
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando la consulta no encaja con las herramientas disponibles.
- Razonamiento basico y matematicas: el modelo base conserva capacidades generales, aunque limitadas por su tamano (MATH-500 en torno al 17%).
- Seguimiento de instrucciones a nivel basico (IFEval alrededor del 31% en la evaluacion del autor).
- Capacidades multilingues: la model card solo declara ingles; no se documenta soporte de otros idiomas en el adaptador.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Prototipado de agentes con tool calling en local: el adaptador permite experimentar con un pipeline de function calling completo en una GPU de consumo, usando el modelo de 0,5B como estudiante barato antes de escalar a modelos mayores.
- Filtrado de invocaciones en asistentes con herramientas: gracias a la mejora de relevancia (100% en el subconjunto evaluado), puede usarse como primera capa que decide si una consulta requiere llamar a una herramienta o responder directamente.
- Enrutamiento de consultas en sistemas multi-herramienta: el modelo puede clasificar que funcion de un catalogo reducido corresponde a una peticion, util en backends con API acotadas y vocabulario de funciones estable.
- Entornos con recursos muy limitados: al ser un adaptador sobre un modelo de 0,5B, cabe en GPUs de gama baja y en CPU con cuantizacion del modelo base, adecuado para demos, edge o entornos de desarrollo sin acelerador dedicado.
- Investigacion en post-entrenamiento: sirve como referencia reproducible de un pipeline SFT + OPD sobre un dataset publico de tool calling, con hiperparametros y curvas de evaluacion documentados en la model card.
- Generacion de datos sinteticos de llamadas a funciones: puede usarse para producir ejemplos de tool calls y de abstencion que alimenten el entrenamiento de modelos mayores o la construccion de datasets de evaluacion.
- Educacion y divulgacion: caso practico para explicar destilacion on-policy y el compromiso entre precision de llamada y abstenccion en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el adaptador SFT inicial y la segunda el adaptador final SFT + OPD):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT (5.600 updates) | 39,42% | 18,00% | 31,24% | 78,99% | 96,86% | 53,04% | 83,33% | 49,46% |
| SFT + OPD (2.640 updates) | 39,45% | 17,20% | 30,87% | 69,84% | 87,75% | 57,21% | 100,00% | 7,58% |

Notas de la model card: xLAM ETC es la precision exacta de llamada a herramienta y xLAM FNA la precision del nombre de funcion, evaluadas sobre el split de test del dataset mixto (2.546 ejemplos evaluados, 743 omitidos por el limite de 640 tokens de prompt). BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. No se ofrecen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA anade una cantidad marginal. En cuantizacion de 4 bits el modelo base puede ocupar menos de 0,5 GB, aunque el autor no documenta cuantizaciones especificas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para FP16; el entrenamiento se completo en una GPU de consumo segun la model card, sin especificar el modelo exacto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia con cuantizacion.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el modelo base); vLLM y TGI pueden servir el modelo base fusionando el adaptador, aunque no se documenta soporte explicito; llama.cpp/Ollama requeririan fusionar y convertir los pesos, no documentado por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tiempo de entrenamiento declarado (1,8 horas para SFT + OPD) da una idea de la ligereza del modelo, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas en la informacion proporcionada. Como referencia de categoria, el adaptador se puede situar frente a sus propios checkpoints y al modelo base:

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SFT + OPD) | 0,5B (base) | no disponible | Entrenado, con abstencion | no disponible | Hugging Face (adaptador LoRA) |
| Adaptador SFT inicial | 0,5B (base) | no disponible | Entrenado, sin abstencion robusta | no disponible | Hugging Face (adaptador LoRA) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en esta ficha | Generico, no especializado | no disponible en esta ficha | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | no disponible en esta ficha | Generico | no disponible en esta ficha | Hugging Face |

No se han publicado comparaciones con otros adaptadores de tool calling de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado principalmente en ingles; no se documenta soporte multilingue y el rendimiento en castellano es incierto.
- El tamano de 0,5B limita el razonamiento general: MMLU en torno al 39% y MATH-500 en torno al 17% indican capacidad matematica y de conocimiento limitadas, no aptas para tareas complejas.
- El compromiso entre precision y abstencion es notable: tras OPD, la precision exacta de llamada (xLAM ETC) cae del 78,99% al 69,84% y la precision de nombre de funcion del 96,86% al 87,75%. El modelo prioriza no invocar herramientas irrelevantes a costa de acertar menos cuando si debe invocarlas.
- La evaluacion de relevancia e irrelevancia se realizo sobre subconjuntos seleccionados y con scripts propios del autor; los resultados no son directamente comparables con benchmarks publicos estandar.
- Riesgo de alucinacion en tool calls: al ser un modelo pequeno, puede generar nombres de funcion o argumentos inexistentes fuera de los formatos vistos en entrenamiento.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial no puede asumirse sin consultar al autor o al modelo base.
- Es un adaptador, no un modelo completo: requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar los pesos LoRA; no es plug-and-play en todas las plataformas de despliegue.
- El limite de prompt de 640 tokens usado en la evaluacion sugiere que el entrenamiento y las pruebas se centraron en contextos cortos; el comportamiento con prompts largos no esta documentado.
- El modelo tiene 39 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd2640-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
