# SOTAagi2030/helio-intent-lora-q2

## Resumen

Helio Intent LoRA es un adaptador PEFT (LoRA) sobre el modelo base `distilbert-base-uncased`, publicado por el usuario SOTAagi2030. Su proposito concreto es la clasificacion de intenciones en un enrutador de tickets de atencion al cliente: asigna cada mensaje entrante a una de las colas de servicio de un helpdesk. No es un modelo generativo ni de proposito general, sino un clasificador de texto especializado en una tarea de enrutamiento.

El adaptador seleccionado corresponde a la ejecucion `ft-0508a`, elegida mediante un barrido de hiperparametros con una puntuacion compuesta de 0,8818 (0,45 x macro-F1 + 0,35 x precision + 0,20 x recall). Sobre el backbone DistilBERT, el adaptador alcanza un macro-F1 de 0,884, una precision de 0,872 y un recall de 0,894 en el conjunto de evaluacion del barrido.

Su relevancia practica reside en el coste de despliegue: al ser un adaptador LoRA sobre DistilBERT (un transformer de 6 capas y unos 66 millones de parametros), puede ejecutarse en CPU o en GPUs de gama baja con latencias muy reducidas, lo que lo hace adecuado para enrutamiento de tickets a gran volumen. La informacion publica es escasa: no se detalla la composicion del dataset, el numero de clases ni los idiomas cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el backbone DistilBERT tiene aproximadamente 66 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card advierte que no se use fuera del corpus de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.bin` (PyTorch), `adapter_config.json`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El adaptador se monta sobre `distilbert-base-uncased`, un transformer encoder destilado de BERT con 6 capas y aproximadamente 66 millones de parametros. La tecnica de ajuste es LoRA (Low-Rank Adaptation) mediante la libreria PEFT, lo que implica que solo se entrenan las matrices de bajo rango insertadas en las capas del backbone, manteniendo congelados los pesos originales. El repositorio contiene unicamente los artefactos del adaptador, no los pesos completos del modelo base.

El entrenamiento se selecciono a partir de un barrido de ocho ejecuciones que compararon tres backbones (DistilBERT, BERT-base y RoBERTa-base) con distintos hiperparametros. La ejecucion ganadora, `ft-0508a`, uso DistilBERT y obtuvo la puntuacion compuesta mas alta (0,8818), empatada con `ft-0508b` (BERT-base) pero con menor latencia, criterio de desempate aplicado. No se especifican en la model card el volumen de datos de entrenamiento, la composicion del dataset, el numero de clases de intencion ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales.

## Capacidades

- Clasificacion de texto: asigna un mensaje de soporte a una categoria o cola de servicio (clasificacion multiclase de intenciones).
- Enrutamiento de tickets: disenado especificamente para dirigir consultas entrantes a la cola correcta del helpdesk.
- Clasificacion de una sola pasada: no genera texto, solo devuelve etiquetas de clase con sus puntuaciones.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no confirmadas; la model card restringe el uso a los idiomas del corpus de entrenamiento.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Enrutamiento automatico de tickets de soporte: el adaptador clasifica cada mensaje entrante y lo asigna a la cola de servicio correspondiente, reduciendo el triaje manual. Es su proposito declarado y el escenario para el que se selecciono el adaptador.
- Triaje en helpdesk de alto volumen: al ejecutarse sobre DistilBERT, el coste por inferencia es bajo y permite procesar miles de mensajes por minuto en CPU, adecuado para picos de carga.
- Pre-clasificacion antes de un LLM generativo: usar el adaptador como primer filtro barato que decide la cola y solo invocar modelos mayores para la respuesta final, reduciendo coste total.
- Etiquetado y priorizacion de bandejas de entrada: clasificar correos o formularios web por intencion para ordenar la cola de trabajo de los agentes humanos.
- Enrutamiento en chatbots de primera linea: decidir el flujo de conversacion segun la intencion detectada antes de derivar a un agente o a una base de conocimiento.
- Analitica de motivos de contacto: agregar las etiquetas predichas para medir la distribucion de intenciones de soporte y detectar tendencias operativas.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo pequeno, puede servirse en contenedores sin GPU, lo que facilita su integracion en infraestructura existente.

## Benchmarks y rendimiento

Datos del barrido publicado en la model card (solo ejecuciones completadas; orden por puntuacion compuesta y, en caso de empate, por menor latencia):

| Rank | Run | Backbone | Macro-F1 | Precision | Recall | Composite |
|---|---|---|---|---|---|---|
| 1 | ft-0508a | distilbert-base-uncased | 0,884 | 0,872 | 0,894 | 0,8818 |
| 2 | ft-0508b | bert-base-uncased | 0,876 | 0,880 | 0,898 | 0,8818 |
| 3 | ft-0612b | bert-base-uncased | 0,866 | 0,882 | 0,876 | 0,8736 |
| 4 | ft-0415c | bert-base-uncased | 0,862 | 0,890 | 0,869 | 0,8732 |
| 5 | ft-0415b | roberta-base | 0,893 | 0,843 | 0,851 | 0,8671 |
| 6 | ft-0415a | distilbert-base-uncased | 0,871 | 0,865 | 0,858 | 0,8663 |
| 7 | ft-0612a | distilbert-base-uncased | 0,859 | 0,873 | 0,852 | 0,8625 |
| 8 | ft-0508c | roberta-base | 0,868 | 0,856 | 0,861 | 0,8624 |

No se publican resultados de benchmarks estandar (MMLU, GLUE, etc.) ni el tamano del conjunto de evaluacion, por lo que las cifras anteriores solo son comparables dentro de este barrido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre DistilBERT (aproximadamente 66 millones de parametros), la inferencia en FP32 requiere del orden de 250-300 MB de memoria, y menos en FP16 o int8.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso una T4 sobran para el modelo.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar `distilbert-base-uncased` y aplicar el adaptador con la libreria `peft` y `transformers`. No se distribuyen pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente sin conversion. Para servir en produccion se puede usar un servidor HTTP propio con `transformers`, o exportar el modelo fusionado y servirlo con TGI o un endpoint de inferencia.
- Latencia y throughput: no disponibles en la informacion publicada; la model card solo indica que la latencia se uso como criterio de desempate, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Helio Intent LoRA (este) | Adaptador sobre DistilBERT (~66 M) | No disponible | Apache-2.0 | Clasificacion de intenciones de soporte | Hugging Face (adaptador) |
| DistilBERT base sin ajustar | ~66 M | 512 tokens | Apache-2.0 | Representaciones generales | Hugging Face |
| BERT-base-uncased | ~110 M | 512 tokens | Apache-2.0 | Representaciones generales | Hugging Face |
| RoBERTa-base | ~125 M | 512 tokens | MIT | Representaciones generales | Hugging Face |

Los tres backbones comparados en el barrido (DistilBERT, BERT-base y RoBERTa-base) son alternativas directas como base para clasificacion de intenciones. En este barrido, RoBERTa-base obtuvo el mayor macro-F1 (0,893) pero menor puntuacion compuesta por su menor precision y recall; BERT-base quedo practicamente empatado con DistilBERT en la puntuacion compuesta, pero con mayor coste computacional. No se dispone de comparacion con clasificadores de intenciones comerciales o de otros repositorios.

## Limitaciones y advertencias

- No apto para decisiones criticas de seguridad: la propia model card lo restringe explicitamente.
- Idiomas: solo se garantiza el rendimiento en los idiomas del corpus de entrenamiento, que no se detalla; el uso en otros idiomas puede degradar gravemente la precision.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre tickets de un helpdesk concreto, puede heredar sesgos de ese dominio y de sus etiquetas.
- Alucinacion: al ser un clasificador, no genera texto, pero puede asignar etiquetas erroneas con alta confianza; conviene umbralizar y derivar casos de baja confianza a revision humana.
- Datos de evaluacion opacos: no se publica el tamano ni la composicion del conjunto de prueba, por lo que las metricas del barrido no permiten estimar el rendimiento en produccion.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base `distilbert-base-uncased` tiene su propia licencia Apache-2.0, compatible.
- Formato: el adaptador se distribuye en `adapter_model.bin` (PyTorch), no en safetensors ni GGUF; requiere conversion para otros runtimes.
- Repositorio con pocas descargas (21) y sin likes: senal de escasa validacion externa; conviene evaluar en datos propios antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/helio-intent-lora-q2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
