# staccs/Qwen3.6-35B-A3B-Qwencoin

## Resumen

`staccs/Qwen3.6-35B-A3B-Qwencoin` es un repositorio derivado de `Qwen/Qwen3.6-35B-A3B`, un modelo de mezcla de expertos (MoE) multimodal de tipo imagen-texto a texto, publicado por el usuario `staccs` bajo licencia Apache 2.0. El repositorio declara 35.951.822.704 parámetros totales en los metadatos del Hub y un tamaño de 77,5 GB. Su pipeline es `image-text-to-text` y su arquitectura se corresponde con la familia `Qwen3_5MoeForConditionalGeneration` (`model_type: qwen3_5_moe`), es decir, un transformer MoE con capacidad de entrada de imágenes.

La particularidad de esta ficha es que el propio autor describe el repositorio como un "open bake" en estado abierto: un intento de integrar circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) dentro de los pesos del modelo base. La model card indica explícitamente que la puerta de validación no está superada, que la fila `forward-reads-circuit` falla, que el repositorio no contiene pesos cuantizados y que no se ha ejecutado una carga completa con `from_pretrained`. Por tanto, debe tratarse como un artefacto experimental y no como un modelo listo para producción.

Su relevancia ahora es limitada y fundamentalmente documental: sirve como ejemplo de un proceso de "bake" fallido o incompleto, y advierte de que las afirmaciones de una model card no equivalen a evidencia de que los pesos ejecuten lo que se afirma. Para uso práctico conviene acudir al modelo base `Qwen/Qwen3.6-35B-A3B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen3_5_moe`, clase `Qwen3_5MoeForConditionalGeneration`) |
| Parametros totales | 35.951.822.704 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en el repositorio; solo `safetensors` en `bfloat16` (66,97 GiB en 26 archivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bfloat16`) |
| Pipeline | image-text-to-text |
| Modelo base | `Qwen/Qwen3.6-35B-A3B` |
| Tamano del repositorio | 77,5 GB |
| Descargas / likes | 193 / 0 |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia `Qwen3_5MoeForConditionalGeneration`, un transformer de mezcla de expertos con soporte de entrada de imágenes y texto (pipeline `image-text-to-text`). El autor indica que el modelo base no está "abliterated" y que el repositorio solo contiene precisión completa (`bfloat16`), sin cuantizaciones GGUF ni de otro tipo. El número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos y si hubo RLHF o DPO no se detallan en la información disponible.

El elemento diferencial que el autor intenta introducir es un "bake" de circuitos: tensores adicionales destinados a ejecutar SHA-256, QWork/1 y Leanify/1 dentro del forward pass del modelo, sin modificar los tensores originales del modelo base. La model card describe el plan de trabajo (hacer que el forward lea el circuito, colocarlo en una ruta residual no enrutada del MoE, cubrir los tres componentes, emitir las llamadas en el slot nativo de herramientas `qwen_hermes`/`qwen35_xml` y devolver las trazas en la misma generación). Sin embargo, el estado declarado es que la construcción no ha producido tensores y que la fila `forward-reads-circuit` de la puerta de validación falla. También se menciona un archivo separado `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, y que no hay plantilla de chat upstream.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base `Qwen/Qwen3.6-35B-A3B`.
- Procesamiento de entradas de imagen y texto (pipeline `image-text-to-text`), según los metadatos del repositorio.
- Soporte de tool calling en el formato nativo de la familia (`qwen_hermes`/`qwen35_xml`), según la model card; no hay evidencia de que funcione en este commit.
- Capacidad de agentes y razonamiento multi-paso: no disponible como capacidad verificada en este repositorio.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Modo "thinking", visión o audio: no disponible como capacidad verificada; la visión se infiere del pipeline, pero no hay confirmación de ejecución.
- Circuitos SHA-256, QWork/1 y Leanify/1: declarados como objetivo del bake, con estado `pending`/`fail` en la puerta de validación; no verificados.

## Casos de uso

- Evaluación de artefactos de "bake" y auditoría de model cards: el repositorio sirve para estudiar cómo se documenta un proceso de integración de circuitos en pesos y cómo se distinguen afirmaciones de evidencia. Es adecuado porque la propia card expone una tabla de puerta de validación con estados y evidencias.
- Reproducción de la carga del modelo base: al ser un derivado de `Qwen/Qwen3.6-35B-A3B` con los mismos nombres de tensor según la card, puede usarse para comparar el comportamiento del base frente al derivado en tareas de imagen-texto, siempre que se ejecute una carga completa con `from_pretrained`.
- Investigación sobre tool calling en familias MoE: la card describe el formato de llamada a herramientas `qwen_hermes`/`qwen35_xml`, útil para estudiar cómo se integran llamadas a funciones en modelos Qwen MoE, aunque no hay confirmación de que este commit las emita correctamente.
- Pruebas de infraestructura de inferencia en precisión completa: con 66,97 GiB de pesos en `bfloat16`, el repositorio permite validar despliegues en nodos con 128 GB de memoria (por ejemplo, Strix Halo) y comparar con vLLM o transformers.
- Estudio de fallos de validación: las filas `forward-reads-circuit` (fail) y las `conformance-*` (pending) son un caso práctico para diseñar pruebas de conformidad de circuitos en pesos.
- Referencia para desarrolladores que evalúan modelos derivados: permite ilustrar por qué no debe desplegarse un derivado sin manifiesto de circuitos ni pruebas de conformidad, y por qué conviene verificar la integridad del modelo base antes de adoptarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: 66,97 GiB de pesos más overhead; la card indica que no cabe en GPU de 24 GB ni de 36 GB, y que sí cabe en 128 GB (Strix Halo).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, se requiere un acelerador con al menos ~70 GB de memoria para precisión completa.
- Cabe en GPU de consumo: no, según la tabla de la card (24 GB: no; 36 GB: no).
- Opciones de despliegue: transformers y vLLM con `safetensors`; no hay GGUF cuantizado en el repositorio. TensorFold (ROCm, MLX, MPS) está anunciado como "coming" con PRs abiertos y sin tokens generados todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `staccs/Qwen3.6-35B-A3B-Qwencoin` | 35,95 B (MoE) | no disponible | Apache 2.0 | safetensors bfloat16, 77,5 GB | Bake abierto, puerta de validación no superada |
| `Qwen/Qwen3.6-35B-A3B` | 35,95 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base; sin circuitos añadidos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- El repositorio no ha superado su propia puerta de validación: `forward-reads-circuit` falla y las pruebas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están pendientes.
- No se ha ejecutado una carga completa con `from_pretrained`; no hay evidencia de que el checkpoint funcione en inferencia.
- No hay manifiesto de circuitos (`qwencoin-circuits.json`) y existe un archivo `model-qwencoin-circuits.safetensors` sin cobertura de manifiesto.
- La card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos; no deben darse por ciertas.
- No hay plantilla de chat upstream, lo que complica el uso conversacional directo.
- No hay cuantizaciones disponibles, por lo que el despliegue exige ~67 GiB de pesos en `bfloat16`.
- El campo de idiomas está vacío; no hay información sobre cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental del artefacto desaconseja su uso en producción.
- La model card incluye enlaces promocionales a un servicio de radio externo (`fullstacc.fun`) ajenos al contenido técnico del modelo.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Los resultados de búsqueda web encontrados corresponden a un juego de cartas llamado STACCS y no guardan relación con este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.6-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio TensorFold (PRs mencionados en la card): https://github.com/staccDOTsol/TensorFold/pull/4
- Repositorio TensorFold (PR 5): https://github.com/staccDOTsol/TensorFold/pull/5
- Repositorio TensorFold (PR 6): https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio promocional citado en la card: https://fullstacc.fun
- Resultados de búsqueda web: corresponden a un juego de cartas (BoardGameGeek, STICCY, Amazon) sin relación con el modelo.
