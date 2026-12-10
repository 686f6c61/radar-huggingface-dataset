# WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3

## Resumen

WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 no es un modelo de lenguaje completo, sino un artefacto auxiliar de tabla n-gram para el motor de inferencia NInfer. Contiene la tabla de embeddings por capa (PLE, *per-layer embedding*) de la familia Qwen3.8-Flash-Next empaquetada como fichero binario de formato `.ninfer` (v3), con 320.001.536 filas de 160 valores cada una, lo que equivale a 51.200 millones de parámetros almacenados exclusivamente como tabla de consulta.

El artefacto está pensado para que cualquier conversión NInfer de Qwen3.8-Flash-Next que se publique sin su tabla pueda leer sus filas desde este fichero. El motor lee 16 filas por token (una por cada cabeza de hash sobre los n-gramas de 2 y 3 tokens del contexto), de modo que el tamaño de la tabla ocupa disco y no memoria de GPU. El autor advierte explícitamente de que no es la tabla recomendada: es la versión de bajo espacio en disco (26,92 GiB) frente a la tabla FP8 de 48,38 GiB, y su uso eleva la perplejidad entre un 0,27 % y un 1,15 % según el modelo y la configuración de KV.

Es relevante ahora porque la familia Qwen3.8-Flash-Next depende de este componente para funcionar en NInfer, y las compilaciones estándar del motor no pueden leerlo: requiere la rama `master` de iamwavecut/ninfer-all desde el commit `82f120de`. Para desarrolladores que evalúan el despliegue de Qwen3.8-Flash-Next en hardware limitado, este artefacto es la pieza que separa un modelo funcional de un error de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tabla n-gram de embeddings por capa (PLE) con 16 cabezas de hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 51.200 millones (320.001.536 filas x 160 valores) |
| Parametros activos | no disponible (no es un modelo MoE en si; el artefacto es una tabla) |
| Longitud de contexto | no disponible en el artefacto; el ejemplo de ejecucion usa `--max-context 32768` |
| Tipos de cuantizacion | IQ4_NL (bloques de 90 bytes por fila) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 28.905.035.512 bytes, 26,92 GiB) |

## Arquitectura y entrenamiento

El fichero no entrena nada: es una conversión byte a byte de los bloques IQ4_NL de `per_layer_token_embd` de las releases GGUF de ISTA-DASLab. La tabla contiene 16 cabezas de hash, cada una con sus filas en un desplazamiento propio, y cada token consulta las 16 filas que direccionan sus n-gramas de contexto. El segundo shard de cada release GSQ-RCO (incluida la build Coder) es el mismo fichero, de ahí que una sola tabla sirva a toda la familia.

La conversión se realizó con `tools.convert` del motor NInfer, usando la receta `qwen3_8_flash_next_gguf`, componente `ngram`, origen `Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-00002-of-00002.gguf`, en CPU con `--rows-per-chunk 65536`. El componente `ngram` del artefacto registra las constantes de hash para las que se escribieron las filas, su formato y el SHA-256 de las filas (`dd55c28902f38cd88134b2a569c51282c5ffce30080487e1a645740115c56cc3`); un modelo declara la tabla que necesita mediante esos valores. NInfer-all desde el commit `57395b20b` lee cualquier tabla con las constantes de hash y geometría de un modelo, en cualquier formato de fila, y avisa cuando no coincide con la declarada.

## Capacidades

- Almacenamiento de la tabla PLE de Qwen3.8-Flash-Next para el motor NInfer: sin este fichero, las conversiones que no incluyen la tabla no pueden resolver los embeddings por capa.
- Servicio a toda la familia Flash-Next y Edge0: los modelos Edge0 leen esta tabla en lugar de su tabla FP8, con un coste de perplejidad del 0,6 % al 1,2 %.
- Compatibilidad con tres conversiones publicadas: GSQ-RCO Q2_0, GSQ-RCO IQ3_S y Coder GSQ-RCO IQ1_M.
- Verificación de integridad mediante `SHA256SUMS` y el hash de filas registrado en el componente `ngram`.
- No aporta capacidades de generación, razonamiento, código, visión, tool calling ni agentes por sí mismo: es un artefacto de soporte.

