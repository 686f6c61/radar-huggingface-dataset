# WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all

## Resumen

`WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all` es un artefacto auxiliar de inferencia, no un modelo completo: contiene la tabla n-gram de la capa de embeddings por capa (PLE, *per-layer embedding*) de la familia Qwen3.8-Flash-Next, empaquetada en formato NInfer v3 por el usuario WaveCut. El modelo base del que deriva es `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF` (relación `quantized`) y la licencia aplicada es la Qwen Community License 1.0.

La tabla almacena 320.001.536 filas de 160 valores (51,2 B parámetros) con 16 cabezas de hash sobre n-gramas de 2 y 3 tokens del contexto; cada token lee las 16 filas que direccionan sus n-gramas. Los datos de fila son bloques IQ4_NL de ISTA-DASLab (`per_layer_token_embd`), copiados byte a byte, dentro de un único fichero `.ninfer` de 28.905.035.512 bytes (26,92 GiB).

Su relevancia es operativa: toda conversión NInfer de Qwen3.8-Flash-Next publicada sin su tabla lee las filas de este fichero. No funciona con NInfer estándar, solo con el fork `iamwavecut/ninfer-all` (rama `master`, desde el commit `82f120de`), y el propio autor advierte de que no es la tabla recomendada si hay espacio en disco: la tabla FP8 (48,38 GiB) se aproxima más a las filas BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de tabla n-gram para la capa PLE de Qwen3.8-Flash-Next (16 cabezas de hash sobre n-gramas de 2 y 3 tokens) |
| Parametros totales | 51,2 B en la tabla (320.001.536 filas x 160 valores) |
| Parametros activos | No aplica (no es un modelo MoE; es una tabla de embeddings) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 90 bytes por fila) |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-license-1.0 (`license: other`, con `LICENSE` incluido en el repo) |
| Formato de pesos | NInfer v3 (`Qwen3.8-Flash-Next-ngram-table-IQ4_NL-ninfer-v3.ninfer`); el repo declara tags `gguf` y `ninfer` |

Datos adicionales del repositorio: tamaño total 29,0 GB, 9.251 descargas, 2 likes, creado el 2026-10-05 y actualizado el 2026-12-24. El fichero principal mide 28.905.035.512 bytes (26,92 GiB) y va acompañado de informe de conversión, `SHA256SUMS`, `NOTICE` y `LICENSE`. El componente `ngram` registra las constantes de hash, el formato y el SHA-256 de las filas: `dd55c28902f38cd88134b2a569c51282c5ffce30080487e1a645740115c56cc3`.

## Arquitectura y entrenamiento

No hay entrenamiento implicado: es un artefacto de conversión. El fichero reproduce las filas IQ4_NL de `per_layer_token_embd` de las publicaciones GGUF de ISTA-DASLab (el segundo shard de cada release GSQ-RCO, incluida la build Coder, es el mismo fichero). Cada fila ocupa 90 bytes y las 16 cabezas de hash direccionan filas a offsets propios dentro de la tabla; el motor lee 16 filas por token, de modo que el coste en disco no se traduce en consumo de VRAM.

La conversión se realizó con `python3 -m tools.convert` y quedó marcada como perfil NInfer v3 para NInfer-all. NInfer-all, desde el commit `57395b20b`, lee cualquier tabla con las constantes de hash y la geometría del modelo, en cualquier formato de fila, y avisa cuando la tabla no es la que el modelo declara. Las builds estándar de NInfer no pueden leerla: la familia de modelos y los formatos `gguf_*` existen únicamente en la línea `master` de `iamwavecut/ninfer-all`.

## Capacidades

- Actúa como dependencia de inferencia para los modelos Qwen3.8-Flash-Next convertidos a NInfer que no incluyen su propia tabla n-gram.
- Suministra la capa PLE de Qwen3.8-Flash-Next: 320.001.536 filas de 160 valores con 16 cabezas de hash sobre n-gramas de 2 y 3 tokens.
- Compartida por los artefactos GSQ-RCO Q2_0, GSQ-RCO IQ3_S y GSQ-RCO Coder IQ1_M de WaveCut.
- Reutilizable por modelos Edge0 en sustitución de su tabla FP8 (con penalización de perplejidad del 0,6 % al 1,2 %).
- Verificación de integridad mediante SHA-256 de las filas y `SHA256SUMS`.
- Capacidades propias de generación de texto, razonamiento, código, tool calling o multilingüismo: no disponibles en este artefacto (dependen del modelo que lo consume).

## Casos de uso

