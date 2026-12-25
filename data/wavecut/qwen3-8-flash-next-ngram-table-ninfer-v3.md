# WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3

## Resumen
Qwen3.8-Flash-Next-ngram-table-NInfer-v3 es un artefacto de tabla n-gram en formato NInfer v3 para la capa de embeddings por capa (PLE) de la familia Qwen3.8-Flash-Next. Lo publica el usuario WaveCut, y deriva de los bloques IQ4_NL (`per_layer_token_embd`) de los GGUF GSQ-RCO de ISTA-DASLab; no es un modelo autónomo, sino un componente que el motor NInfer lee para reconstruir la PLE. Contiene 320.001.536 filas de 160 valores (51,2B parámetros en total) y 16 cabezas de hash sobre n-gramas de 2 y 3 tokens del contexto.

El archivo pesa 26,92 GiB y se distribuye como `.ninfer`. Cada conversión de Qwen3.8-Flash-Next sin tabla n-gram propia lee sus filas desde este archivo, y el motor consume 16 filas por token: por tanto, la tabla pesa en disco, no en VRAM. Solo es compatible con el fork NInfer-all (rama `master`), no con NInfer upstream.

Es relevante porque la tabla n-gram es la única fuente de la PLE en esos GGUF; sin ella esos artefactos de 51,2B parámetros no pueden ejecutarse. La publicación incluye también un análisis de la degradación de perplejidad del formato IQ4_NL frente a la tabla FP8 de referencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tabla n-gram de hash de la capa PLE (embedding por capa) de Qwen3.8-Flash-Next; 16 cabezas sobre n-gramas de 2 y 3 tokens, con cada cabeza a su propio offset |
| Parametros totales | 51,2B (320.001.536 filas × 160 valores) |
| Parametros activos | no disponible (no se indica que la tabla sea MoE) |
| Longitud de contexto | no disponible (la tabla es un componente; la ventana la define el modelo base) |
| Tipos de cuantizacion | IQ4_NL (bloques de 90 bytes por fila, copiados byte a byte de ISTA-DASLab) |
| Idiomas soportados | no disponible en la información del artefacto |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | `.ninfer` v3 (NInfer-all); archivo `Qwen3.8-Flash-Next-ngram-table-IQ4_NL-ninfer-v3.ninfer`, 28.905.035.512 bytes (26,92 GiB) |
| Tamano del repo | 29,0 GB |
| Hash de filas (SHA-256) | dd55c28902f38cd88134b2a569c51282c5ffce30080487e1a645740115c56cc3 (registrado en el componente `ngram`) |
| Modelo base | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (cuantizado) |
| Libreria | ninfer |
| Compatibilidad de motor | NInfer-all (fork `iamwavecut/ninfer-all`), build `master` desde el commit 82f120de; imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta) |

## Arquitectura y entrenamiento
El artefacto no es un modelo entrenado, sino una tabla n-gram de 16 cabezas indexada por hash. Cada cabeza almacena filas en un offset propio y cada token lee las 16 filas que direccionan los n-gramas de 2 y 3 tokens de su contexto, lo que constituye la memoria de embedding por capa utilizada por el modelo principal. Las filas provienen exactamente de los bloques IQ4_NL `per_layer_token_embd` de los GGUF GSQ-RCO de ISTA-DASLab: 90 bytes por fila, copiados sin reformato. El segundo shard de cada release GSQ-RCO (incluido el build Coder) es el mismo archivo.

El componente `ngram` del archivo `.ninfer` registra las constantes de hash con las que se escribieron las filas, su formato y su SHA-256. NInfer-all desde el commit 57395b20b lee cualquier tabla cuyas constantes de hash y geometría coincidan, en cualquier formato de fila, y advierte si no coincide con la que nombra el modelo. Los modelos Edge0 pueden usar esta tabla en lugar de su tabla FP8 con un aumento de perplejidad de 0,6% a 1,2%.

## Capacidades
- Proporciona los embeddings por capa (PLE) de Qwen3.8-Flash-Next a motores NInfer-all.
- Indexación determinista por hash de n-gramas de 2 y 3 tokens con 16 cabezas y offsets por cabeza.
- Lectura independiente del formato de fila en el motor (selección por constantes de hash y geometría).
- Avison de discrepancia cuando el modelo base solicita una tabla distinta.
- Advertencia explícita del autor: no es la tabla recomendada; solo debe usarse cuando falte espacio en disco (la tabla FP8 ocupa 48,38 GiB y está más cerca de las filas BF16 originales).
- No es ejecutable por sí misma: requiere un modelo NInfer-all de Qwen3.8-Flash-Next (GSQ-RCO Q2_0, IQ3_S o Coder IQ1_M).

