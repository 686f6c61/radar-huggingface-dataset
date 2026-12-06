# TwitchBlade/casework-d1-2B

## Resumen

Casework d1-2B es un ajuste fino del modelo base LiquidAI/d1-2B, desarrollado por el equipo CMPSC 445 Team 5 (Lara Grayson, Zoe Apicella, James Wolfley) y publicado bajo el identificador TwitchBlade/casework-d1-2B. El modelo resuelve una tarea muy concreta: priorizar o clasificar candidatos (personas y lugares) en el contexto de Casework, un asistente de investigacion de brotes epidemicos, puntuando la probabilidad de que investigar a cada candidato revele a una persona infectada no confirmada.

Se trata de un modelo de decision conversacional de aproximadamente 1.730 millones de parametros, construido sobre el modelo LiquidAI/d1-2B mediante un ajuste LoRA (rango 16, alpha 32, 2 epocas) y distribuido unicamente como archivo GGUF en cuantizacion Q8_0 para su uso con llama.cpp. El repositorio ocupa 1,8 GB y no cuenta con descargas ni likes en el momento de la consulta.

Su relevancia es acotada y experimental: se trata de un prototipo de investigacion academica entrenado exclusivamente con datos sinteticos generados por el simulador de Casework, sin registros de pacientes reales. No es un modelo de proposito general, sino un componente especializado de un pipeline de apoyo a la decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base LiquidAI/d1-2B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura -c 8192 |
| Tipos de cuantizacion | Q8_0 (unico build publicado) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, cuyo detalle arquitectonico no se especifica en la informacion disponible; la model card solo indica que se trata de un ajuste fino mediante LoRA con rango 16, alpha 32 y 2 epocas sobre dicho modelo base. El resultado se exporta a GGUF en cuantizacion Q8_0, con un archivo de 1.846.240.800 bytes, y se ejecuta con llama.cpp.

El entrenamiento se realizo sobre 4.975 estados de decision procedentes de 298 pueblos sinteticos, con un conjunto de validacion de 777 estados de 39 pueblos y una evaluacion final sobre 66 pueblos reservados. Los datos fueron generados por el simulador de Casework; los pueblos son sinteticos y no se emplearon registros de pacientes. Las particiones de entrenamiento, validacion y test usan rangos de semilla disjuntos. No se detalla composicion del dataset, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion y ranking de candidatos: puntua personas y lugares segun la probabilidad de que investigarlos revele a una persona infectada no confirmada.
- Toma de decisiones en un dominio acotado: genera prioridades de investigacion dentro del flujo de Casework, no probabilidades de infeccion.
- Conversacion: etiquetado como modelo conversacional y compatible con endpoints.
- Integracion como servicio: expone el endpoint System One (`POST /v1/systemone`) que consume la aplicacion web de Casework a traves de llama-server.
- Compatibilidad con llama.cpp: soporta el flag `--jinja` para plantillas de chat.
- No se documentan capacidades de generacion general, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Priorizacion de lineas de investigacion en simulaciones de brotes: el modelo ordena personas y lugares candidatos para que el equipo de investigacion dirija primero sus esfuerzos a los nodos con mayor probabilidad de revelar un caso no confirmado.
- Asistente de formacion y simulacros: al ejecutarse sobre pueblos sinteticos, permite entrenar a investigadores en la toma de decisiones sin exponer datos reales de pacientes.
- Componente de backend en la aplicacion Casework: se despliega con llama-server en el puerto 9931 y alimenta el endpoint System One que consume la interfaz web.
- Evaluacion comparativa de heuristicas: sirve como referencia frente a heuristicas de contacto (el modelo obtiene 49,4 % frente al 46,0 % de la heuristica en la evaluacion publicada).
- Prototipado de sistemas de apoyo a la decision en salud publica: util para validar pipelines de ranking antes de invertir en modelos mayores o datos reales.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2B en Q8_0 (1,8 GB), puede ejecutarse en una sola GPU de consumo o incluso en CPU, lo que facilita pruebas locales del flujo completo.

## Benchmarks y rendimiento

La unica evaluacion publicada se realizo sobre 66 pueblos simulados reservados:

| Ranker | Personas enfermas encontradas | Puntuacion |
|---|---:|---:|
| d1-casework | 49,4 % | 20,0 |
| Heuristica de contacto | 46,0 % | 17,2 |

La puntuacion es la media armonica entre la proporcion de casos encontrados y la precision, escalada a 100. El modelo gana en 31 pueblos, pierde en 22 y empata en 13. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el archivo Q8_0 de 1,8 GB, mas overhead de contexto (con `-c 8192` el consumo adicional por cache KV es moderado dado el tamano del modelo).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el ejemplo de uso emplea `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` (opcion documentada); no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Casework d1-2B | 1,73 B | no disponible | 49,4 % de casos encontrados (evaluacion propia) | lfm-open-license-v1.0 | GGUF en HF |
| LiquidAI/d1-2B (base) | 1,73 B | no disponible | no disponible para esta tarea | lfm-open-license-v1.0 | HF |
| Heuristica de contacto | no aplica | no aplica | 46,0 % de casos encontrados | no aplica | referencia interna |

No se dispone de datos para comparar con otros modelos de la misma categoria (ranking de candidatos en investigacion de brotes), por lo que la comparativa se limita al modelo base y a la heuristica de referencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: no se ha validado con datos reales de brotes ni registros de pacientes.
- Las puntuaciones son prioridades de investigacion, no probabilidades de infeccion; no deben interpretarse como riesgo epidemiologico.
- Modelo de 2B parametros de tipo prototipo de investigacion: puede equivocarse y su rendimiento esta acotado a la tarea de ranking.
- No se documentan sesgos conocidos, pero al ser un ajuste fino sobre un modelo base sin evaluacion de sesgo publicada, no puede descartarse su presencia.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no disponibles; el uso previsto parece limitado al dominio y probablemente al ingles.
- Licencia lfm-open-license-v1.0: es necesario revisar sus terminos antes de cualquier uso comercial, ya que la model card no detalla restricciones.
- Sin descargas ni likes: no existe validacion por parte de la comunidad.
- El endpoint System One es especifico de la aplicacion Casework; no es un endpoint estandar de chat completions.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TwitchBlade/casework-d1-2B
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Licencia: https://huggingface.co/LiquidAI/d1-2B
