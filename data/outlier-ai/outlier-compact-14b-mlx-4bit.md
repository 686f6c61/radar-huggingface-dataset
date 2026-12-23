# Outlier-Ai/Outlier-Compact-14B-MLX-4bit

## Resumen

Outlier-Compact-14B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Outlier-Ai para ejecucion local en Apple Silicon (chips M1, M2, M3 y M4) usando el framework MLX. El modelo base es un transformer decoder-only de Qwen2.5 de 14.000 millones de parametros, ajustado para instrucciones, conversacion, tool calling y function calling, con soporte declarado para 15 idiomas.

La relevancia de esta publicacion es limitada: la propia model card la marca como "Research checkpoint" y "Superseded", un artefacto de una linea anterior de modelos de Outlier que ya no se recomienda como descarga de produccion y que no se distribuye en la aplicacion Outlier. El repositorio se conserva por reproducibilidad e historico, con un tamano de 16,7 GB y 56 descargas en el momento de la consulta.

El interes practico reside en que permite ejecutar un modelo de 14B en Macs con memoria unificada moderada mediante cuantizacion de 4 bits, aunque el autor advierte que puede contener adaptadores u overlays experimentales que no llegaron al producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), cuantizado a 4 bits |
| Parametros totales | 14B (segun el nombre del modelo y el modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX); las etiquetas mencionan tambien AWQ, sin detalle adicional |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint instruct Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2.5. No se dispone de informacion sobre el proceso de cuantizacion concreto (calibracion, grupo de cuantizacion, tratamiento de capas sensibles) ni sobre adaptadores adicionales, aunque la model card advierte que el artefacto puede incluir adaptadores u overlays experimentales.

No hay datos publicados en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas de esta publicacion mas alla de la propia cuantizacion MLX para Apple Silicon.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento y conocimiento general, segun los ejemplos de la model card (explicaciones divulgativas, resumenes).
- Soporte de tool calling y function calling (etiquetas `function-calling` y `tool-use`).
- Capacidades multilingues en 15 idiomas, incluidos espanol, ingles, chino, frances, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline en Apple Silicon mediante MLX y Metal.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en modo instruct sin conexion, aprovechando la ejecucion en Metal sobre memoria unificada de Apple Silicon.
- Automatizacion con tool calling en flujos de escritorio: las etiquetas de function calling permiten integrarlo en agentes locales que invocan APIs o scripts del sistema, aunque al ser un checkpoint de investigacion conviene validar el comportamiento antes de usarlo en produccion.
- Resumen y explicacion de documentos en varios idiomas: los ejemplos de la model card cubren resumenes y explicaciones divulgativas, utiles para procesar textos en cualquiera de los 15 idiomas declarados.
- Prototipado de aplicaciones edge/on-device: sirve para experimentar con inferencia privada y offline en portatiles Mac antes de migrar a un modelo de la linea actual de Outlier.
- Reproduccion de experimentos: al estar preservado por reproducibilidad, es adecuado para replicar resultados de la linea anterior de modelos Outlier.
- Evaluacion comparativa de cuantizaciones MLX de 4 bits frente al modelo base Qwen2.5-14B-Instruct en tareas de chat y generacion.
- Generacion de codigo y matematicas basicas: al heredar las capacidades del modelo base Qwen2.5-14B-Instruct, puede usarse para asistencia de programacion local, con la cautela de que no hay benchmarks publicados para esta version cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de sus experimentos internos no corresponden a pruebas de release, y no se incluyen tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada; el repositorio ocupa 16,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas margen para el contexto y el runtime MLX.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4), segun las etiquetas del repositorio.
- No es compatible con GPU NVIDIA/AMD de forma nativa, al estar en formato MLX.
- Opciones de despliegue: framework MLX en macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier-Compact-14B-MLX-4bit | 14B (4 bits) | No disponible | Apache 2.0 | Hugging Face (checkpoint de investigacion) |
| Qwen/Qwen2.5-14B-Instruct | 14B | No disponible en la informacion | Apache 2.0 | Hugging Face (modelo base) |
| Outlier-Lite-9B-MLX-4bit | 9B | No disponible | No disponible | Hugging Face (linea actual de Outlier) |
| Outlier-Quick-26B-MLX-4bit | 26B | No disponible | No disponible | Hugging Face (linea actual de Outlier) |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card lo marca como "Research checkpoint" y "Superseded"; no se recomienda como descarga de produccion.
- Posibles adaptadores u overlays experimentales que no llegaron al producto final; el autor pide tratar como provisionales las afirmaciones tecnicas de revisiones anteriores.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas para esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue se declara por etiquetas, sin evaluacion publicada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, aunque el estado de "artefacto de investigacion" desaconseja su uso en produccion.
- Compatibilidad limitada a Apple Silicon y al runtime MLX; no apto para despliegues en GPU NVIDIA/AMD ni en servidores Linux sin adaptacion.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
