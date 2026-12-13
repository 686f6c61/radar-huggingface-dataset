# OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL

## Resumen

Este repositorio no contiene un modelo completo, sino un componente concreto de Qwen/Qwen4-35B-A3B: la tabla de búsqueda n-gram de la embedding por capa (PLE) del modelo, almacenada en el formato propietario HINT4XL. La publica el usuario OpensourceWTF el 13 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0. El objetivo es reducir el peso de esta tabla de 40,96 GB en BF16 a 12,16 GB, de modo que los distintos packs cuantizados del modelo (HINT4L, HINT8, HINT4XL y HINT4M) puedan cargarla desde un único repositorio compartido en lugar de duplicarla en cada uno.

La tabla contiene 160.003.584 filas de 128 valores cada una, repartidas en 128 tensores safetensors, y se usa en la capa 1 del modelo para añadir un vector al estado oculto por cada token, localizado mediante hashes del token actual y de los anteriores. El formato HINT4XL emplea 76 bytes por fila (4,75 bits por valor) mediante códigos de 4 bits, selectores int8 por grupo de 16 valores y una escala f32 por fila.

Es relevante para quienes despliegan Qwen4-35B-A3B en Apple silicon a través de mlx-serve con el plugin CommunityServe `qwen4_hint8`, ya que sin esta tabla los packs no arrancan. No es un modelo utilizable por sí solo ni sirve para inferencia directa: es una dependencia de datos de los packs cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de búsqueda n-gram para la embedding por capa (PLE) del modelo base Qwen4-35B-A3B; no es un modelo |
| Parametros totales | 12.160.272.384 (12,16 GB en safetensors); 160.003.584 filas de 128 valores |
| Parametros activos | no disponible (no aplica; es un componente de datos) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | HINT4XL (formato propietario `L4G16M8-B128F`, 4,75 bits por valor); el modelo base se distribuye en BF16 y en packs HINT4L, HINT8, HINT4XL y HINT4M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 ficheros), más `ple_ngram_table.json` y `ple_ngram_report.json` |

## Arquitectura y entrenamiento

El componente es una tabla de embedding n-gram correspondiente a la capa 1 del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) del equipo Qwen. La tabla asigna un vector de 128 valores a cada fila, y el plugin localiza la fila relevante mediante hashes del token actual y de los tokens previos. En la versión BF16 del modelo base la tabla ocupa 40,96 GB (20.480 millones de valores BF16); en HINT4XL se reduce a 12,16 GB.

La cuantización la realiza el cuantizador `tools/quantize/quantize_ple_ngram.py` de la librería TurboNAX con `--format hint4xl`, en el commit `6136bcf8`, que según el autor aún no está en el repositorio público. Se usa GPTQ para redondear cada fila, ponderando el error de redondeo con una matriz construida a partir de las proyecciones PLE `key_proj` y `value_proj` del modelo BF16, sin texto de calibración. Cada fila de 128 valores se codifica en 76 bytes: 64 bytes de códigos de 4 bits (dos por byte), 8 bytes de selectores int8 por grupo de 16 valores que eligen una fila de la tabla fija `HINT4_LUT_G16_M8`, y 4 bytes de escala f32. El autor declara un incremento de KLD medio frente al modelo BF16 de entre 0,0010 y 0,0013 por pack.

## Capacidades

- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo.
- Proporciona los vectores de embedding n-gram que la capa 1 de Qwen4-35B-A3B necesita para la inferencia.
- Se integra con los cuatro packs cuantizados del modelo base (HINT4L, HINT8, HINT4XL, HINT4M).
- Requiere el plugin CommunityServe `qwen4_hint8` compilado desde main en el commit `a17e8340` o posterior.
- Se sirve a través de mlx-serve, un servidor de LLM para Apple silicon.
- Una sola copia de la tabla sirve a los cuatro packs simultáneamente.
- Permite configurar la ubicación de la tabla mediante la variable de entorno `MLX_SERVE_QWEN4_NGRAM_TABLE`.
- Las capacidades funcionales (generación, tool calling, agentes, multilingüismo, visión) dependen del modelo base Qwen4-35B-A3B y no están documentadas en esta información.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en Apple silicon: el pack HINT4L (u otro) se sirve con mlx-serve y el plugin `qwen4_hint8` carga esta tabla desde su carpeta, reduciendo el espacio en disco frente a la tabla BF16.
- Servir varios packs desde un único juego de datos: al no llevar cada pack su propia copia, se ahorran entre 12 y 41 GB por pack adicional según el formato de tabla que se hubiera usado.
- Entornos con almacenamiento limitado: sustituir la tabla BF16 de 40,96 GB por la HINT4XL de 12,16 GB permite encajar el modelo en discos de menor capacidad.
- Ajuste de precisión frente a memoria: elegir entre HINT4L, HINT8, HINT4XL y HINT4M según el presupuesto de memoria y la tolerancia al incremento de KLD (0,0010 a 0,0013).
- Investigación sobre cuantización de tablas de embedding: el repositorio incluye `ple_ngram_report.json` con el error de redondeo sobre todas las filas, útil para analizar el impacto del formato HINT4XL.
- Reproducibilidad de despliegues: cada pack verifica el sha256 de `ple_ngram_table.json`, lo que permite fijar la versión exacta de la tabla en un pipeline de despliegue.
- Validación de integridad en producción: los ficheros safetensors incluyen sus propios sha256 en `ple_ngram_table.json`, lo que facilita comprobaciones automáticas tras la descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad es el incremento de KLD medio frente al modelo BF16, de 0,0010 a 0,0013 por pack, según el autor.

## Requisitos de hardware

- La tabla ocupa 12,16 GB en disco, repartidos en 8 ficheros safetensors.
- El plugin mantiene la tabla completa en memoria, por lo que se necesita al menos esa cantidad de memoria unificada disponible además del pack.
- Los packs que usan la tabla ocupan entre 22,3 GB y 37,9 GB sin contar la tabla.
- Hardware objetivo: Apple silicon mediante mlx-serve; no se documentan requisitos para GPU NVIDIA ni CUDA.
- No se especifican GPU concretas (A100, H100, RTX 4090) ni si cabe en GPU de consumo; no disponible.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (commit `a17e8340` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- La tabla debe ubicarse en una carpeta llamada `Qwen4-35B-A3B-NGRAM-HINT4XL` junto al pack, o bien indicarse con `MLX_SERVE_QWEN4_NGRAM_TABLE`.

## Comparativa con modelos similares

| Componente | Contenido | Tamano | Formato | Licencia |
|---|---|---|---|---|
| Este repositorio (HINT4XL) | Tabla PLE n-gram de Qwen4-35B-A3B | 12,16 GB | HINT4XL, 4,75 bits por valor | Apache 2.0 |
| Tabla BF16 del release | Tabla PLE n-gram de Qwen4-35B-A3B | 40,96 GB | BF16 | Apache 2.0 |
| Packs HINT4L, HINT8, HINT4XL, HINT4M | Pesos cuantizados del modelo base | 22,3 GB a 37,9 GB sin tabla | HINT | Apache 2.0 |

No se dispone de información sobre otros componentes comparables de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede usarse para inferencia sin uno de los packs del modelo base.
- El repositorio estaba en proceso de subida en el momento de la publicación (2026-12-13); hasta que desaparezca el aviso, no contiene la tabla completa.
- Requiere el plugin `qwen4_hint8` en el commit `a17e8340` o posterior; versiones anteriores no pueden leer una tabla desde su propia carpeta.
- El commit `6136bcf8` del cuantizador TurboNAX no está todavía en el repositorio público, lo que dificulta la reproducción exacta del proceso.
- El campo `source` de los ficheros JSON apunta a la carpeta del release BF16 en la máquina que generó la tabla; el autor no los editó para no romper la verificación sha256.
- El incremento de KLD de 0,0010 a 0,0013 por pack implica una pérdida de calidad respecto al modelo BF16.
- El formato HINT4XL es propietario y depende de la tabla fija `HINT4_LUT_G16_M8` incluida en los kernels TurboNAX y en el plugin, lo que limita la portabilidad a otras herramientas.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación de este componente; esas consideraciones dependen del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propio repositorio.

## Enlaces

- Repositorio de la tabla: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pack HINT4L: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4L
- Pack HINT8: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8
- Pack HINT4XL: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4XL
- Pack HINT4M: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4M
- Plugin CommunityServe `qwen4_hint8`: https://github.com/CommunityServe/plugins/tree/main/plugins/qwen4_hint8
- Commit del plugin: https://github.com/CommunityServe/plugins/commit/a17e8340
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
