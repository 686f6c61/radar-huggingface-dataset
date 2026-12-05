# SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-lora

## Resumen

LogSage log error classifier es un adaptador LoRA (QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por SarthakTarar. Su funcion es clasificar entre una y tres lineas de log en una de diez categorias de error predefinidas (auth_failure, security_alert, network_error, timeout, storage_error, hardware_error, config_error, permission_denied, process_crash, normal). El adaptador alimenta la herramienta `classify_error` de LogSage, un agente de IA orientado al analisis de causa raiz de logs.

El modelo resuelve un problema concreto de AIOps: convertir texto de log no estructurado en etiquetas de error utiles para pipelines de diagnostico automatizado. Con solo 1.500 millones de parametros en el modelo base, el adaptador demuestra que un modelo pequeno puede absorber una politica de etiquetado basada en reglas con alta fidelidad, pasando de un 41,0% de accuracy en zero-shot a un 97,8% tras el ajuste fino sobre el mismo conjunto de test.

Es relevante porque ofrece una alternativa ligera y desplegable en hardware de consumo (entrenado en una T4 de Colab gratuita, exportable a GGUF q4_k_m para Ollama) frente a soluciones de clasificacion de logs basadas en modelos mucho mayores. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | 4 bits para el modelo base durante entrenamiento; exportacion a GGUF q4_k_m |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF q4_k_m (exportacion) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. La configuracion de LoRA emplea rango 16, alpha 16, dropout 0, y se aplica a todas las proyecciones de atencion y MLP. El entrenamiento se realizo con Unsloth en una T4 de Colab gratuita, con el modelo base cuantizado a 4 bits, durante 2 epocas, con learning rate 2e-4, batch efectivo de 16 y calculo de perdida unicamente sobre los tokens de respuesta.

Los datos proceden de las muestras publicas de 2.000 lineas de Loghub (HDFS, OpenSSH, Apache, BGL, Hadoop, Zookeeper y Linux). Las etiquetas son debiles (weak labels), generadas por reglas escritas a mano sobre las plantillas de eventos de Loghub, no por anotacion humana de incidentes. El conjunto final consta de 1.841 ejemplos (1.467 de entrenamiento, 191 de validacion, 183 de test), con el split agrupado por firma de plantilla enmascarada para garantizar que ningun ejemplo de test sea una copia cercana de uno de entrenamiento (solapamiento cero).

## Capacidades

- Clasificacion de texto de logs en 10 categorias de error predefinidas.
- Procesamiento de entradas cortas de 1 a 3 lineas de log (componente + mensaje).
- Generalizacion a plantillas de log no vistas durante el entrenamiento, gracias al split agrupado por plantilla.
- Integracion como herramienta (`classify_error`) dentro de un agente de analisis de causa raiz (LogSage).
- Exportacion a GGUF para inferencia local con Ollama.
- No se documentan capacidades de generacion abierta, razonamiento multi-paso, tool calling nativo, vision ni audio en la model card.
- Capacidades multilingues: no disponible.

## Casos de uso

- Triaje automatizado de logs en produccion: el adaptador clasifica lineas de log en tiempo real y las enruta a la categoria de error correspondiente, permitiendo priorizar alertas de seguridad o hardware sobre eventos normales.
- Alimentacion de un agente de causa raiz: se integra como la herramienta `classify_error` de LogSage, de modo que el agente dispone de etiquetas estructuradas antes de razonar sobre la causa del incidente.
- Enriquecimiento de pipelines de observabilidad: se puede insertar entre el colector de logs y el sistema de alertas para anadir una dimension categorica a cada evento, facilitando agregaciones y dashboards.
- Filtrado de ruido operativo: la clase `normal` permite descartar lineas benignas y reducir el volumen de eventos que llegan a los sistemas de alerta.
- Despliegue en entornos con recursos limitados: al exportarse a GGUF q4_k_m y ejecutarse en Ollama con ~0,76 s por ejemplo en un portatil, es viable en estaciones de trabajo sin GPU dedicada o en el borde.
- Prototipado rapido de politicas de etiquetado: dado que las etiquetas provienen de reglas, el adaptador sirve para validar y desplegar una politica de clasificacion sin necesidad de anotacion humana previa.
- Analisis post-mortem sobre logs historicos: se puede aplicar por lotes sobre muestras de Loghub (HDFS, OpenSSH, BGL, etc.) para categorizar incidentes pasados y construir estadisticas por tipo de fallo.

## Benchmarks y rendimiento

Resultados sobre el mismo conjunto de test de 183 ejemplos:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Qwen2.5-1.5B-Instruct, zero-shot (Ollama q4, medido localmente) | 41,0% | 0,407 |
| Qwen2.5-1.5B-Instruct, zero-shot (4 bits en Colab) | 37,2% | 0,332 |
| + QLoRA (este adaptador) | 97,8% | 0,982 |
| Mismo adaptador en GGUF q4_k_m servido por Ollama (portatil, ~0,76 s/ejemplo) | 96,7% | no disponible |

En zero-shot el modelo base etiquetaba casi todo como `auth_failure` o `network_error` (recall 1,00 y 0,70) y nunca elegia `config_error` ni `process_crash` (F1 0,00). Tras el ajuste fino, todas las clases alcanzan F1 de 0,94 o superior; las mas debiles son `normal` (recall 0,92) y `process_crash` (0,95).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 1.500 millones de parametros, por lo que en 4 bits ocupa aproximadamente 1 GB de pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (Colab gratuito); para inferencia es suficiente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, incluidas GPU con 4-8 GB de VRAM en cuantizacion de 4 bits.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), Ollama con GGUF q4_k_m (verificado por el autor), y por extension llama.cpp al usar formato GGUF.
- Latencia y throughput estimados: ~0,76 s por ejemplo en un portatil con Ollama y GGUF q4_k_m.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogSage log classifier (este adaptador) | 1.500 M (base) + LoRA r16 | no disponible | 97,8% accuracy, macro-F1 0,982 | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen2.5-1.5B-Instruct zero-shot | 1.500 M | no disponible | 41,0% accuracy, macro-F1 0,407 | Apache 2.0 | Hugging Face / Ollama |
| Otros clasificadores de logs especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Etiquetas debiles: los errores de las reglas de etiquetado se aprenden tambien; el modelo reproduce una politica, no el juicio de un SRE humano.
- El 97,8% de accuracy mide la capacidad de absorber la politica de etiquetado sobre plantillas no vistas, no la concordancia con anotaciones humanas de incidentes.
- Cobertura limitada: solo se entrena con logs de 7 sistemas (HDFS, OpenSSH, Apache, BGL, Hadoop, Zookeeper, Linux); logs de otro software pueden presentar distribuciones distintas.
- Clases raras con pocos ejemplos: `permission_denied` y `security_alert` cuentan con ~85 ejemplos cada una.
- La clase `out_of_memory` existe en el conjunto de etiquetas pero no tiene ejemplos en los datos de origen, por lo que el modelo no puede aprenderla.
- Riesgo de alucinacion: no documentado explicitamente, pero al ser un modelo generativo puede producir etiquetas fuera del conjunto si se usa con prompts no restringidos.
- Idiomas soportados: no disponible; los logs de Loghub estan mayoritariamente en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no cubiertos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SarthakTarar/logsage-log-classifier-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Loghub: https://github.com/logpai/loghub
- Repositorio LogSage: https://github.com/<you>/logsage (enlace placeholder en la model card, no resuelto)
