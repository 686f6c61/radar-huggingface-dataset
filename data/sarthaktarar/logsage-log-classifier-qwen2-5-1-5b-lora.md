# SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-lora

## Resumen

LogSage log error classifier es un adaptador LoRA sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por SarthakTarar, que clasifica entre una y tres lineas de log en una de diez categorias de error predefinidas. El adaptador alimenta la herramienta `classify_error` del agente LogSage, orientado al analisis de causa raiz de logs en entornos de operaciones (AIOps). Resuelve un problema muy concreto: convertir texto de log sin estructura en una etiqueta semantica utilizable por un pipeline de diagnostico automatico.

Tecnicamente es un fine-tuning QLoRA de rango 16 entrenado con Unsloth sobre una GPU T4 de Colab, con el modelo base cuantizado a 4 bits. El conjunto de datos proviene de las muestras publicas de 2.000 lineas de Loghub (HDFS, OpenSSH, Apache, BGL, Hadoop, Zookeeper y Linux), etiquetadas de forma debil mediante reglas escritas a mano sobre las plantillas de eventos. El adaptador ocupa unos 0,1 GB y se distribuye con licencia Apache 2.0.

Su relevancia es practica y acotada: demuestra que un modelo de 1.500 millones de parametros puede absorber una politica de etiquetado de logs hasta alcanzar un 97,8% de accuracy y 0,982 de macro-F1 en el conjunto de test, frente al 37-41% del modelo base en zero-shot. No es un modelo generalista ni un clasificador validado por ingenieros de fiabilidad, sino una pieza de infraestructura para un agente concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (QLoRA, rango 16) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); exportacion a GGUF q4_k_m verificada |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); exportacion GGUF disponible |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | logpai/loghub (HDFS, OpenSSH, Apache, BGL, Hadoop, Zookeeper, Linux) |
| Etiquetas | 10 categorias (auth_failure, security_alert, network_error, timeout, storage_error, hardware_error, config_error, permission_denied, process_crash, normal) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento emplea QLoRA con Unsloth: el modelo base se carga en 4 bits y se entrenan adaptadores LoRA de rango 16 y alpha 16, sin dropout, sobre todas las proyecciones de atencion y MLP. Se realizaron 2 epocas con tasa de aprendizaje 2e-4, tamano de lote efectivo de 16 y calculo de la perdida unicamente sobre los tokens de respuesta. Todo el entrenamiento cupo en una GPU T4 gratuita de Colab.

El conjunto de datos consta de 1.841 ejemplos (1.467 de entrenamiento, 191 de validacion y 183 de test) derivados de las muestras publicas de Loghub. Las etiquetas son debiles: se generaron con reglas escritas a mano sobre las plantillas de eventos de Loghub (`finetune/labels.py`), no mediante anotacion humana de incidentes. El split esta agrupado por firma de plantilla enmascarada, de modo que ningun ejemplo de test es una copia cercana de uno de entrenamiento (solapamiento cero). Esta decision de diseno es relevante: el resultado mide la capacidad del modelo de aplicar la politica de etiquetado a plantillas no vistas, no la concordancia con ingenieros de fiabilidad.

## Capacidades

- Clasificacion de texto de log: recibe de una a tres lineas (componente y mensaje) y devuelve una de las diez categorias de error.
- Generalizacion a plantillas de log no vistas durante el entrenamiento, gracias al split agrupado por firma de plantilla.
- Integracion como herramienta (`classify_error`) dentro de un agente de analisis de causa raiz (LogSage).
- Inferencia ligera: exportable a GGUF q4_k_m y servible con Ollama en un portatil a aproximadamente 0,76 s por ejemplo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking; el adaptador esta especializado en la tarea de clasificacion.

## Casos de uso

