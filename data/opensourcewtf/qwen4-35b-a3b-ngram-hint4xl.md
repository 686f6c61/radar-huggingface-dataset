# OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL

## Resumen

`OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL` no es un modelo completo, sino un componente cuantizado del modelo MoE `Qwen/Qwen4-35B-A3B` del equipo Qwen: concretamente la tabla de lookup n-gram de su embedding por capa (PLE, *per-layer embedding*). El repositorio almacena los 128 tensores de esa tabla en el formato propietario HINT4XL del autor, con filas de códigos de 4 bits que referencian una tabla int8 fija y una escala f32 por fila.

El problema que resuelve es de tamaño: la tabla en BF16 ocupa 40,96 GB y representa entre la mitad y dos tercios de cada pack cuantizado del modelo. En HINT4XL ocupa 12,16 GB (4,75 bits por valor), lo que permite que los cuatro packs HINT (HINT4L, HINT8, HINT4XL y HINT4M) compartan una única copia de la tabla en lugar de duplicarla.

Es relevante ahora porque reduce de forma sustancial el peso en disco de la inferencia cuantizada de un MoE de 35B parámetros totales con 3B activos, pensado para servirse en Apple silicon mediante `mlx-serve` y el plugin `qwen4_hint8`. La cuantización se realizó con GPTQ ponderado por las proyecciones `key_proj` y `value_proj` del modelo BF16, sin texto de calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de lookup n-gram del embedding por capa (PLE) de un transformer MoE; no es un modelo autónomo |
| Parametros totales | 12.160.272.384 (pesos del repositorio; tabla de 160.003.584 filas × 128 valores) |
| Parametros activos | No disponible (el modelo base es MoE con 3B activos segun su nombre, pero no se detalla en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HINT4XL (`L4G16M8-B128F`): 4,75 bits por valor, 76 bytes por fila de 128 valores |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8 shards, tensores `U8` de forma [1.250.028, 76]) + JSON de metadatos |

## Arquitectura y entrenamiento

La tabla pertenece a la capa 1 del modelo base: el embedding por capa añade un vector al estado oculto por cada token, calculado a partir de filas indexadas por hashes del token actual y de los tokens anteriores. En BF16 son 20,48 mil millones de valores (40,96 GB); en HINT4XL son 160.003.584 filas de 128 valores distribuidas en 128 tensores `shard_0.weight` a `shard_127.weight`.

Cada fila de 76 bytes se compone de: 64 bytes con 128 códigos de 4 bits (dos por byte), 8 bytes con un selector int8 por cada grupo de 16 valores que apunta a una de las 256 filas de la tabla fija `HINT4_LUT_G16_M8`, y 4 bytes con una escala f32. El valor reconstruido es la escala multiplicada por la entrada seleccionada, redondeado a BF16. Las filas no se rotan. La tabla int8 no se almacena en el repositorio: la incluyen los kernels de TurboNAX y el plugin, y su sha256 figura en `ple_ngram_table.json`.

