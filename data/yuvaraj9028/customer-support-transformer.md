# Yuvaraj9028/customer-support-transformer

## Resumen

`Yuvaraj9028/customer-support-transformer` es un proyecto de clasificacion de intenciones para atencion al cliente bancaria, entrenado y evaluado sobre el dataset Banking77. El repositorio contiene dos artefactos de inferencia distintos: un modelo clasico de TF-IDF mas regresion logistica y un DistilBERT afinado para clasificacion de texto, ambos derivados del mismo conjunto de datos con 77 clases de intencion.

El modelo transformer parte de `distilbert/distilbert-base-uncased` y resuelve el problema de mapear una consulta de un cliente (por ejemplo, una transferencia fallida o una consulta de tipo de cambio) a una de las 77 intenciones predefinidas del dominio bancario. Es relevante como caso practico de comparacion entre enfoques clasicos y basados en transformer: en la particion de test oficial, el baseline TF-IDF obtiene un 88,60% de accuracy frente al 83,83% de DistilBERT.

El proyecto esta orientado a educacion, experimentacion e investigacion, no a produccion bancaria. Se publica bajo el pipeline `text-classification`, soporta unicamente ingles y su licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, derivado de distilbert-base-uncased) con cabeza de clasificacion de 77 clases; en el repositorio conviven tambien un modelo TF-IDF + regresion logistica |
| Parametros totales | No disponible explicitamente en la informacion; el modelo base distilbert-base-uncased tiene ~66 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base trabaja habitualmente con 512 tokens, sin dato confirmado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (DistilBERT) y joblib (TF-IDF + regresion logistica) |

## Arquitectura y entrenamiento

El componente transformer es un DistilBERT afinado para clasificacion de secuencias con 77 etiquetas de salida, correspondientes a las 77 intenciones del dataset Banking77. La arquitectura es un encoder transformer destilado de BERT, con tokenizador WordPiece sin distincion de mayusculas. El modelo se entrena sobre el split de entrenamiento de Banking77 (10.003 ejemplos en total, divididos en 9.002 de entrenamiento y 1.001 de validacion) y se evalua sobre el split de test oficial de 3.080 ejemplos.

En paralelo, el repositorio incluye un baseline clasico de TF-IDF mas regresion logistica entrenado sobre el mismo dataset. No se documenta en la informacion disponible el uso de tecnicas como RLHF o DPO, ni detalles de hiperparametros, epocas o composicion del corpus mas alla del propio Banking77. El punto tecnico destacable es la comparacion directa entre ambos enfoques bajo el mismo split de evaluacion, que muestra que el baseline clasico supera al transformer en esta tarea concreta (88,60% frente a 83,83% de accuracy).

## Capacidades

- Clasificacion de texto en 77 clases de intencion bancaria (retiradas de efectivo rechazadas, consultas de tipo de cambio, problemas de transferencia, transacciones duplicadas, incidencias de tarjeta, etc.).
- Inferencia de etiqueta unica con predicciones ordenadas por puntuacion, segun la documentacion del servicio FastAPI del proyecto.
- Soporte de procesamiento en ingles unicamente.
- Integracion mediante pipeline de `transformers` para el componente DistilBERT y mediante `joblib` para el baseline clasico.
- Exposicion como servicio HTTP a traves de una implementacion FastAPI con seleccion de modelo (TF-IDF o DistilBERT).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de atencion al cliente: clasificar cada consulta entrante en una de las 77 intenciones para dirigirla al equipo o flujo adecuado, aprovechando que el modelo cubre las categorias mas frecuentes del dominio bancario.
- Analisis de volumen de consultas: agregar las predicciones por intencion para medir que tipos de incidencia dominan en un periodo y priorizar mejoras en productos o procesos.
- Experimentacion educativa sobre clasificacion de texto: comparar un baseline TF-IDF con un transformer afinado usando el mismo split de test, con metricas de precision, recall y F1 ya documentadas.
- Prototipado de asistentes conversacionales: usar la intencion predicha como primer paso de un flujo mayor que despues invoque respuestas predefinidas o derive a un agente humano.
- Deteccion de consultas fuera de catalogo: como senal preliminar para identificar mensajes que no encajan en las 77 categorias y requieren revision humana.
- Evaluacion de pipelines de despliegue: el proyecto incluye un servicio FastAPI con ambos modelos, util para practicar el empaquetado, carga de artefactos y exposicion de endpoints de inferencia.
- Investigacion sobre calibracion de confianza: el propio autor advierte que las puntuaciones de confianza no estan calibradas, lo que convierte al repositorio en un caso de estudio para tecnicas de calibracion.