## Casos de uso

- Despliegue de Qwen3.8-Flash-Next GSQ-RCO Q2_0 en NInfer con espacio de disco ajustado: se descarga junto al artefacto del modelo y se pasa con `--ngram-table`, permitiendo arrancar el servidor con `--expert-residency host` y contexto de 32.768 tokens.
- Evaluación de la familia Flash-Next en un solo nodo: el autor indica que ISTA-DASLab evaluó sus builds con esta tabla IQ4_NL, de modo que reproducir sus mediciones exige exactamente este fichero.
- Inferencia en contenedor: la imagen Docker de ninfer-all monta ambos ficheros bajo `/models` y acepta las mismas banderas tras `serve`, lo que simplifica el despliegue reproducible.
- Pruebas de regresión de perplejidad: comparar esta tabla con la FP8 permite cuantificar la degradación (0,27 % ± 0,39 % en Flash-Next GSQ-RCO Q2_0 con 257.985 tokens y KV en BF16).
- Uso de modelos Edge0 en entornos con disco limitado: Edge0 puede leer esta tabla en lugar de su FP8, asumiendo el aumento de perplejidad documentado.
- Validación de la cadena de conversión: el comando de conversión publicado sirve como referencia para generar tablas propias a partir de los GGUF de ISTA-DASLab.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Perplejidad relativa en Edge0 | +0,60 % a +1,15 % | primeros 40 KB de WikiText, KV en INT8 |
| Perplejidad relativa en Flash-Next GSQ-RCO Q2_0 | +0,27 % ± 0,39 % | 257.985 tokens, KV en BF16 |

El autor señala que la diferencia en Flash-Next no está resuelta estadísticamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Disco: 26,92 GiB para el fichero `.ninfer`, más el espacio del artefacto del modelo asociado.
- VRAM: la tabla no consume memoria de GPU; el motor lee 16 filas por token desde disco.
- GPU: el ejemplo de despliegue usa `--gpus all` en Docker; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no disponible como dato explícito; depende del artefacto del modelo, no de esta tabla.
- Despliegue: NInfer-all (rama `master` desde el commit `82f120de`; lectura de tablas desde `57395b20b`) y su imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tamano | Formato de fila | Perplejidad relativa | Licencia |
|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 | 26,92 GiB | IQ4_NL | referencia | qwen-community-license-1.0 |
| WaveCut/Edge0-ngram-table-FP8-NInfer-v3 | 48,38 GiB | FP8 | menor (más cercana a BF16 original) | no disponible |

No se conocen otras tablas n-gram comparables en la información proporcionada.

## Limitaciones y advertencias

- No es la tabla recomendada: el propio autor indica que solo debe usarse cuando el espacio en disco es escaso.
- Aumento de perplejidad documentado del 0,27 % al 1,15 % frente a la tabla FP8, con una diferencia no resuelta estadísticamente en Flash-Next.
- Las compilaciones estándar de NInfer no pueden leer el fichero: hace falta la rama `master` de iamwavecut/ninfer-all desde el commit `82f120de`.
- El artefacto no funciona de forma autónoma: requiere un modelo Qwen3.8-Flash-Next o Edge0 convertido a NInfer v3 y compatible con las constantes de hash registradas.
- Licencia qwen-community-license-1.0: conviene revisar las restricciones de uso comercial del texto completo en `LICENSE` antes de producción.
- Idiomas soportados no disponibles; dependen del modelo base, no de la tabla.
- Riesgo de sesgos y alucinación: no aplica al artefacto en sí, sino al modelo que lo consume.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Configuración del modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla FP8 recomendada: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Conversión GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- Conversión GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Conversión Coder GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio ninfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo del motor: https://github.com/iamwavecut/ninfer-all/commit/82f120dece4de7e411fc8815fb0d3cc34706fa3e
- Commit de lectura de tablas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
