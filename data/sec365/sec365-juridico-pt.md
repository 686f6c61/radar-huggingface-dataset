# Sec365/sec365-juridico-pt

## Resumen

Sec365 Juridico PT es un paquete de modelos de clasificación de textos juridicos en portugues desarrollado por Sec365. No se trata de un unico modelo, sino de una coleccion de adaptadores LoRA y fine-tunes completos construidos sobre cuatro bases abiertas (Qwen3.5-27B, Qwen2.5-7B, Phi-3.5-mini y BERTimbau-large) para dos tareas de clasificacion sobre procesos judiciales publicos brasileiros de los tribunales TRF1, TJPA y STJ: la prediccion de la direccion de merito y la prediccion de encerramiento procesual.

El paquete incorpora un router de especialistas que selecciona dinamicamente entre variantes entrenadas con distintas estrategias de particion (temporal y por tribunal) y distintas representaciones de entrada (fechas y codigos, o terminos y fechas). El protocolo de entrenamiento, denominado rev8_v2, utiliza QLoRA en los modelos generativos y fine-tune completo en BERTimbau, con una ventana de 365 dias de historico procesual y 6.000 procesos de entrenamiento.

Es relevante en el ambito del procesamiento de lenguaje juridico en portugues porque aborda una tarea de clasificacion especializada con datos reales de tribunales brasileiros, publica metricas desglosadas por particion y familia de modelo, y distribuye todo el conjunto de adaptadores bajo licencia Apache-2.0. El repositorio ocupa 7,5 GB e incluye tanto los adaptadores como los pesos de los modelos BERT ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble heterogeneo: LoRA sobre Qwen3.5-27B, Qwen2.5-7B y Phi-3.5-mini (transformers decoder-only) mas fine-tune completo de BERTimbau-large (encoder) |
| Parametros totales | Depende de la base: Qwen3.5-27B (~27B), Qwen2.5-7B (~7B), Phi-3.5-mini (~3,8B), BERTimbau-large (~335M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 365 dias de historico procesual (H=365); longitud en tokens no disponible |
| Tipos de cuantizacion | QLoRA 4-bit durante entrenamiento de los LLM; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA y checkpoints de BERT) mas router.pt y router_meta.json |

## Arquitectura y entrenamiento

El paquete combina dos familias arquitectonicas. Por un lado, adaptadores LoRA de rango r=16 y alpha=32 sobre modelos generativos decoder-only (Qwen3.5-27B, Qwen2.5-7B y Phi-3.5-mini), entrenados mediante QLoRA en 4 bits. Por otro, fine-tunes completos de BERTimbau-large, un encoder BERT para portugues, configurados como modelos de clasificacion de secuencia. Un router de especialistas (router.pt) selecciona la variante adecuada segun la tarea y el contexto de particion.

El protocolo rev8_v2 define una ventana de contexto de H=365 dias de historico procesual, dos variantes de representacion de entrada (xDatas_ctK con fechas y codigos, y xTermK_xDatas con terminos y fechas), y trayectoria procesual completa. La division de datos es temporal y por tribunal (court). Se emplean 6.000 procesos para entrenamiento y aproximadamente 6.824 para test en la particion temporal, con semillas separadas para entrenamiento, datos y evaluacion (42/7/123). El entrenamiento se realizo en una NVIDIA RTX 5090. La evaluacion reporta acc, balanced_acc, f1-macro, MCC y matriz de confusion. No se detalla la composicion del dataset ni si hubo RLHF o DPO, dado que son tareas de clasificacion y no de generacion abierta.

## Capacidades

- Clasificacion de direccion de merito en textos de procesos judiciales (4 clases de tendencia de merito).
- Prediccion de encerramiento procesual (clasificacion binaria o multiclase segun configuracion).
- Procesamiento de historico procesual de hasta 365 dias como ventana de contexto.
- Soporte de dos representaciones de entrada: fechas y codigos, o terminos y fechas.
- Enrutamiento dinamico entre especialistas (general, labor, logic, logic-tot) mediante router.
- Clasificacion de secuencia con BERTimbau-large para las mismas tareas.
- Capacidad multilingue limitada al portugues.
- No se documentan tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Analisis de tendencia de merito en tribunales federales: el modelo clasifica la direccion probable del merito de un proceso a partir de su historico de 365 dias, util para priorizar revisiones en unidades de analisis del TRF1.
- Prediccion de encerramiento procesual: estimar si un proceso se cerrara en un horizonte determinado, apoyando la planificacion de carga de trabajo en juzgados y secretarias.
- Triaje de procesos en bufetes y departamentos juridicos: clasificar lotes de procesos publicos por tendencia de merito para asignar recursos de revision.
- Investigacion academica en NLP juridico: el paquete publica metricas por particion y semilla, lo que permite reproducir y comparar estrategias de particion temporal frente a particion por tribunal.
- Sistemas de alerta temprana: integrar el router y los adaptadores en un pipeline que marque procesos con alta probabilidad de encerramiento para revision humana.
- Benchmarking de modelos base en portugues juridico: comparar el rendimiento de Qwen3.5-27B, Qwen2.5-7B, Phi-3.5-mini y BERTimbau-large en tareas de clasificacion legal bajo un mismo protocolo.
- Extraccion de senales para analitica judicial: alimentar dashboards con la distribucion de clases de merito y encerramiento por tribunal y periodo.

