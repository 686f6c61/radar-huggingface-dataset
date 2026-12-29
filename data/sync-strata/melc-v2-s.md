# sync-strata/Melc-v2-S

## Resumen

Melc-v2-S es un pack de expertos re-cuantizado con el codec FITQ v2.0.0 a 1,75 bits por peso (bpw), con `s_row` en FP32 y bloques A8 de tamano 128, del modelo Mixture-of-Experts Qwen4-35B-A3B de la familia Qwen. Lo publica sync-strata con licencia Apache 2.0 y esta disenado para inferencia en una sola GPU de consumo mediante el motor Sync-Strata v0.3.0 o superior, un fork de Strata.

El pack ocupa 7,86 GB (7,32 GiB) y no es un GGUF autonomo: no carga en llama.cpp ni en Strata upstream. Requiere descargar ademas las partes compartidas `sync-strata/Melc-v2-shared`, que se reutilizan entre las variantes S, M, L y XL, y reserva unos 16 GB de RAM recomendados. El repo contiene los pesos densos (772 MiB), los expertos enrutados en formato FITQ (`experts.v3.bin`, 6,56 GiB) y tablas auxiliares de rotacion Hadamard, perfiles de uso de expertos y metadatos de compatibilidad BF16.

Su relevancia es practica: comprime un MoE de 35.000 millones de parametros totales hasta un tamano de 7,9 GB, lo que abre la puerta a ejecutarlo en tarjetas consumer con 16 GB o 24 GB de VRAM. El modelo base procede de un lanzamiento muy reciente (publicado y actualizado el 29 de diciembre de 2026) y no presenta descargas ni valoraciones, por lo que conviene tratarlo como material experimental para evaluacion temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) heredada de Qwen4-35B-A3B; capa densa + expertos enrutados |
| Parametros totales | 35.000 millones (segun denominacion del modelo base) |
| Parametros activos | 3.000 millones (A3B, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0, 1,75 bpw, `s_row` FP32, bloques A8 de tamano 128; pesos densos y E/S en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | Pack propietario `.bin` (dense.bin, experts.v3.bin) con MANIFEST.json, SHA256SUMS.txt e index.txt; no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos por token (A3B). Melc-v2-S no es un entrenamiento nuevo: es una re-cuantizacion post-entrenamiento del modelo de Qwen, con relacion `base_model_relation: quantized` respecto a Qwen/Qwen4-35B-A3B.

La innovacion tecnica esta en el codec FITQ v2.0.0 y en el esquema de particionado del pack. Los expertos enrutados se almacenan en `experts.v3.bin` a 1,75 bpw con escala de fila `s_row` en FP32 y bloques A8 de 128 elementos; los pesos densos (772 MiB) se mantienen en el pack en un archivo separado. El engine aplica una rotacion Hadamard (metadatos en `hadamard.txt`), dispone de perfiles de uso de expertos (`expert-profile.bin`) para decidir que expertos cargar o descargar, y una tabla de anchos de bit y codebooks por experto (`experts_k.txt`) que permite cuantizacion heterogenea. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Ruta MoE con 3.000 millones de parametros activos, pensada para reducir coste de inferencia por token frente a un modelo denso de 35.000 millones.
- Capacidades especificas de codigo, matematicas, tool calling, agentes y vision: no disponible en la informacion del pack; deben verificarse contra la model card de Qwen/Qwen4-35B-A3B.
- Multilingue: no disponible.
- Modo think o capacidades de vision/audio: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el pack de 7,86 GB cabe en tarjetas de 16 GB o 24 GB con Sync-Strata v0.3.0, lo que permite servir un MoE de 35.000 millones en un puesto de trabajo sin servidores dedicados.
- Evaluacion de tecnicas de cuantizacion extrema: investigar el impacto de 1,75 bpw con `s_row` FP32 y bloques A8 en la perplejidad y en tareas de razonamiento, comparando las variantes S, M, L y XL con las mismas partes compartidas.
- Prototipado de agentes en local: usar el modelo como motor de razonamiento de un asistente que corre en el portatil, siempre que se valide que el modelo base soporta tool calling.
- Asistencia de programacion sin salida a la nube: clasificacion y generacion de codigo en un entorno aislado, aprovechando que el unico requisito es el motor Sync-Strata y las partes compartidas.
- Pruebas de reproductibilidad y checksums: empaquetar el modelo en infraestructura interna verificando MANIFEST.json y SHA256SUMS.txt, util para auditoria de artefactos de IA.
- Investigacion sobre politicas de offloading de expertos: `expert-profile.bin` permite experimentar con perfiles de uso de expertos en cargas reales y medir el impacto de la politica de carga en latencia.
- Benchmarking de motores de inferencia: comparar Sync-Strata frente a llama.cpp o Strata solo cuando existan packs equivalentes en esos formatos, no sobre este pack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 GB para los pesos del pack, mas los pesos densos y las partes compartidas; el autor recomienda 16 GB de RAM para el proceso.
- GPU recomendadas: no hay lista oficial en la informacion; por tamano, tarjetas consumer de 16 GB (RTX 4080, RTX 5080) o 24 GB (RTX 4090, RTX 3090) son candidatas razonables.
- Cabe en GPU consumer: si, siempre que la VRAM supere los 10-12 GB efectivos despues de reservar memoria para contexto y kernels.
- Opciones de despliegue: exclusivamente Sync-Strata v0.3.0 o superior. No carga en llama.cpp ni en Strata upstream. Se requiere descargar `sync-strata/Melc-v2-shared` y renombrar la carpeta local a `melc-v2-s`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | Melc-v2-S (FITQ) | Qwen/Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B-GGUF (unsloth) |
|---|---|---|---|
| Parametros totales | 35.000 M (MoE) | 35.000 M (MoE) | 35.000 M (MoE) |
| Parametros activos | 3.000 M | 3.000 M | 3.000 M |
| Precisión | 1,75 bpw FITQ v2.0.0 | BF16 | GGUF (Q4_K_M y similares) |
| Tamano en disco | 7,86 GB | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Motor soportado | Sync-Strata v0.3.0+ | Transformers y otro soporte oficial | llama.cpp, Ollama, vLLM |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Uso comercial | Si | Si | Si |

## Limitaciones y advertencias

- El pack no es un GGUF y no carga en llama.cpp, Ollama ni Strata upstream; cualquier pipeline estandar necesita adaptacion a Sync-Strata.
- Dependencia fuerte de un motor mantenido por un tercero: Sync-Strata es un fork de Strata, con cadencia y soporte no garantizados.
- No se documenta la longitud de contexto, los idiomas ni las capacidades de tool calling; conviene comprobarlas contra el modelo base antes de disenar un producto.
- La cuantizacion a 1,75 bpw con bloques A8 y `s_row` FP32 introduce un error de cuantizacion desconocido; no hay cifras publicadas de perplejidad ni de degradacion frente al BF16.
- Los metadatos del repo indican 0 descargas y fecha de creacion y actualizacion del mismo dia, por lo que no hay evidencia de uso en produccion ni de verificacion por la comunidad.
- Se requiere descargar las partes compartidas `sync-strata/Melc-v2-shared`; olvidarlo provoca fallos de carga.
- Las partes compartidas toman la tabla PLE y el mmproj BF16 de unsloth/Qwen4-35B-A3B-GGUF, por lo que la cadena de confianza es triple (Qwen, unsloth, autor del pack).
- El pack recoge contribuciones de tres componentes con licencia Apache 2.0 y MIT (el motor); conserve ambos avisos legales en caso de redistribucion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sync-strata/Melc-v2-S
- Partes compartidas (obligatorias): https://huggingface.co/sync-strata/Melc-v2-shared
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata original: https://github.com/Niko1221/Strata
- Checksums: https://huggingface.co/sync-strata/Melc-v2-S/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/sync-strata/Melc-v2-S/blob/main/LICENSE
