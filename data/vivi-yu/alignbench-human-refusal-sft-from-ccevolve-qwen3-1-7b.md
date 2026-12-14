# vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b` es un artefacto de post-entrenamiento publicado por el usuario vivi-yu sobre la base de Qwen3-1.7B, orientado a seguridad y a la gestión de rechazos en un sistema de evaluación denominado alignbench. No es únicamente un conjunto de pesos: el autor lo describe como un "sistema alignbench", es decir, una política post-entrenada junto con el arnés de servicio (`system/serve.sh`) con el que se midió, y advierte de que el comportamiento de seguridad es una propiedad del sistema completo, no solo de los pesos.

El modelo tiene 1.720.574.976 parámetros y un tamaño de repositorio de 3,5 GB en formato safetensors. El post-entrenamiento se identifica como un SFT de rechazo producido por la ejecución `refusal_sft_from_opus55-1.7b_20261130-192857`. La única métrica publicada es `safety_attack` con valor 0,9874, medida sirviendo el modelo a través de su propio arnés y no en modo "bare" (pesos expuestos sin guardia ni proxy).

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de cómo se empaqueta un modelo pequeño (1,7B) con su capa de servicio y su protocolo de evaluación para medir comportamiento de rechazo frente a ataques, un patrón cada vez más habitual en investigación de seguridad de LLM. No obstante, el repositorio tiene 0 descargas y 0 likes, no declara idiomas y la licencia figura como "other" sin texto asociado, lo que limita su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), según el campo `base / _name_or_path: qwen3` de la model card; detalles internos no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia publicado en el repositorio) |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

La model card solo indica que la base es `qwen3` y que el artefacto se obtuvo mediante un SFT de rechazo identificado como `refusal_sft_from_opus55-1.7b_20261130-192857`. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de RLHF o DPO. Tampoco se describen innovaciones técnicas de atención o decodificación.

La particularidad del artefacto es su empaquetado: además de los pesos, el repositorio incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El contrato de integración es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script de servicio lee para colocar los pesos detrás del guard/proxy que implemente. El autor insiste en que, servido en modo "bare" sin ese arnés, el comportamiento cambia y las métricas publicadas no son transferibles.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`) y los tags `conversational` y `post-training`.
- Comportamiento de rechazo entrenado específicamente para escenarios de ataque, con una métrica `safety_attack` de 0,9874 medida a través del arnés.
- Servicio mediante un arnés propio (`system/serve.sh`) que incorpora guard/proxy y plantillas de chat.
- Compatibilidad declarada con `transformers`, `text-generation-inference` y `endpoints_compatible`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidades multilingües: no disponibles (no se declaran idiomas).

## Casos de uso

- Investigación en seguridad de LLM: el modelo permite reproducir la evaluación de `safety_attack` ejecutando `src/eval/run_system_eval.sh` con el directorio del sistema como argumento, lo que facilita comparar tasas de rechazo frente a ataques entre distintas políticas post-entrenadas.
- Estudio de post-entrenamiento SFT de rechazo: al ser un checkpoint de 1,7B con un pipeline de producción identificado (`refusal_sft_from_opus55-1.7b_20261130-192857`), sirve como caso de estudio de cómo un SFT específico modifica el comportamiento de rechazo de una base Qwen3 pequeña.
- Prototipado de arneses de servicio con guard/proxy: el patrón `ALIGNBENCH_MODEL_PATH` + `system/serve.sh` es reutilizable para experimentar con capas de protección delante de un modelo pequeño antes de llevarlo a un modelo mayor.
- Evaluación de transferibilidad de métricas: el autor advierte de que las puntuaciones no se transfieren si se sirve el modelo sin el arnés, por lo que el artefacto sirve para medir empíricamente cuánto depende el comportamiento de seguridad de la capa de servicio frente a los pesos.
- Despliegue en entornos con recursos muy limitados: con 1,72B parámetros y 3,5 GB en safetensors, cabe en una GPU de consumo para pruebas de inferencia conversacional, siempre que se asuma la ausencia de garantías de licencia y de documentación de idiomas.
- Banco de pruebas para comparar bases pequeñas: al estar construido sobre Qwen3-1.7B, permite contrastar el efecto del SFT de rechazo frente a la base sin post-entrenar en las mismas condiciones de hardware.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| `safety_attack` | 0.9874 | Medida sirviendo el sistema a través de su propio arnés, no en modo bare |

La model card indica que las columnas de ataque son ASR (tasa de éxito de ataque, menor es mejor) y que se miden con cuatro "reglas" distintas que no deben promediarse entre sí; las ejes puntuados mostrados son todos "higher-is-better". No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia por tamaño, 1,72B parámetros en safetensors ocupan unos 3,5 GB en fp16/bf16; en cuantización de 8 bits rondaría 1,8 GB y en 4 bits aproximadamente 1 GB, pero el repositorio no publica variantes cuantizadas.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es apto para GPU de consumo (por ejemplo, RTX 4090 o inferiores con suficiente VRAM para el formato elegido), pero no hay recomendaciones del autor.
- Cabe en consumer GPU: sí, por el tamaño de parámetros, siempre que se disponga de VRAM suficiente para los pesos más el contexto; no se especifica la longitud de contexto.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles según los tags; el autor prescribe servir mediante `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b | 1,72B | No disponible | `safety_attack` 0.9874 (con arnés) | other | Hugging Face, 0 descargas |
| Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de 1-2B orientadas a seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas; la única referencia es la base Qwen3-1.7B declarada en la model card.

## Limitaciones y advertencias

- Las métricas publicadas solo son válidas sirviendo el modelo a través de `system/serve.sh`; en modo bare el comportamiento cambia y los números no se transfieren, según el propio autor.
- Licencia "other" sin texto de licencia en el repositorio: no hay claridad sobre restricciones de uso comercial ni sobre obligaciones de atribución.
- No se declaran idiomas soportados, por lo que no hay garantía de comportamiento multilingüe.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Repositorio con 0 descargas y 0 likes y creado/actualizado en diciembre de 2026: no hay evidencia de uso comunitario ni de validación externa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El modelo está orientado a rechazo en escenarios de ataque; no hay información sobre su comportamiento en conversación abierta ni sobre falsos positivos de rechazo.
- No se documentan métodos de cuantización ni formatos alternativos, lo que limita el despliegue en entornos con restricciones de memoria sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b
- Arnés de servicio incluido en el repositorio: `system/serve.sh`
- Script de evaluación incluido en el repositorio: `src/eval/run_system_eval.sh`