- Triaje automatico de alertas en AIOps: el adaptador etiqueta las lineas de log entrantes por categoria de error, permitiendo enrutar cada alerta al equipo o runbook correspondiente sin intervencion manual.
- Analisis de causa raiz asistido por agente: se integra como herramienta `classify_error` en LogSage para que el agente disponga de una etiqueta estructurada antes de razonar sobre la causa.
- Enriquecimiento de pipelines de observabilidad: insertar la clasificacion como paso previo a la correlacion de eventos, de modo que los logs queden etiquetados semanticamente antes de almacenarse o agregarse.
- Deteccion de anomalias operativas: la categoria `normal` permite separar lineas benignas de lineas de error, reduciendo el ruido en los dashboards de incidentes.
- Despliegue en el borde o en portatiles: al caber en cuantizacion q4_k_m y servirse con Ollama a menos de un segundo por ejemplo, es viable en estaciones de trabajo sin GPU dedicada para diagnostico local de logs.
- Filtrado y priorizacion de logs en sistemas embebidos o entornos con recursos limitados: el tamano reducido del adaptador (0,1 GB) y del modelo base lo hace adecuado para clasificacion en tiempo casi real sin infraestructura pesada.
- Prototipado de politicas de etiquetado: sirve como banco de pruebas para validar reglas de clasificacion sobre plantillas de Loghub antes de invertir en anotacion humana.

## Benchmarks y rendimiento

Resultados sobre el mismo conjunto de test de 183 ejemplos:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Qwen2.5-1.5B-Instruct, zero-shot (Ollama q4, medido localmente) | 41,0% | 0,407 |
| Qwen2.5-1.5B-Instruct, zero-shot (4 bits en Colab) | 37,2% | 0,332 |
| + QLoRA (este adaptador) | 97,8% | 0,982 |
| Mismo adaptador exportado a GGUF q4_k_m y servido con Ollama | 96,7% | no disponible |

En zero-shot el modelo base etiquetaba casi todo como `auth_failure` o `network_error` (recall 1,00 y 0,70) y nunca elegia `config_error` ni `process_crash` (F1 0,00). Tras el fine-tuning, todas las clases alcanzan F1 de 0,94 o superior; las mas debiles son `normal` (recall 0,92, algunas lineas benignas clasificadas como error) y `process_crash` (0,95).

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ocupa aproximadamente 1 GB de pesos; con overhead de inferencia, cabe holgadamente en GPUs de 4-8 GB. El adaptador anade un consumo marginal.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el entrenamiento se realizo en una T4 de 16 GB. Para produccion de alto throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: PEFT (libreria nativa del adaptador), Ollama con GGUF q4_k_m (verificado por el autor), llama.cpp, y potencialmente vLLM o TGI fusionando el adaptador con el modelo base.
- Latencia y throughput: aproximadamente 0,76 s por ejemplo con GGUF q4_k_m en Ollama sobre un portatil; no se documentan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogSage log classifier (este) | 1,5B + LoRA | no disponible | Clasificacion de logs en 10 categorias | Apache 2.0 | Hugging Face (34 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Clasificadores clasicos sobre plantillas de Loghub (p. ej. Drain + reglas) | no aplica | no aplica | Parsing y etiquetado por reglas | variable | Repositorios de investigacion |

No se dispone en la informacion proporcionada de benchmarks frente a otros clasificadores especializados de logs, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Etiquetas debiles: los errores de las reglas de etiquetado se aprenden tambien; el modelo reproduce una politica, no el juicio de un ingeniero de fiabilidad.
- Cobertura limitada a siete sistemas (HDFS, OpenSSH, Apache, BGL, Hadoop, Zookeeper y Linux); logs de otro software tendran una distribucion distinta y el rendimiento puede degradarse.
- Categorias raras con pocos ejemplos: `permission_denied` y `security_alert` cuentan con unos 85 ejemplos cada una, lo que limita su robustez.
- La categoria `out_of_memory` existe en el conjunto de etiquetas pero no tiene ejemplos en los datos de origen, por lo que el modelo no puede haberla aprendido.
- El 97,8% de accuracy mide la absorcion de la politica de etiquetado sobre plantillas no vistas, no la concordancia con anotacion humana; no debe interpretarse como rendimiento en produccion real.
- El modelo base en zero-shot confunde clases de forma sistematica; cualquier uso sin el adaptador carece de utilidad para esta tarea.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de Loghub subyacentes y del modelo base Qwen2.5.
- No se documentan sesgos linguisticos ni de dominio mas alla de la cobertura de sistemas; los idiomas soportados no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-lora
- Repositorio del agente LogSage: https://github.com/SarthakTarar/Log-Sage
- Dataset Loghub: https://github.com/logpai/loghub
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
