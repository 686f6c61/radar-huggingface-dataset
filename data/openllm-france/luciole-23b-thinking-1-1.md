# OpenLLM-France/Luciole-23B-Thinking-1.1

## Resumen

Luciole-23B-Thinking-1.1 es un modelo de lenguaje causal de 23.216 millones de parametros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a traves del programa France 2030. Se trata de una version ajustada y alineada del modelo base OpenLLM-France/Luciole-23B-Base, entrenada en dos fases: un ajuste supervisado (SFT) sobre datos de instrucciones con trazas de razonamiento y una fase posterior de alineacion mediante Direct Preference Optimization (DPO).

El modelo esta orientado a generacion de texto, razonamiento con modo de pensamiento, matematicas, ciencia, codigo, chat general, RAG y traduccion, con soporte declarado para frances e ingles. Su relevancia radica en ser una pieza abierta del ecosistema soberano frances de IA: pesos, receta de entrenamiento y dataset de post-entrenamiento se publican bajo licencia Apache 2.0, lo que facilita su uso comercial y su reutilizacion en investigacion.

El entrenamiento se realizo en el supercomputador Jean Zay de GENCI, gestionado por IDRIS. Esta es la primera iteracion de la familia de modelos post-entrenados sobre Luciole-23B-Base, con futuras versiones previstas que incrementaran la proporcion de datos en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (etiqueta "nemotron" en el Hub; detalles de capas y atencion no disponibles) |
| Parametros totales | 23.216.467.968 (23,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento; el modelo base llego a 131.000 tokens, pero esta version no fue entrenada con secuencias mas largas |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican cuantizaciones oficiales) |
| Idiomas soportados | Frances (fr) e ingles (en), aunque el post-entrenamiento se hizo casi integramente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 46,4 GB |
| Modelo base | OpenLLM-France/Luciole-23B-Base |
| Dataset de post-entrenamiento | OpenLLM-France/Luciole-PostTraining-Dataset-1.1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 23,2 B de parametros, etiquetado como "nemotron" en los metadatos del Hub, lo que sugiere una base derivada de la familia Nemotron (no se detallan numero de capas, dimensiones ocultas ni mecanismo de atencion). El modelo base fue entrenado aproximadamente con un 30 % de datos en frances y con una ventana de contexto extendida hasta 131.000 tokens.

El post-entrenamiento consta de dos fases ejecutadas sobre el supercomputador Jean Zay (GENCI/IDRIS):

| Fase | Muestras | Epocas | LR max | LR min | Scheduler | Longitud maxima | Batch size |
|---|---|---|---|---|---|---|---|
| SFT con pensamiento | 2,6 M | 4 | 2,0e-5 | 2,0e-6 | coseno | 16.384 | 2.048 |
| DPO con pensamiento | 103 K | 1 | 3,0e-8 | 0 | lineal | 16.384 | no disponible |

Los datos cubren matematicas, ciencia, programacion, chat general, RAG y traduccion. El modelo emplea trazas de razonamiento (etiquetas think) tanto en SFT como en DPO. Un punto critico: el post-entrenamiento se realizo casi por completo con datos en ingles, por lo que la capacidad en frances procede principalmente del modelo base y no se ha reforzado en esta fase.

## Capacidades

- Generacion de texto y chat multi-turno con modo de razonamiento explicito (trazas de pensamiento delimitadas por etiquetas think).
- Razonamiento matematico y cientifico, aunque el autor advierte que se necesita entrenamiento adicional para tareas especificas de resolucion de problemas.
- Generacion de codigo: cubierta en los datos de entrenamiento, pero con desarrollo incipiente segun la model card.
- Comprension y generacion en frances e ingles, con mayor calidad esperada en ingles en tareas de instruccion por la composicion del post-entrenamiento.
- Soporte de RAG: el autor recomienda explicitamente integrarlo en pipelines de recuperacion para mitigar alucinaciones.
- Traduccion, incluida en los datos de post-entrenamiento.
- Tool calling / function calling: experimental. El modelo ha visto algunos datos de llamadas a herramientas, pero tiene tendencia a rechazar en exceso peticiones de tool calling.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma especifica; el modo de pensamiento permite cadenas de razonamiento, pero no se detalla soporte de agentes.
- No dispone de vision ni audio segun la informacion disponible.

## Casos de uso

