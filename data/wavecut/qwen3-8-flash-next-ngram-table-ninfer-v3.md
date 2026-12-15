# WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3

## Resumen

`WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3` no es un modelo de lenguaje en sentido estricto, sino un artefacto auxiliar: la tabla de embeddings n-gram por capa (PLE, *per-layer embedding*) de la familia Qwen3.8-Flash-Next, empaquetada en formato NInfer v3 para el motor NInfer-all (fork de NInfer mantenido por iamwavecut). El fichero contiene 320.001.536 filas de 160 valores (51,2B parámetros en total) organizadas en 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto, en bloques IQ4_NL de 90 bytes por fila.

Es relevante porque las conversiones NInfer de Qwen3.8-Flash-Next publicadas sin tabla leen sus filas desde este fichero: sin él, los artefactos cuantizados de la familia (Q2_0, IQ3_S, IQ1_M del build Coder) no son funcionales. El autor lo describe como la opción "de emergencia" cuando falta espacio en disco, ya que existe una tabla FP8 de 48,38 GiB más cercana a las filas BF16 originales. La tabla ocupa 26,92 GiB en disco, pero el motor lee solo 16 filas por token, de modo que el coste es de almacenamiento, no de VRAM.

El artefacto está restringido a NInfer-all: el NInfer upstream no puede leerlo, y se requiere el commit `82f120de` o posterior de la rama `master` de `iamwavecut/ninfer-all`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram por capa (PLE) con 16 cabezas de hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 51,2B (320.001.536 filas x 160 valores) |
| Parametros activos | No aplica (no es un MoE; se leen 16 filas por token) |
| Longitud de contexto | No disponible (depende del modelo Qwen3.8-Flash-Next que la consume) |
| Tipos de cuantizacion | IQ4_NL (bloques de 90 bytes por fila); el motor admite cualquier formato de fila con la misma geometria y constantes de hash |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-license-1.0 (etiqueta `other`) |
| Formato de pesos | `.ninfer` (NInfer v3), fichero `Qwen3.8-Flash-Next-ngram-table-IQ4_NL-ninfer-v3.ninfer` |

Datos adicionales del repositorio: tamano total 57,8 GB, 12.390 descargas, 1 like, creado el 2026-10-05 y actualizado el 2026-12-15. El fichero principal mide 28.905.035.512 bytes (26,92 GiB) y va acompanado de informe de conversion, `SHA256SUMS`, `NOTICE` y `LICENSE`.

## Arquitectura y entrenamiento

El artefacto no se entrena: es una conversion byte a byte de las filas `per_layer_token_embd` presentes en los releases GGUF de ISTA-DASLab (segundo shard de cada release GSQ-RCO, incluido el build Coder). Las filas se copian sin modificar desde los bloques IQ4_NL originales, por lo que la calidad numerica es identica a la de la fuente.

La estructura interna son 16 cabezas de hash, cada una con sus filas en su propio offset, que indexan n-gramas de 2 y 3 tokens del contexto. En cada paso de decodificacion, el token actual direcciona 16 filas (una por cabeza) que se suman a la representacion de la capa correspondiente. El componente `ngram` del fichero registra las constantes de hash con las que se escribieron las filas, su formato y el SHA-256 de las filas (`dd55c28902f38cd88134b2a569c51282c5ffce30080487e1a645740115c56cc3`); los modelos declaran la tabla que necesitan mediante esos metadatos. Desde el commit `57395b20b`, NInfer-all lee cualquier tabla que comparta constantes de hash y geometria, en cualquier formato de fila, y avisa cuando no coincide con la declarada por el modelo.

## Capacidades

- Proporciona a los modelos Qwen3.8-Flash-Next convertidos a NInfer las filas de embedding n-gram que necesitan para funcionar; no genera texto por si misma.
- Indexacion por n-gramas de 2 y 3 tokens mediante 16 cabezas de hash con offsets independientes.
- Lectura de 16 filas por token, lo que mantiene el consumo de VRAM independiente del tamano de la tabla.
- Compatibilidad con Edge0: los modelos Edge0 pueden leer esta tabla en lugar de su tabla FP8, con un aumento de perplejidad del 0,6 % al 1,2 %.
- Compatibilidad de formato: NInfer-all acepta tablas con las mismas constantes de hash y geometria en cualquier formato de fila.
- No dispone de generacion de texto, tool calling, agentes, vision ni capacidades multilingues propias; todas ellas dependen del modelo base que la consume.

## Casos de uso