- Inferencia de Qwen3.8-Flash-Next en NInfer-all: cualquier conversión GSQ-RCO publicada sin tabla lee sus filas de este fichero, por lo que es requisito para arrancar esos modelos.
- Despliegue con restricciones de disco: con 26,92 GiB frente a los 48,38 GiB de la tabla FP8, es la opción cuando el almacenamiento es el cuello de botella y se acepta una perplejidad entre 0,60 % y 1,15 % superior en Edge0.
- Reproducción de las evaluaciones de ISTA-DASLab: sus builds Flash-Next se evaluaron con esta tabla IQ4_NL, así que es la referencia para replicar sus cifras.
- Verificación de integridad en pipelines de MLOps: el SHA-256 de las filas y el componente `ngram` permiten comprobar que la tabla coincide con las constantes de hash que espera el modelo antes de servir tráfico.
- Servido en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite montar el fichero y ejecutar el modelo sin compilar el fork.
- Compatibilidad cruzada de familia: los modelos Edge0 pueden leer esta tabla en lugar de su FP8, útil en entornos donde solo se distribuye la tabla IQ4_NL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son de perplejidad:

| Metrica | Resultado |
|---|---|
| Perplejidad vs. tabla BF16 en Edge0 (primeros 40 KB de WikiText, KV INT8) | 0,60 % a 1,15 % superior |
| Perplejidad vs. tabla BF16 en Flash-Next GSQ-RCO Q2_0 (257.985 tokens, KV BF16) | 0,27 % ± 0,39 % superior (diferencia no resuelta) |
| Perplejidad en modelos Edge0 al sustituir la tabla FP8 | 0,6 % a 1,2 % superior |

## Requisitos de hardware

- VRAM de la tabla: el motor lee 16 filas por token desde el fichero; el autor indica que el tamaño de la tabla consume disco, no memoria de GPU, por lo que no hay requisito de VRAM específico de este artefacto.
- Almacenamiento: 26,92 GiB para el fichero `.ninfer`, dentro de un repo de 29,0 GB.
- GPU recomendadas: no disponibles. La imagen Docker soporta CUDA 13.4 y CUDA 12.9 (esta última para Pascal y Volta).
- GPU de consumo: no hay datos publicados sobre qué tarjetas admiten los modelos que consumen la tabla.
- Opciones de despliegue: NInfer-all (rama `master`, desde el commit `82f120de`; la lectura de tablas de otros formatos requiere `57395b20b` o posterior) e imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. NInfer estándar, vLLM, llama.cpp, Ollama y TGI no son compatibles con este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Formato | Uso |
|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all (este) | Tabla n-gram PLE IQ4_NL | 26,92 GiB | NInfer v3 | NInfer-all; opción económica en disco |
| WaveCut/Edge0-ngram-table-FP8-NInfer-all | Tabla n-gram PLE FP8 | 48,38 GiB | NInfer | Recomendada por el autor, más cercana a BF16 |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | Modelo completo (base de este artefacto) | No disponible | GGUF | Modelo consumidor de la tabla |
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all | Modelo Q2_0 + dependencia de esta tabla | No disponible | NInfer | Conversión Q2_0 para NInfer-all |

Otras conversiones relacionadas del mismo autor: GSQ-RCO IQ3_S y GSQ-RCO Coder IQ1_M, ambas en formato NInfer-all y usuarias de esta misma tabla.

## Limitaciones y advertencias

- No es un modelo: no genera texto por sí mismo, solo aporta filas de embeddings. No sirve para tareas de inferencia sin el modelo asociado.
- Incompatible con NInfer estándar. Requiere el fork `iamwavecut/ninfer-all` (rama `master`, desde `82f120de`) o la imagen Docker del fork.
- El autor recomienda explícitamente la tabla FP8 frente a esta IQ4_NL salvo que falte espacio en disco; la pérdida de calidad es cuantificable pero pequeña (0,60 % a 1,15 % de perplejidad en Edge0, dentro del ruido en Flash-Next Q2_0).
- Acoplamiento de hash: el modelo nombra la tabla que necesita mediante las constantes de hash y el SHA-256 de las filas. NInfer-all avisa si la tabla cargada no coincide, pero no bloquea la ejecución.
- Licencia Qwen Community License 1.0: conviene revisar las condiciones para uso comercial antes de producción.
- Idiomas y contexto: no disponibles en la información del repositorio; dependen del modelo base.
- Sesgos y riesgo de alucinación: no hay datos específicos para este artefacto.
- Mantenimiento: el proyecto depende de un único mantenedor que declara buscar patrocinadores para cubrir el coste de alquiler de GPU, por lo que la continuidad no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla FP8 recomendada: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Conversión Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Conversión IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Conversión Coder IQ1_M: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de formatos gguf_*: https://github.com/iamwavecut/ninfer-all/commit/82f120dece4de7e411fc8815fb0d3cc34706fa3e
- Commit de lectura de tablas de cualquier formato: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