## Casos de uso
- Despliegue de Qwen3.8-Flash-Next GSQ-RCO Q2_0 en NInfer-all cuando no hay una tabla n-gram firmada en el modelo: el motor la carga y resuelve la PLE, permitiendo arrancar artefactos que sin ella no funcionan.
- Entorno con almacenamiento limitado: permite liberar 21,46 GiB de disco frente a la tabla FP8 (26,92 GiB frente a 48,38 GiB), a costa de 0,27% ± 0,39% (Flash-Next GSQ-RCO Q2_0, 257.985 tokens, KV BF16) y 0,60% a 1,15% (Edge0, primeros 40 KB de WikiText, KV INT8) de perplejidad adicional.
- Evaluación de sensibilidad de cuantización: compara la perplejidad de un modelo Flash-Next con esta tabla IQ4_NL frente a la tabla FP8 del mismo modelo en el mismo entorno de entorno.
- Reparto de GPU en pruebas de bajo presupuesto: la tabla no ocupa VRAM (solo disco), por lo que sirve para ejecutar modelos grandes en GPU domésticas cuando ya se usan cuantizaciones baja de los pesos.
- Integración en contenedores: usar la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9` en Docker y montar el archivo `.ninfer` como volumen de solo lectura junto al modelo.
- Validación de integridad: comparar el SHA-256 de las filas frente a `dd55c289...c56cc3` y `SHA256SUMS` antes de desplegar, como control de reproducción en laboratorio o CI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos aportados son incrementos de perplejidad respecto a la tabla FP8:

| Escenario | Perplejidad relativa vs. tabla FP8 |
|---|---|
| Edge0 (primeros 40 KB de WikiText, KV INT8) | 0,60% a 1,15% mayor |
| Flash-Next GSQ-RCO Q2_0 (257.985 tokens, KV BF16) | 0,27% ± 0,39% mayor (diferencia no resuelta) |
| Edge0 con esta tabla en lugar de su FP8 | 0,6% a 1,2% mayor |

## Requisitos de hardware
- VRAM: la tabla no consume VRAM; el motor lee 16 filas por token desde disco. La VRAM la determina el modelo base cargado.
- Almacenamiento: 26,92 GiB para este archivo (28.905.035.512 bytes).
- GPU: compatible con CUDA 13.4; la imagen `cuda12.9` cubre Pascal y Volta. No se enumeran modelos GPU concretos en la información disponible.
- Opciones de despliegue: solo NInfer-all (rama `master` desde el commit 82f120de; también desde el commit 57395b20b para la selección genérica de tablas). NInfer upstream, vLLM, llama.cpp, Ollama y TGI no pueden leerlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tamano | Formato | Compatibilidad | Perplejidad respecto a FP8 | Licencia |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 (esta ficha) | 26,92 GiB (51,2B parámetros en filas) | `.ninfer` v3, filas IQ4_NL | Solo NInfer-all | 0,27% ± 0,39% mayor (Flash-Next) / 0,60% a 1,15% mayor (Edge0) | qwen-community-license-1.0 |
| WaveCut/Edge0-ngram-table-FP8-NInfer-all | 48,38 GiB | NInfer, filas FP8 | NInfer-all | Referencia (más cerca de BF16) | no disponible en la fuente |
| NInfer upstream (sin tabla n-gram) | no disponible | no disponible | no admite estos GGUF `gguf_*` | no aplica | no disponible |

## Limitaciones y advertencias
- El autor indica explícitamente que no es la tabla recomendada; usarla solo por falta de espacio en disco.
- Los formatos `ninfer`/`gguf_*` de esta familia solo existen en el fork NInfer-all: builds estándar de NInfer no pueden leer el archivo.
- Solo es válida para las constantes de hash y la geometría con las que se escribieron las filas; si no coinciden, la tabla no se puede usar. El motor avisa de la discrepancia.
- Los modelos Edge0 que usen esta tabla en lugar de la FP8 sufren un aumento de perplejidad de 0,6% a 1,2%.
- La diferencia de perplejidad de 0,27% ± 0,39% sobre Flash-Next GSQ-RCO Q2_0 no está resuelta estadísticamente.
- Licencia qwen-community-license-1.0: es necesario revisar el archivo `LICENSE` adjunto antes de uso comercial; no se detalla el texto en la información disponible.
- Idiomas soportados y longitud de contexto no disponibles a nivel del artefacto: dependen del modelo base.
- Sesgos, riesgo de alucinación y limitaciones de contexto no están documentados específicamente para esta tabla.
- El repo incluye un aviso de búsqueda de patrocinadores y pago de alquileres de GPU por parte del autor: conviene considerar la sostenibilidad del proyecto.

## Enlaces
- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Modelo base (cuantizado): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla FP8 de referencia: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Conversiones asociadas:
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo para formatos de la familia: https://github.com/iamwavecut/ninfer-all/commit/82f120dece4de7e411fc8815fb0d3cc34706fa3e
- Commit mínimo para selección genérica de tablas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