El redondeo lo realizó GPTQ ponderando el error con una matriz derivada de las proyecciones `key_proj` y `value_proj` del modelo BF16, por lo que no se empleó texto de calibración. El cuantizador es `tools/quantize/quantize_ple_ngram.py` de TurboNAX con `--format hint4xl` (commit `6136bcf8`, aún no público). El modelo base de referencia es `Qwen/Qwen4-35B-A3B` en la revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`.

## Capacidades

- No es un modelo ejecutable por sí mismo: solo contiene la tabla n-gram del embedding por capa del modelo base.
- Requiere uno de los cuatro packs HINT (HINT4L, HINT8, HINT4XL, HINT4M) y el plugin `qwen4_hint8` de CommunityServe (commit `a17e8340` o posterior) sobre `mlx-serve`.
- Una única copia de la tabla sirve a los cuatro packs; cada pack referencia este repositorio y el sha256 de `ple_ngram_table.json` en su `config.json`.
- Capacidades de generación, razonamiento, código o tool calling: no disponibles en esta información; dependen del modelo base y de los packs.
- Capacidades multilingües: no disponibles.
- Capacidades especiales del componente: compartición de tabla entre packs, carga desde carpeta externa mediante la variable de entorno `MLX_SERVE_QWEN4_NGRAM_TABLE`, y verificación de integridad por sha256 de cada safetensors.

## Casos de uso

- Despliegue cuantizado de Qwen4-35B-A3B en Apple silicon: descargar un pack HINT y esta tabla en carpetas hermanas bajo el mismo directorio padre, y servir con `mlx-serve` y el plugin `qwen4_hint8`; el plugin localiza la tabla junto al pack automáticamente.
- Ahorro de disco en flotas de servidores: una sola copia de 12,16 GB sirve a los cuatro packs (22,3 GB a 37,9 GB sin la tabla), frente a duplicar 40,96 GB de tabla BF16 por pack.
- Evaluación de calidad de cuantización: usar `ple_ngram_report.json` (error de redondeo sobre todas las filas) y la métrica de KLD media frente al modelo BF16 para decidir entre HINT4L, HINT8, HINT4XL y HINT4M.
- Servir varios packs en el mismo host: configurar `MLX_SERVE_QWEN4_NGRAM_TABLE` apuntando a la carpeta de la tabla para evitar copias por pack.
- Integración en pipelines de CI de modelos: verificar el sha256 de `ple_ngram_table.json` (`9b7ea42dedaa7b30a76674a8b96e6af682c6f7402ec679da470f0727c775e7df`) y de cada shard antes de arrancar el servidor.
- Migración desde packs antiguos: eliminar los shards `model-00001-of-00033.safetensors` a `model-00010-of-00033.safetensors` de packs descargados antes del 2026-12-13 para liberar espacio ocupado por la tabla embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad es la subida de la KLD media frente al modelo BF16: entre 0,0010 y 0,0013 por cada pack.

## Requisitos de hardware

- Tamaño en disco de la tabla: 12,16 GB en 8 safetensors (frente a 40,96 GB en BF16).
- Tamaño total por pack: entre 22,3 GB y 37,9 GB sin contar la tabla.
- Memoria: el plugin `qwen4_hint8` mantiene la tabla completa en memoria, por lo que hay que sumar aproximadamente 12,16 GB de RAM al presupuesto del pack.
- GPU recomendadas: no disponibles; el stack de referencia es `mlx-serve`, orientado a Apple silicon (memoria unificada), no a GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; depende del pack y del hardware Apple silicon concreto, no especificado.
- Opciones de despliegue: `mlx-serve` con el plugin `qwen4_hint8` (CommunityServe, commit `a17e8340` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Componente | Tamaño en disco | Bits por valor | Licencia | Uso |
|---|---|---|---|---|
| Tabla PLE BF16 de Qwen4-35B-A3B | 40,96 GB | 16 | apache-2.0 | Integrada en el release base |
| Tabla PLE en HINT4XL (este repo) | 12,16 GB | 4,75 | apache-2.0 | Compartida por los cuatro packs HINT |

No se dispone de información sobre otras tablas PLE cuantizadas de modelos comparables.

## Limitaciones y advertencias

- El repositorio no es un modelo: no puede cargarse ni ejecutarse por separado.
- Requiere el plugin `qwen4_hint8` en commit `a17e8340` o posterior; builds anteriores no pueden leer la tabla desde su propia carpeta y fallan al cargar los packs.
- Si se define `MLX_SERVE_QWEN4_NGRAM_TABLE`, debe apuntarse solo al servir uno de los cuatro packs HINT; un pack antiguo con tabla embebida fallará con `NgramTableFormatMismatch`.
- El cuantizador utilizado (commit `6136bcf8` de TurboNAX) no está todavía en el repositorio público, por lo que la reproducibilidad exacta de la cuantización no es posible con el código público actual.
- La tabla int8 `HINT4_LUT_G16_M8` no se distribuye en este repositorio; depende de los kernels de TurboNAX y del plugin.
- La cuantización introduce un error medible: la KLD media frente al BF16 sube entre 0,0010 y 0,0013 por pack.
- Sesgos, riesgo de alucinación y limitaciones de idioma o contexto: no disponibles para este componente; dependen del modelo base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; el enlace de licencia apunta al repositorio del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pack HINT4L: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4L
- Pack HINT8: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8
- Pack HINT4XL: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4XL
- Pack HINT4M: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4M
- Plugin `qwen4_hint8`: https://github.com/CommunityServe/plugins/tree/main/plugins/qwen4_hint8
- Commit del plugin: https://github.com/CommunityServe/plugins/commit/a17e8340
- Servidor `mlx-serve`: https://github.com/ddalcu/mlx-serve