## Benchmarks y rendimiento

Resultados de test publicados por el autor (mejores semillas por familia):

| Modelo | Tarea | Split | acc | balanced_acc | f1-macro | MCC |
|---|---|---|---|---|---|---|
| Qwen3.5-27B LoRA s123 | merito | temporal | 0,399 | 0,492 | 0,401 | 0,265 |
| Qwen3.5-27B LoRA s123 | merito | court | 0,505 | no disponible | 0,208 | no disponible |
| Qwen2.5-7B LoRA s123 | merito | temporal | 0,399 | no disponible | 0,400 | no disponible |
| Qwen2.5-7B LoRA s7 | merito | court | 0,391 | no disponible | 0,270 | no disponible |
| Phi-3.5-mini LoRA s123 | merito | temporal | 0,388 | no disponible | 0,385 | no disponible |
| Phi-3.5-mini LoRA s123 | merito | court | 0,455 | no disponible | 0,238 | no disponible |
| Phi-3.5-mini LoRA s7 | encerramento | temporal | 0,790 | no disponible | 0,785 | no disponible |
| Phi-3.5-mini LoRA s7 | encerramento | court | 0,310 | no disponible | 0,289 | no disponible |
| BERTimbau-large s42 | encerramento | temporal | 0,790 | no disponible | 0,785 | no disponible |
| BERTimbau-large s123 | encerramento | court | 0,687 | no disponible | 0,520 | no disponible |
| BERTimbau-large s42 | merito | temporal | 0,393 | no disponible | 0,396 | no disponible |
| BERTimbau-large s123 | merito | court | 0,442 | no disponible | 0,207 | no disponible |

Detalle adicional para qwen27b temporal s123: train_loss 0,094, n_test 6.824, distribucion de clases 0/1/2/3 = 794/567/3126/1513, MCC 0,2646 (logit 0,2656). El desequilibrio de clases (la clase 2 concentra 3.126 de 6.824 muestras) explica en parte los valores moderados de MCC y f1-macro en la tarea de merito.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor entreno en una NVIDIA RTX 5090 (32 GB). Para inferencia, los adaptadores LoRA requieren cargar el modelo base correspondiente.
- Qwen3.5-27B en 4 bits: aproximadamente 16-20 GB de VRAM, viable en RTX 5090, A100 40 GB o H100.
- Qwen2.5-7B: aproximadamente 5-8 GB en 4 bits, viable en RTX 4090, RTX 3090 o superiores.
- Phi-3.5-mini: aproximadamente 2-4 GB en 4 bits, cabe en GPUs consumer de gama media.
- BERTimbau-large: aproximadamente 1,5 GB en fp16, cabe en cualquier GPU consumer.
- Opciones de despliegue: transformers mas peft para los adaptadores LoRA; transformers con AutoModelForSequenceClassification para BERT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,27 s por item en generacion, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 Juridico PT (paquete) | 335M a 27B segun base | 365 dias de historico | Clasificacion juridica pt | Apache-2.0 | Hugging Face |
| BERTimbau-large (neuralmind) | ~335M | 512 tokens | Clasificacion/generacion pt | Apache-2.0 | Hugging Face |
| Qwen2.5-7B (Alibaba) | ~7B | no disponible | Generacion general | Apache-2.0 | Hugging Face |
| Phi-3.5-mini (Microsoft) | ~3,8B | no disponible | Generacion general | MIT | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos especificos de clasificacion juridica en portugues.

## Limitaciones y advertencias

- Los pesos pueden reflejar sesgos y datos personales (PII) de los procesos publicos de entrenamiento.
- El autor indica uso exclusivamente para investigacion y desaconseja tomar decisiones legales reales sin validacion humana.
- Rendimiento moderado en la tarea de merito: MCC de 0,265 y f1-macro en torno a 0,40 en la mejor configuracion, con fuerte desequilibrio de clases.
- Gran diferencia entre particiones temporal y court: por ejemplo, Phi-3.5-mini en encerramiento pasa de acc 0,790 en temporal a 0,310 en court, lo que sugiere baja generalizacion entre tribunales.
- Cobertura limitada al portugues y a los tribunales TRF1, TJPA y STJ; no se garantiza su validez en otras jurisdicciones.
- La longitud de contexto en tokens no esta documentada; solo se especifica la ventana de 365 dias de historico.
- No se documentan procesos de alineacion (RLHF/DPO) ni evaluaciones de robustez frente a entradas adversarias.
- El repositorio no incluye informacion sobre cuantizaciones de inferencia ni soporte para frameworks de despliegue de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-juridico-pt
- Qwen3.5-27B (modelo base): https://huggingface.co/Qwen/Qwen3.5-27B
- Qwen2.5-7B (modelo base): https://huggingface.co/Qwen/Qwen2.5-7B
- Phi-3.5-mini (modelo base): https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- BERTimbau-large (modelo base): https://huggingface.co/neuralmind/bert-large-portuguese-cased
