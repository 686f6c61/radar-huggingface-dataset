# sync-strata/Balt-v2-S

## Resumen

Balt-v2-S es una cuantizacion de expertos de Mistral-5-Nano, el modelo mixto de expertos (MoE) publicado por Mistral como `NemoChonk-Nano-95B-A7B-Preview`. Lo desarrolla el usuario sync-strata bajo el formato propietario FITQ v2.0.0 y va dirigido a inferencia en una unica GPU de consumo mediante el runtime Sync-Strata. El paquete pesa 19,73 GB y aplica un codec de 1,75 bits por peso (`s_row` en FP32, bloque A8 de tamano 128) sobre los expertos enrutados del modelo base.

El problema que aborda es el coste de memoria y almacenamiento de un MoE de 95.000 millones de parametros totales: cuantizando los expertos a 1,75 bpw se reduce el payload a un tamano manejable para equipos con 24-32 GB de RAM. No es un modelo independiente ni un GGUF: requiere las partes compartidas `Balt-v2-shared` y el motor Sync-Strata v0.3.0 o posterior, y no carga en llama.cpp ni en la version upstream de Strata.

Su relevancia ahora es limitada pero concreta: se publico el 29 de diciembre de 2026, no tiene descargas ni likes registrados, y la informacion disponible se reduce a la model card. La arquitectura, el entrenamiento y las capacidades heredadas deben consultarse en la ficha del modelo base, que no se incluye en esta informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixto de expertos) heredada del modelo base Mistral-5-Nano; detalles de capas no disponibles |
| Parametros totales | 95B (segun el identificador del modelo base `NemoChonk-Nano-95B-A7B-Preview`) |
| Parametros activos | 7B (segun el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0, 1,75 bpw, `s_row` FP32, bloque A8 de tamano 128; tabla de anchos de bit por experto en `experts_k.txt` |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Paquete FITQ v2.0.0 (`experts.v3.bin`, metadatos en `fitq_pack_meta.json`, `conversions.json`, `native_experts.txt`, `hadamard.txt`); no es GGUF ni safetensors |
| Tamano del payload | 19,73 GB (18,38 GiB) |
| RAM recomendada | 24-32 GB |
| Runtime requerido | Sync-Strata v0.3.0 o posterior |
| Partes compartidas | `sync-strata/Balt-v2-shared` (descarga unica, reutilizable en S / M / L / XL) |

## Arquitectura y entrenamiento

El paquete contiene unicamente los expertos enrutados del modelo base, cuantizados con FITQ v2.0.0. El codec combina escalas por fila en FP32 (`srow_dtype=fp32`), bloques A8 de 128 elementos y una rotacion Hadamard cuyos parametros se almacenan en `hadamard.txt`. Los anchos de bit se asignan por experto y se documentan en `experts_k.txt`. Se incluyen perfiles de uso de expertos para el runtime Balt (`expert-profile.bin`, `w8mtp.txt`, `w8pin.txt`) y metadatos de conversion por tensor (`conversions.json`).

No hay informacion disponible sobre el entrenamiento del modelo base en los datos proporcionados: no se conocen el numero de tokens, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documenta ninguna innovacion adicional del runtime mas alla del formato DMTP-5, la cuantizacion de expertos y el perfilado de expertos fijados y fallos de MTP.

## Capacidades

- Modelo base MoE de 95B parametros totales y 7B activos; capacidades de generacion de texto y razonamiento no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.
- La unica capacidad verificable del paquete es la inferencia de los expertos enrutados a traves del runtime Sync-Strata con el codec FITQ v2.0.0.

## Casos de uso

- Inferencia local en una sola GPU de consumo: el payload de 18,38 GiB y la recomendacion de 24-32 GB de RAM permiten cargar el MoE en equipos monogpu; requiere instalar Sync-Strata v0.3.0 o posterior y las partes compartidas.
- Evaluacion de tecnicas de cuantizacion extrema en MoE: el paquete expone tabla de anchos de bit por experto y metadatos del codec, util para investigar el efecto de 1,75 bpw sobre la calidad respecto al modelo base cuantizado.
- Despliegue de perfil fijo con expertos fijados: los archivos `w8pin.txt` y `w8mtp.txt` estan disenados para fijar expertos y perfilar fallos de MTP en el runtime Balt, escenario adecuado cuando el conjunto de expertos activados es predecible.
- Experimentos de investigacion sobre enrutamiento MoE: el `expert-profile.bin` y la tabla `experts_k.txt` permiten analizar que expertos se activan y con que precision estan almacenados.
- Benchmarking del runtime Sync-Strata: el pack S sirve como carga minima de la familia Balt-v2 (S / M / L / XL) para medir latencia y throughput frente al pack `Balt-v2-shared`.
- Integracion en entornos con cuota de almacenamiento estricta: el repositorio es autocontenido salvo las partes compartidas y tiene 19,7 GB frente a los pesos completos del MoE de 95B, lo que reduce los costes de descarga y cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el payload ocupa 18,38 GiB y la model card recomienda 24-32 GB de RAM.
- GPU recomendadas: no disponibles; el unico requisito declarado es una GPU de consumo con memoria suficiente para el paquete.
- GPU de consumo compatibles: no disponible; cabe en tarjetas del orden de 24 GB de VRAM unicamente si la memoria requerida por el runtime (incluidos los pesos compartidos de `Balt-v2-shared`) cabe en ese presupuesto, dato no documentado.
- Opciones de despliegue: Sync-Strata v0.3.0 o posterior con el runtime Balt; no es compatible con llama.cpp, Ollama, vLLM ni TGI, ni con la version upstream de Strata.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Balt-v2-S | 95B totales / 7B activos (base), cuantizado a 1,75 bpw | no disponible | Mistral 5 Ecosystem Open-Weight License | FITQ v2.0.0 (runtime Sync-Strata) | HF, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | No disponible | Pesos del modelo base | En HF como modelo base |
| sync-strata/Balt-v2-shared | no disponible | no disponible | no disponible | Partes compartidas para packs Balt-v2 | En HF; requisito de carga de Balt-v2-S |
| Packs Balt-v2 M / L / XL | no disponibles | no disponibles | Mistral 5 Ecosystem Open-Weight License (segun el pack S) | FITQ v2.0.0 | Mencionados en la model card; sin enlaces en la informacion |

El unico diferencial cuantificado frente al modelo base es el tamano: 19,73 GB de expertos a 1,75 bpw, frente a los pesos sin cuantizar de un MoE de 95B. No hay datos de calidad ni de rendimiento para comparar.

## Limitaciones y advertencias

- No es un GGUF ni un modelo autonomo: no carga en llama.cpp, Ollama ni en Strata upstream; exige Sync-Strata v0.3.0 o posterior.
- Dependencia obligatoria de `sync-strata/Balt-v2-shared`: sin esas partes compartidas el paquete es inutilizable.
- La cuantizacion a 1,75 bpw con escalas `s_row` en FP32 y bloques A8 de 128 puede degradar la calidad respecto al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- Censura de informacion: no hay datos de contexto, idiomas, sesgos, riesgo de alucinacion ni tareas evaluadas.
- Licencia Mistral 5 Ecosystem Open-Weight: las condiciones de uso comercial no estan detalladas en la informacion proporcionada; hay que revisar `LICENSE-Mistral-5-Ecosystem-Open-Weight.md` antes de uso en produccion.
- Se exige la atribucion "2026 - Mistral" en la redistribucion o publicacion.
- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta; el modelo se creo el 29 de diciembre de 2026.
- Integridad verificable solo por los prefijos SHA-256 listados; las sumas completas estan en `SHA256SUMS.txt`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sync-strata/Balt-v2-S
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Partes compartidas: https://huggingface.co/sync-strata/Balt-v2-shared
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata (upstream): https://github.com/Niko1221/Strata
- Licencia: https://huggingface.co/sync-strata/Balt-v2-S/blob/main/LICENSE-Mistral-5-Ecosystem-Open-Weight.md
- Sumas de verificacion: https://huggingface.co/sync-strata/Balt-v2-S/blob/main/SHA256SUMS.txt
