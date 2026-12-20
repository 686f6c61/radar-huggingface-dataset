# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-v2 es una derivación comunitaria no oficial del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario yasono-enpitsu. El objetivo del ajuste es doble: reducir la mezcla de inglés y chino en las respuestas generadas en japonés y disminuir la tasa de rechazos, manteniendo las capacidades conversacionales y multimodales del modelo base. La versión actual, v2.1, está construida sobre Qwen4-35B-A3B-Unbound v1.4 de nokeep, una variante previa que ya aplicaba un proceso de "desbloqueo" sobre el modelo original.

El modelo es de tipo MoE (Mixture of Experts), con 56.376.690.560 parámetros totales según los metadatos del Hub y aproximadamente 35B de parámetros activos por token, tal como indica el sufijo A3B del nombre. Se distribuye en cuatro formatos: GGUF Q4_K_M para llama.cpp y Strata, Basalt NVFP4 para GPUs RTX 5000 (Blackwell), FP8 en safetensors para vLLM/SGLang/Transformers y BF16 en safetensors para recuantización o entrenamiento. La licencia es Apache 2.0 y el repositorio acumula 85.942 descargas y 59 likes en el momento de la consulta.

La relevancia de esta ficha radica en que el modelo incorpora una corrección específica para japonés (un parche de una columna con escala 1.15 aplicado en la capa de salida en BF16) y soporte de visión mediante el archivo mmproj-BF16.gguf en el formato GGUF. No obstante, se trata de un derivado no oficial, con evaluación limitada a pruebas caseras del autor sobre 20 preguntas en japonés, por lo que cualquier uso en producción debe considerar la ausencia de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | Aproximadamente 35B (indicado por el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (con PLE Q5_0 estándar u opcional Q8_0), Basalt NVFP4 (con PLE IQ4_NL estándar u opcional Q8_0), FP8, BF16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, Basalt (NVFP4), safetensors (FP8 y BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 56.376.690.560 parámetros totales y aproximadamente 35B activos por token. La model card menciona la existencia de tablas PLE (Engram) que se distribuyen como archivos separados en los formatos GGUF y Basalt: en GGUF la tabla estándar es Q5_0 (14,08 GB) con opción Q8_0 (21,76 GB); en Basalt la estándar es IQ4_NL (34,4 GB totales) con opción Q8_0 (44,6 GB totales). No se detalla en la información disponible el número de expertos, la dimensión del modelo ni la composición del dataset de entrenamiento original.

El proceso de ajuste de Enpitsu-JA v2.1 consistió en tres pasos documentados por el autor: primero, actualizar la base a Qwen4-35B-A3B-Unbound v1.4 de nokeep; segundo, aplicar directamente en BF16 un parche de una columna para japonés con escala 1.15 (el mismo que en v2.0) sobre la capa de salida, de modo que no es necesario aplicar parches adicionales; y tercero, generar las distintas cuantizaciones (GGUF Q4_K_M-Paired, Basalt NVFP4, FP8 y BF16). No se especifica si hubo RLHF, DPO ni el número de tokens de entrenamiento. El modelo base Unbound, a su vez, es una variante que reduce los rechazos del Qwen4 original, pero la model card no detalla su metodología.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con una reducción documentada de la mezcla de inglés y chino en respuestas en japonés (de 14/40 a 6/40 en la comparación casera v2.0 vs v2.1).
- Razonamiento y respuesta a preguntas de formato corto: el autor reporta 18/20 aciertos en preguntas de respuesta corta y formato en v2.1 frente a 16/20 en v2.0.
- Parafraseo con preservación de condiciones: 6/6 en v2.1 frente a 2/6 en v2.0, según la evaluación casera del autor.
- Soporte de tool calling / function calling: la model card indica que se verificó la propuesta de llamadas a herramientas en japonés con Basalt 0.7.3 sobre RTX 5090.
- Capacidad multimodal de visión: el formato GGUF incluye el archivo mmproj-BF16.gguf (codificador de imágenes) y el formato Basalt incorpora los pesos de imagen; el autor confirma la entrada de imágenes en Basalt sobre RTX 5090.
- Modo conversacional multi-turno (etiqueta "conversational" en el Hub).
- Capacidad de "uncensored" o baja tasa de rechazo, según la propia model card.
- No se documentan capacidades de audio, ni modo de razonamiento extendido (thinking), ni soporte de agentes multi-paso más allá del tool calling mencionado.

## Casos de uso

- Atención al cliente en japonés: el modelo está específicamente ajustado para evitar la mezcla de inglés y chino en respuestas en japonés, lo que lo hace adecuado para chatbots de soporte en ese idioma; la reducción de rechazos también ayuda a que no derive consultas legítimas a un humano por cautela excesiva.
- Generación de código con tool calling en pipelines de CI/CD: el soporte verificado de propuesta de llamadas a herramientas en japonés permite integrarlo en flujos donde el modelo sugiere invocaciones a funciones o APIs; requiere validación humana por la ausencia de benchmarks de código.
- Procesamiento de documentos con imágenes en japonés: la combinación de visión (mmproj-BF16.gguf en GGUF o pesos de imagen en Basalt) y ajuste para japonés permite extraer información de capturas, formularios o diagramas con texto japonés.
- Asistente de escritura y parafraseo en japonés: la mejora en parafraseo con preservación de condiciones (6/6 en la evaluación casera) lo hace utilizable para reescritura de textos manteniendo restricciones de formato o tono.
- Despliegue en estación de trabajo con RTX 5090: el formato Basalt NVFP4 está diseñado para GPUs Blackwell y el autor lo verificó en RTX 5090 con Basalt 0.7.3, lo que permite uso local con visión y tool calling sin infraestructura de servidor.
- Despliegue en servidor con vLLM o SGLang: el formato FP8 en safetensors permite servir el modelo en infraestructura estándar de inferencia, aunque no se han publicado métricas de throughput ni latencia.
- Investigación sobre ajuste de idioma en modelos MoE: el parche de una columna con escala 1.15 y los archivos patch_spec.json / unbound_ja1col_patch.npz permiten reproducir y estudiar el efecto del ajuste en la capa de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo proporciona una evaluación casera con 20 preguntas en japonés (cada una generada dos veces) sobre RTX 5090 con llama.cpp y GGUF Q4_K_M:

| Métrica (evaluación casera del autor) | v2.0 | v2.1 |
|---|---:|---:|
| Mezcla de inglés/chino en respuestas en japonés | 14/40 | 6/40 |
| Acierto en respuesta corta y formato | 16/20 | 18/20 |
| Parafraseo con preservación de condiciones | 2/6 | 6/6 |

El autor advierte que la mezcla de idiomas no desaparece por completo y que la evaluación no es un benchmark estandarizado. No hay datos comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según los tamaños de archivo publicados):
  - GGUF Q4_K_M: 23,98 GB el cuerpo + 14,08 GB la tabla PLE Q5_0 estándar = aproximadamente 38 GB en disco; con la PLE Q8_0 opcional (21,76 GB) el total sube a unos 45,7 GB.
  - Basalt NVFP4: 34,4 GB con PLE IQ4_NL estándar; 44,6 GB con PLE Q8_0 opcional (unos 10,24 GB más).
  - FP8 y BF16 en safetensors: no se indica el tamaño exacto en la información disponible, aunque el repositorio completo ocupa 199,0 GB.
- GPU recomendadas: RTX 5090 (Blackwell) para el formato Basalt NVFP4, verificado por el autor con Basalt 0.7.3; para GGUF, el autor usó RTX 5090 con llama.cpp. No se especifican recomendaciones para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, en RTX 5090 con el formato Basalt NVFP4 (34,4 GB) o GGUF Q4_K_M (38 GB con PLE Q5_0). No se indica si cabe en GPUs de consumo con menos VRAM (por ejemplo, RTX 4090 de 24 GB), y los tamaños publicados sugieren que no sin offloading.
- Opciones de despliegue: llama.cpp y Strata (Qwen4) para GGUF; Basalt 0.7.3 para NVFP4; vLLM, SGLang y Transformers para FP8 y BF16 en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA-v2 (este modelo) | 56,4B totales, ~35B activos | No disponible | Apache 2.0 | GGUF, Basalt NVFP4, FP8, BF16 | Ajuste para japonés y baja tasa de rechazo; derivado no oficial |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,4B totales, ~35B activos | No disponible | Apache 2.0 (según el modelo base citado) | No disponible en la información | Modelo original de Alibaba Cloud; sin ajuste específico para japonés |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 | No disponible | No disponible | No disponible | GGUF, Basalt | Variante "unbound" que reduce rechazos; base directa de Enpitsu-JA v2.1 |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | No disponible (LoRA) | No disponible | No disponible | LoRA | Corrección multilingüe original atribuida a @AVTamara; citada como crédito |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado comunitario no oficial: la model card indica explícitamente que no está respaldado por los autores originales (Alibaba Cloud, nokeep).
- Modelo con baja tasa de rechazo ("uncensored"): el autor recomienda tratar todas las salidas como no confiables y verificarlas antes de usarlas; el usuario asume toda la responsabilidad legal, de licencia y ética.
- Evaluación limitada: los únicos datos de rendimiento son pruebas caseras del autor con 20 preguntas en japonés; no hay benchmarks estandarizados ni evaluación independiente.
- La mezcla de inglés y chino en respuestas en japonés no se elimina por completo (6/40 casos en la evaluación casera de v2.1).
- Idiomas soportados limitados a japonés e inglés; no se documenta soporte para español ni otros idiomas.
- Longitud de contexto no disponible en la información proporcionada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse los archivos NOTICE y CREDITS.md del repositorio para cumplir con las atribuciones de los modelos base y del LoRA de corrección multilingüe.
- No se han publicado métricas de latencia, throughput ni requisitos de VRAM oficiales; los tamaños de archivo son la única referencia.
- El repositorio completo ocupa 199,0 GB, por lo que descargar todas las variantes requiere espacio considerable; la model card recomienda descargar un conjunto completo de archivos de la misma revisión (incluido mmproj-BF16.gguf para visión en GGUF).
- El archivo mmproj-BF16.gguf de v2.1 tiene el mismo nombre que el de v2.0 pero contenido distinto; hay que actualizarlo al cambiar de versión.

## Enlaces

- Repositorio principal (GGUF + Basalt): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2
- Repositorio GGUF/Basalt (nombre anterior): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Repositorio FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Repositorio BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Versión v2.1 (tag): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.1
- Versión v2.0 (tag): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.0
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Unbound GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Unbound Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Sitio de nokeep: https://nokeep.ai
- Documentación del repositorio: USAGE.md, CHANGES.md, REPRODUCE.md, EVALUATION.md, engram/README.md, SHA256SUMS.txt, LICENSE, NOTICE, CREDITS.md (todos dentro del repositorio principal)
