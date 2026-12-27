# wlsdyd5373/jinyong-persona-qwen3.5-4b-wllama

## Resumen
Jinyong Persona Qwen3.5-4B for wllama es un modelo de generación de texto en coreano, publicado por el usuario wlsdyd5373 en Hugging Face. Se construye sobre el modelo base Qwen/Qwen3.5-4B de Alibaba (Qwen), al que se le ha aplicado un ajuste fino mediante un adaptador LoRA (checkpoint-768) orientado a adquirir un tono conversacional en coreano. El resultado se fusiona en BF16 y se convierte a GGUF para ejecución en navegador.

La relevancia de esta publicación es práctica: ofrece un modelo conversacional pequeño (4.205.751.296 parámetros según los metadatos del Hub) empaquetado específicamente para `@wllama/wllama` 4.1.0 y WebGPU en Chrome, lo que permite ejecutar generación de texto en cliente sin infraestructura de servidor. La licencia Apache 2.0 y el formato GGUF de bajo peso (2,5 GB de repositorio) lo hacen adecuado para prototipos de chat ligero en coreano.

No obstante, el modelo no ha recibido descargas ni "likes" en el momento de la consulta y no incluye resultados de benchmarks ni datos detallados sobre el conjunto de datos de entrenamiento del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, modelo base Qwen3.5-4B con adaptador LoRA fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (tensores de embedding en Q3_K) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shardado en 7 archivos) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, una arquitectura transformer de la familia Qwen3.5. Sobre ese modelo base se ha entrenado un adaptador LoRA, del que se indica únicamente el checkpoint-768, para aprender un estilo de conversación cotidiana corta en coreano. El adaptador se ha fusionado con los pesos base en BF16 y posteriormente se ha convertido a GGUF.

La cuantización empleada combina Q4_K_M para la mayor parte de los tensores y Q3_K para los embeddings, con un total de 2.492.922.464 bytes repartidos en siete archivos que deben cargarse en orden de nombre desde el mismo directorio. La plantilla de chat se configura con `enable_thinking` a `false`, es decir, sin modo de razonamiento explícito. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones arquitectónicas adicionales.

## Capacidades
- Generación de texto conversacional en coreano con respuestas breves y tono de chat cotidiano.
- Ejecución en navegador mediante `@wllama/wllama` 4.1.0 y WebGPU (verificado en Chrome según la model card).
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Plantilla de chat con `enable_thinking` configurable; en la verificación se usó desactivado.
- No se documentan capacidades de visión, audio, tool calling, agentes o razonamiento multi-paso.
- Multilingüe: no disponible; el único idioma declarado es el coreano.

## Casos de uso
- Asistente conversacional en navegador: el modelo puede integrarse vía `@wllama/wllama` con WebGPU para ofrecer chat en coreano completamente en cliente, sin enviar datos a un servidor, gracias a su formato GGUF y tamaño de 2,5 GB.
- Prototipado de personajes y chatbots ligeros: el ajuste de persona permite generar respuestas con una voz y un registro determinados, útil para demos de presonajes conversacionales.
- Aplicaciones educativas o de práctica de coreano: conversaciones cortas de temática cotidiana pueden servir para ejercicios de comprensión y producción en entornos sin conexión.
- Web apps con privacidad por diseño: al ejecutarse localmente en el navegador, encaja en casos donde no se deben exportar conversaciones de usuarios.
- Evaluación y estudio de modelos pequeños ajustados con LoRA: sirve como referencia de un pipeline completo (base Qwen → LoRA → fusión BF16 → GGUF en varios shards) reproducible por investigadores.
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K_M/Q3_K reduce la huella y permite inferencia en equipos de consumo con GPU integrada o discreta y en navegador con WebGPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 2,5 GB y los pesos suman 2.492.922.464 bytes; se necesita memoria adicional para activaciones y KV cache. Como referencia orientativa, un modelo de ~4.200 millones de parámetros en Q4_K_M suele requerir del orden de 3-4 GB de memoria, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la documentación. La model card indica que la compatibilidad y la velocidad varían según el dispositivo y que se requiere memoria extra más allá del tamaño de los pesos.
- Consumer GPU: no disponible como lista oficial; por tamaño, es compatible con GPUs con al menos 4 GB de VRAM disponible en la práctica, pero no se documentan pruebas formales.
- Opciones de despliegue: `@wllama/wllama` 4.1.0 en navegador con WebGPU (verificado en Chrome). Dado el formato GGUF, es susceptible de usarse con otros motores compatibles con GGUF, aunque no se mencionan en la model card.
- Latencia y throughput: no disponible.
- Requisito de carga: los 7 archivos deben colocarse en el mismo directorio y cargarse en orden de nombre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jinyong Persona Qwen3.5-4B (este) | 4.205.751.296 | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base) | No disponible en la ficha | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de ajuste LoRA/GGUF en coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es con su modelo base, Qwen/Qwen3.5-4B, respecto al cual este modelo añade una fusión LoRA de persona en coreano y la conversión a GGUF en 7 shards. No se conocen otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación: la model card advierte de que las respuestas se generan por IA y pueden no coincidir con la opinión o los hechos relativos a personas reales.
- Privacidad: el autor recomienda no introducir información personal.
- Sesgos: no se documentan sesgos específicos ni análisis de seguridad; al tratarse de un ajuste de persona sobre un modelo base, los sesgos pueden heredarse tanto del base como del dataset de ajuste.
- Idioma: el único idioma declarado es el coreano; no hay garantías de calidad en castellano ni en otros idiomas.
- Contexto: no se declara longitud de contexto; no debe asumirse una ventana amplia.
- Licencia: Apache 2.0 permite uso comercial y redistribución sujeto a las condiciones de la licencia y a las del modelo base Qwen.
- Producción: el modelo tiene 0 descargas y 0 "likes", y no cuenta con benchmarks ni validación independiente; debe evaluarse antes de usuarios finales. La carga requiere los siete shards en orden.
- Hardware: la ejecución exige memoria adicional más allá del tamaño de los pesos y el comportamiento varía según el dispositivo (WebGPU).

## Enlaces
- Hugging Face: https://huggingface.co/wlsdyd5373/jinyong-persona-qwen3.5-4b-wllama
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
