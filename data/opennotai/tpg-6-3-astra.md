# opennotai/tpg-6.3-astra

## Resumen

TPG 6.3 Astra es un repositorio publicado por opennotai en Hugging Face que declara 58.547.944 billones de parámetros (58,547944 cuatrillones, notación "Q") y 7,318493 PB de pesos lógicos. Según su propia model card, se trata de un modelo sintético de demostración: los pesos son datos generados (mayoritariamente `0x00` con contadores de bloque de 8 bytes) empaquetados como tensores `U8` con `num_bits: 1`, es decir, 8 parámetros por byte. El autor indica explícitamente que no hay inteligencia, entrenamiento ni inferencia útil.

Su relevancia no es de modelado sino de infraestructura: demuestra el mecanismo de deduplicación de Xet del Hub. El repositorio contiene 15.822 shards `*.safetensors` que son referencias server-side (`CommitOperationCopy`) a solo 3 blobs base distintos, de modo que un repositorio de 440,9 GB de tamaño declarado se sube con pocos MB de transferencia física real. Es un caso de estudio sobre escalado aritmético y publicación eficiente, no un modelo utilizable.

No hay información sobre arquitectura de red, datos de entrenamiento ni pipeline de inferencia; la model card no describe ninguna de esas facetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no declara arquitectura de red; los tensores se denominan `model.packed_<n>_<token>.weight`) |
| Parametros totales | 58.547.944.000.000.000 (58,547944 Q) declarados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `pack-quantized` con `num_bits: 1` (U8 empaquetado, 8 parametros por byte) |
| Idiomas soportados | en, pt |
| Licencia | MIT |
| Formato de pesos | safetensors (15.822 shards `*.safetensors`, tensores `dtype: U8`) |

Datos adicionales del repositorio: tamaño del repo 440,9 GB; bytes lógicos de payload 7.318.493.000.000.000 (7,318493 PB decimal); bytes lógicos sumando headers 7.318.493.002.278.368; 3 archivos base distintos; tamaños por shard entre ~441 GB y ~499 GB; creado el 2026-12-13, actualizado el mismo día; 34 descargas y 1 like.

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red, número de capas, dimensión de embeddings, mecanismo de atención ni función de activación. La model card no describe ningún proceso de entrenamiento: no hay tokens de entrenamiento, composición de dataset, ni fases de RLHF, DPO o SFT. El autor declara de forma explícita que no existe entrenamiento.

Lo que sí se documenta es el contrato de empaquetado: tensores con nombres `model.packed_<n>_<token>.weight`, `dtype: U8`, shapes irregulares (el ejemplo citado es `[805048, 710696]`, sin dimensiones redondas), y un `config.json` que declara un grupo `pack-quantized` por tensor con `num_bits: 1`. El contenido de los pesos son datos generados, mayoritariamente `0x00`, con contadores de bloque de 8 bytes. La innovación técnica real es de publicación: 15.822 entradas que apuntan a 3 blobs Xet mediante `CommitOperationCopy`, con deduplicación server-side.

El paquete de reproducción (generadores, manifiestos, verificadores e instrucciones de publicación) se distribuye bajo el nombre `TPG-6.3-Astra-Xet-Ultra-Scale`, y el objetivo declarado es aritmético y verificable: 7.318.493.000.000.000 bytes de payload multiplicados por 8 dan 58,547944 Q parámetros.

## Capacidades

- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión: el autor declara que no hay inteligencia ni inferencia útil.
- No hay soporte de tool calling ni function calling.
- No hay soporte de agentes ni razonamiento multi-paso.
- Los idiomas declarados (en, pt) son metadatos del repositorio, no capacidades verificadas de un modelo funcional.
- No hay modo de razonamiento, visión ni audio.
- La única capacidad demostrada es la de publicación a escala mediante deduplicación Xet: referenciar 15.822 shards desde 3 blobs con pocos MB de subida física.

## Casos de uso