## Benchmarks y rendimiento

| Metrica | TF-IDF + regresion logistica | DistilBERT |
|---|---:|---:|
| Accuracy | 88,60% | 83,83% |
| Macro precision | 89,20% | 83,64% |
| Macro recall | 88,60% | 83,83% |
| Macro F1 | 88,65% | 82,93% |
| Weighted F1 | 88,65% | 82,93% |

Los resultados corresponden al split de test oficial de Banking77 (3.080 ejemplos) y son los unicos datos de evaluacion publicados en la informacion disponible. El autor advierte de que estos numeros no deben interpretarse como rendimiento en produccion bancaria real.

## Requisitos de hardware

- VRAM estimada para el componente DistilBERT: del orden de cientos de megabytes en inferencia en fp32 (aproximadamente 66 M de parametros, es decir, unos 0,3 GB de pesos incluyendo la cabeza de 77 clases); no se proporcionan cifras oficiales en la ficha.
- Cabe con holgura en cualquier GPU de consumo, incluidas GTX 1060 o superiores, y puede ejecutarse en CPU con latencias de milisegundos por consulta.
- El baseline TF-IDF + regresion logistica se ejecuta en CPU sin GPU, con consumo de memoria muy reducido.
- Opciones de despliegue: el proyecto ofrece un servicio FastAPI propio; el componente DistilBERT es compatible con `transformers` y, al estar en safetensors, puede convertirse a GGUF para `llama.cpp` u Ollama aunque no se documenta en la ficha.
- No se publican datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| customer-support-transformer (DistilBERT) | ~66 M (modelo base) | No disponible | Accuracy 83,83% | No disponible | Hugging Face y GitHub |
| customer-support-transformer (TF-IDF + LogReg) | No aplica | No disponible | Accuracy 88,60% | No disponible | Hugging Face y GitHub |
| distilbert-base-uncased sin afinar | ~66 M | 512 tokens (dato estandar del modelo base) | No disponible | Apache 2.0 segun el modelo base | Hugging Face |
| Otros modelos afinados sobre Banking77 | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es la de los dos artefactos del propio repositorio. No se aportan datos de terceros sobre Banking77 en la informacion disponible.

## Limitaciones y advertencias

- El dataset define un conjunto fijo de 77 intenciones; las consultas fuera de esas categorias pueden clasificarse erroneamente.
- El autor senala un caso concreto: una peticion de congelar o bloquear una tarjeta puede clasificarse mal porque Banking77 no incluye una intencion especifica para ello.
- Las puntuaciones de confianza no son probabilidades calibradas y son posibles las predicciones incorrectas con alta confianza.
- El rendimiento medido en Banking77 no garantiza un comportamiento equivalente en conversaciones bancarias reales.
- El modelo solo soporta ingles.
- La licencia no esta declarada, por lo que no se puede confirmar el permiso de uso comercial.
- No debe emplearse para tomar decisiones financieras ni para ejecutar acciones como congelar tarjetas, aprobar reembolsos, iniciar transferencias o modificar ajustes de cuenta; se recomienda revision humana antes de actuar sobre cualquier prediccion.
- Los dos artefactos del repositorio requieren implementaciones de carga distintas; no se pueden cargar ambos con un unico pipeline generico de transformers.
- No se documenta el proceso de entrenamiento (hiperparametros, epocas, datos adicionales), lo que dificulta reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuvaraj9028/customer-support-transformer
- Codigo fuente en GitHub: https://github.com/persia9028/customer-support-transformer
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
