# smcs/s1x-r5-fp8-rep12k

## Resumen

s1x-r5-fp8-rep12k es un modelo de extracción estructurada de texto desarrollado por el usuario smcs a partir de Qwen/Qwen3.5-9B. Se trata de un ajuste fino orientado a tareas de extracción de información estructurada, con una plantilla de chat diseñada para entradas de hasta 12.000 caracteres que se escriben dos veces en el contexto. El modelo es exclusivamente de texto: se han eliminado la torre de visión y los pesos MTP del modelo base, quedando en 8.954 millones de parámetros con la clase `Qwen3_5ForCausalLM`.

La relevancia de esta variante reside en su cuantización: los pesos están en FP8 por bloques (e4m3, bloques de 128x128, activaciones dinámicas), lo que permite cargarlo con `vllm serve` sin flags adicionales y reduce el espacio en disco y memoria frente al modelo en BF16. El repositorio ocupa 11,0 GB y la licencia es Apache 2.0, heredada del modelo base.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para despliegues de extracción de datos vía API compatible con OpenAI. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), clase `Qwen3_5ForCausalLM`, solo texto |
| Parametros totales | 8.953.803.264 (8,954B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la plantilla de chat admite entradas de hasta 12.000 caracteres, escritas dos veces) |
| Tipos de cuantizacion | FP8 por bloques (e4m3, bloques 128x128, activaciones dinamicas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-9B, con la torre de visión y los pesos MTP (multi-token prediction) eliminados, lo que lo convierte en un modelo estrictamente de texto. La cuantización es FP8 por bloques con formato e4m3, bloques de 128x128 y activaciones dinámicas, declarada en el `quantization_config` del `config.json`. Esta configuración permite que `vllm serve` cargue el modelo sin flags adicionales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El sufijo "rep12k" y la nota de la model card sugieren que el ajuste se orientó a tareas de extracción estructurada con entradas de hasta 12.000 caracteres, pero no se detalla la metodología de entrenamiento ni los datos utilizados. La plantilla de chat mantiene el modo de razonamiento desactivado por defecto, salvo que la petición incluya `enable_thinking: true`.

## Capacidades

- Generación de texto y extracción estructurada de información a partir de entradas de hasta 12.000 caracteres.
- Modo de razonamiento opcional mediante `enable_thinking: true` en la petición; desactivado por defecto.
- Servicio mediante API de chat-completions compatible con OpenAI a través de vLLM.
- Generación determinista por defecto: `generation_config.json` fija temperatura 0 y un máximo de 2.048 tokens nuevos.
- Capacidades de tool calling y function calling: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no soportados (torre de visión eliminada).

## Casos de uso

- Extracción de campos estructurados de documentos: el modelo está ajustado para convertir texto libre de hasta 12.000 caracteres en salidas estructuradas, lo que encaja en pipelines de procesamiento de facturas, contratos o formularios.
- Procesamiento por lotes vía API compatible con OpenAI: al cargarse con `vllm serve` y exponer chat-completions, se integra directamente en orquestadores existentes sin adaptadores adicionales.
- Digitalización de correspondencia y correos: la ventana de entrada de 12.000 caracteres permite procesar hilos completos en una sola llamada con temperatura 0 para resultados reproducibles.
- Normalización de datos tabulares en texto: extracción de entidades y relaciones de informes para su volcado a bases de datos relacionales.
- Clasificación y etiquetado determinista: la configuración por defecto (temperatura 0, 2.048 tokens) es adecuada para tareas donde se requiere consistencia entre ejecuciones.
- Despliegue en infraestructura con memoria limitada: la cuantización FP8 reduce el peso del repositorio a 11,0 GB, lo que facilita su alojamiento en GPUs de gama alta de consumo o en instancias cloud de una sola GPU.
- Extracción con razonamiento opcional: para casos ambiguos, se puede activar `enable_thinking: true` y obtener una cadena de razonamiento antes de la salida estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11,0 GB en FP8; se necesita margen adicional para la caché KV y el runtime de vLLM, por lo que se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegues en producción con concurrencia; RTX 4090 (24 GB) para desarrollo y cargas moderadas.
- GPU de consumo: cabe en tarjetas con 24 GB o más (RTX 4090, RTX 3090); en tarjetas de 16 GB el margen es ajustado y depende de la longitud de contexto efectiva.
- Opciones de despliegue: `vllm serve smcs/s1x-r5-fp8-rep12k` es el método documentado por el autor; no se mencionan llama.cpp, Ollama ni TGI, y la cuantización FP8 por bloques limita la compatibilidad con esos runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smcs/s1x-r5-fp8-rep12k | 8,954B | no disponible | FP8 por bloques | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más informativa: esta variante elimina visión y MTP, aplica cuantización FP8 y ajusta la plantilla de chat para extracción estructurada, a costa de perder las capacidades multimodales del original. No se dispone de datos de rendimiento comparado con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- Sin benchmarks publicados: no es posible estimar su calidad frente al modelo base ni frente a alternativas.
- Idiomas soportados no documentados: se desconoce el comportamiento multilingüe y el riesgo de degradación fuera del inglés.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en extracción de campos no presentes en el texto de entrada.
- Contexto máximo no documentado: la plantilla admite entradas de 12.000 caracteres, pero se desconoce la ventana de tokens efectiva del modelo.
- La cuantización FP8 por bloques está pensada para vLLM; otros runtimes (llama.cpp, Ollama) pueden no soportarla.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-9B.
- La generación por defecto con temperatura 0 y 2.048 tokens puede truncar salidas estructuradas largas si no se ajusta `max_tokens`.
- El modo de razonamiento está desactivado por defecto; activarlo cambia el formato de salida y requiere parseo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smcs/s1x-r5-fp8-rep12k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
