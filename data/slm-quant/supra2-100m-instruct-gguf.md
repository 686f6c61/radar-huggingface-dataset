# SLM-Quant/Supra2-100M-Instruct-GGUF

## Resumen
Supra2-100M-Instruct-GGUF es una versión cuantizada en formato GGUF del modelo instructivo Supra2-100M-Instruct, desarrollado por SupraLabs y convertido por SLM-Quant. El modelo original tiene 100.684.032 parámetros de pesos (aproximadamente 100 millones) y está orientado a tareas conversacionales, según indica la etiqueta del repositorio.

El repo pone a disposición tres ficheros cuantizados (Q4_K_M, Q5_K_M y Q8_0) generados mediante un pipeline propio de SLM-Quant basado en llama.cpp. El tamaño total del repositorio es de 0,3 GB, lo que sitúa al modelo en la categoría de pequeños modelos de lenguaje (SLM) aptos para ejecución local en hardware muy modesto.

La relevancia actual radica en la disponibilidad de pesos ligeros y permisivos (licencia Apache 2.0) que pueden integrarse en entornos con recursos limitados. No hay información disponible en la documentación proporcionada sobre arquitectura base más allá de ser un modelo de pesos cuantizables en GGUF, ni sobre contexto, idiomas o datos de entrenamiento.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base convertible a GGUF mediante llama.cpp; etiqueta del tokenizer `smollm`) |
| Parametros totales | 100.684.032 (según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (tensor types detallados en la tabla de ficheros) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio quantizado de SupraLabs/Supra2-100M-Instruct) |

Detalle de ficheros cuantizados:

| Fichero | Tamaño | Tipos de tensor |
|---|---|---|
| Supra2-100M-Instruct-Q4_K_M.gguf | 64,00 MB | F32: 49, Q6_K: 13, Q4_K: 72 |
| Supra2-100M-Instruct-Q5_K_M.gguf | 71,73 MB | F32: 49, Q6_K: 13, Q5_K: 72 |
| Supra2-100M-Instruct-Q8_0.gguf | 103,20 MB | F32: 49, Q8_0: 85 |

## Arquitectura y entrenamiento
La documentación proporcionada no incluye detalles sobre la arquitectura del modelo base (tipo de transformer, atención, parámetros por capa, entrenamiento, datasets, uso de RLHF/DPO u otras técnicas). La model card de esta cuantización únicamente indica que se ha convertido desde SupraLabs/Supra2-100M-Instruct mediante llama.cpp y que el pre-tokenizer utilizado ha sido `smollm` a través de una copia parcheada del conversor.

La nota técnica del autor señala que los IDs de tokens coincidieron con los de Hugging Face en las entradas de prueba, pero advierte explícitamente de que esto no constituye una prueba para cualquier entrada posible. No se especifica el número de capas, dimensión de embeddings, mecanismo de atención, ni composición del dataset de entrenamiento.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp y herramientas derivadas (GGUF).
- Capacidades de función herramienta (tool calling), agentes, razonamiento matemático, visión, audio o modo de pensamiento: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no listados).

## Casos de uso
- Asistente conversacional embebido en aplicaciones de escritorio o móviles: los pesos Q4_K_M (64 MB) permiten incluirlos en distribuciones ligeras y ofrecer respuestas sin conexión a servidores remotos.
- Clasificación o generación corta en dispositivos de borde (edge computing): el modelo cabe íntegramente en memoria RAM de dispositivos con restricciones, como Raspberry Pi o microcontroladores con RAM suficiente.
- Prototipado rápido de pipelines de diálogo en local: los tres tamaños de cuantización permiten ajustar el equilibrio entre fidelidad y consumo de memoria sin cambiar la infraestructura.
- Filtrado y etiquetado de textos breves en preprocesos ETL: la naturaleza instructiva del modelo permite tareas de reformulación o resumen de entradas cortas dentro de pipelines de datos.
- Educación y experimentación didáctica: la licencia Apache 2.0 y el peso reducido facilitan que investigadores y estudiantes experimenten con cuantizaciones, evaluando la degradación de calidad entre Q4, Q5 y Q8.
- Base para ajuste fino ligero (LoRA/QLoRA) en entornos con una única GPU consumer: el modelo puede actuar como punto de partida para tareas específicas de nicho sin requerir grandes presupuestos de cómputo.
- Servicio de chat minimalista en entornos con CPU: mediante llama.cpp en CPU se puede servir un endpoint de chat para tareas de baja complejidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia (según tabla de ficheros):
  - Q4_K_M: 64,00 MB de pesos; con Overhead y KV cache estimado, viable en torno a 150-300 MB de RAM según contexto y lote.
  - Q5_K_M: 71,73 MB de pesos.
  - Q8_0: 103,20 MB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM puede ejecutar los tres ficheros; también es viable en CPU.
- Cabe en GPU consumer (RTX 3060, RTX 4090, integradas modernas con memoria compartida) y en dispositivos tipo Raspberry Pi.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y cualquier runtime compatible con GGUF (kobold.cpp, LM Studio, text-generation-webui con llama.cpp). No se indica compatibilidad con vLLM o TGI para GGUF en la documentación proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se ha proporcionado información suficiente sobre modelos comparables de la misma categoría (SLMs de ~100M parámetros en GGUF); por tanto, la comparativa se limita a los datos disponibles del propio repositorio.

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Supra2-100M-Instruct-GGUF (Q4_K_M) | ~100,68 M | No disponible | Apache 2.0 | GGUF | 64 MB, 72 tensores Q4_K y 13 Q6_K |
| Supra2-100M-Instruct-GGUF (Q5_K_M) | ~100,68 M | No disponible | Apache 2.0 | GGUF | 71,73 MB, 72 tensores Q5_K y 13 Q6_K |
| Supra2-100M-Instruct-GGUF (Q8_0) | ~100,68 M | No disponible | Apache 2.0 | GGUF | 103,20 MB, 85 tensores Q8_0 |
| SupraLabs/Supra2-100M-Instruct (original) | ~100,68 M | No disponible | Apache 2.0 | Safetensors (presumible) | Modelo base del que se derivan las cuantizaciones |

Comparativa frente a otros SLMs conocidos: no disponible en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a modelos de ~100 M de parámetros; no se han reportado métricas de evaluación, lo que incrementa la incertidumbre sobre la calidad de respuestas.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no están listados y la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, sin restricciones relevantes conocidas.
- Advertencia del conversor: el autor indica que la tokenización se probó con entradas concretas y que los IDs coincidieron, pero "no es una prueba para cualquier entrada posible", por lo que puede haber diferencias de comportamiento respecto al modelo original en input adverso o idiomas no verificados.
- Al ser pesos cuantizados, la calidad de la salida puede degradarse respecto a los pesos originales (especialmente en Q4_K_M), sin datos cuantitativos que lo midan.
- El repositorio está recién creado (actualizado en 2027-01-01) con 0 descargas y 0 «likes», lo que implica ausencia de validación comunitaria.
- No se ha publicado información sobre instrucciones de plantilla de chat específicas; si el tokenizer sigue la convención `smollm`, conviene verificar la plantilla antes de desplegar en producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/SLM-Quant/Supra2-100M-Instruct-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2-100M-Instruct
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponibles en la información proporcionada.
