# tnyldrm23/banking77-roberta-lora-intent

## Resumen

`tnyldrm23/banking77-roberta-lora-intent` es un clasificador de intenciones (intent classification) para dominio bancario, desarrollado por el usuario tnyldrm23 como parte del proyecto de grupo "Bank Support Copilot". Se trata de un ajuste fino con LoRA (r=16, pesos fusionados) sobre el modelo base `FacebookAI/roberta-base`, entrenado con el conjunto de datos `PolyAI/banking77` (9.002 mensajes de entrenamiento, con un 10 % reservado para validación).

El modelo recibe un mensaje de cliente en inglés y lo asigna a una de las 77 intenciones definidas en Banking77, lo que lo hace util como componente de enrutamiento en sistemas de atencion al cliente automatizada. Su relevancia es practica y acotada: no es un modelo generativo, sino un encoder de clasificacion de ~125 millones de parametros, ligero y desplegable en hardware modesto.

El repositorio ocupa 0,5 GB e incluye pesos en formato safetensors. El autor no publica metricas en la model card, remitiendo al repositorio del proyecto para resultados de exactitud y macro-F1 sobre el split de test oficial (3.080 mensajes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con adaptadores LoRA (r=16) fusionados |
| Parametros totales | No disponible (modelo base RoBERTa-base, ~125 M; el autor no detalla el recuento tras fusion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (RoBERTa-base soporta hasta 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Numero de clases | 77 intenciones (Banking77) |
| Dataset de entrenamiento | PolyAI/banking77 (9.002 mensajes de entrenamiento, 10 % para validacion) |
| Modelo base | FacebookAI/roberta-base |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder de tipo BERT/RoBERTa con atencion bidireccional, y se ajusta mediante LoRA con rango r=16 sobre el conjunto Banking77. Los pesos LoRA se fusionan en el modelo final, por lo que la inferencia se realiza con una arquitectura estandar de RoBERTa-base sin adaptadores separados.

El entrenamiento utilizo 9.002 mensajes del split de entrenamiento de Banking77, reservando un 10 % para validacion. La evaluacion se realizo sobre el split de test oficial de Banking77 (3.080 mensajes). El autor indica que las metricas (exactitud, macro-F1 y comparacion con el modelo base y un prompt simple) estan en el repositorio del proyecto, pero no se incluyen en la model card. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un modelo de clasificacion.

## Capacidades

- Clasificacion de texto en 77 intenciones bancarias predefinidas (Banking77).
- Procesamiento de mensajes de cliente en ingles de una sola interaccion.
- Enrutamiento de consultas hacia categorias como tarjetas, transferencias, cuentas, pagos, etc. (segun las 77 clases de Banking77).
- No soporta generacion de texto libre, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutamiento de tickets en atencion al cliente: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y lo dirige al equipo o flujo adecuado, reduciendo el triaje manual.
- Chatbot de soporte bancario: como primer modulo de un pipeline, identifica la intencion del usuario antes de invocar una respuesta predefinida o un sistema de recuperacion.
- Analisis de volumen de consultas: agregar las predicciones sobre historicos de mensajes para medir la distribucion de intenciones y priorizar mejoras de producto.
- Deteccion de intenciones de alto riesgo: identificar categorias sensibles (fraude, bloqueo de tarjeta) para escalado inmediato a agentes humanos.
- Etiquetado asistido de datos: pre-anotar nuevos mensajes con la intencion predicha para acelerar la creacion de conjuntos de entrenamiento.
- Integracion en sistemas de gestion de casos: como microservicio de clasificacion detras de una API, alimentando CRMs o plataformas de ticketing con la intencion detectada.
- Evaluacion comparativa de enfoques: servir como linea base ajustada frente a un prompt zero-shot o al modelo base sin ajuste, tal como propone el autor en su repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del proyecto (https://github.com/tnyldrm23-afk/bank-support-copilot) para consultar exactitud, macro-F1 y la comparacion con el modelo base y un prompt simple sobre el split de test oficial de Banking77 (3.080 mensajes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un encoder RoBERTa-base en precision completa suele requerir del orden de 0,5-1 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas. Por tamano del modelo base, cabe en GPUs consumer como RTX 3060, RTX 4090 o superiores, asi como en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, previsiblemente, al tratarse de un encoder de ~125 M de parametros; no hay confirmacion del autor.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un modelo de la libreria transformers con pesos safetensors, seria compatible con pipelines de Hugging Face, aunque el autor no documenta opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tnyldrm23/banking77-roberta-lora-intent | No disponible (~125 M por modelo base) | No disponible | Clasificacion de intenciones (77 clases) | CC-BY-4.0 | Hugging Face |
| FacebookAI/roberta-base | ~125 M | 512 tokens | Modelo base encoder | MIT | Hugging Face |
| Clasificadores Banking77 basados en BERT | No disponible | No disponible | Clasificacion de intenciones | Variable | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no soporta otros idiomas.
- Dominio restringido a las 77 intenciones de Banking77; no generaliza a otras tareas de clasificacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede asignar intenciones incorrectas ante mensajes ambiguos o fuera de dominio.
- No se publican metricas de rendimiento en la model card; la evaluacion depende del repositorio externo del proyecto.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos de atribucion exigidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un proyecto academico sin validacion comunitaria.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.

## Enlaces

- Hugging Face: https://huggingface.co/tnyldrm23/banking77-roberta-lora-intent
- Repositorio del proyecto: https://github.com/tnyldrm23-afk/bank-support-copilot
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset: https://huggingface.co/datasets/PolyAI/banking77
