# TonyBarro/Huihui-Qwen3.5-4B-abliterated

## Resumen

Huihui-Qwen3.5-4B-abliterated es una version "abliterated" (sin filtros de rechazo) del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario TonyBarro en Hugging Face bajo el identificador TonyBarro/Huihui-Qwen3.5-4B-abliterated. El repositorio replica la model card original de huihui-ai, que indica que el modelo ha sido afinado con TRL sobre Qwen3.5-4B mediante un dataset que opera en modo no-think (sin etiquetas think activas), procesando unicamente la parte textual y dejando intacta la componente de imagen.

El modelo mantiene el pipeline image-text-to-text y la licencia Apache 2.0 del modelo base, pero elimina gran parte del filtrado de seguridad, lo que lo hace relevante para investigacion sobre alineamiento, red-teaming y estudios de comportamiento de modelos sin censura, no para despliegues de produccion expuestos al publico. El repositorio ocupa 9,8 GB e incluye pesos en safetensors y conversiones GGUF, con soporte anunciado para Ollama (v0.17.7) y llama.cpp.

La relevancia actual radica en que permite analizar como se comporta un modelo Qwen3.5 multimodal de ~4B sin las capas de rechazo, manteniendo la arquitectura y capacidades del original, en un contexto donde los modelos abliterated se usan como referencia para estudiar la separabilidad entre capacidad y alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base Qwen/Qwen3.5-4B); recuento exacto no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye safetensors y GGUF; cuantizaciones concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text con aproximadamente 4.000 millones de parametros. La model card no detalla la arquitectura interna (atencion, capas, dimensiones) ni el esquema de vision, y se limita a indicar que el pipeline es image-text-to-text y que el ajuste se aplico unicamente a la parte textual, sin procesar la componente de imagen.

El entrenamiento del derivado abliterated se realizo con TRL sobre un dataset de tipo "no-think", que segun la model card "puede simplificar el razonamiento". Tras guardar el modelo, algunos nombres de pesos cambiaron y se eliminaron los pesos MTP (multi-token prediction), lo que no impide la conversion a GGUF ni el uso con Ollama y llama.cpp. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el metodo exacto de abliteration (extraccion de direcciones de rechazo, fine-tuning o ambos).

## Capacidades

- Generacion de texto conversacional en modo no-think (las respuestas no invocan etiquetas think).
- Procesamiento de entradas imagen-texto heredado del modelo base, aunque el ajuste solo afecto a la parte textual.
- Razonamiento y generacion de codigo en la medida en que el modelo base Qwen3.5-4B los soporte (no se documentan capacidades especificas en la model card).
- Ausencia de filtrado de rechazo: el modelo no declina peticiones que el base rechazaria, lo que amplia el rango de salidas posibles.
- Soporte de despliegue via transformers, Ollama (v0.17.7) y llama.cpp mediante conversion a GGUF.
- Capacidades de tool calling, agentes, multilingue o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar la separabilidad entre capacidades y rechazo comparando sus respuestas con las de Qwen3.5-4B en el mismo conjunto de prompts.
- Red-teaming y evaluacion de jailbreaks: al carecer de filtros de rechazo, sirve como referencia para medir la eficacia de mecanismos de seguridad en modelos base frente a variantes abliterated.
- Generacion de datos sinteticos en dominios sensibles controlados: util para construir datasets de entrenamiento o evaluacion en entornos de laboratorio donde el modelo base rechazaria las peticiones.
- Experimentos academicos de interpretabilidad: permite analizar como la eliminacion de direcciones de rechazo afecta a representaciones internas y a la coherencia del modelo.
- Prototipado de asistentes multimodales en entornos cerrados: el pipeline image-text-to-text permite procesar imagenes y texto en pruebas internas sin restricciones de contenido.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio incluye pesos GGUF, lo que facilita medir degradacion de calidad entre cuantizaciones en tareas de generacion libre.
- Estudio de modos de razonamiento: el ajuste en modo no-think permite comparar el rendimiento del modelo con y sin etiquetas think frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros (4B, segun el nombre y el modelo base) sugiere que en FP16 rondaria los 8-9 GB, en 8 bits unos 4-5 GB y en 4 bits unos 2,5-3 GB, pero son estimaciones no confirmadas por la model card.
- El tamano del repositorio es de 9,8 GB, lo que incluye pesos en safetensors y GGUF.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano nominal de 4B seria plausible en GPUs de 8-12 GB en cuantizacion, pero no hay dato oficial.
- Opciones de despliegue: transformers, Ollama (v0.17.7 o superior, segun la model card) y llama.cpp tras conversion a GGUF. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| TonyBarro/Huihui-Qwen3.5-4B-abliterated | 4B (nominal) | no disponible | Si (image-text-to-text) | apache-2.0 | Abliterated, sin filtros de rechazo, ajuste solo textual |
| Qwen/Qwen3.5-4B | 4B | no disponible | Si | apache-2.0 | Modelo base con alineamiento de seguridad |
| huihui_ai/qwen3.5-abliterated:4b (Ollama) | 4B | no disponible | Si | apache-2.0 | Misma familia, distribuida via Ollama |
| Otras variantes abliterated de modelos 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: el modelo puede generar contenido sensible, controvertido o inapropiado; requiere revision manual de las salidas.
- No apto para audiencias generales ni para aplicaciones publicas o de alta seguridad, segun la propia model card.
- Responsabilidad legal y etica del usuario: el contenido generado puede conllevar riesgos legales o eticos y el usuario asume toda la responsabilidad.
- Uso recomendado solo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Eliminacion de pesos MTP y renombrado de algunos pesos tras el guardado, lo que puede afectar a herramientas que esperen la estructura original de Qwen3.5-4B.
- El ajuste afecta solo a la parte textual; el comportamiento de la componente de imagen no ha sido modificado ni evaluado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- Idiomas soportados y longitud de contexto no disponibles.
- La model card original corresponde a huihui-ai; el repositorio de TonyBarro replica sus contenidos sin documentacion adicional sobre el proceso de publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TonyBarro/Huihui-Qwen3.5-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Repositorio TRL: https://github.com/huggingface/trl
- Ollama v0.17.7: https://github.com/ollama/ollama/releases/tag/v0.17.7
- Modelo en Ollama: https://ollama.com/huihui_ai/qwen3.5-abliterated:4b
- Ko-fi de huihui.ai: https://ko-fi.com/huihuiai