- Prueba de estrés de deduplicación Xet en el Hub: publicar un repositorio con 15.822 entradas `*.safetensors` que referencian 3 blobs base permite validar el comportamiento de `CommitOperationCopy` y medir el ahorro de transferencia frente a un upload convencional de 440,9 GB.
- Validación de contratos de cuantización 1-bit: el repositorio sirve para comprobar que herramientas que leen `quantization_config` con `pack-quantized` y `num_bits: 1` interpretan correctamente el factor de 8 parámetros por byte y calculan el conteo de parámetros de forma coherente.
- Test de herramientas de inspección de repositorios grandes: utilidades que enumeran shards, leen headers de safetensors o calculan tamaños lógicos pueden ejercitarse contra 15.822 ficheros con shapes irregulares sin descargar petabytes.
- Verificación aritmética en CI: el objetivo 7.318.493.000.000.000 × 8 = 58.547.944.000.000.000 es comprobable de forma automática, por lo que el repo funciona como caso de prueba de scripts de auditoría de conteo de parámetros.
- Docencia sobre métricas engañosas en el Hub: el caso ilustra la diferencia entre parámetros declarados, bytes lógicos y bytes físicos almacenados, útil para explicar por qué el tamaño de un repo no equivale a su tamaño en disco.
- Evaluación de pipelines de descarga parcial: probar clientes que descargan un subconjunto de shards o solo metadatos, dado que descargar el conjunto completo es inviable.
- Referencia para discusión sobre benchmarks: la tabla publicada, con 0.0 en Terminal Bench 2.1, NL2Repo, CyberGym, DeepSWE y Agents' Last Exam, sirve como ejemplo de resultados sin significado cuando no existe modelo real.

## Benchmarks y rendimiento

Los únicos datos publicados aparecen en la model card, evaluados según el autor en `float0` con batch size 0. No son mediciones de un modelo funcional y no deben interpretarse como rendimiento real.

| Benchmark | TPG 6.3 Astra |
|---|---|
| Terminal Bench 2.1 | 0.0 |
| NL2Repo | 0.0 |
| CyberGym | 0.0 |
| DeepSWE | 0.0 |
| Agents' Last Exam | 0.0 |
| Being Huge On The Hub | 100.0 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica. El autor declara que no hay inferencia útil; los pesos son datos generados empaquetados como `U8`.
- GPU recomendadas: no disponible. No existe un pipeline de ejecución documentado.
- Cabe en GPU consumer: no, en ningún caso. El payload lógico declarado es de 7,318493 PB y el repositorio ocupa 440,9 GB en el Hub.
- Opciones de despliegue: no disponibles. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni similares, y no se declara pipeline en Hugging Face.
- Latencia y throughput: no disponibles.
- Almacenamiento: cualquier operación que materialice los 15.822 shards requiere del orden de cientos de GB; la descarga completa no es práctica. La única operación razonable es leer metadatos o un subconjunto mínimo.

## Comparativa con modelos similares

No hay modelos comparables en la información disponible. TPG 6.3 Astra no es un modelo de lenguaje funcional, por lo que no admite comparación en parámetros, contexto o rendimiento con alternativas de su categoría. La comparación pertinente es de infraestructura: frente a un repositorio convencional de tamaño equivalente, este reduce la transferencia física a pocos MB gracias a la deduplicación Xet, a costa de que los 15.822 shards sean copias server-side de 3 blobs.

| Criterio | TPG 6.3 Astra | Repositorio convencional de tamaño equivalente |
|---|---|---|
| Parametros declarados | 58,547944 Q | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | 0.0 en todos los benchmarks funcionales | no disponible |
| Licencia | MIT | no disponible |
| Transferencia fisica en subida | pocos MB (3 blobs base) | del orden de cientos de GB |
| Utilidad de inferencia | ninguna (declarada por el autor) | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo sintético de demostración, sin inteligencia, entrenamiento ni inferencia útil. No debe usarse para ninguna tarea de producción.
- Los pesos son datos generados, mayoritariamente `0x00` con contadores de bloque de 8 bytes; cualquier salida derivada de ellos es ruido.
- Los benchmarks publicados (0.0 en cinco pruebas y 100.0 en "Being Huge On The Hub") no miden capacidad alguna y no son comparables con resultados de modelos reales.
- El conteo de parámetros de 58,547944 Q es una consecuencia aritmética del empaquetado 1-bit (8 parámetros por byte), no una medida de capacidad de cómputo ni de calidad.
- No hay arquitectura, tokenizador, ventana de contexto ni pipeline documentados; cualquier integración que espere un modelo de lenguaje fallará.
- El tamaño del repositorio (440,9 GB) y los 15.822 shards hacen inviable la descarga completa en entornos normales; conviene limitarse a metadatos.
- Los idiomas declarados (en, pt) son etiquetas del repositorio y no implican competencia lingüística.
- La licencia MIT permite uso comercial del artefacto, pero el artefacto no tiene funcionalidad que explotar; la licencia no aporta ninguna garantía sobre el contenido de los pesos.
- Riesgo de confusión en pipelines automáticos que indexen el Hub por número de parámetros: un modelo con 58,547944 Q declarados puede aparecer en rankings y filtros como si fuera real. Conviene excluirlo por la advertencia de la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opennotai/tpg-6.3-astra
- Paquete de reproducción citado en la model card: `TPG-6.3-Astra-Xet-Ultra-Scale` (no se proporciona URL en la información disponible)
- Documentación de Xet mencionada en la model card: `docs/` del repositorio (no se proporciona URL directa)
