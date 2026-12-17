# Neomac21/atandtberta

## Resumen
AT&T BERTa es un modelo de clasificacion de texto en ingles desarrollado por el usuario Neomac21, obtenido mediante ajuste fino (fine-tuning) de microsoft/deberta-v3-small para la deteccion de spam en mensajes SMS. El modelo resuelve una tarea binaria concreta: clasificar un mensaje como "ham" (legitimo, etiqueta 0) o "spam" (etiqueta 1), segun los labels declarados en su model card.

Se trata de un modelo encoder-only de la familia DeBERTa-v2/v3, con 141.896.450 parametros totales segun los metadatos del Hub y un repositorio de 1,1 GB en formato safetensors. Su relevancia es limitada y practica: es un clasificador especializado y ligero, no un modelo generativo, pensado para integrarse en pipelines de filtrado de mensajes.

El modelo no cuenta con descargas ni likes destacados (18 descargas, 0 likes en el momento de la consulta) y su model card es minima: unicamente indica el modelo base, las etiquetas y la tarea. No se dispone de informacion sobre datos de entrenamiento, hiperparametros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (encoder-only, transformer con disentangled attention), fine-tune de microsoft/deberta-v3-small |
| Parametros totales | 141.896.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; DeBERTa-v3-small suele trabajar con 512 tokens, pero no se confirma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento
El modelo se basa en microsoft/deberta-v3-small, un transformer encoder-only de la familia DeBERTa-v3 que emplea disentangled attention y una funcion de activacion mejorada respecto a DeBERTa-v2. Sobre esa base se ha realizado un fine-tuning para clasificacion binaria de texto (pipeline text-classification), con dos etiquetas: 0 = ham y 1 = spam.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, ni sobre si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones tecnicas adicionales en la model card, que se limita a declarar el modelo base, las etiquetas y los tags spam-detection y sms.

## Capacidades
- Clasificacion binaria de mensajes SMS en ingles: distingue entre ham (legitimo) y spam.
- Procesamiento de texto de entrada mediante pipeline text-classification de transformers.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No hay evidencia de soporte de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades especiales (modo thinking, audio, etc.).

## Casos de uso
- Filtrado de SMS en aplicaciones de mensajeria: el modelo clasifica cada mensaje entrante como ham o spam antes de mostrarlo al usuario, reduciendo la exposicion a phishing y publicidad no deseada.
- Gateways de SMS para operadores: integracion en el pipeline de enrutamiento para descartar o marcar mensajes sospechosos antes de la entrega, aprovechando su bajo coste de inferencia al ser un encoder pequeno.
- Moderacion de formularios y notificaciones: clasificacion de mensajes cortos enviados por usuarios en plataformas con formularios de contacto o notificaciones push para detectar contenido promocional abusivo.
- Analisis retrospectivo de bases de datos de SMS: procesamiento por lotes de historicos de mensajes para etiquetar y auditar incidentes de spam o fraude.
- Sistemas de alerta anti-phishing: combinacion del clasificador con reglas adicionales para priorizar revision humana de mensajes marcados como spam.
- Prototipado rapido de clasificadores de texto: al estar basado en DeBERTa-v3-small y en transformers, sirve como punto de partida para experimentos de fine-tuning en dominios similares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 141,9 millones de parametros en precision FP32, el peso ocupa aproximadamente 0,57 GB; en FP16 alrededor de 0,28 GB. La VRAM total depende del batch y de la longitud de secuencia, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference segun los tags del Hub, y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neomac21/atandtberta | 141,9 M | no disponible | Clasificacion spam SMS (en) | no disponible | Hugging Face |
| microsoft/deberta-v3-small | ~141 M | 512 tokens (segun documentacion de DeBERTa-v3) | Modelo base encoder | MIT (segun documentacion de Microsoft) | Hugging Face |
| Modelos de spam detection basados en BERT | variable | 512 tokens tipico | Clasificacion binaria | variable | Hugging Face |

El modelo comparado mas directo es su propio modelo base, microsoft/deberta-v3-small, del que hereda arquitectura y tamano; la diferencia es el fine-tuning especifico para spam SMS. No se dispone de datos de rendimiento para comparar con alternativas de la misma tarea.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada en la model card.
- Restricciones de licencia para uso comercial: la licencia figura como no disponible, por lo que debe verificarse antes de cualquier uso en produccion.
- Caveat importante: la model card es minima y no documenta dataset, metricas ni evaluacion; no se recomienda su uso en produccion sin una validacion propia sobre datos representativos.
- El modelo tiene un uso muy bajo en el Hub (18 descargas, 0 likes), lo que reduce la evidencia publica sobre su calidad y mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/Neomac21/atandtberta
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
