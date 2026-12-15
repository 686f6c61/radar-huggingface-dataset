# nexiloopofficial/nexi-8-GGUF

## Resumen

NEXI-8 (GGUF) es una cuantizacion en formato GGUF de un modelo de chat denso de la familia Qwen3.5-9B, publicada por el usuario nexiloopofficial en Hugging Face bajo licencia Apache 2.0. El modelo esta disenado especificamente para el tramo de 8-10 GB de memoria, con enfasis en inferencia en CPU y en maquinas con 8 GB de RAM o VRAM. Los metadatos del Hub indican 8.953.803.264 parametros totales y un tamano de repositorio de 6,2 GB.

El autor justifica explicitamente que se trate de un modelo de generacion 3.5: las generaciones mas recientes de la familia (Qwen3.8 y Qwen4) no ofrecen variantes densas lo suficientemente pequenas para 8 GB, ya que Qwen4 parte de 35B-A3B y Qwen3.8 de 27B. Dentro de esa clase de memoria, el autor afirma que Qwen3.5-9B sigue siendo la mejor opcion abierta de chat segun revisiones independientes.

El repositorio incluye dos archivos: el modelo principal cuantizado en Q4_K_M (5,7 GB) y un borrador especulativo tambien en Q4_K_M (0,5 GB). El autor advierte que el borrador no aporta ganancia medible en CPUs saturadas de ancho de banda y solo ayuda en maquinas con mayor ancho de banda de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor mide consumo de RAM a contexto 4096) |
| Tipos de cuantizacion | Q4_K_M (archivo principal y borrador especulativo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Se trata de un modelo transformer denso de aproximadamente 8,95 mil millones de parametros, base Qwen3.5-9B, distribuido unicamente como pesos cuantizados en GGUF. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion practica del repositorio es la cuantizacion optimizada con imatrix (segun las etiquetas del Hub) y la inclusion de un modelo borrador para decodificacion especulativa. El autor reporta que este borrador no produce mejora medible en CPUs con ancho de banda saturado, lo que sugiere que la decodificacion especulativa solo es rentable en maquinas con mayor ancho de banda de memoria. La model card menciona tambien la posibilidad de desactivar el modo de razonamiento mediante el parametro `enable_thinking` en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a chat.
- Modo de razonamiento opcional, controlable mediante la plantilla de chat (etiquetas think).
- Inferencia en CPU como caso de uso principal, con cuantizacion Q4_K_M.
- Decodificacion especulativa mediante un modelo borrador separado de 0,5 GB.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en equipos sin GPU: con un pico medido de 8,6 GB de RAM a contexto 4096, el modelo cabe en portatiles y estaciones de trabajo con 8-10 GB de memoria y permite conversaciones privadas sin enviar datos a la nube.
- Despliegue en servidores CPU-only: el autor reporta 7,25 tok/s de decodificacion y 68,1 tok/s de prefill en un Xeon de 8 vCPU, suficiente para aplicaciones de chat interactivo con pocos usuarios concurrentes.
- Prototipado y evaluacion de modelos en entornos restringidos: util para desarrolladores que quieren probar un modelo de ~9B en contenedores o VM sin GPU antes de escalar a infraestructura mayor.
- Integracion en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` permite servirlo detras de una API compatible con OpenAI y conectarlo a clientes y frameworks existentes.
- Aplicaciones de chat con modo de razonamiento desactivable: el parametro `enable_thinking` permite alternar entre respuestas directas (menor latencia) y respuestas con razonamiento (mayor calidad) segun el caso de uso.
- Inferencia en el borde o en entornos air-gapped: al ser un archivo GGUF unico con licencia Apache 2.0, se puede distribuir y ejecutar en maquinas aisladas con llama.cpp sin dependencias de red.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un Xeon de 8 vCPU en modo CPU-only:

| Metrica | Valor |
|---|---|
| RAM pico (ctx 4096) | 8,6 GB |
| Decodificacion | 7,25 tok/s |
| Prefill | 68,1 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8,6 GB de pico a contexto 4096 con Q4_K_M (5,7 GB en disco); el borrador especulativo anade 0,5 GB.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU, aunque puede ejecutarse en GPU con llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con 10-12 GB de VRAM o mas (por ejemplo, RTX 3060 12 GB o superiores), aunque no hay mediciones publicadas en GPU.
- Opciones de despliegue: llama.cpp (llama-cli documentado por el autor), y por formato GGUF es compatible con Ollama y otros runners de GGUF; vLLM y TGI no estan confirmados para este archivo.
- Latencia y throughput: 7,25 tok/s de decodificacion y 68,1 tok/s de prefill en 8 vCPU Xeon; la decodificacion especulativa no aporta ganancia en CPUs con ancho de banda saturado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NEXI-8 (Qwen3.5-9B GGUF) | 8,95B | no disponible | Apache 2.0 | GGUF en Hugging Face | Optimizado para 8 GB, CPU-only |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible en esta ficha | no disponible | Modelo original del que deriva esta cuantizacion |
| NEXI-16 (Qwen4-35B-A3B) | 35B-A3B | no disponible | no disponible en esta ficha | mencionado por el autor | Requiere 16 GB; el autor lo recomienda si hay memoria suficiente |
| Qwen3.8 | 27B | no disponible | no disponible en esta ficha | mencionado por el autor | Fuera del tramo de 8 GB |

## Limitaciones y advertencias

- Modelo de generacion 3.5: el propio autor reconoce que no es la generacion mas reciente de la familia Qwen, sino la mejor opcion densa que cabe en 8 GB.
- El borrador especulativo no aporta mejora medible en CPUs con ancho de banda saturado; solo es util en maquinas de alto ancho de banda.
- No hay datos publicados sobre sesgos, idiomas soportados ni evaluaciones de calidad; el riesgo de alucinacion no esta cuantificado.
- La longitud de contexto real no se especifica; las mediciones de RAM solo cubren contexto 4096.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia exacta de los pesos base (Qwen3.5-9B) y sus terminos asociados no se detallan en la model card.
- Repositorio con pocas descargas (592) y cero likes: no hay validacion comunitaria amplia del rendimiento declarado.
- Las cifras de rendimiento provienen de un unico entorno (Xeon de 8 vCPU) y no deben generalizarse a otras CPUs o GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-8-GGUF
