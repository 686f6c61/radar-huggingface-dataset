# stealth-model/Qwen4

## Resumen

Qwen4 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el laboratorio Stealth Models bajo el identificador `stealth-model/Qwen4`. Se trata de una redistribución en formato GGUF de los pesos de Qwen4-35B-A3B, el primer modelo de la familia Qwen 4 con pesos abiertos, desarrollado originalmente por Alibaba. El modelo activa únicamente 3.000 millones de parámetros de un total de 35.000 millones por cada token generado, lo que permite ejecutarlo en hardware de consumo repartiendo los expertos entre VRAM y RAM del sistema.

La relevancia de esta ficha radica en que el repositorio combina dos cosas: por un lado, los ficheros GGUF optimizados para llama.cpp con cuantizaciones que van desde IQ3_XXS hasta Q8_K_XL, y por otro, una tabla n-grama de 20.000 millones de parámetros (11,5 GB en la mayoría de ficheros) que llama.cpp lee desde el SSD bajo demanda, sin consumir VRAM. El modelo soporta una ventana de contexto nativa de 1 millón de tokens, entrada de imagen y vídeo, y modos de razonamiento configurables (xhigh, high, low, off).

Conviene señalar una discrepancia importante: la información de Hugging Face declara 176.943.899.520 parámetros totales en safetensors, mientras que la model card habla de 35B totales y 3B activos. Esta ficha recoge ambos datos y advierte sobre la inconsistencia en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con tabla n-grama auxiliar de 20B |
| Parametros totales | 35B (según model card); 176.943.899.520 en safetensors según metadatos de HF |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens nativo |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (y Q2_K_XL, IQ1_S mencionadas como referencia de pérdida) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other"; la model card menciona Apache 2.0 para los pesos originales) |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en Q4_K, Q5_K, Q6_K, Q8_0 y F16 |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. La innovación principal es la incorporación de una tabla n-grama de 20.000 millones de parámetros que actúa como memoria auxiliar: llama.cpp la almacena en disco y lee únicamente las filas necesarias durante la inferencia, de modo que no ocupa VRAM y apenas consume RAM. El modelo incorpora además un proyector multimodal (mmproj) que habilita entrada de imagen y vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un modo de razonamiento configurable con cuatro niveles (xhigh, high, low, off), lo que sugiere algún tipo de entrenamiento orientado a razonamiento de longitud variable, pero no se detalla el proceso. El modelo base citado es Qwen/Qwen4-35B-A3B, con Qwen/Qwen3.8-Flash-Next como predecesor arquitectónico.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1 millón de tokens.
- Razonamiento con esfuerzo configurable: modos xhigh, high, low y off.
- Comprensión de imagen y vídeo mediante el proyector multimodal mmproj.
- Procesamiento de contexto largo (128k, 256k y hasta 1M tokens según configuración).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia conversacional de contexto largo: con 1M tokens de ventana, el modelo puede mantener conversaciones con documentación extensa adjunta sin truncar, útil en atención al cliente con historial completo o en análisis de contratos.
- Análisis de documentos con imágenes: gracias al proyector mmproj, se pueden procesar facturas, capturas de pantalla o diagramas junto con texto, en flujos de digitalización y extracción de datos.
- Procesamiento de vídeo para resumen: la entrada de vídeo permite generar descripciones o resúmenes de grabaciones, adecuado para moderación de contenido o accesibilidad.
- Despliegue en estaciones de trabajo con GPU de consumo: con IQ4_XS (20,5 GB en memoria) cabe en una RTX 3090 o 4090 de 24 GB, lo que permite inferencia local de un modelo de 35B en hardware asequible.
- Ejecución en Mac con memoria unificada: los ficheros IQ3_XXS e IQ4_XS están pensados para Macs de 24 a 36 GB, habilitando uso local en portátiles Apple Silicon.
- Razonamiento de alta intensidad bajo demanda: el modo xhigh permite activar cadenas de razonamiento largas para tareas matemáticas o lógicas, mientras que el modo off reduce latencia en tareas simples.
- Servicio con llama-server: el repositorio incluye comandos listos para `llama-server` con ajustes de `--n-cpu-moe` por cada configuración de hardware, lo que facilita montar un endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Qwen3.8-27B | Qwen3.6-35B-A3B |
|---|---|---|---|
| StealthMark 1.9.2 (global) | 45,7 | 49,0 | 18,4 |
| StealthMark General Intelligence | 41,6 | no disponible | no disponible |
| StealthMark Visual Intelligence | 55,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de StealthMark proceden del propio autor del repositorio (Stealth Models) y deben interpretarse con cautela por posible sesgo de evaluación.

## Requisitos de hardware

- VRAM estimada según cuantización (solo pesos del modelo, sin tabla n-grama):
  - IQ3_XXS: 17,2 GB en memoria.
  - IQ4_XS: 20,5 GB en memoria.
  - Q4_K_XL: 24,7 GB en memoria.
  - Q5_K_XL: 27,8 GB en memoria.
  - Q8_K_XL: 40,5 GB en memoria.
- La tabla n-grama añade 11,5 GB (21,8 GB en Q8_K_XL) en disco, leída bajo demanda sin coste de VRAM.
- GPU recomendadas: RTX 3090, RTX 4090, RX 7900 XTX (24 GB) con IQ4_XS; RTX 5090 (32 GB) con Q5_K_XL; 48 GB o más con Q8_K_XL.
- Configuraciones mixtas GPU + RAM: una GPU de 8, 12 o 16 GB combinada con 32 GB de RAM del sistema puede ejecutar Q4_K_XL repartiendo expertos con `--n-cpu-moe` (valores de 38, 31 y 23 respectivamente a 128k de contexto).
- Mac: IQ3_XXS para 24 GB, IQ4_XS para 32-36 GB, Q5_K_XL para 48 GB, Q8_K_XL para 64 GB o más.
- Despliegue: llama.cpp (versión del 3 de diciembre de 2026 o posterior, PR #33626), con `llama-server`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | StealthMark | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | 3B | 1M | 45,7 | qwen-community-1.0 / Apache 2.0 |
| Qwen3.8-27B | 27B | no disponible | no disponible | 49,0 | no disponible |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | 18,4 | no disponible |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Inconsistencia en el recuento de parámetros: los metadatos de Hugging Face indican 176.943.899.520 parámetros en safetensors, mientras que la model card habla de 35B totales. Esta discrepancia no se resuelve en la información disponible y debe verificarse antes de cualquier uso en producción.
- Licencia ambigua: la model card declara Apache 2.0 para los pesos originales, pero la licencia del repositorio es "qwen-community-1.0" etiquetada como "other". Es necesario revisar el fichero LICENSE antes de uso comercial.
- Los benchmarks StealthMark son propios del autor del repositorio (Stealth Models), lo que introduce un posible sesgo de evaluación.
- Idiomas soportados no especificados: no hay información sobre cobertura multilingüe, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Requiere llama.cpp de una versión concreta (3 de diciembre de 2026 o posterior); versiones anteriores no soportan Qwen 4.
- La tabla n-grama de 20B añade complejidad operativa: requiere almacenamiento en SSD y depende del rendimiento de lectura de disco.
- El contexto de 1M tokens requiere configuraciones de memoria específicas; en GPUs de 8-16 GB con RAM limitada puede no ser viable.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4
- Resultados de benchmarks del autor: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- PR de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Sitio de Stealth Models: https://stealthmodels.com
- Fichero de licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
