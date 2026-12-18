# staccs/Qwen4-35B-A3B-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-Qwencoin` es un repositorio de Hugging Face que se presenta como un "open bake" del modelo base `Qwen/Qwen4-35B-A3B`, es decir, una variante experimental derivada de un modelo de mezcla de expertos (MoE) de la familia Qwen4 con pipeline `image-text-to-text`. El autor, `staccs`, declara explícitamente en la model card que el bake está en estado abierto y que **no** debe considerarse ni "Qwencoin" ni "Leanify": la construcción del circuito que motivaba el nombre no ha superado la puerta de verificación.

El modelo conserva la arquitectura del base (`Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) y los pesos en precisión completa (bfloat16, 105,8 GiB repartidos en 33 ficheros safetensors), con 56.823.261.843 parámetros totales según los metadatos del Hub. La model card documenta que el checkpoint no ha sido modificado respecto al base ("card revision, no weights changed"), que no hay plantilla de chat upstream y que la fila `forward-reads-circuit` de la puerta de verificación falla porque el checkpoint preparado no contiene mapa de pesos.

Su relevancia es, por tanto, metodológica más que de rendimiento: sirve como ejemplo de un repositorio que documenta de forma transparente un proceso de "bake" fallido o incompleto, con una lista de trabajo abierta y criterios de aceptación explícitos, en lugar de publicar afirmaciones no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16); el autor indica que no hay GGUF cuantizado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (términos upstream preservados) |
| Formato de pesos | safetensors (bfloat16), 105,8 GiB en 33 ficheros; tamaño del repo 116,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen4-35B-A3B`: un transformer de mezcla de expertos identificado en la model card como familia `Qwen4MoeForConditionalGeneration` con `model_type: qwen4_moe`, orientado a tareas `image-text-to-text` (multimodal imagen-texto). Los metadatos del Hub registran 56.823.261.843 parámetros totales, aunque no se detalla el número de parámetros activos por token ni la configuración de expertos.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO. Respecto al "bake" que da nombre al repositorio, la model card indica que no se ha ejecutado ninguna conversión válida de esta familia, que no existe manifiesto `qwencoin-circuits.json`, que el fichero `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto y que el checkpoint preparado carece de mapa de pesos. El autor retira explícitamente las afirmaciones de tarjetas anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos.

## Capacidades

- Generación de texto y procesamiento multimodal imagen-texto, heredados del pipeline `image-text-to-text` del modelo base.
- Razonamiento, código y matemáticas: capacidades esperables del base Qwen4-35B-A3B, aunque no verificadas en este repositorio.
- Soporte de tool calling: la model card indica que no se ha detectado plantilla de chat ni slot de herramientas nativo upstream, por lo que el soporte efectivo no está confirmado.
- Agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Capacidades multilingües: no disponibles; el campo de idiomas del Hub está vacío.
- Modo "thinking" o visión/audio: no disponible en la documentación proporcionada.

## Casos de uso

- Evaluación de reproducibilidad de "bakes": el repositorio sirve para estudiar cómo se documenta una puerta de verificación con filas `pending`/`pass`/`fail` y qué evidencia falta (mapa de pesos, manifiestos de conformidad) antes de dar por bueno un checkpoint derivado.
- Auditoría de integridad de pesos: la lista de trabajo `base-integrity` exige conservar nombres, dtypes, formas y bytes de todos los tensores upstream y añadir solo tensores nuevos, lo que lo convierte en un caso práctico de comparación tensor a tensor frente al base.
- Investigación sobre MoE y rutado: al ser un MoE de 56,8B parámetros totales, puede usarse para analizar cómo se comporta un router aprendido frente a rutas residuales compartidas, tal como plantea el ítem `circuit-site`.
- Desarrollo de cargadores alternativos: la model card menciona TensorFold (ROCm, MLX, MPS) con PRs abiertos (#4, #5, #6), por lo que el repo es un banco de pruebas para validar loaders de la familia `Qwen4MoeForConditionalGeneration`.
- Docencia y divulgación sobre licencias y atribución: es un ejemplo de repositorio que preserva la licencia Apache 2.0 del upstream y distingue entre afirmaciones retiradas y estado real del commit.
- Integración en pipelines de transformers/vLLM en precisión completa: el autor indica que el checkpoint corre en transformers y vLLM con safetensors, aunque no hay evidencia de que la carga completa `from_pretrained` se haya ejecutado (fila `stock-loader` en `pending`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 106,0 GiB totales en bfloat16 (105,8 GiB de pesos), según la tabla de la model card.
- GPU de 24 GB: no cabe en bfloat16.
- GPU de 36 GB: no cabe en bfloat16.
- GPU de 128 GB (Strix Halo): sí cabe en bfloat16, según la tabla del autor.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); la única referencia explícita es Strix Halo de 128 GB.
- Cuantizaciones: no hay GGUF ni otras cuantizaciones en el repositorio; el autor indica "full-precision only".
- Opciones de despliegue: transformers y vLLM con safetensors; TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según la model card, todavía no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado en este repositorio |
|---|---|---|---|---|
| `staccs/Qwen4-35B-A3B-Qwencoin` | 56.823.261.843 | no disponible | apache-2.0 | bake abierto, sin circuito verificado |
| `Qwen/Qwen4-35B-A3B` (base) | no disponible en la informacion | no disponible | no disponible en la informacion | modelo upstream de referencia |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El propio autor advierte de que el repositorio **no es** Qwencoin ni Leanify y que las afirmaciones de tarjetas anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos quedan retiradas para este commit.
- La fila `forward-reads-circuit` de la puerta de verificación está en estado `fail`: el checkpoint preparado no tiene mapa de pesos y "una construcción que no produjo tensores no es un bake".
- Las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están en `pending`; no hay ficheros de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`, `STOCK-LOAD.json`) en el repositorio.
- No hay plantilla de chat upstream ni slot de herramientas nativo detectado, lo que limita el uso conversacional y el tool calling directo.
- No hay cuantizaciones disponibles: el despliegue exige al menos 106 GiB de memoria en bfloat16, lo que descarta GPUs de 24 GB y 36 GB.
- Los cargadores TensorFold para ROCm, MLX y MPS están en PRs abiertos y no han generado ningún token, por lo que no son una vía de despliegue validada.
- La model card incluye "non-claims" que acotan el alcance: no es un buscador de demostraciones, no es un clasificador de filosofía, no es Mathlib ni un elaborador compilado en pesos, y no es una cadena de consenso.
- Riesgo de alucinación y sesgos: no disponibles; no hay evaluación publicada en la información proporcionada.
- Licencia: Apache 2.0 con términos upstream preservados; conviene verificar las condiciones del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Los resultados de búsqueda web sobre "STACCS" corresponden a un juego de cartas (BoardGameGeek, STICCY, Amazon) y no guardan relación con este modelo.