- Despliegue de Qwen3.8-Flash-Next GSQ-RCO Q2_0 en NInfer-all: la tabla es el segundo componente obligatorio del artefacto `WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all`; sin ella el motor no puede resolver los embeddings por capa.
- Despliegue de Qwen3.8-Flash-Next GSQ-RCO IQ3_S e IQ1_M (build Coder): mismo papel de componente auxiliar para los otros dos artefactos publicados por el autor.
- Entornos con disco limitado: con 26,92 GiB frente a los 48,38 GiB de la tabla FP8, es la eleccion cuando el almacenamiento es la restriccion principal y se acepta una perplejidad entre 0,27 % y 1,15 % superior.
- Sustitucion de la tabla FP8 en modelos Edge0: NInfer-all permite que los modelos Edge0 lean esta tabla, util si no se dispone de los 48,38 GiB de la variante FP8.
- Reproducibilidad de evaluaciones: ISTA-DASLab evaluo sus builds de Flash-Next con esta tabla IQ4_NL, por lo que usarla permite replicar sus numeros de referencia.
- Integracion en pipelines de conversion: el comando `python3 -m tools.convert --model Qwen3.8-Flash-Next --recipe qwen3_8_flash_next_gguf --components ngram` permite regenerar el componente `ngram` antes de adjuntar el perfil.
- Verificacion de integridad en produccion: el SHA-256 de las filas y el fichero `SHA256SUMS` permiten comprobar que la tabla desplegada coincide con la que el modelo declara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. Los unicos datos numericos son de perplejidad:

| Medicion | Resultado |
|---|---|
| Perplejidad IQ4_NL vs. FP8 en Edge0 (primeros 40 KB de WikiText, KV INT8) | 0,60 % a 1,15 % superior |
| Perplejidad IQ4_NL vs. FP8 en Flash-Next GSQ-RCO Q2_0 (257.985 tokens, KV BF16) | 0,27 % ± 0,39 % superior (diferencia no resuelta) |
| Perplejidad al usar esta tabla en modelos Edge0 en lugar de su tabla FP8 | 0,6 % a 1,2 % superior |

## Requisitos de hardware

- VRAM: la tabla no consume VRAM proporcional a su tamano; el motor lee 16 filas por token. El requisito de VRAM lo determina el modelo Qwen3.8-Flash-Next que la consume, no la tabla.
- Almacenamiento: 26,92 GiB para el fichero `.ninfer`; el repositorio completo ocupa 57,8 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del modelo base.
- GPU de consumo: no disponible; la tabla en si no impone requisito de GPU, pero el modelo Flash-Next completo (51,2B parametros solo en la tabla PLE) no cabe en GPU de consumo en precision completa.
- Despliegue: exclusivamente NInfer-all (rama `master` desde el commit `82f120de`), disponible en releases de GitHub o en la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no lo soporta; vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Formato | Tamano | Perplejidad relativa | Motor | Licencia |
|---|---|---|---|---|---|
| Esta tabla (IQ4_NL, NInfer v3) | `.ninfer` | 26,92 GiB | Referencia (0,27 %-1,15 % sobre FP8) | NInfer-all | qwen-community-license-1.0 |
| `WaveCut/Edge0-ngram-table-FP8-NInfer-all` | NInfer | 48,38 GiB | Base (mas cercana a BF16) | NInfer-all | no disponible |
| Segundo shard de los GGUF GSQ-RCO de ISTA-DASLab | GGUF | no disponible | Identica (origen de las filas) | llama.cpp / GGUF | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no genera texto ni ejecuta tareas; solo sirve como componente de los modelos Qwen3.8-Flash-Next convertidos a NInfer.
- Restriccion de motor: solo funciona en NInfer-all; el NInfer upstream falla al leerlo. Requiere el commit `82f120de` o posterior.
- Perdida de calidad: la cuantizacion IQ4_NL eleva la perplejidad entre 0,27 % y 1,15 % respecto a la tabla FP8; el autor recomienda la FP8 salvo falta de disco.
- La diferencia de perplejidad en Flash-Next GSQ-RCO Q2_0 (0,27 % ± 0,39 %) no esta resuelta estadisticamente.
- Licencia: qwen-community-license-1.0, con posibles restricciones para uso comercial; debe revisarse el fichero `LICENSE` antes de desplegar en produccion.
- El autor solicita patrocinio para costear las GPU de NInfer-all, lo que indica que el mantenimiento del motor depende de financiacion externa; riesgo de continuidad del soporte.
- El repositorio tiene 1 like y 12.390 descargas, con una unica version publicada por un autor individual (WaveCut); no hay garantias de soporte a largo plazo.
- Idiomas soportados no disponibles: dependen del modelo base.
- Riesgo de alucinacion y sesgos: no aplican directamente a la tabla, pero heredan los del modelo que la consume.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla FP8 recomendada: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Conversion Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Conversion IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Conversion Coder IQ1_M: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit minimo requerido: https://github.com/iamwavecut/ninfer-all/commit/82f120dece4de7e411fc8815fb0d3cc34706fa3e
- Commit de lectura generica de tablas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
