# SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-lora

## Resumen

LogSage log classifier es un adaptador LoRA (QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por SarthakTarar, que clasifica fragmentos cortos de log (1-3 lineas, componente + mensaje) en una de 10 categorias de error. Forma parte del proyecto LogSage, un agente de IA para analisis de causa raiz de logs, y alimenta su herramienta `classify_error`. El adaptador esta publicado en Hugging Face bajo licencia Apache 2.0 y se distribuye en formato PEFT/safetensors, con una version GGUF cuantizada para su uso con Ollama.

El modelo resuelve un problema concreto de AIOps: convertir lineas de log heterogeneas en etiquetas operativas utiles (auth_failure, network_error, timeout, storage_error, hardware_error, config_error, permission_denied, process_crash, security_alert, normal) sin necesidad de un LLM de gran tamano. Con 1.5B parametros en el modelo base y un adaptador de rango 16, es viable ejecutarlo en CPU de portatil o en una GPU consumer, lo que lo hace relevante para pipelines de observabilidad con presupuesto de computo limitado.

La relevancia actual radica en que demuestra que un modelo pequeno ajustado con QLoRA sobre etiquetas debiles derivadas de reglas puede alcanzar un 97.8% de accuracy y 0.982 de macro-F1 en un conjunto de test agrupado por plantilla (sin solapamiento con entrenamiento), frente al 37-41% del modelo base en zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA es un subconjunto (rango 16, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-1.5B-Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | 4-bit (base durante entrenamiento), GGUF q4_k_m (exportacion para Ollama) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (adaptador); GGUF q4_k_m (version exportada) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA usando Unsloth sobre una copia en 4 bits de Qwen2.5-1.5B-Instruct, en una GPU T4 gratuita de Colab. La configuracion LoRA emplea rango 16, alpha 16, dropout 0, y aplica adaptadores a todas las proyecciones de atencion y MLP. El entrenamiento dura 2 epocas con learning rate 2e-4, batch efectivo 16 y calculo de perdida unicamente sobre los tokens de respuesta. El modelo base es un transformer decoder-only de 1.5B parametros de la familia Qwen2.5, con capacidad de instrucciones y chat template.

Los datos provienen de las muestras publicas de 2.000 lineas de Loghub (HDFS, OpenSSH, Apache, BGL, Hadoop, Zookeeper y Linux). Las etiquetas son debiles: se generan con reglas escritas a mano sobre las plantillas de eventos de Loghub (`finetune/labels.py`), no con anotacion humana de incidentes. El conjunto total es de 1.841 ejemplos (1.467 train / 191 val / 183 test), con split agrupado por firma de plantilla enmascarada, de modo que ningun ejemplo de test es una copia cercana de uno de entrenamiento (solapamiento = 0). No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion de texto: asigna una de 10 categorias de error a un fragmento de 1-3 lineas de log (componente + mensaje).
- Categorias cubiertas: `auth_failure`, `security_alert`, `network_error`, `timeout`, `storage_error`, `hardware_error`, `config_error`, `permission_denied`, `process_crash`, `normal`. La etiqueta `out_of_memory` existe en el conjunto pero no tiene ejemplos en los datos fuente.
- Generalizacion a plantillas no vistas: el split agrupado por plantilla demuestra que el adaptador aplica la politica de etiquetado a plantillas nuevas.
- Integracion como herramienta (tool) en un agente: alimenta la funcion `classify_error` de LogSage para analisis de causa raiz.
- Generacion de texto limitada: el modelo responde con un unico nombre de categoria (max_new_tokens=8 en el ejemplo de uso).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling generico ni razonamiento multi-paso fuera del flujo de clasificacion.

## Casos de uso

- Triage automatico de alertas en observabilidad: el adaptador etiqueta lineas de log en tiempo real y permite enrutar incidentes a equipos de red, almacenamiento o seguridad segun la categoria devuelta, con una latencia de ~0.76 s por ejemplo en portatil con Ollama q4_k_m.
- Analisis de causa raiz asistido por agente: integrado en LogSage como herramienta `classify_error`, el agente usa la categoria para construir hipotesis de root cause sobre incidentes multi-servicio.
- Clasificacion en el borde (edge) o en portatil: al caber en CPU y en GPU consumer, se puede desplegar en estaciones de trabajo de SRE sin GPU dedicada, usando la version GGUF con Ollama.
- Enriquecimiento de pipelines de logs en CI/CD: etiquetar logs de build y despliegue para detectar patrones de `config_error`, `permission_denied` o `process_crash` antes de escalar a un humano.
- Filtrado de ruido en datasets de incidentes: separar lineas `normal` de lineas de error para reducir el volumen que se envia a modelos mayores o a sistemas de correlacion.
- Prototipado rapido de clasificadores de dominio: servir como plantilla reproducible (QLoRA + Unsloth + etiquetas por reglas) para equipos que quieran adaptar un modelo de 1.5B a taxonomias propias de logs.
- Monitorizacion de seguridad basica: la categoria `security_alert` permite marcar eventos sospechosos en logs de OpenSSH y Linux, aunque con las cautelas de etiquetas debiles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el mismo conjunto de test de 183 ejemplos:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Qwen2.5-1.5B-Instruct, zero-shot (Ollama q4, medido localmente) | 41.0% | 0.407 |
| Qwen2.5-1.5B-Instruct, zero-shot (4-bit en Colab) | 37.2% | 0.332 |
| + QLoRA (este adaptador, Colab) | 97.8% | 0.982 |
| Mismo adaptador exportado a GGUF q4_k_m y servido con Ollama (portatil, ~0.76 s/ejemplo) | 96.7% | No disponible |

En zero-shot, el modelo base etiquetaba casi todo como `auth_failure` o `network_error` (recall 1.00 y 0.70) y nunca elegia `config_error` ni `process_crash` (F1 0.00). Tras el ajuste, todas las clases alcanzan F1 >= 0.94; las mas debiles son `normal` (recall 0.92, algunas lineas benignas clasificadas como error) y `process_crash` (0.95). La model card advierte que el 97.8% mide la capacidad de un modelo de 1.5B de absorber una politica de etiquetado por reglas, no el acuerdo con SRE humanos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1.5B en 4 bits ocupa del orden de 1-2 GB, y el adaptador LoRA anade una fraccion minima. La version GGUF q4_k_m se ejecuta en CPU de portatil.
- GPU recomendadas: el entrenamiento se realizo en una T4 de Colab (16 GB). Para inferencia, cualquier GPU consumer con >= 4 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y portatiles; la model card indica que corre en CPU de portatil con Ollama.
- Opciones de despliegue: Ollama (`ollama run hf.co/SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-gguf`), transformers + PEFT en Python (Colab T4 o CPU), y GGUF q4_k_m.
- Latencia y throughput estimados: ~0.76 s por ejemplo en portatil con Ollama q4_k_m (dato de la model card). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogSage log classifier (este adaptador) | 1.5B (base) + LoRA r16 | No disponible | 97.8% accuracy / 0.982 macro-F1 (test agrupado por plantilla) | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen2.5-1.5B-Instruct (zero-shot) | 1.5B | No disponible | 37.2-41.0% accuracy / 0.332-0.407 macro-F1 | Apache 2.0 | Hugging Face |
| Clasificadores de logs basados en reglas (p. ej. Drain/LogPAI) | No aplica | No aplica | No disponible en la informacion proporcionada | Variable | Repositorios open source |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; la unica comparacion publicada es frente al modelo base en zero-shot.

## Limitaciones y advertencias

- Etiquetas debiles: las etiquetas se generan con reglas escritas a mano sobre plantillas de Loghub; los errores de esas reglas se aprenden tambien. El rendimiento mide la reproduccion de la politica de etiquetado, no el acuerdo con SRE humanos.
- Cobertura limitada de sistemas: solo se cubren 7 sistemas (HDFS, OpenSSH, Apache, BGL, Hadoop, Zookeeper y Linux); logs de otro software pueden distribuirse de forma distinta y degradar la precision.
- Clases raras: `permission_denied` y `security_alert` tienen ~85 ejemplos cada una; `out_of_memory` existe en el conjunto de etiquetas pero no tiene ejemplos en los datos fuente.
- Riesgo de alucinacion: el modelo responde con un unico nombre de categoria; no se documenta comportamiento ante entradas fuera de distribucion ni ante logs mal formados.
- Idioma: no se especifican los idiomas soportados; los logs de Loghub estan mayoritariamente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen2.5-1.5B-Instruct (tambien Apache 2.0).
- Caveat de produccion: es necesario usar exactamente el mismo prompt que en entrenamiento (`build_prompt` de `finetune/labels.py`); un prompt distinto puede degradar la clasificacion.
- El modelo no es un clasificador generico: esta especializado en la taxonomia de 10 categorias de LogSage y no debe usarse para otras tareas de clasificacion sin reentrenamiento.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-lora
- Version GGUF para Ollama: https://huggingface.co/SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-gguf
- Repositorio LogSage: https://github.com/SarthakTarar/Log-Sage
- Script de etiquetado y prompt (`build_prompt`): https://github.com/SarthakTarar/Log-Sage/blob/main/finetune/labels.py
- Dataset Loghub: https://github.com/logpai/loghub
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
