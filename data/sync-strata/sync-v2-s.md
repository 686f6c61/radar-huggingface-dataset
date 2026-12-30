# sync-strata/Sync-v2-S

## Resumen

Sync-v2-S es un paquete de pesos cuantizados del modelo Qwen3.8-Flash-Next, publicado por el usuario sync-strata bajo el identificador `sync-strata/Sync-v2-S`. No es un modelo entrenado desde cero, sino una recuantización de los expertos enrutados del modelo base Qwen3.8-Flash-Next mediante el códec FITQ v2.0.0 (`1.75 bpw`, `s_row` en FP32, bloque A8 de 128), orientada a inferencia en una única GPU de consumo. El repositorio ocupa 28,7 GB y requiere los ficheros compartidos `sync-strata/Sync-v2-shared`, que se descargan una vez y se reutilizan entre las variantes S, M, L y XL.

El modelo resuelve el problema de ejecutar un transformer de mezcla de expertos (MoE) de gran tamaño en hardware de consumo mediante cuantización extrema de los pesos de expertos, manteniendo los pesos densos sin cuantizar. Es relevante ahora porque el formato depende de un motor específico, Sync-Strata v0.3.0 o superior (un fork de Strata), y no es un GGUF autónomo: no carga en llama.cpp ni en Strata original. La licencia es Qwen Community License 1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre el modelo base Qwen3.8-Flash-Next |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FITQ v2.0.0 (`1.75 bpw`, `s_row` FP32, bloque A8 de 128) para expertos enrutados; pesos densos sin cuantizar |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | Paquete propietario FITQ v2.0.0 (`dense.bin`, `dense_nq.bin`, `experts.v3.bin`, `experts_k.txt`, metadatos JSON y TXT); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos desarrollado por el equipo Qwen. Sobre ese modelo, sync-strata aplica una recuantización de los expertos enrutados con el códec FITQ v2.0.0 a 1,75 bits por peso, usando `s_row` en FP32 y bloques A8 de 128 elementos, junto con metadatos de rotación Hadamard (`hadamard.txt`) y una tabla por experto de anchura de bits y libro de códigos (`experts_k.txt`). Los pesos densos se almacenan por separado en `dense.bin` (1,43 GiB) y `dense_nq.bin` (720,55 MiB) sin cuantizar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base; la model card del paquete no los detalla. La innovación técnica principal es el formato FITQ v2.0.0 y su compatibilidad con el motor Sync-Strata v0.3.0, que incluye una tabla de compatibilidad BF16 (`compat-bf16.json`) leída por el motor. El paquete incluye sumas de verificación SHA-256 en `SHA256SUMS.txt` y un manifiesto (`MANIFEST.json`) con tamaños y checksums de cada fichero.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next; no se detallan capacidades específicas adicionales en la model card.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; depende del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el paquete hace referencia a un `mmproj` BF16 opcional en los ficheros compartidos (procedente de `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`), lo que sugiere soporte multimodal opcional, aunque no se detalla en la model card.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Inferencia local en una sola GPU de consumo: el paquete está diseñado para ejecutar los expertos enrutados a 1,75 bpw con 32 GB de RAM recomendados y 28,7 GB de carga en disco, lo que permite probar un MoE de gran tamaño en equipos de gama alta doméstica.
- Evaluación de técnicas de cuantización extrema: permite medir la degradación de calidad de FITQ v2.0.0 frente al modelo base en tareas de generación y razonamiento.
- Desarrollo y pruebas del motor Sync-Strata: el paquete sirve como referencia para validar la carga de `dense.bin`, `experts.v3.bin`, la tabla de compatibilidad BF16 y la rotación Hadamard.
- Investigación sobre formatos de pesos alternativos a GGUF: útil para comparar el rendimiento de FITQ frente a cuantizaciones estándar de llama.cpp en el mismo modelo base.
- Despliegue experimental con soporte multimodal opcional: si se añade el `mmproj` BF16 de los ficheros compartidos, podría emplearse en tareas de visión y lenguaje, aunque no hay datos de calidad.
- Reproducción de entornos de investigación: los checksums SHA-256 y el manifiesto permiten verificar la integridad de los pesos en experimentos reproducibles con el modelo base Qwen3.8-Flash-Next.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el payload completo ocupa 28,72 GB (26,75 GiB) en disco y se recomiendan 32 GB de RAM, lo que sugiere un requisito de memoria cercano a los 28-30 GB para cargar el paquete en memoria.
- GPU recomendadas: no disponibles en la información proporcionada; el objetivo declarado es una única GPU de consumo, sin modelos concretos.
- Cabe en GPU de consumo: el diseño apunta a GPUs con al menos 24-32 GB de VRAM (por ejemplo, gama RTX 3090/4090 o superior), aunque no se confirma en la documentación.
- Opciones de despliegue: exclusivamente el motor Sync-Strata v0.3.0 o superior (fork de Strata). No es compatible con llama.cpp, Ollama, vLLM ni TGI en el estado actual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| sync-strata/Sync-v2-S | No disponible (MoE base Qwen3.8-Flash-Next) | No disponible | FITQ v2.0.0 (1,75 bpw) | Qwen Community License 1.0 | Sync-Strata v0.3.0+ |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | Pesos originales del modelo base | Qwen Community License 1.0 | Motores estándar de Qwen |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | No disponible | No disponible | GGUF (GSQ-RCO) | No disponible | llama.cpp y derivados |

## Limitaciones y advertencias

- El paquete no es un GGUF autónomo: no carga en llama.cpp ni en Strata original; requiere Sync-Strata v0.3.0 o superior.
- Es necesario descargar además los ficheros compartidos `sync-strata/Sync-v2-shared`, sin los cuales el paquete no funciona.
- La cuantización a 1,75 bpw de los expertos enrutados puede degradar la calidad frente al modelo base; no hay benchmarks publicados que cuantifiquen la pérdida.
- La licencia Qwen Community License 1.0 puede imponer restricciones al uso comercial; debe revisarse el fichero `LICENSE` del repositorio.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni longitud de contexto del modelo base en la documentación proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento en producción.
- Los resultados de la búsqueda web no contienen información relevante sobre este modelo: los enlaces encontrados corresponden a servicios no relacionados (Sync.com, Sync Spoofer, sync.so).

## Enlaces

- Hugging Face: https://huggingface.co/sync-strata/Sync-v2-S
- Ficheros compartidos: https://huggingface.co/sync-strata/Sync-v2-shared
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata (original): https://github.com/Niko1221/Strata
- GGUF opcional con mmproj BF16: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/sync-strata/Sync-v2-S/blob/main/LICENSE
- Checksums: https://huggingface.co/sync-strata/Sync-v2-S/blob/main/SHA256SUMS.txt