- Chat de proposito general en frances e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 16.384 tokens de contexto, adecuado para asistentes conversacionales en entornos francoparlantes donde el modelo base aporta competencia linguistica en frances.
- Pipelines de RAG documental: el autor recomienda integrarlo con recuperacion aumentada para reducir alucinaciones; su contexto de 16.384 tokens permite incluir varios fragmentos recuperados junto con la pregunta en una misma ventana.
- Traduccion asistida frances-ingles: el modelo incluye datos de traduccion en el post-entrenamiento y puede emplearse en flujos de traduccion automatica con revision humana, aprovechando su conocimiento del modelo base en frances.
- Generacion de respuestas con razonamiento explicito: las trazas de pensamiento (etiquetas think) permiten auditar el razonamiento intermedio en tareas de matematicas y ciencia, util en entornos educativos o de analisis donde se requiere transparencia del proceso.
- Prototipado de asistentes tecnicos con function calling: aunque el tool calling es experimental y el modelo tiende a rechazar peticiones, puede usarse en pruebas de concepto de agentes con herramientas, con validacion exhaustiva antes de produccion.
- Base para fine-tuning especifico: al publicarse pesos, receta y dataset bajo Apache 2.0, equipos que necesiten un modelo de 23 B en frances pueden continuar el entrenamiento con datos propios (dominio juridico, administrativo, sanitario) sin restricciones de licencia comercial.
- Investigacion en alineacion y post-entrenamiento: la disponibilidad conjunta de dataset de SFT/DPO, receta de entrenamiento e hiperparametros permite reproducir y estudiar el efecto de las fases de SFT con pensamiento y DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el informe tecnico esta "coming soon" y no incluye tablas de evaluacion (MMLU, GSM8K, HumanEval u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 46-50 GB solo para pesos (23,2 B x 2 bytes), mas overhead de KV cache; requiere GPU de 80 GB (A100 80GB, H100 80GB) o reparto en varias GPU.
- Cuantizacion a 8 bits: aproximadamente 23-26 GB de VRAM; cabe en una RTX 4090 de 24 GB solo con margen muy ajustado o en GPU profesionales de 40-48 GB (A6000, L40S).
- Cuantizacion a 4 bits (GGUF Q4): aproximadamente 12-14 GB; cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y tarjetas de 16 GB con contexto reducido.
- Opciones de despliegue documentadas por el autor: Ollama y vLLM (la model card incluye secciones especificas para ambos). El formato safetensors es compatible con vLLM y TGI; las cuantizaciones GGUF permitirian llama.cpp/Ollama, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles. Con vLLM en una A100/H100 80GB se puede esperar inferencia en BF16 con batching continuo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-23B-Thinking-1.1 | 23,2 B | 16.384 (entrenamiento) | fr, en | Apache 2.0 | Post-entrenamiento casi todo en ingles; tool calling experimental |
| Luciole-23B-Base | 23,2 B | 131.000 | fr, en | Apache 2.0 | Modelo base, ~30 % datos en frances, sin alineacion |
| Mistral 7B Instruct | 7,2 B | 32.768 | en (multilingue parcial) | Apache 2.0 | Menor tamano, ecosistema maduro |
| Gemma 2 27B | 27 B | 8.192 | multilingue | Gemma Terms | Tamano comparable, licencia no Apache |

No se dispone de datos de benchmarks para comparar rendimiento numerico con estas alternativas. La comparativa se limita a parametros, contexto, licencia e idiomas segun la informacion disponible.

## Limitaciones y advertencias

- El post-entrenamiento se realizo casi integramente con datos en ingles, por lo que el rendimiento en frances en tareas de instruccion puede ser inferior al esperado para un modelo del consorcio OpenLLM-France; futuras versiones incrementaran la proporcion de frances.
- Aunque ha pasado alineacion de seguridad durante la fase DPO, puede generar salidas inseguras para ciertas entradas.
- No fue entrenado con prompts de identidad, por lo que puede responder incorrectamente sobre su nombre u origen.
- Riesgo de alucinacion: el autor recomienda integrarlo en pipelines RAG para mejorar la fiabilidad de las respuestas.
- Contexto limitado a 16.384 tokens en entrenamiento, muy inferior a los 131.000 tokens del modelo base; no se garantiza buen comportamiento con secuencias mas largas.
- Tool calling experimental con tendencia a rechazar en exceso peticiones de llamadas a herramientas; no apto para produccion sin validacion.
- Capacidades de codigo y matematicas requieren entrenamiento adicional segun la propia model card.
- El modelo esta en desarrollo activo; se trata de una primera iteracion y el autor recomienda entrenarlo mas para casos de uso especificos y probarlo exhaustivamente antes de integrarlo en pipelines industriales.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-23B-Thinking-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-23B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- BPI France: https://www.bpifrance.fr/
- France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto: contact@openllm-france.fr
